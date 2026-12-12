"""Q2-D: what a calculation rule calculates, read from the fact's own source lines. Pure code, no model.

`calc_parts` returns ("plain", expr) | ("cond", (then, cond, otherwise)) | None (unreadable or no assignment to the
target). Handles `x = e`, keyword `x=e,`, `const x = e`, `return e`, `a if c else b`, `c ? a : b`, and an `if/else`
pair of assignments to the same target inside the fact's lines.

ponytail: character scanner, not a parser; strings and brackets are tracked, comments are not.
"""
import re

from api.services.wiki.understanding.branches import _indent, _lines

MAX_CALC_EXPR = 160
LOOKAHEAD = 12   # lines read past the fact's end to finish a statement that starts inside it
_OPEN, _CLOSE = "([{", ")]}"
_ASSIGN = re.compile(r"(?:^|[\s(,{;])(?:(?:const|let|var)\s+)?((?:[\w$]+\.)*[\w$]+)\s*(?::[^=\n]*?)?(\*\*|//|[-+*/%|&])?=(?![=>])\s*")
_PROP = re.compile(r"(?:^|[{,(])\s*([\w$]+)\s*:(?!:)\s*")   # object key / keyword-like `key: value`
_LEAD_OP = re.compile(r"^\s*(?:\?(?!\?)|:|\.|\+|-|\*|/|&&|\|\||\?\?|and\b|or\b)")
_ELSE = re.compile(r"^\s*else\s*:?\s*\{?\s*$")
_IF = re.compile(r"^\s*(?:\}\s*)?if\s*\(?(.*?)\)?\s*(?::|\{)\s*$")


def _flat(s: str) -> str:
    return re.sub(r"[^a-z0-9]", "", s.lower())


def _scan(text: str, start: int) -> str | None:
    """The statement that begins at `start`: up to a depth-0 `,` `;` closer or end of statement; None if unbalanced."""
    depth, quote, i, n = 0, "", start, len(text)
    while i < n:
        ch = text[i]
        if quote:
            if ch == "\\":
                i += 1
            elif ch == quote:
                quote = ""
        elif ch in "\"'`":
            quote = ch
        elif ch in _OPEN:
            depth += 1
        elif ch in _CLOSE:
            if depth == 0:
                break
            depth -= 1
        elif depth == 0 and ch in ",;":
            break
        elif depth == 0 and ch == "\n":
            before, after = text[start:i].rstrip(), text[i + 1:]
            nxt = next((x for x in after.split("\n") if x.strip()), "")
            if before.endswith(("\\", "+", "-", "*", "/", "&", "|", "?", ":", "=", "<", ">", "and", "or")) or _LEAD_OP.match(nxt):
                pass
            else:
                break
        i += 1
    out = " ".join(text[start:i].split())
    out = re.sub(r"([(\[{]) ", r"\1", re.sub(r" ([)\]}])", r"\1", out))   # a statement joined over lines
    return out if depth == 0 and not quote else None


def _unwrap(s: str) -> str:
    """Drops parentheses that wrap the whole text."""
    while s.startswith("(") and s.endswith(")"):
        depth = 0
        for k, ch in enumerate(s):
            depth += 1 if ch == "(" else -1 if ch == ")" else 0
            if depth == 0 and k < len(s) - 1:
                return s
        s = s[1:-1].strip()
    return s


def _top(s: str):
    """Yields (index, char) of the characters of `s` at bracket depth 0 outside strings."""
    depth, quote = 0, ""
    for i, ch in enumerate(s):
        if quote:
            if ch == quote and s[i - 1] != "\\":
                quote = ""
        elif ch in "\"'`":
            quote = ch
        elif ch in _OPEN:
            depth += 1
        elif ch in _CLOSE:
            depth -= 1
        elif depth == 0:
            yield i, ch


def _ternary(expr: str) -> tuple[str, str, str] | None:
    """(then, cond, otherwise) of `a if c else b` or `c ? a : b` at the top level of `expr`."""
    ifs = [m.start() for m in re.finditer(r"\sif\s", expr) if m.start() in {i for i, _ in _top(expr)}]
    if ifs:
        elses = [m.start() for m in re.finditer(r"\selse\s", expr) if m.start() > ifs[0]
                 and m.start() in {i for i, _ in _top(expr)}]
        if elses:
            a, c, b = expr[:ifs[0]], expr[ifs[0] + 4:elses[0]], expr[elses[0] + 6:]
            return _unwrap(a.strip()), _unwrap(c.strip()), _unwrap(b.strip())
    q = [i for i, ch in _top(expr) if ch == "?" and expr[i + 1:i + 2] not in ("?", ".") and expr[i - 1:i] != "?"]
    if q:
        depth, colon = 0, None
        for i, ch in _top(expr):
            if i <= q[0]:
                continue
            if ch == "?" and expr[i + 1:i + 2] not in ("?", "."):
                depth += 1
            elif ch == ":":
                if depth == 0:
                    colon = i
                    break
                depth -= 1
        if colon is not None:
            return (_unwrap(expr[q[0] + 1:colon].strip()), _unwrap(expr[:q[0]].strip()),
                    _unwrap(expr[colon + 1:].strip()))
    return None


def clip(text: str, limit: int = MAX_CALC_EXPR) -> str:
    """At most `limit` characters, cut at a token boundary and ended with an ellipsis."""
    text = " ".join(text.split())
    if len(text) <= limit:
        return text
    head = text[:limit - 1]
    cut = max(head.rfind(" "), head.rfind(","), head.rfind("("))
    head = head[:cut] if cut > limit // 2 else head
    return head.rstrip(" ,(+-*/&|?:=<>") + "…"


def code(text: str) -> str:
    """Markdown code span; a text with a backtick gets a double fence."""
    return f"`` {text} ``" if "`" in text else f"`{text}`"


def _assignments(lines: tuple[str, ...], start: int, end: int, leaf: str) -> list[tuple[int, str]]:
    """(0-based line index, right-hand side) of each assignment to `leaf` that begins inside the fact's lines."""
    window = lines[start - 1:end + LOOKAHEAD]
    text = "\n".join(window)
    starts = [0]
    for ln in window:
        starts.append(starts[-1] + len(ln) + 1)
    out: list[tuple[int, str]] = []
    for m in sorted([*_ASSIGN.finditer(text), *_PROP.finditer(text)], key=lambda m: m.start()):
        lhs = m.group(1)
        row = next(k for k in range(len(window)) if starts[k + 1] > m.start(1))
        name = _flat(lhs.split(".")[-1])
        if row > end - start or not (name == leaf or (len(name) >= 4 and leaf.endswith(name) and m.re is _PROP)):
            continue
        rhs = _scan(text, m.end())
        if rhs:
            op = m.group(2) if m.re is _ASSIGN else None
            out.append((start - 1 + row, f"{lhs} {op} {rhs}" if op else rhs))
    return out


def calc_parts(root: str, path: str, start: int, end: int, target: str):
    lines = _lines(root, path)
    if not lines or not 1 <= start <= len(lines):
        return None
    end = min(max(end, start), len(lines))
    leaf = _flat(target.split(".")[-1])
    found = _assignments(lines, start, end, leaf) if leaf else []
    if len(found) >= 2:   # `if c: x = a` / `else: x = b` inside the fact's lines
        (i1, a), (i2, b) = found[0], found[1]
        els = next((k for k in range(i1 + 1, i2) if _ELSE.match(lines[k])), None)
        head = next((k for k in range(i1 - 1, start - 2, -1) if lines[k].strip()
                     and _indent(lines[k]) < _indent(lines[i1])), None)
        m = _IF.match(lines[head]) if head is not None else None
        if els is not None and m and m.group(1).strip():
            return "cond", (_unwrap(a), m.group(1).strip(), _unwrap(b))
    if found:
        rhs = _unwrap(found[0][1])
        return ("cond", t) if (t := _ternary(rhs)) else ("plain", rhs)
    for k in range(start - 1, end):   # a function that returns the value: `return expr`
        m = re.match(r"\s*return\b\s*(.*)$", lines[k])
        if m:
            rhs = _scan("\n".join(lines[k:end + LOOKAHEAD]), len("return") + (len(lines[k]) - len(lines[k].lstrip())))
            if rhs:
                rhs = _unwrap(rhs)
                return ("cond", t) if (t := _ternary(rhs)) else ("plain", rhs)
    return None
