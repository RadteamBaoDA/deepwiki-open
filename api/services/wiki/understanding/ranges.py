"""O0: repair function ranges the extraction cut short (a function that crosses a chunk boundary), by plain code.

The end of a function is only ever extended; calls found in the added lines are appended to the function's calls.
"""
import re

from api.services.wiki.understanding.model import Call, Function

_PY = (".py",)
_TS = (".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs")

# ponytail: no regex-literal handling in the TS mask; a `/"/` literal can hide the rest of its line. The brace scan
# only extends, and an unbalanced scan keeps the recorded end, so the damage is bounded. Upgrade: a real tokenizer.


def _mask_py(lines: list[str]) -> tuple[list[str], list[bool]]:
    """Lines with string contents and comments blanked; flag per line: starts inside a triple-quoted string."""
    out: list[str] = []
    inside: list[bool] = []
    tri = ""
    for line in lines:
        inside.append(bool(tri))
        res: list[str] = []
        i, n = 0, len(line)
        q = ""
        while i < n:
            ch = line[i]
            if tri:
                if line.startswith(tri, i):
                    res.append(tri)
                    i += 3
                    tri = ""
                else:
                    res.append(" ")
                    i += 2 if ch == "\\" else 1
                continue
            if q:
                if ch == "\\":
                    res.append("  ")
                    i += 2
                elif ch == q:
                    res.append(ch)
                    q = ""
                    i += 1
                else:
                    res.append(" ")
                    i += 1
                continue
            if ch == "#":
                break
            if ch in "'\"":
                if line.startswith(ch * 3, i):
                    tri = ch * 3
                    res.append(tri)
                    i += 3
                else:
                    q = ch
                    res.append(ch)
                    i += 1
                continue
            res.append(ch)
            i += 1
        out.append("".join(res))
    return out, inside


def _mask_ts(lines: list[str]) -> list[str]:
    """Lines with string contents, template text and comments blanked; `${...}` inside a template stays code."""
    out: list[str] = []
    block = False
    tpl: list[int] = []          # one entry per open template: brace depth of its current `${` (-1: in template text)
    for line in lines:
        res: list[str] = []
        i, n = 0, len(line)
        q = ""
        while i < n:
            ch = line[i]
            two = line[i:i + 2]
            if block:
                if two == "*/":
                    block = False
                    res.append("  ")
                    i += 2
                else:
                    res.append(" ")
                    i += 1
                continue
            if tpl and tpl[-1] < 0:                       # template text
                if ch == "\\":
                    res.append("  ")
                    i += 2
                elif ch == "`":
                    tpl.pop()
                    res.append("`")
                    i += 1
                elif two == "${":
                    tpl[-1] = 0
                    res.append("${")
                    i += 2
                else:
                    res.append(" ")
                    i += 1
                continue
            if q:
                if ch == "\\":
                    res.append("  ")
                    i += 2
                elif ch == q:
                    res.append(ch)
                    q = ""
                    i += 1
                else:
                    res.append(" ")
                    i += 1
                continue
            if two == "//":
                break
            if two == "/*":
                block = True
                res.append("  ")
                i += 2
                continue
            if ch in "'\"":
                q = ch
                res.append(ch)
            elif ch == "`":
                tpl.append(-1)
                res.append(ch)
            elif tpl and ch == "{":
                tpl[-1] += 1
                res.append(ch)
            elif tpl and ch == "}":
                if tpl[-1] == 0:
                    tpl[-1] = -1
                else:
                    tpl[-1] -= 1
                res.append(ch)
            else:
                res.append(ch)
            i += 1
        out.append("".join(res))
    return out


def _indent(line: str) -> int:
    return len(line) - len(line.lstrip(" \t"))


def _py_end(fn: Function, lines: list[str], masked: list[str], inside: list[bool]) -> int | None:
    """Last line of the body of the Python function whose `def` is within 6 lines of fn.start; None when unsure."""
    pat = re.compile(rf"^\s*(async\s+)?def\s+{re.escape(fn.name)}\b")
    d = next((i for i in range(fn.start - 1, min(fn.start + 6, len(lines))) if pat.match(masked[i])), None)
    if d is None:
        return None
    base = _indent(lines[d])
    depth = 0
    last = d
    for i in range(d, len(lines)):
        m = masked[i]
        if i > d and depth <= 0 and not inside[i] and m.strip() and _indent(lines[i]) <= base:
            break
        if m.strip() or inside[i]:
            last = i
        depth += sum(m.count(c) for c in "([{") - sum(m.count(c) for c in ")]}")
    return last + 1


def _ts_end(fn: Function, masked: list[str]) -> int | None:
    """Line of the brace closing the function body, or the end of an expression-bodied arrow; None when unsure."""
    text = "\n".join(masked[fn.start - 1:])
    line_at = [0]
    for m in re.finditer("\n", text):
        line_at.append(m.end())

    def line_of(pos: int) -> int:
        lo, hi = 0, len(line_at) - 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if line_at[mid] <= pos:
                lo = mid
            else:
                hi = mid - 1
        return fn.start + lo

    prev = ""
    p = 0
    n = len(text)
    paren = 0
    closed0 = False                                       # a parameter list has closed at depth 0
    while p < n:
        ch = text[p]
        if ch.isspace():
            p += 1
            continue
        if text.startswith("=>", p) and paren <= 1:
            q = p + 2
            while q < n and text[q].isspace():
                q += 1
            if q < n and text[q] != "{":                  # expression body: up to `;` at bracket depth 0
                depth = 0
                for r in range(q, n):
                    c = text[r]
                    if c in "([{":
                        depth += 1
                    elif c in ")]}":
                        depth -= 1
                        if depth < 0:
                            return line_of(r - 1) if r > q else None
                    elif c == ";" and depth == 0:
                        return line_of(r)
                return None
            p += 2
            prev = ">"
            continue
        if ch == "(":
            paren += 1
        elif ch == ")":
            paren -= 1
            closed0 = closed0 or paren == 0
        elif ch == "{" and ((paren == 0 and closed0) or (prev in (")", ">") and paren <= 1)):
            depth = 0
            for r in range(p, n):
                c = text[r]
                if c == "{":
                    depth += 1
                elif c == "}":
                    depth -= 1
                    if depth == 0:
                        return line_of(r)
            return None
        prev = ch
        p += 1
    return None


_CALL_RE = re.compile(r"(?<![\w$.)\]])((?:[A-Za-z_$][\w$]*\s*\.\s*)*[A-Za-z_$][\w$]*)\s*\(")
_AFTER_RE = re.compile(r"(?<![\w$])(?:def|class|function|new|import|from)\s+$")
_KEYWORDS = frozenset("""if elif else for while with return def class lambda not and or in is assert raise except yield
await async print del global nonlocal switch catch function typeof void delete new super import require throw
""".split())
_BUILTINS = frozenset("""len range str int float bool list dict set tuple isinstance issubclass getattr setattr
hasattr sorted min max sum any all enumerate zip map filter type repr open iter next abs round bytes frozenset
id hash vars callable reversed bytearray divmod format hex chr ord object property staticmethod classmethod
Array Object Promise JSON Math String Number Boolean Date Map Set Error parseInt parseFloat isNaN setTimeout
clearTimeout setInterval clearInterval fetch encodeURIComponent decodeURIComponent
""".split())
_RECV_SKIP = frozenset("self this cls".split())
# method names of builtin types, a bare `x.name(` call of these on a local variable is not a call into the repo
_STD_METHODS = frozenset("""append extend pop remove insert sort reverse copy clear get keys values items update add
discard join split strip lstrip rstrip format lower upper startswith endswith replace find encode decode read write
close map filter reduce forEach push slice splice concat includes indexOf toString then catch finally log warn error
info debug exception isoformat strftime total_seconds""".split())


def _calls_in(masked: list[str], a: int, b: int, imported: set[str]) -> list[Call]:
    """`name(` and `a.b.name(` tokens on lines a..b (1-based), in line order."""
    out: list[Call] = []
    for ln in range(a, b + 1):
        m = masked[ln - 1]
        for hit in _CALL_RE.finditer(m):
            name = re.sub(r"\s+", "", hit.group(1))
            if _AFTER_RE.search(m[:hit.start()] + " "):
                continue
            parts = name.split(".")
            if parts[-1] in _KEYWORDS or name in _BUILTINS or parts[0] in _KEYWORDS:
                continue
            if len(parts) > 1 and parts[0] not in _RECV_SKIP and parts[0] not in imported \
                    and not parts[0][:1].isupper() and parts[-1] in _STD_METHODS:
                continue
            out.append(Call(name=name, line=ln))
    return out


def repair_function_ranges(functions: dict[str, Function], snap, imports: dict | None = None) -> dict[str, int]:
    """Extend the `end` of every function whose body runs past it and add the calls of the added lines.
    Mutates `functions`. Returns counts: ranges_extended_py/ts, range_calls_added, functions_extended."""
    stats = {"ranges_extended_py": 0, "ranges_extended_ts": 0, "range_calls_added": 0}
    by_path: dict[str, list[Function]] = {}
    for fn in functions.values():
        if fn.path.endswith(_PY + _TS):
            by_path.setdefault(fn.path, []).append(fn)
    for path, fns in by_path.items():
        sf = snap.get(path)
        if sf is None or sf.skipped:
            continue
        lines = sf.lines
        py = path.endswith(_PY)
        if py:
            masked, inside = _mask_py(lines)
        else:
            masked, inside = _mask_ts(lines), []
        imported = {k for k in (imports or {}).get(path, {}) if not k.startswith("*")}
        for fn in fns:
            if not 1 <= fn.start <= fn.end <= len(lines):
                continue
            try:
                new = _py_end(fn, lines, masked, inside) if py else _ts_end(fn, masked)
            except Exception:  # noqa: BLE001 - unsure: keep the recorded end
                new = None
            if not new or new <= fn.end or new > len(lines):
                continue
            added = _calls_in(masked, fn.end + 1, new, imported)
            fn.calls = sorted([*fn.calls, *added], key=lambda c: c.line)
            fn.end = new
            stats["ranges_extended_py" if py else "ranges_extended_ts"] += 1
            stats["range_calls_added"] += len(added)
    return stats
