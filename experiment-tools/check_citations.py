"""Check every source citation of a saved wiki against the repository checkout.

Usage: check_citations.py <wiki.json> <repo dir> [<out.json>] [--commit SHA]
A citation is a Markdown link to <repo>/blob/<branch>/<path>[#La-Lb].
Checks: (1) the file exists, (2) the line range is inside the file,
(3) identifier support: when the text line that carries the citation names code in backticks,
at least one of those names appears in the cited lines (+-5 lines).
With --commit, check regular blobs at that snapshot, independent of the URL ref.
Profile grouping uses the fn- page prefix and the wiki's default developer engine.
Identifier matches are lexical evidence only, never a semantic correctness score.
"""
import argparse
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote

LINK = re.compile(r"\[([^\[\]\n]*)\]\((https://github\.com/[^/\s]+/[^/\s]+/blob/[^/\s)]+/([^)#\s]+))(?:#L(\d+)(?:-L(\d+))?)?\)")
TICK = re.compile(r"`([^`\n]{2,80})`")
FENCE = re.compile(r"```.*?```", re.S)
WORD = re.compile(r"[A-Za-z_][A-Za-z0-9_]{2,}")


def names(text: str) -> set[str]:
    out: set[str] = set()
    for t in TICK.findall(text):
        for w in WORD.findall(t):
            out.add(w)
    return out


def safe_path(path: str) -> bool:
    return (
        not re.search(r"[\\:\x00-\x1f]", path)
        and all(part and part.lower() != ".git" and part == part.rstrip(" .")
                and not re.match(r"^(?:con|prn|aux|nul|com[1-9]|lpt[1-9])(?:\.|$)", part, re.I)
                for part in path.split("/"))
    )


def snapshot(repo: Path, commit: str):
    if not re.fullmatch(r"[0-9a-fA-F]{4,64}", commit):
        raise ValueError("--commit requires a full or abbreviated commit hash")
    git = ["git", "--no-replace-objects", "--no-lazy-fetch", "-C", str(repo)]
    sha = subprocess.check_output([*git, "rev-parse", "--verify", commit + "^{commit}"]).decode().strip()
    if not sha.startswith(commit.lower()):
        raise ValueError("--commit must identify the commit directly")
    tree = subprocess.check_output([*git, "ls-tree", "-rz", "--full-tree", sha])
    blobs = {}
    for record in tree.split(b"\0"):
        if record:
            meta, path = record.split(b"\t", 1)
            mode, _, oid = meta.split()
            if mode in (b"100644", b"100755"):
                blobs[path.decode("utf-8", "surrogateescape")] = oid
    return sha, blobs


def rates(c: Counter):
    def ratio(num, den):
        return round(num / den, 4) if den else None

    ranged = c["range_ok"] + c["bad_range"]
    return {
        "file_exists": round(1 - c["missing_file"] / c["citations"], 4) if c["citations"] else None,
        "range_valid": round(c["range_ok"] / max(1, ranged), 4),
        "with_line_range": ratio(ranged, c["citations"]),
        "names_supported": ratio(c["names_supported"], c["with_names"]),
        "names_supported_exact": ratio(c["names_supported_exact"], c["with_names"]),
    }


def audit(wiki_path: Path, repo: Path, commit=None):
    wiki = json.loads(wiki_path.read_text(encoding="utf-8"))
    repo = repo.resolve(strict=True)
    sha, blobs = snapshot(repo, commit) if commit is not None else (None, {})
    files: dict[str, list[str] | None] = {}

    def lines_of(path: str):
        if not safe_path(path):
            return None
        if path not in files:
            if sha:
                if path not in blobs:
                    return None
                data = subprocess.check_output(
                    ["git", "--no-replace-objects", "--no-lazy-fetch", "-C", str(repo),
                     "cat-file", "blob", blobs[path].decode()]
                )
            else:
                p = (repo / path).resolve()
                if not p.is_relative_to(repo) or not p.is_file():
                    return None
                data = p.read_bytes()
            files[path] = data.decode("utf-8", errors="replace").splitlines()
        return files[path]

    engine = wiki.get("engine") or "v1"
    profiles = {}
    profile_files = {}
    tot = Counter()
    bad: list[dict] = []
    per_page: dict[str, dict] = {}
    cited_files: set[str] = set()
    for pid, page in (wiki.get("generated_pages") or {}).items():
        profile = "functional" if pid.startswith("fn-") else f"developer-{engine}"
        group = profiles.setdefault(profile, Counter())
        paths = profile_files.setdefault(profile, set())
        content = page.get("content") or ""
        body = FENCE.sub("", content)
        c = Counter()
        for line in body.splitlines():
            for m in LINK.finditer(line):
                path = unquote(m.group(3))
                a = int(m.group(4)) if m.group(4) else None
                b = int(m.group(5)) if m.group(5) else a
                c["citations"] += 1
                src = lines_of(path)
                if src is None:
                    c["missing_file"] += 1
                    bad.append({"page": pid, "cite": m.group(1), "why": "file not in repo"})
                    continue
                cited_files.add(path)
                paths.add(path)
                if a is None:
                    c["no_range"] += 1
                    continue
                if not (1 <= a <= b <= len(src)):
                    c["bad_range"] += 1
                    bad.append({"page": pid, "cite": m.group(1), "why": f"range outside file ({len(src)} lines)"})
                    continue
                c["range_ok"] += 1
                idents = names(LINK.sub("", line))
                if idents:
                    c["with_names"] += 1
                    token = re.compile(r"\b(?:" + "|".join(sorted(idents)) + r")\b")
                    if token.search("\n".join(src[a - 1:b])):
                        c["names_supported_exact"] += 1
                        c["names_supported"] += 1
                    elif token.search("\n".join(src[max(0, a - 6): b + 5])):
                        c["names_supported"] += 1
                    else:
                        bad.append({"page": pid, "cite": m.group(1), "why": "no named identifier in cited lines",
                                    "names": sorted(idents)[:8]})
        c["chars"] = len(content)
        per_page[pid] = dict(c)
        c["pages"] = 1
        if not c["citations"]:
            c["pages_without_citation"] = 1
        group.update(c)
        tot.update(c)

    res = {
        "wiki": wiki_path.name,
        "engine": engine,
        "commit": sha,
        "wiki_type": wiki.get("wiki_type"),
        "model": wiki.get("model"),
        "totals": dict(tot),
        "distinct_cited_files": len(cited_files),
        "rates": rates(tot),
        "profiles": {
            key: {"totals": dict(counts), "rates": rates(counts),
                  "distinct_cited_files": len(profile_files[key])}
            for key, counts in profiles.items()
        },
        "problems": bad,
        "per_page": per_page,
    }
    return res


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("wiki", type=Path)
    parser.add_argument("repo", type=Path)
    parser.add_argument("out", type=Path, nargs="?")
    parser.add_argument("--commit", help="read Git objects at this full or abbreviated commit hash")
    args = parser.parse_args()
    try:
        res = audit(args.wiki, args.repo, args.commit)
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        parser.error(str(exc))
    if args.out:
        args.out.write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({k: v for k, v in res.items() if k not in ("problems", "per_page")}, indent=2))
    print("problems:", len(res["problems"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
