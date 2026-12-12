"""Import tables and module resolution (fix wave K1). Pure code, regex based, no AST library."""
import posixpath
import re

TS_EXTS = (".ts", ".tsx", ".js", ".jsx", ".mjs", ".vue", ".svelte")
_RESOLVE_EXTS = (".ts", ".tsx", ".js", ".jsx", ".mjs")
REEXPORT = "\x00export:"  # reserved key prefix: REEXPORT + exposed name (or `*`) + ":" + specifier

_PY_FROM = re.compile(r"^[ \t]*from[ \t]+(\.*[\w.]*)[ \t]+import[ \t]+(\([^)]*\)|[^\n(]*)", re.M)
_PY_IMPORT = re.compile(r"^[ \t]*import[ \t]+([^\n#;]+)", re.M)
_TS_IMPORT = re.compile(r"\bimport\s+(?:type\s+)?([^;'\"]*?)\s*\bfrom\s*['\"]([^'\"]+)['\"]", re.S)
_TS_EXPORT_NAMED = re.compile(r"\bexport\s+(?:type\s+)?\{([^}]*)\}\s*from\s*['\"]([^'\"]+)['\"]")
_TS_EXPORT_STAR = re.compile(r"\bexport\s+\*\s*(?:as\s+(\w+)\s*)?from\s*['\"]([^'\"]+)['\"]")
_AS = re.compile(r"^(\S+)\s+as\s+(\S+)$")


def _split_names(clause: str) -> list[tuple[str, str]]:
    """`a, b as c` -> [(local, original)]; `type` prefixes and comments are dropped."""
    out: list[tuple[str, str]] = []
    for raw in re.sub(r"#[^\n]*|//[^\n]*", "", clause).strip("() \t\r\n").split(","):
        item = re.sub(r"^type\s+", "", " ".join(raw.split()))
        if not item or item == "*":
            continue
        m = _AS.match(item)
        out.append((m.group(2), m.group(1)) if m else (item, item))
    return out


def _parse_py(text: str) -> dict[str, tuple[str, str | None]]:
    out: dict[str, tuple[str, str | None]] = {}
    for m in _PY_FROM.finditer(text):
        for local, orig in _split_names(m.group(2)):
            out[local] = (m.group(1), orig)
    for m in _PY_IMPORT.finditer(text):
        for part in m.group(1).split(","):
            part = " ".join(part.split())
            if not part:
                continue
            a = _AS.match(part)
            if a:
                out[a.group(2)] = (a.group(1), None)
            else:
                out[part] = (part, None)
                out.setdefault(part.split(".")[0], (part.split(".")[0], None))
    return out


def _parse_ts(text: str) -> dict[str, tuple[str, str | None]]:
    out: dict[str, tuple[str, str | None]] = {}
    for m in _TS_IMPORT.finditer(text):
        clause, spec = m.group(1).strip(), m.group(2)
        brace = re.search(r"\{([^}]*)\}", clause)
        if brace:
            for local, orig in _split_names(brace.group(1)):
                out[local] = (spec, orig)
            clause = (clause[:brace.start()] + clause[brace.end():]).strip().strip(",").strip()
        star = re.search(r"\*\s*as\s+(\w+)", clause)
        if star:
            out[star.group(1)] = (spec, None)
        elif clause and re.fullmatch(r"[\w$]+", clause):
            out[clause] = (spec, "default")
        elif clause:  # `d, * as ns` or `d,` left over
            head = clause.split(",")[0].strip()
            if re.fullmatch(r"[\w$]+", head):
                out[head] = (spec, "default")
    for m in _TS_EXPORT_NAMED.finditer(text):
        for exposed, orig in _split_names(m.group(1)):
            out[f"{REEXPORT}{exposed}:{m.group(2)}"] = (m.group(2), orig)
    for m in _TS_EXPORT_STAR.finditer(text):
        if m.group(1):
            out[m.group(1)] = (m.group(2), None)
        else:
            out[f"{REEXPORT}*:{m.group(2)}"] = (m.group(2), None)
    return out


def parse_imports(path: str, text: str) -> dict[str, tuple[str, str | None]]:
    """Local name -> (module specifier as written, imported symbol or None when the local name is the module)."""
    if path.endswith(".py"):
        return _parse_py(text)
    if path.endswith(TS_EXTS):
        return _parse_ts(text)
    return {}


# ---- module resolution ------------------------------------------------------

_tail_cache: tuple[set, int, dict[str, list[str]]] | None = None


def _tails(paths: set[str]) -> dict[str, list[str]]:
    """Every directory-boundary suffix of every path -> the paths that end with it (cached for the last set)."""
    global _tail_cache
    if _tail_cache is not None and _tail_cache[0] is paths and _tail_cache[1] == len(paths):
        return _tail_cache[2]
    idx: dict[str, list[str]] = {}
    for p in paths:
        segs = p.split("/")
        for i in range(len(segs)):
            idx.setdefault("/".join(segs[i:]), []).append(p)
    _tail_cache = (paths, len(paths), idx)
    return idx


def _unique(rels: list[str], paths: set[str], idx: dict[str, list[str]]) -> str | None:
    for rel in rels:  # exact root-relative path first
        if rel in paths:
            return rel
    hits = {p for rel in rels for p in idx.get(rel, [])}
    return next(iter(hits)) if len(hits) == 1 else None


def _resolve_py(spec: str, from_path: str, paths: set[str]) -> str | None:
    if spec.startswith("."):
        dots = len(spec) - len(spec.lstrip("."))
        base = posixpath.dirname(from_path)
        for _ in range(dots - 1):
            base = posixpath.dirname(base)
        rest = spec.lstrip(".").replace(".", "/")
        rel = posixpath.join(base, rest) if rest else base
        for cand in ([f"{rel}.py"] if rest else []) + [posixpath.join(rel, "__init__.py") if rel else "__init__.py"]:
            if cand in paths:
                return cand
        return None
    rel = spec.replace(".", "/")
    if not rel:
        return None
    return _unique([f"{rel}.py", f"{rel}/__init__.py"], paths, _tails(paths))


def _ts_candidates(rel: str) -> list[str]:
    cands = [rel] + [rel + e for e in _RESOLVE_EXTS] + [f"{rel}/index{e}" for e in _RESOLVE_EXTS]
    stem, ext = posixpath.splitext(rel)
    if ext in (".js", ".jsx", ".mjs"):  # TS sources imported with the compiled extension
        cands += [stem + ".ts", stem + ".tsx"]
    return cands


def _resolve_ts(spec: str, from_path: str, paths: set[str]) -> str | None:
    if spec.startswith("."):
        rel = posixpath.normpath(posixpath.join(posixpath.dirname(from_path), spec))
        return next((c for c in _ts_candidates(rel) if c in paths), None)
    segs = spec.split("/")
    if segs[0] not in ("@", "~") or len(segs) < 2:
        return None  # a package
    rel = "/".join(segs[1:])
    return _unique(_ts_candidates(rel), paths, _tails(paths))


def resolve_module(spec: str, from_path: str, paths: set[str]) -> str | None:
    """The snapshot path a specifier names, or None (a package, or no unique match)."""
    if from_path.endswith(".py"):
        return _resolve_py(spec, from_path, paths)
    return _resolve_ts(spec, from_path, paths)
