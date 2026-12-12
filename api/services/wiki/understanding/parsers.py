"""Plain-code parsers: i18n files, test names, route tables and documentation headings. No model call."""
import ast
import json
import re
from collections.abc import Callable
from pathlib import PurePosixPath

from api.services.wiki.understanding.files import SourceFile, Snapshot
from api.services.wiki.understanding.guards import _balanced_cond, _tidy
from api.services.wiki.understanding.fn_rules import STATUS_RE
from api.services.wiki.understanding.model import Fact
from api.services.wiki.understanding.textutil import ident_words, text_words

_PROP_RE = re.compile(r"^\s*([^=:\s#!][^=:]*?)\s*[=:]\s*(.*)$")
_JVM_TEST_RE = re.compile(r"@Test\b|\[Fact\]|\[Test\]")
_JVM_FN_RE = re.compile(r"(?:void|fun|Task)\s+(\w+)\s*\(")
_JS_TEST_RE = re.compile(r"\b(?:it|test)\(\s*['\"`](.+?)['\"`]")
_JS_DESCRIBE_RE = re.compile(r"describe\(\s*['\"`](.+?)['\"`]")
_PY_TEST_RE = re.compile(r"^(\s*)(?:async\s+)?def\s+(test_\w+)\s*\(")
_PY_CLASS_RE = re.compile(r"^(\s*)class\s+(Test\w+)")
_GO_TEST_RE = re.compile(r"^func\s+(Test\w+)\(")
_CALL_RE = re.compile(r"(\w+)\.(\w+)\(")
_CLASS_RE = re.compile(r"\bclass\s+(\w+)")
_SPRING_PREFIX_RE = re.compile(r'@RequestMapping\(\s*(?:value\s*=\s*|path\s*=\s*)?"([^"]*)"')
_SPRING_METHOD_RE = re.compile(r'@(Get|Post|Put|Delete|Patch)Mapping(?:\(\s*(?:value\s*=\s*|path\s*=\s*)?"([^"]*)"[^)]*\))?')
_HANDLER_RE = re.compile(r"\s(\w+)\s*\(")
_FA_PREFIX_RE = re.compile(r"APIRouter\(\s*prefix\s*=\s*[\"']([^\"']*)")
_FA_ROUTE_RE = re.compile(r"@\w+\.(get|post|put|delete|patch)\(\s*[\"']([^\"']*)[\"']")   # M8: `""` is the prefix itself
_FA_DEF_RE = re.compile(r"(?:async\s+)?def (\w+)")
_NG_ROUTE_RE = re.compile(r"\{\s*path:\s*'([^']*)'\s*,\s*(?:component:\s*(\w+)|redirectTo:\s*'([^']*)')")
_HEADING_RE = re.compile(r"^#{1,6}\s+(.+?)\s*$")
_NEXT_PAGES = {"page.tsx", "page.jsx", "page.ts", "page.js"}
_LOCALE_DIR_RE = re.compile(r"^[A-Za-z]{2,3}([-_][A-Za-z0-9]{2,4})?$")
_GENERIC_DIRS = {"i18n", "locale", "locales", "lang", "translations"}


def _fact(kind: str, key: str, f: SourceFile, start: int, end: int, quote: str, attrs: dict) -> Fact:
    return Fact(kind=kind, key=key, attrs=attrs, path=f.path, start=start, end=end, quote=quote, conf="exact")


def _first_line(f: SourceFile) -> str:
    return next((ln.strip() for ln in f.lines if ln.strip()), "")


def _norm_path(*parts: str) -> str:
    return re.sub(r"/{2,}", "/", "/" + "/".join(p.strip("/") for p in parts if p.strip("/")))


# ---- i18n -------------------------------------------------------------------

def _lang(path: str) -> str:
    stem = PurePosixPath(path).stem
    if stem.startswith("messages"):
        return stem[len("messages"):].lstrip("_") or "default"
    return stem


def parse_i18n(f: SourceFile) -> list[Fact]:
    lang = _lang(f.path)
    out: list[Fact] = []
    if f.path.endswith(".json"):
        try:
            data = json.loads(f.text)
        except ValueError:
            return []
        leaves: list[tuple[str, str]] = []

        def walk(node, prefix: str) -> None:
            if isinstance(node, dict):
                for k, v in node.items():
                    walk(v, f"{prefix}.{k}" if prefix else str(k))
            elif isinstance(node, str):
                leaves.append((prefix, node))

        walk(data, "")
        pure = PurePosixPath(f.path)
        ns = pure.stem if _LOCALE_DIR_RE.match(pure.parent.name) and pure.parent.name not in _GENERIC_DIRS else None
        if ns:
            lang = pure.parent.name  # apps/web/locales/en-us/<namespace>.json
        cursor = 0
        for flat, text in leaves:
            needle = f'"{flat.rsplit(".", 1)[-1]}"'
            ln = next((i for i in range(cursor, len(f.lines)) if needle in f.lines[i]), None)
            if ln is None:
                line, quote = 1, ""
            else:
                line, quote, cursor = ln + 1, f.lines[ln].strip(), ln + 1
            attrs = {"text": text, "lang": lang, "key": f"{ns}.{flat}" if ns else flat, "role": "label"}
            if ns:
                attrs["ns"] = ns
            out.append(_fact("ui.text", f"{f.path}:{flat}", f, line, line, quote, attrs))
        return out
    for i, line in enumerate(f.lines):
        if line.lstrip().startswith(("#", "!")):
            continue
        m = _PROP_RE.match(line)
        if m:
            key, text = m.group(1).strip(), m.group(2).strip()
            out.append(_fact("ui.text", f"{f.path}:{key}", f, i + 1, i + 1, line.strip(),
                             {"text": text, "lang": lang, "key": key, "role": "label"}))
    return out


# ---- test names -------------------------------------------------------------

def _test_kind(path: str) -> str:
    low = path.lower()
    if any(s in low for s in ("e2e", "cypress", "playwright")):
        return "e2e"
    if "integration" in low:
        return "integration"
    return "unit"


def _gwt(words: list[str]) -> dict[str, str]:
    out = {"given": "", "when": "", "then": ""}
    marks = [(w, i) for i, w in enumerate(words) if w in out]
    for n, (w, i) in enumerate(marks):
        if out[w]:
            continue
        end = marks[n + 1][1] if n + 1 < len(marks) else len(words)
        out[w] = " ".join(words[i + 1:end])
    return out


def _nearest(lines: list[str], idx: int, rx: re.Pattern) -> str:
    for j in range(idx - 1, -1, -1):
        m = rx.search(lines[j])
        if m:
            return m.group(1)
    return ""


def _test_starts(f: SourceFile) -> list[tuple[int, str, str, list[str]]]:
    """(line index, test name, suite, words) for each test in the file."""
    ext = PurePosixPath(f.path).suffix
    lines = f.lines
    out = []
    if ext in (".java", ".kt", ".cs"):
        for i, line in enumerate(lines):
            if _JVM_TEST_RE.search(line):
                for j in range(i + 1, min(i + 4, len(lines))):
                    m = _JVM_FN_RE.search(lines[j])
                    if m:
                        out.append((j, m.group(1), _nearest(lines, j, _CLASS_RE), ident_words(m.group(1))))
                        break
    elif ext in (".ts", ".tsx", ".js", ".jsx"):
        for i, line in enumerate(lines):
            m = _JS_TEST_RE.search(line)
            if m:
                out.append((i, m.group(1), _nearest(lines, i, _JS_DESCRIBE_RE), text_words(m.group(1))))
    elif ext == ".py":
        for i, line in enumerate(lines):
            m = _PY_TEST_RE.match(line)
            if m:
                indent = len(m.group(1))
                suite = ""
                for j in range(i - 1, -1, -1):
                    c = _PY_CLASS_RE.match(lines[j])
                    if c and len(c.group(1)) < indent:
                        suite = c.group(2)
                        break
                out.append((i, m.group(2), suite, ident_words(m.group(2))))
    elif ext == ".go":
        for i, line in enumerate(lines):
            m = _GO_TEST_RE.match(line)
            if m:
                out.append((i, m.group(1), "", ident_words(m.group(1))))
    return out


def parse_tests(f: SourceFile) -> list[Fact]:
    starts = _test_starts(f)
    out: list[Fact] = []
    for n, (idx, name, suite, words) in enumerate(starts):
        body_end = starts[n + 1][0] if n + 1 < len(starts) else len(f.lines)
        while body_end > idx + 1 and not f.lines[body_end - 1].strip():
            body_end -= 1
        calls: list[list[str]] = []
        for line in f.lines[idx:body_end]:
            for m in _CALL_RE.finditer(line):
                pair = [m.group(1), m.group(2)]
                if pair not in calls:
                    calls.append(pair)
        attrs = {"name": name, "suite": suite, "kind": _test_kind(f.path), "words": words,
                 "calls": calls, **_gwt(words)}
        out.append(_fact("test.case", f"{f.path}:{name}", f, idx + 1, body_end, f.lines[idx].strip(), attrs))
    return out


# ---- routes -----------------------------------------------------------------

def parse_spring_routes(f: SourceFile) -> list[Fact]:
    lines = f.lines
    cls_idx = next((i for i, ln in enumerate(lines) if _CLASS_RE.search(ln)), len(lines))
    cls = _CLASS_RE.search(lines[cls_idx]).group(1) if cls_idx < len(lines) else ""
    prefix = ""
    for ln in lines[:cls_idx]:
        m = _SPRING_PREFIX_RE.search(ln)
        if m:
            prefix = m.group(1)
    out: list[Fact] = []
    for i, line in enumerate(lines):
        m = _SPRING_METHOD_RE.search(line)
        if not m:
            continue
        for j in range(i + 1, min(i + 6, len(lines))):
            if lines[j].strip().startswith("@"):
                continue
            h = _HANDLER_RE.search(lines[j])
            if h:
                method, path = m.group(1).upper(), _norm_path(prefix, m.group(2) or "")
                handler = f"{cls}.{h.group(1)}" if cls else h.group(1)
                out.append(_fact("contract.http.provides", f"{method} {path}", f, i + 1, j + 1, line.strip(),
                                 {"method": method, "path": path, "handler": handler, "framework": "spring"}))
            break
    return out


def parse_fastapi_routes(f: SourceFile) -> list[Fact]:
    prefix = next((m.group(1) for m in map(_FA_PREFIX_RE.search, f.lines) if m), "")
    out: list[Fact] = []
    for i, line in enumerate(f.lines):
        m = _FA_ROUTE_RE.search(line)
        if not m:
            continue
        for j in range(i + 1, len(f.lines)):
            d = _FA_DEF_RE.search(f.lines[j])
            if d:
                method, path = m.group(1).upper(), _norm_path(prefix, m.group(2))
                out.append(_fact("contract.http.provides", f"{method} {path}", f, i + 1, j + 1, line.strip(),
                                 {"method": method, "path": path, "handler": d.group(1), "framework": "fastapi"}))
                break
    return out


def parse_angular_routes(f: SourceFile) -> list[Fact]:
    if "Routes" not in f.text:
        return []
    out: list[Fact] = []
    for i, line in enumerate(f.lines):
        for m in _NG_ROUTE_RE.finditer(line):
            path = m.group(1)
            attrs: dict = {"path": path}
            if m.group(2):
                attrs["component"] = m.group(2)
            if m.group(3) is not None:
                attrs["redirect_to"] = "/" + m.group(3).lstrip("/")
            out.append(_fact("ui.route", "/" + path, f, i + 1, i + 1, line.strip(), attrs))
    return out


def parse_next_routes(f: SourceFile) -> list[Fact]:
    p = PurePosixPath(f.path)
    dirs = p.parts[:-1]
    if p.name not in _NEXT_PAGES or "app" not in dirs:
        return []
    segs = dirs[dirs.index("app") + 1:]
    path = "/" + "/".join(segs)
    return [_fact("ui.route", path, f, 1, 1, _first_line(f), {"path": path, "file": f.path})]


# ---- documentation ----------------------------------------------------------

def parse_doc(f: SourceFile) -> list[Fact]:
    headings: list[str] = []
    fenced = False
    for line in f.lines:
        if line.lstrip().startswith("```"):
            fenced = not fenced
            continue
        m = None if fenced else _HEADING_RE.match(line)
        if m:
            headings.append(m.group(1))
    name = PurePosixPath(f.path).name.lower()
    kind = "readme" if name.startswith("readme") else "docs"
    attrs = {"kind": kind, "title": headings[0] if headings else "", "headings": headings}
    return [_fact("doc.existing", f.path, f, 1, 1, _first_line(f), attrs)]


# ---- dispatch ---------------------------------------------------------------

def run_parsers(snap: Snapshot) -> list[Fact]:
    out: list[Fact] = []
    for f in snap.values():
        if f.skipped:
            continue
        if f.kind == "i18n":
            out += parse_i18n(f)
        elif f.is_test:
            out += parse_tests(f)
        elif f.kind == "doc":
            out += parse_doc(f)
        else:
            ext = PurePosixPath(f.path).suffix
            if ext in (".java", ".kt"):
                out += parse_spring_routes(f)
            elif ext == ".py":
                out += parse_fastapi_routes(f)
            elif ext == ".ts":
                out += parse_angular_routes(f)
            if PurePosixPath(f.path).name in _NEXT_PAGES:
                out += parse_next_routes(f)
    return out


# ---- persistence writes the extraction missed (fix wave K6) -------------------

_RECV = r"(?i:\w*(?:session|db))"
_ADD_NEW = re.compile(rf"\b{_RECV}\.add\(\s*(?:await\s+)?([A-Z]\w*)\s*\(")
_ADD_VAR = re.compile(rf"\b{_RECV}\.add\(\s*([A-Za-z_]\w*)\s*\)")
_DEL_VAR = re.compile(rf"\b{_RECV}\.delete\(\s*([A-Za-z_]\w*)\s*\)")
_STMT = re.compile(r"(?<![\w])(?:\w+\.)?(insert|update|delete)\(\s*([A-Z]\w*)\s*\)")
_OBJECTS_CREATE = re.compile(r"\b([A-Z]\w*)\.objects\.create\(")
_PRISMA = re.compile(r"\bprisma\.(\w+)\.(create|update|delete)(?:Many)?\(")
_STMT_OP = {"insert": "create", "update": "update", "delete": "delete"}
_NEW_OF = re.compile(r"=\s*(?:await\s+)?([A-Z]\w*)\s*\(")
_READ_OF = re.compile(r"select\(\s*([A-Z]\w*)|\.get\(\s*([A-Z]\w*)\s*,")
_SET_ATTR = re.compile(r"^([a-z_]\w*)\.\w+\s*(?:[-+*/|&]|//)?=(?!=)")   # O4: `row.field = x`, `row.count += 1`


def _enclosing(fns: list, line: int, lines: list[str] | None = None):
    """Smallest function whose range holds the line. Extracted ranges can stop short of the real end: then the
    nearest earlier function counts when only blank or indented lines lie between its end and the line."""
    best = None
    for fn in fns:
        if fn.start <= line <= fn.end and (
                best is None or (fn.end - fn.start, -fn.start) < (best.end - best.start, -best.start)):
            best = fn
    if best is not None or lines is None or not lines[line - 1][:1].isspace():
        return best
    prev = max((f for f in fns if f.start <= line), key=lambda f: f.start, default=None)
    if prev is None:
        return None
    indent = len(lines[prev.start - 1]) - len(lines[prev.start - 1].lstrip())
    deeper = all(not t.strip() or len(t) - len(t.lstrip()) > indent for t in lines[prev.end:line])
    return prev if deeper else None


_CALL_RHS = re.compile(r"=\s*(?:await\s+)?([A-Za-z_]\w*)\s*\(")


def _class_of_var(lines: list[str], fn_start: int, line: int, var: str, assign: re.Pattern,
                  returns: Callable[[str, int], str | None] | None = None) -> str | None:
    """Class assigned to `var` on the nearest earlier line of the same function (1-based lines). X2: `a, var = call(..)`
    (a tuple target, position k) and `var = call(..)` take the class from the return annotation of the function called
    (`-> C`, `-> tuple[.., C, ..]`) when `returns(name, k)` knows it."""
    for i in range(line - 1, fn_start - 1, -1):
        text = " ".join(lines[i - 1:i + 3])
        if re.match(rf"\s*{re.escape(var)}\s*(?::[^=]+)?=", lines[i - 1]):
            hit = assign.search(text)
            if hit:
                return next(g for g in hit.groups() if g)
            if returns and (call := _CALL_RHS.search(text)):
                return returns(call.group(1), 0)
        elif returns and (m := re.match(rf"\s*\(?\s*((?:\w+\s*,\s*)*){re.escape(var)}\s*(?:,\s*\w+\s*)*\)?\s*=(?!=)", lines[i - 1])):
            if (call := _CALL_RHS.search(text)):
                return returns(call.group(1), m.group(1).count(","))
    return None


def _return_class(snap: Snapshot, functions: dict, entities: set[str], path: str) -> Callable[[str, int], str | None]:
    """X2/F: (function name, position) -> the entity class its return annotation gives that position (None when the
    function is not unique, has no such annotation, or the class is not a known entity)."""
    from api.services.wiki.understanding.reach import _ann_class

    def returns(name: str, k: int) -> str | None:
        cands = [f for f in functions.values() if f.name == name]
        same = [f for f in cands if f.path == path]
        cands = same if len(same) == 1 else cands
        if len(cands) != 1 or cands[0].path not in snap:
            return None
        lines = snap[cands[0].path].lines
        header = " ".join(lines[cands[0].start - 1:cands[0].start + 14])
        if "->" not in header:
            return None
        rest, depth, cut = header.split("->", 1)[1], 0, None
        for idx, ch in enumerate(rest):   # the annotation ends at the `:` that closes the header
            depth += (ch in "([{") - (ch in ")]}")
            if ch == ":" and depth == 0:
                cut = idx
                break
        ann = rest[:cut].strip() if cut is not None else ""
        try:
            node = ast.parse(ann, mode="eval").body
        except SyntaxError:
            return None
        if isinstance(node, ast.Subscript) and getattr(node.value, "id", getattr(node.value, "attr", "")).lower() == "tuple":
            elts = node.slice.elts if isinstance(node.slice, ast.Tuple) else [node.slice]
            node = elts[k] if k < len(elts) else None
        elif k != 0:
            return None
        cls = _ann_class(node) if node is not None else None
        return cls if cls in entities else None
    return returns


def sniff_writes(snap: Snapshot, functions: dict, facts: list[Fact]) -> list[Fact]:
    """K6: `data.effect` facts (conf inferred) for ORM write idioms; dropped when the same function already has an
    extracted effect with the same op and entity. ponytail: idiom table, extend per ORM when a repository needs it"""
    known = {(f.fn, str(f.attrs.get("op")), str(f.attrs.get("entity", "")).lower())
             for f in facts if f.kind == "data.effect" and f.fn}
    by_path: dict[str, list] = {}
    for fn in functions.values():
        by_path.setdefault(fn.path, []).append(fn)
    out: list[Fact] = []
    entities = {f.key for f in facts if f.kind == "data.entity"}
    for sf in snap.values():
        if sf.kind != "code" or sf.is_test or sf.skipped or sf.path not in by_path:
            continue
        fns = by_path[sf.path]
        returns = _return_class(snap, functions, entities, sf.path) if sf.path.endswith(".py") else None
        for n, text in enumerate(sf.lines, 1):
            s = text.strip()
            if not s or s.startswith(("#", "//", "*", "/*")):
                continue
            hits: list[tuple[str, str]] = []  # (op, entity)
            fn = None
            m = _ADD_NEW.search(s)
            if m:
                hits.append(("create", m.group(1)))
            else:
                m = _ADD_VAR.search(s)
                if m:
                    fn = _enclosing(fns, n, sf.lines)
                    cls = _class_of_var(sf.lines, fn.start, n, m.group(1), _NEW_OF) if fn else None
                    if cls:
                        hits.append(("create", cls))
            m = _DEL_VAR.search(s)
            if m:
                fn = fn or _enclosing(fns, n, sf.lines)
                cls = _class_of_var(sf.lines, fn.start, n, m.group(1), _READ_OF, returns) if fn else None
                if cls:
                    hits.append(("delete", cls))
            m = _SET_ATTR.match(s) if sf.path.endswith(".py") else None
            if m and m.group(1) not in ("self", "cls"):   # O4: a field set on a row read in this function = update
                fn = fn or _enclosing(fns, n, sf.lines)
                cls = _class_of_var(sf.lines, fn.start, n, m.group(1), _READ_OF, returns) if fn else None
                if cls:
                    hits.append(("update", cls))
            m = _STMT.search(s)
            if m and ("execute(" in s or (n > 1 and "execute(" in sf.lines[n - 2])):
                hits.append((_STMT_OP[m.group(1)], m.group(2)))
            m = _OBJECTS_CREATE.search(s)
            if m:
                hits.append(("create", m.group(1)))
            m = _PRISMA.search(s)
            if m:
                hits.append((_STMT_OP[m.group(2)], m.group(1)[:1].upper() + m.group(1)[1:]))
            if not hits:
                continue
            fn = fn or _enclosing(fns, n, sf.lines)
            if fn is None:
                continue
            for op, entity in dict.fromkeys(hits):
                if (fn.id, op, entity.lower()) in known:
                    continue
                known.add((fn.id, op, entity.lower()))  # one fact per function, op and entity
                out.append(Fact(kind="data.effect", key=f"effect:{sf.path}:{n}", path=sf.path, start=n, end=n,
                                quote=s[:200], conf="inferred", fn=fn.id,
                                attrs={"entity": entity, "op": op, "via": s[:120]}))
    return out


# ---- permissions declared as framework dependencies (fix wave M8) -----------------

_DEP_RE = re.compile(r"\b(?:Depends|Security)\(\s*([\w.]+)")
_PERM_WORDS = ("require", "permission", "role", "admin", "owner", "scope", "access", "verify", "login", "current_user")
_GETTERS = ("get", "make", "build", "create", "provide", "open", "new", "init", "load")
_DENIED_RE = re.compile(r"\b40[13]\b|HTTP_40[13]|\bUnauthorized\b|\bForbidden\b")
_ROUTER_RE = re.compile(r"^(\w+)\s*=\s*APIRouter\(")
_ALIAS_RE = re.compile(r"^(\w+)\s*(?::[^=]+)?=\s*Annotated\[")
_DECO_VAR_RE = re.compile(r"@(\w+)\.(?:get|post|put|delete|patch)\b")


def _bracketed(lines: list[str], i: int, col: int = 0) -> tuple[str, int]:
    """Text from line i (0-based) column col to the bracket that closes the first opened one, and its first line."""
    text, depth, opened = "", 0, False
    for ln in lines[i:i + 60]:
        chunk = ln[col:] if not text else ln
        for ch in chunk:
            text += ch
            if ch in "([{":
                depth, opened = depth + 1, True
            elif ch in ")]}":
                depth -= 1
                if opened and depth <= 0:
                    return text, i + 1
        text += "\n"
    return text, i + 1


def _line_of(text: str, offset: int, first: int) -> int:
    return first + text.count("\n", 0, offset)


def _perm_name(name: str, denies: frozenset[str] = frozenset()) -> str:
    """The action words of a dependency name when it looks like an access check, else ''. O3: `auth` alone counts
    for a guard, not for a getter (`get_auth_redis` provides a client); a getter counts only with a strong access word
    or when its own body raises 401/403 (`denies`: short names of such functions)."""
    short = name.split(".")[-1]
    words = ident_words(short)
    flat = "_".join(words)
    strong = any(w.startswith(k) for w in words for k in _PERM_WORDS if "_" not in k) or "current_user" in flat
    weak = any(w.startswith("auth") for w in words)
    getter = bool(words) and words[0] in _GETTERS
    if not (strong or (weak and not getter) or short in denies):
        return ""
    return " ".join(w for w in words if w != "require")


def _deps_in(text: str, first: int) -> list[tuple[str, int]]:
    return [(m.group(1).split(".")[-1], _line_of(text, m.start(), first)) for m in _DEP_RE.finditer(text)]


def _dependencies_kwarg(text: str, first: int) -> list[tuple[str, int]]:
    out: list[tuple[str, int]] = []
    for m in re.finditer(r"\bdependencies\s*=\s*\[", text):
        inner = text[m.end() - 1:]
        depth, end = 0, len(inner)
        for k, ch in enumerate(inner):
            depth += ch == "["
            depth -= ch == "]"
            if depth == 0:
                end = k + 1
                break
        out += _deps_in(inner[:end], _line_of(text, m.end() - 1, first))
    return out


def sniff_permissions(snap: Snapshot, functions: dict, facts: list[Fact]) -> list[Fact]:
    """M8: `auth.permission` facts (empty subject) for FastAPI `Depends(require_x)` / `Security(...)` guards on a router,
    a route decorator or a handler parameter (also through a module-level `Alias = Annotated[..., Depends(x)]`).
    ponytail: FastAPI only; add other frameworks' guards (Spring @PreAuthorize is already extracted by the model)
    when needed"""
    routes = [f for f in facts if f.kind == "contract.http.provides" and f.attrs.get("framework") == "fastapi"]
    denies = frozenset(fn.name for fn in functions.values() if (sf0 := snap.get(fn.path)) is not None
                       and _DENIED_RE.search("\n".join(sf0.lines[fn.start - 1:fn.end])))
    by_file: dict[str, list[Fact]] = {}
    for f in routes:
        by_file.setdefault(f.path, []).append(f)
    out: list[Fact] = []
    for path, rs in by_file.items():
        sf = snap.get(path)
        if sf is None:
            continue
        lines = sf.lines
        routers: dict[str, tuple[str, list[tuple[str, int]]]] = {}
        aliases: dict[str, str] = {}
        for i, ln in enumerate(lines):
            if m := _ROUTER_RE.match(ln):
                text, first = _bracketed(lines, i, m.end() - 1)
                pm = re.search(r"\bprefix\s*=\s*[\"']([^\"']*)", text)
                routers[m.group(1)] = (pm.group(1) if pm else "", _dependencies_kwarg(text, first))
            elif m := _ALIAS_RE.match(ln):
                text, first = _bracketed(lines, i, m.end() - 1)
                names = [n for n, _ in _deps_in(text, first) if _perm_name(n, denies)]
                if names:
                    aliases[m.group(1)] = names[-1]
        fns = [fn for fn in functions.values() if fn.path == path]
        for r in rs:
            handler = next((fn for fn in fns if fn.name == r.attrs.get("handler")), None)
            if handler is None:
                continue
            deco, dfirst = _bracketed(lines, r.start - 1, 0)
            sig, sfirst = _bracketed(lines, r.end - 1, lines[r.end - 1].find("(") if "(" in lines[r.end - 1] else 0)
            var = (_DECO_VAR_RE.search(lines[r.start - 1]) or [None, ""])[1]
            hits: list[tuple[str, int, str]] = []   # (name, line, object)
            obj = f"{r.attrs.get('method', '')} {r.attrs.get('path', '')}".strip()
            if var in routers:
                prefix, deps = routers[var]
                hits += [(n, ln, prefix or obj) for n, ln in deps]
            hits += [(n, ln, obj) for n, ln in _dependencies_kwarg(deco, dfirst)]
            hits += [(n, ln, obj) for n, ln in _deps_in(sig, sfirst)]
            for alias, name in aliases.items():
                for m in re.finditer(rf"(?<![\w.]){re.escape(alias)}(?!\w)", sig):
                    hits.append((name, _line_of(sig, m.start(), sfirst), obj))
            for name, line, target in dict.fromkeys(hits):
                action = _perm_name(name, denies)
                if not action:
                    continue
                out.append(Fact(kind="auth.permission", key=f"perm:{path}:{line}:{handler.id}:{name}", path=path,
                                start=line, end=line, quote=lines[line - 1].strip()[:200], conf="exact",
                                fn=handler.id, attrs={"subject": "", "action": action, "object": target,
                                                      "layer": "api", "via": name}))
    return out


# ---- enumerations and free state assignment (fix wave N) --------------------------

_STR_LIT = re.compile(r"""(["'])([^"'\n]*)\1""")
_PY_LITERAL = re.compile(r"^(\w+)\s*(?::\s*[\w.]+\s*)?=\s*(?:typing\.)?Literal\[")
_PY_ENUM = re.compile(r"^(\s*)class\s+(\w+)\s*\(([^)]*)\)\s*:")
_PY_MEMBER = re.compile(r"""^\s+([A-Za-z_]\w*)\s*=\s*(["'])(.*?)\2\s*(?:#.*)?$""")
_TS_TYPE = re.compile(r"^\s*(?:export\s+)?(?:declare\s+)?type\s+(\w+)\s*=\s*(.*)$")
_TS_ENUM = re.compile(r"^\s*(?:export\s+)?(?:declare\s+)?(?:const\s+)?enum\s+(\w+)\s*\{")
_TS_MEMBER = re.compile(r"""\b(\w+)\s*=\s*(["'])(.*?)\2""")
_CODE_EXT = (".py", ".ts", ".tsx", ".js", ".jsx")


def _enum_fact(f: SourceFile, name: str, start: int, end: int, values: list[str], members: dict[str, str] | None) -> Fact:
    attrs: dict = {"values": values}
    if members:
        attrs["members"] = members
    return Fact(kind="data.enum", key=name, path=f.path, start=start, end=end, quote=f.lines[start - 1].strip()[:200],
                conf="inferred", attrs=attrs)


def _ts_alias(f: SourceFile, i: int) -> tuple[int, list[str]] | None:
    """(last line index, values) of a TS `type X = 'a' | 'b'` declaration starting at line i, else None."""
    m = _TS_TYPE.match(f.lines[i])
    if not m:
        return None
    text, end = re.sub(r"//.*$", "", m.group(2)), i
    while end + 1 < len(f.lines) and end - i < 60:
        s = text.rstrip()
        nxt = f.lines[end + 1].strip()
        if s.endswith(";") or (s and not s.endswith(("|", "=")) and not nxt.startswith("|")):
            break
        end += 1
        text += " " + re.sub(r"//.*$", "", f.lines[end])
    rest = _STR_LIT.sub("", text.rstrip().rstrip(";"))
    values = [v for _, v in _STR_LIT.findall(text)]
    return (end, values) if len(values) >= 2 and not rest.strip(" |\t") else None


def sniff_enums(snap: Snapshot, facts: list[Fact]) -> list[Fact]:
    """N2a: `data.enum` facts (conf inferred) for Python `Name = Literal[...]` and `class Name(str, Enum)`, TS
    `type Name = 'a' | 'b'` and `enum Name {}`; skipped when extraction already gave an enum with the same key.
    ponytail: string members only; numeric and computed enums need the model or a real parser"""
    known = {f.key for f in facts if f.kind == "data.enum"}
    out: list[Fact] = []
    for sf in snap.values():
        if sf.kind != "code" or sf.is_test or sf.skipped or not sf.path.endswith(_CODE_EXT):
            continue
        py, lines = sf.path.endswith(".py"), sf.lines
        for i, line in enumerate(lines):
            found: tuple[str, int, list[str], dict[str, str] | None] | None = None   # name, end line, values, members
            if py and (m := _PY_LITERAL.match(line)):
                text, first = _bracketed(lines, i, m.end() - 1)
                values = [v for _, v in _STR_LIT.findall(text)]
                found = (m.group(1), first + text.count("\n"), values, None)
            elif py and (m := _PY_ENUM.match(line)) and re.search(r"\b(?:Str)?Enum\b", m.group(3)):
                indent, members, end = len(m.group(1)), {}, i + 1
                for j in range(i + 1, len(lines)):
                    if lines[j].strip() and len(lines[j]) - len(lines[j].lstrip()) <= indent:
                        break
                    if mm := _PY_MEMBER.match(lines[j]):
                        members[mm.group(1)] = mm.group(3)
                        end = j + 1
                found = (m.group(2), end, list(members.values()), members)
            elif not py and (alias := _ts_alias(sf, i)):
                found = (_TS_TYPE.match(line).group(1), alias[0] + 1, alias[1], None)
            elif not py and (m := _TS_ENUM.match(line)):
                members, end = {}, i + 1
                for j in range(i, min(i + 200, len(lines))):
                    members.update({k: v for k, _, v in _TS_MEMBER.findall(lines[j])})
                    if "}" in lines[j]:
                        end = j + 1
                        break
                found = (m.group(1), end, list(members.values()), members)
            if found and found[0] not in known and len(found[2]) >= 2:
                out.append(_enum_fact(sf, found[0], i + 1, found[1], found[2], found[3]))
    return out


_ATTR_SET = re.compile(r"^([A-Za-z_]\w*)\.([A-Za-z_]\w*)\s*(?::[^=]+)?=(?!=)\s*(.+?)\s*;?$")
_KWARG = re.compile(r"(?<![\w.])([A-Za-z_]\w*)\s*=(?!=)\s*([^,()]+(?:\([^()]*\))?[^,()]*?)\s*(?:,|\)|$)")
_OBJ_KEY = re.compile(r"(?<![\w.])([A-Za-z_]\w*)\s*:\s*([^,{}]+?)\s*(?=,|\}|$)")
_STMT_ENT = re.compile(r"\b(?:update|insert)\(\s*([A-Z]\w*)\s*\)")
_PRISMA_CALL = re.compile(r"\bprisma\.(\w+)\.(create|update)(?:Many)?\(")
_PLAIN_REF = re.compile(r"^[A-Za-z_][\w.]*(?:\[[^\]]+\])?$")
_NOT_REF = {"None", "True", "False", "null", "undefined", "true", "false", "self", "this"}


def _open_call(lines: list[str], n: int, col: int) -> tuple[str, str] | None:
    """(callee text, text before the callee) of the call that is still open at line n (1-based) column col."""
    text = "\n".join(lines[max(0, n - 41):n - 1] + [lines[n - 1][:col]])
    depth = 0
    for k in range(len(text) - 1, -1, -1):
        ch = text[k]
        if ch == ")":
            depth += 1
        elif ch == "(":
            if depth == 0:
                m = re.search(r"([\w.]+)\s*$", text[:k])
                return (m.group(1), text[:m.start()]) if m else None
            depth -= 1
    return None


def sniff_assigns(snap: Snapshot, functions: dict, facts: list[Fact]) -> list[Fact]:
    """N4: `rule.state_transition` facts (any state -> a literal) and `state.assign` facts (the function sets a state
    field to a value it receives) for `var.status = x`, `Entity(status=x)`, `update(Entity)...values(status=x)` and
    prisma `{ status: x }` data; the entity is a constructor name or a variable equal to an entity key ignoring
    case and `_`; unresolved: no fact. A literal inside a constructor is the initial value, not a change: no fact.
    ponytail: idiom table; setattr loops, Django `.update(status=...)` and dict writes need more"""
    keys = {f.key for f in facts if f.kind == "data.entity"}
    by_norm = {k.lower().replace("_", ""): k for k in keys}
    members: dict[str, dict[str, str]] = {}
    for f in facts:
        if f.kind == "data.enum":
            members.setdefault(f.key, {}).update(f.attrs.get("members") or {})
    known = {(f.fn, str(f.attrs.get("entity", "")).lower(), str(f.attrs.get("field", "")), str(f.attrs.get("to", "")))
             for f in facts if f.kind == "rule.state_transition" and f.fn}
    known_at = {(f.path, f.start) for f in facts if f.kind == "rule.state_transition"}
    by_path: dict[str, list] = {}
    for fn in functions.values():
        by_path.setdefault(fn.path, []).append(fn)
    out: list[Fact] = []
    seen: set = set()
    for sf in snap.values():
        if sf.kind != "code" or sf.is_test or sf.skipped or sf.path not in by_path or not sf.path.endswith(_CODE_EXT):
            continue
        py, lines = sf.path.endswith(".py"), sf.lines
        for n, text in enumerate(lines, 1):
            s = text.strip()
            if not s or s.startswith(("#", "//", "*", "/*")):
                continue
            hits: list[tuple[str, str, str, bool]] = []   # entity, field, rhs, on_create
            if m := _ATTR_SET.match(s):
                ent = by_norm.get(m.group(1).lower().replace("_", ""))
                if ent and STATUS_RE.search(m.group(2)):
                    hits.append((ent, m.group(2), m.group(3), False))
            elif py:
                for m in _KWARG.finditer(text):
                    if not STATUS_RE.search(m.group(1)) or (call := _open_call(lines, n, m.start())) is None:
                        continue
                    callee, before = call[0].split(".")[-1], call[1]
                    if callee == "values" and (e := _STMT_ENT.findall(before[-600:])):
                        ent = by_norm.get(e[-1].lower().replace("_", ""))
                        if ent:
                            hits.append((ent, m.group(1), m.group(2), "insert(" in before[-600:] and "update(" not in before[-600:]))
                    elif callee[:1].isupper() and callee in keys:
                        hits.append((callee, m.group(1), m.group(2), True))
            else:
                for m in _OBJ_KEY.finditer(s):
                    if not STATUS_RE.search(m.group(1)):
                        continue
                    for j in range(n, max(0, n - 11), -1):
                        if pm := _PRISMA_CALL.search(lines[j - 1]):
                            ent = by_norm.get(pm.group(1).lower().replace("_", ""))
                            if ent:
                                hits.append((ent, m.group(1), m.group(2), pm.group(2) == "create"))
                            break
            if not hits:
                continue
            fn = _enclosing(by_path[sf.path], n, lines)
            if fn is None:
                continue
            for ent, field, rhs, on_create in hits:
                rhs = rhs.strip().rstrip(";,)").strip()
                lit = _STR_LIT.fullmatch(rhs)
                value = lit.group(2) if lit and re.fullmatch(r"[\w\- ]+", lit.group(2)) else None
                if value is None and (em := re.fullmatch(r"([A-Z]\w*)\.([A-Z_]\w*)", rhs)):
                    mem = members.get(em.group(1), {})
                    value = mem.get(em.group(2)) or (em.group(2).lower() if em.group(1) in members else None)
                if value is not None:
                    key = (fn.id, ent.lower(), field, value)
                    if on_create or key in known or (sf.path, n) in known_at or key in seen:
                        continue
                    seen.add(key)
                    out.append(Fact(kind="rule.state_transition", key=f"transition:{sf.path}:{n}", path=sf.path, start=n,
                                    end=n, quote=s[:200], conf="inferred", fn=fn.id,
                                    attrs={"entity": ent, "field": field, "to": value}))
                elif _PLAIN_REF.fullmatch(rhs) and rhs not in _NOT_REF:
                    key = (fn.id, ent.lower(), field, on_create, "assign")
                    if key in seen:
                        continue
                    seen.add(key)
                    out.append(Fact(kind="state.assign", key=f"assign:{sf.path}:{n}", path=sf.path, start=n, end=n,
                                    quote=s[:200], conf="inferred", fn=fn.id,
                                    attrs={"entity": ent, "field": field, "function": fn.id, "on_create": on_create}))
    return out


# ---- guards the extraction missed (fix wave S1) ------------------------------------

_IF_HEAD = re.compile(r"^\s*(?:\}\s*)?(?:else\s+)?(?:elif|if)\b\s*(.*)$")
_STR_ARG = r"""(f?(?:"(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*'|`[^`]*`))"""
_G_HTTP = re.compile(r"\braise\s+\w*HTTPException\s*\(")
_G_RAISE = re.compile(rf"\b(?:raise|throw\s+new)\s+([A-Z][\w.]*)\s*(?:\(\s*(?:{_STR_ARG}|(_?[A-Z][A-Z0-9_]+))?|(?=[;\s]|$))")
_G_ABORT = re.compile(rf"\babort\(\s*(\d{{3}})\s*(?:,\s*(?:{_STR_ARG}|(_?[A-Z][A-Z0-9_]+)))?")
_G_JSONRESP = re.compile(r"\breturn\s+JSONResponse\s*\(")
_G_TSRET = re.compile(r"\breturn\s+[\w.]*(?:[Ee]rror|[Ff]ail|[Rr]eject|[Ii]nvalid|[Ff]orbidden|[Uu]nauthori[sz]ed|status)\w*\s*\(")
_G_STATUS = re.compile(r"status(?:_code)?\s*[=(:]\s*(?:\w+\.)*?(\d{3})\b|\.status\(\s*(\d{3})\b|\w\(\s*([45]\d\d)\s*[,)]")
_G_DETAIL = re.compile(rf"\b(?:detail|message)\s*=\s*(?:{_STR_ARG}|(_?[A-Z][A-Z0-9_]+))")
GUARDS_PER_FILE = 30
_JS_ONE = re.compile(r"^\s*(?:\}\s*)?(?:else\s+)?if\s*\((.*)\)\s*((?:return|throw)\b.*)$")
_NOT_BUSINESS = {"AttributeError", "ImportError", "NotImplementedError", "StopIteration", "KeyError"}   # plumbing, not a rule
GUARD_BLOCK_LINES = 6


def _str_value(lit: str) -> str:
    return lit[1:][1:-1] if lit[:1] == "f" else lit[1:-1]


def _module_const(lines: list[str], name: str) -> str | None:
    """String value of the module constant `NAME = "text"`, or the `"message"` of `NAME = {"message": "text", ...}`."""
    for i, ln in enumerate(lines[:800]):
        if re.match(rf"{re.escape(name)}\s*(?::[^=]+)?=", ln):
            chunk = " ".join(lines[i:i + 4])
            m = re.search(rf"[\"']message[\"']\s*:\s*{_STR_ARG}", chunk) or re.search(rf"=\s*\(?\s*{_STR_ARG}", chunk)
            return _str_value(m.group(1)) if m else None
    return None


def _guard_exit(block: str, py: bool, lines: list[str]) -> dict | None:
    """What the direct block of an `if` does: attrs of the guard fact (message, status, exception type), or None."""
    if py and (_G_HTTP.search(block) or _G_JSONRESP.search(block)):
        st = _G_STATUS.search(block)
        status = int(next(g for g in st.groups() if g)) if st else 0
        if not 400 <= status <= 599:
            return None
        d = _G_DETAIL.search(block)
        msg = (_str_value(d.group(1)) if d.group(1) else _module_const(lines, d.group(2) or "") or "") if d else ""
        return {"exception_type": "HTTPException" if "HTTPException" in block else "JSONResponse",
                "outcome": "throw" if "HTTPException" in block else "return_error", "status": status,
                **({"message": msg} if msg else {})}
    if m := _G_ABORT.search(block):
        if int(m.group(1)) < 400:
            return None
        msg = _str_value(m.group(2)) if m.group(2) else (_module_const(lines, m.group(3) or "") or "")
        return {"exception_type": "abort", "outcome": "throw", "status": int(m.group(1)), **({"message": msg} if msg else {})}
    if (m := _G_RAISE.search(block)) and m.group(1) not in _NOT_BUSINESS:
        msg = _str_value(m.group(2)) if m.group(2) else (_module_const(lines, m.group(3) or "") or "")
        return {"exception_type": m.group(1).split(".")[-1], "outcome": "throw", **({"message": msg} if msg else {})}
    if not py and _G_TSRET.search(block):
        st = _G_STATUS.search(block)
        d = _G_DETAIL.search(block) or re.search(_STR_ARG, block)
        msg = _str_value(d.group(1)) if d and d.group(1) else ""
        return {"exception_type": "", "outcome": "return_error", **({"status": int(next(g for g in st.groups() if g))} if st else {}),
                **({"message": msg} if msg else {})}
    return None


def sniff_guards(snap: Snapshot, functions: dict, facts: list[Fact]) -> list[Fact]:
    """S1: `rule.guard` facts (conf inferred) for `if <cond>:` blocks that raise/return an error where the extraction
    recorded no guard on those lines. ponytail: line scanning like guards.py; a block is the lines indented deeper
    than the header, at most 6, direct children only; nested ifs are found by their own header."""
    seen: dict[str, list[tuple[int, int]]] = {}
    for f in facts:
        if f.kind == "rule.guard":
            seen.setdefault(f.path, []).append((f.start, max(f.end, f.start)))
    by_path: dict[str, list] = {}
    for fn in functions.values():
        by_path.setdefault(fn.path, []).append(fn)
    out: list[Fact] = []
    for sf in snap.values():
        if sf.kind != "code" or sf.is_test or sf.skipped or sf.path not in by_path or not sf.path.endswith(_CODE_EXT):
            continue
        py, lines, added = sf.path.endswith(".py"), sf.lines, 0
        for i, text in enumerate(lines):
            if added >= GUARDS_PER_FILE:
                break
            m = _IF_HEAD.match(text)
            if not m or text.lstrip().startswith(("#", "//")):
                continue
            one = None if py else _JS_ONE.match(text)   # `if (cond) return fail(...)`
            cond, last = (_tidy(one.group(1)), i) if one else _balanced_cond(tuple(lines), i, m.group(1))
            if not cond:
                continue
            head_indent = len(text) - len(text.lstrip())
            block_lines: list[str] = []
            inline = re.search(r":\s*((?:raise|return|abort)\b.*)$", lines[last]) if py and last == i else None
            if inline:
                block_lines, end = [inline.group(1)], last + 1
            elif one:
                block_lines, end = [one.group(2)], last + 1
            else:
                first_indent, end = None, last + 1
                for j in range(last + 1, min(last + 1 + GUARD_BLOCK_LINES, len(lines))):
                    ln = lines[j]
                    if not ln.strip():
                        continue
                    ind = len(ln) - len(ln.lstrip())
                    if ind <= head_indent:
                        break
                    if first_indent is None:
                        first_indent = ind
                    if ind == first_indent and ln.lstrip().startswith(("raise", "throw", "return", "abort")):
                        k = j + 1   # continuation lines of a multi-line call
                        parts = [ln.strip()]
                        while k < len(lines) and k < j + 8 and lines[k].strip() and len(lines[k]) - len(lines[k].lstrip()) > ind:
                            parts.append(lines[k].strip())
                            k += 1
                        block_lines = parts
                        end = k
                        break
            if not block_lines:
                continue
            attrs = _guard_exit(" ".join(block_lines), py, lines)
            if attrs is None:
                continue
            start, stop = i + 1, end
            if any(a <= stop and start <= b for a, b in seen.get(sf.path, [])):
                continue
            fn = _enclosing(by_path[sf.path], start, lines)
            if fn is None:
                continue
            seen.setdefault(sf.path, []).append((start, stop))
            added += 1
            out.append(Fact(kind="rule.guard", key=f"guard:{sf.path}:{start}", path=sf.path, start=start, end=stop,
                            quote=text.strip()[:200], conf="inferred", fn=fn.id,
                            attrs={"condition_text": cond, "negated": False, "subjects": [], **attrs}))
    return out


_CONST_NAME = re.compile(r"_?[A-Z][A-Z0-9_]{2,}")


def resolve_message_constants(snap: Snapshot, facts: list[Fact]) -> int:
    """N: a guard whose message is the NAME of a module constant (`detail=_PASSWORD_INCORRECT`) takes the constant's text:
    a string literal is the message; a dict literal gives `"message"` (or `"detail"`) as the message and `"code"` as the
    error code. A constant that is not such a literal stays as it is (it is then read as a code). Python only."""
    consts: dict[str, dict[str, object]] = {}
    changed = 0
    for f in facts:
        name = str(f.attrs.get("message") or "")
        sf = snap.get(f.path)
        if f.kind != "rule.guard" or not _CONST_NAME.fullmatch(name) or sf is None or not f.path.endswith(".py"):
            continue
        if f.path not in consts:
            try:
                tree = ast.parse(sf.text)
            except SyntaxError:
                tree = ast.Module(body=[], type_ignores=[])
            found: dict[str, object] = {}
            for node in tree.body:
                if isinstance(node, (ast.Assign, ast.AnnAssign)) and node.value is not None:
                    for t in (node.targets if isinstance(node, ast.Assign) else [node.target]):
                        if isinstance(t, ast.Name):
                            try:
                                found[t.id] = ast.literal_eval(node.value)
                            except (ValueError, SyntaxError):
                                pass
            consts[f.path] = found
        val = consts[f.path].get(name)
        if isinstance(val, dict):
            text = next((val[k] for k in ("message", "detail") if isinstance(val.get(k), str)), None)
            if text:
                f.attrs["message"] = text
                if isinstance(val.get("code"), str) and not f.attrs.get("code"):
                    f.attrs["code"] = val["code"]
                changed += 1
        elif isinstance(val, str) and val.strip():
            f.attrs["message"] = val
            changed += 1
    return changed


# ---- M-a: navigation written in the screens ------------------------------------------------------------------

_NAV_FILES = (".tsx", ".jsx", ".vue", ".svelte", ".ts", ".js")
_PATH = r"""(?:"(/[^"\s]*)"|'(/[^'\s]*)'|`(/[^`\s]*)`)"""
_NAV_CALL = re.compile(rf"""\b(?:router\.(?:push|replace)|navigate|redirect|permanentRedirect)\(\s*{_PATH}""")
_NAV_LINK = re.compile(rf"""<(?:Link|NavLink|a)\b[^>]*?\b(?:href|to)\s*=\s*(?:\{{\s*)?{_PATH}""")
_NAV_TAG = re.compile(r"<(?:Link|NavLink|a)\b")


def sniff_navigation(snap: Snapshot, functions: dict, facts: list[Fact]) -> list[Fact]:
    """M-a: `ui.navigation` facts for a string or template-literal path in `<Link href|to>`, `<a href>`,
    `router.push|replace(..)`, `navigate(..)`, `redirect(..)`. The path starts with one `/` and is not an `/api/` download;
    `${x}` in a template literal becomes `{x}`. A path the code computes is skipped: no fact.
    ponytail: a call split over lines, and a `<Link>` whose target sits more than 2 lines below the tag, are not read"""
    known = {(f.path, f.start) for f in facts if f.kind == "ui.navigation"}
    by_path: dict[str, list] = {}
    for fn in functions.values():
        by_path.setdefault(fn.path, []).append(fn)
    out: list[Fact] = []
    for sf in snap.values():
        if sf.kind != "code" or sf.is_test or sf.skipped or not sf.path.endswith(_NAV_FILES):
            continue
        for n, text in enumerate(sf.lines, 1):
            window = " ".join(sf.lines[n - 1:n + 2]) if _NAV_TAG.search(text) else text
            for rx, where in ((_NAV_CALL, text), (_NAV_LINK, window)):
                m = rx.search(where)
                if not m or (sf.path, n) in known:
                    continue
                target = next(g for g in m.groups() if g)
                target = re.sub(r"\$\{\s*([\w.]*)[^}]*\}", lambda x: "{" + (x.group(1).split(".")[-1] or "param") + "}", target)
                if target.startswith(("//", "/api/")) or " download" in where[:m.end() + 40]:
                    continue
                fn = _enclosing(by_path.get(sf.path, []), n, sf.lines)
                out.append(Fact(kind="ui.navigation", key=f"nav:{sf.path}:{n}", path=sf.path, start=n, end=n,
                                quote=text.strip()[:200], conf="inferred", fn=fn.id if fn else None, attrs={"to": target}))
                known.add((sf.path, n))
                break
    return out


# ---- T1: the control of a form field, read from its element ---------------------------------------------------

_CONTROL_FILES = (".tsx", ".jsx", ".vue", ".html", ".svelte")
_TAG_START = re.compile(r"<[A-Za-z]")
_CONTROL_RULES = (
    (re.compile(r"<(?:\w*[Tt]ext[Aa]rea\b)"), "textarea"),
    (re.compile(r"""type\s*=\s*["']checkbox["']|<(?:Checkbox|Switch)\b"""), "checkbox"),
    (re.compile(r"""type\s*=\s*["'](?:date|datetime-local)["']|<\w*DatePicker\b"""), "date"),
    (re.compile(r"""type\s*=\s*["']number["']|<\w*NumberInput\b"""), "number"),
    (re.compile(r"""type\s*=\s*["']password["']|<\w*Password\w*\b"""), "password"),
    (re.compile(r"<(?:select|Select)\b"), "select"),
)
_DISABLED = re.compile(r"(?<![\w-])(?:disabled|readOnly|aria-disabled)\s*=\s*\{(.+?)\}(?=\s+[\w:-]+\s*=|\s*/?>|\s*$)")
_COMPONENT = re.compile(r"<([A-Z]\w*)\b")


def _control_of(element: str, snap: Snapshot, cache: dict[str, str | None]) -> str | None:
    """The control an element is: its own tag or `type`, else (one hop) the root element of the local component it names."""
    if hit := next((c for rx, c in _CONTROL_RULES if rx.search(element)), None):
        return hit
    m = _COMPONENT.match(element.lstrip())
    if m is None:
        return None
    name = m.group(1)
    if name not in cache:
        cache[name] = None
        defs = re.compile(rf"(?:function|const|class)\s+{name}\b")
        homes = [sf for sf in snap.values() if sf.kind == "code" and sf.path.endswith(_CONTROL_FILES) and any(defs.search(x) for x in sf.lines)]
        if len(homes) == 1:
            lines = homes[0].lines
            at = next(i for i, x in enumerate(lines) if defs.search(x))
            body = " ".join(lines[at:at + 60])
            root = re.search(r"(?:return\s*\(?|=>\s*\(?)\s*(<[A-Za-z].*)", body)
            if root:
                starts = [x.start() for x in _TAG_START.finditer(root.group(1))]
                cache[name] = next((c for rx, c in _CONTROL_RULES if rx.search(root.group(1)[:starts[1]] if len(starts) > 1 else root.group(1))), None)
    return cache[name]


def sniff_controls(snap: Snapshot, facts: list[Fact]) -> int:
    """T1: a `ui.field` with no control, or only `text`/`input`, takes the control of the element that carries its
    name (`name=`, `id=`, `register('n')`, `value={n}`) within its lines +-3; M-b: a tag-name suffix (`*Password*`,
    `*Textarea`, `*NumberInput`) or, one hop, the root element of the one local component of that name decides it.
    H-h2: the `disabled=` / `readOnly=` / `aria-disabled=` expression of that element goes to `attrs["disabled_when"]`
    for every field. Plain code; returns the number of controls changed."""
    changed = 0
    cache: dict[str, str | None] = {}
    for f in facts:
        if f.kind != "ui.field":
            continue
        sf = snap.get(f.path)
        name = str(f.attrs.get("name") or "")
        if sf is None or not name or not f.path.endswith(_CONTROL_FILES):
            continue
        plain = str(f.attrs.get("control") or "text").lower() in ("text", "input", "")
        n = re.escape(name)
        hit = re.compile(rf"""(?<![\w-])(?:name|id)\s*=\s*["']{n}["']|register\(\s*["']{n}["']|value\s*=\s*\{{\s*{n}\s*\}}""")
        lo, hi = max(f.start - 4, 0), min(max(f.end, f.start) + 3, len(sf.lines))
        for i in range(lo, hi):
            if not hit.search(sf.lines[i]):
                continue
            first = next((j for j in range(i, max(i - 6, -1), -1) if _TAG_START.search(sf.lines[j])), i)
            text = " ".join(sf.lines[first:i + 4])
            starts = [m.start() for m in _TAG_START.finditer(text)]
            element = text[:starts[1]] if len(starts) > 1 else text
            if dm := _DISABLED.search(element):
                f.attrs["disabled_when"] = " ".join(dm.group(1).split())[:200]
            control = _control_of(element, snap, cache) if plain else None
            if control:
                f.attrs["control"] = control
                changed += 1
            if control or not plain or f.attrs.get("disabled_when"):
                break
        if not f.attrs.get("disabled_when"):   # X4-1a: no `name=` on the element (a list item): the fact's own lines
            if dm := _DISABLED.search(" ".join(x.strip() for x in sf.lines[max(f.start, 1) - 1:max(f.end, f.start)])):
                f.attrs["disabled_when"] = " ".join(dm.group(1).split())[:200]
    return changed
