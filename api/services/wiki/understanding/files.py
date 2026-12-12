"""Repo reader: lists source files with the RAG indexer's rules and classifies them."""
import fnmatch
import hashlib
import re
from dataclasses import dataclass
from pathlib import Path

from api.config import _should_process_file, configs, iterate_files

EXTRA_CODE = (".sql", ".kt", ".vue")
CONFIG_EXT = (".json", ".yaml", ".yml", ".properties", ".xml", ".toml")
DOC_EXT = (".md", ".txt", ".rst")
I18N_RE = re.compile(r"(^|/)(i18n|locales?|lang|translations)/([^/]+/)?[^/]+\.json$|(^|/)messages[^/]*\.properties$")
LOCK_NAMES = {"package-lock.json", "yarn.lock", "pnpm-lock.yaml", "poetry.lock", "uv.lock",
              "Cargo.lock", "composer.lock", "Pipfile.lock"}
MAX_BYTES = 200_000
_TEST_DIRS = {"test", "tests", "__tests__"}
_TEST_NAME_PATTERNS = ("*Test.*", "*Tests.*", "*_test.*", "*.spec.*", "*.test.*", "test_*.py")
_JVM_LANGS = ("java", "kotlin", "scala")


@dataclass
class SourceFile:
    path: str
    text: str
    lines: list[str]
    sha256: str
    kind: str
    component: str
    is_test: bool
    skipped: str | None = None


Snapshot = dict[str, SourceFile]


def is_test_path(path: str) -> bool:
    parts = path.split("/")
    if any(d in _TEST_DIRS for d in parts[:-1]):
        return True
    return any(fnmatch.fnmatchcase(parts[-1], pat) for pat in _TEST_NAME_PATTERNS)


def _lcp(seqs: list[tuple[str, ...]]) -> tuple[str, ...]:
    out = seqs[0]
    for s in seqs[1:]:
        n = 0
        while n < min(len(out), len(s)) and out[n] == s[n]:
            n += 1
        out = out[:n]
    return out


def java_package_prefixes(paths: list[str]) -> dict[str, tuple[str, ...]]:
    pkgs: dict[str, list[tuple[str, ...]]] = {}
    for p in paths:
        dirs = p.split("/")[:-1]
        if "src" not in dirs:
            continue
        i = dirs.index("src")
        unit = "/".join(dirs[:i])
        rest = dirs[i + 1:]
        if rest[:1] in (["main"], ["test"]):
            rest = rest[1:]
        if rest[:1] and rest[0] in _JVM_LANGS:
            pkgs.setdefault(unit, []).append(tuple(rest[1:]))
    return {unit: _lcp(seqs) for unit, seqs in pkgs.items()}


def component_of(path: str, java_prefix: dict[str, tuple[str, ...]]) -> str:
    dirs = path.split("/")[:-1]
    if "src" not in dirs:
        return "/".join(dirs[:2]) or "(root)"
    i = dirs.index("src")
    unit = "/".join(dirs[:i])
    rest = dirs[i + 1:]
    if rest[:1] in (["main"], ["test"]):
        rest = rest[1:]
    if rest[:1] in (["java"], ["kotlin"], ["scala"], ["resources"]):
        lang, rest = rest[0], rest[1:]
        pre = java_prefix.get(unit, ())
        if lang != "resources" and tuple(rest[:len(pre)]) == pre:
            rest = rest[len(pre):]
    return "/".join(([unit] if unit else []) + rest[:2]) or unit or "(root)"


def component_dir(files: list[str], key: str) -> str:
    """Y12-1: the directory a component really lives in: the longest common directory of its files (keeps `src`,
    which the component key drops). `key` when there are no files or they share no directory."""
    dirs = [tuple(p.split("/")[:-1]) for p in files]
    return ("/".join(_lcp(dirs)) if dirs else "") or key


def _kind(path: str) -> str:
    if I18N_RE.search(path):
        return "i18n"
    if path.endswith(CONFIG_EXT):
        return "config"
    if path.endswith(DOC_EXT):
        return "doc"
    return "code"


def _sha256(full: Path) -> str:
    h = hashlib.sha256()
    with open(full, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def read_repo_files(root: str, *, excluded_dirs=None, excluded_files=None,
                    included_dirs=None, included_files=None) -> Snapshot:
    use_inc = bool(included_dirs or included_files)
    inc_dirs = list(set(included_dirs or []))
    inc_files = list(set(included_files or []))
    exc_dirs: list[str] = []
    exc_files: list[str] = []
    if not use_inc:
        ff = configs.get("file_filters", {})
        exc_dirs = list(set(ff.get("excluded_dirs", [])) | set(excluded_dirs or []))
        exc_files = list(set(ff.get("excluded_files", [])) | set(excluded_files or []))

    rels = set(iterate_files(root, excluded_dirs, excluded_files, included_dirs, included_files))
    base = Path(root)
    for p in base.rglob("*"):
        if p.is_file() and p.suffix.lower() in EXTRA_CODE + (".properties", ".xml", ".toml"):
            rel = p.relative_to(base)
            if _should_process_file(rel, use_inc, inc_dirs, inc_files, exc_dirs, exc_files):
                rels.add(rel.as_posix())
    rels = sorted(r for r in rels if not (Path(r).name.startswith(".env") or Path(r).name.endswith(".env")))
    # A cloned repo is untrusted: a symlink could pull a file from outside the repo into prompts and pages.
    base_real = base.resolve()
    rels = [r for r in rels if not (base / r).is_symlink() and (base / r).resolve().is_relative_to(base_real)]

    pre = java_package_prefixes(rels)
    snap: Snapshot = {}
    for rel in rels:
        full = base / rel
        name = Path(rel).name
        sha = _sha256(full)
        component = component_of(rel, pre)
        is_test = is_test_path(rel)
        skipped = None
        if name in LOCK_NAMES:
            skipped = "lock"
        elif full.stat().st_size > MAX_BYTES:
            skipped = "too_large"
        else:
            raw = full.read_bytes()
            if b"\x00" in raw[:8192]:
                skipped = "binary"
            else:
                try:
                    text = raw.decode("utf-8")
                except UnicodeDecodeError:
                    text = raw.decode("gbk", errors="replace")
        if skipped:
            snap[rel] = SourceFile(rel, "", [], sha, "skipped", component, is_test, skipped)
        else:
            snap[rel] = SourceFile(rel, text, text.splitlines(), sha, _kind(rel), component, is_test)
    return snap


def scope_hints(root: str, snap: Snapshot, filters: dict | None, *, max_lines: int = 8, max_names: int = 6) -> list[str]:
    """Z3-5 (audit item E2): on a partial run, one fact line per parent folder that is only partly indexed, counted
    from the repository tree before the include filter. The writer and roll-up prompts get them so that a sentence
    about every package is not written from the few the run indexed. A whole-repository run has none (D-41)."""
    f = filters or {}
    if not (f.get("included_dirs") or f.get("included_files")):
        return []
    tree = iterate_files(root, f.get("excluded_dirs"), f.get("excluded_files"))
    indexed = {p for p, s in snap.items() if not s.skipped}
    total: dict[str, set[str]] = {}
    done: dict[str, set[str]] = {}
    for path in tree:
        parts = path.split("/")
        for i in range(len(parts) - 1):
            parent = "/".join(parts[:i])
            total.setdefault(parent, set()).add(parts[i])
            if path in indexed:
                done.setdefault(parent, set()).add(parts[i])
    rows = [(parent, sorted(kids), sorted(done.get(parent, ()))) for parent, kids in total.items()
            if len(kids) > len(done.get(parent, ())) > 0]
    rows.sort(key=lambda r: (-len(r[1]), r[0]))
    out = []
    for parent, kids, kept in rows[:max_lines]:
        names = ", ".join(kept[:max_names]) + (f", +{len(kept) - max_names}" if len(kept) > max_names else "")
        out.append(f"`{parent + '/' if parent else './'}`: {len(kept)} of {len(kids)} folders are in this run "
                   f"({names}); do not state what every folder has.")
    return out
