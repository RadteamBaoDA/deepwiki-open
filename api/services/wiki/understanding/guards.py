"""P2: the direction of a guard comes from its source lines, never from the model. Pure code, no model.

Recognised forms (the source is read again; the extraction records carry no direction we trust):
  reject - `if <cond>:` / `elif <cond>:` / TS `if (<cond>) {` whose block raises, throws or returns an error;
           the request is rejected when `<cond>` is true (taken verbatim, multi-line conditions joined).
  hold   - `assert <cond>` / `require(<cond>)`: `<cond>` must hold, the request is rejected when it is false.
  ""     - anything else; the caller states the guard neutrally.

ponytail: line scanning, not a parser; a header is the nearest line above the raise with smaller indentation.
"""
import ast
import re
import textwrap

from .branches import _indent, _lines

_HEADER = re.compile(r"^\s*(?:\}\s*)?(?:else\s+)?(?:elif|if)\b\s*(.*)$")
_ASSERT = re.compile(r"^\s*(?:assert\s+(.*)|require\s*\((.*)\)\s*;?)\s*$")
_EXIT = re.compile(r"\b(?:raise|throw|return)\b")
_INLINE_EXIT = re.compile(r":\s*(?:raise|throw|return)\b|\)\s*(?:return|throw)\b")
_JS_ONE_LINE = re.compile(r"^\s*(?:\}\s*)?(?:else\s+)?if\s*\((.*)\)\s*(?:return|throw)\b")
_EXIT_START = re.compile(r"^\s*(?:raise|throw|return)\b")
_EXCEPT = re.compile(r"^\s*except\b\s*(.*?)(?:\s+as\s+(\w+))?\s*:\s*(?:#.*)?$")
_TRY = re.compile(r"^\s*try\s*:\s*(?:#.*)?$")
MAX_BLOCK_LOOKAHEAD = 12
MAX_COND_LINES = 14


def _balanced_cond(lines: tuple[str, ...], i: int, rest: str) -> tuple[str, int]:
    """Condition text from `rest` (the header line after `if`), joined over lines until the depth-0 `:` or `{`.
    Returns (condition, index of the last header line)."""
    text, depth, j = "", 0, i
    cur = rest
    while True:
        for k, ch in enumerate(cur):
            if ch in "([{" and not (ch == "{" and depth == 0 and not cur[k + 1:].strip()):
                depth += 1
            elif ch in ")]}":
                depth -= 1
            elif ch in ":{" and depth == 0 and not cur[k + 1:].strip().strip("#/ "):
                return _tidy(text + cur[:k]), j
            elif ch == ":" and depth == 0 and _EXIT_START.match(cur[k + 1:]):   # `if x: raise Y`
                return _tidy(text + cur[:k]), j
        text += cur + " "
        j += 1
        if j >= len(lines) or j - i > MAX_COND_LINES:
            return "", i
        cur = lines[j].strip()


def _tidy(text: str) -> str:
    text = re.sub(r"\s+", " ", text).strip()
    if text.startswith("(") and text.endswith(")"):   # TS `if (cond) {` or `if (cond):`; only when one pair wraps all
        depth = 0
        for k, ch in enumerate(text):
            depth += (ch == "(") - (ch == ")")
            if depth == 0 and k < len(text) - 1:
                return text
        return text[1:-1].strip()
    return text


def _first_arg(text: str) -> str:
    """`cond, "message"` -> `cond` (first top-level comma)."""
    depth = 0
    for k, ch in enumerate(text):
        depth += (ch in "([{") - (ch in ")]}")
        if ch == "," and depth == 0:
            return text[:k]
    return text


def _except_form(lines: tuple[str, ...], i: int, exit_i: int, m: re.Match) -> str:
    """X11/2: `try: x = call(..)` / `except (A, B) as e:` / `raise Other(..)` states "`call(..)` raises A or B". "" when the
    try block is not one statement with a call, or the handler re-raises the caught exception unchanged (bare `raise`, `raise e`)."""
    try:
        names = [ast.unparse(n) for n in (lambda t: t.elts if isinstance(t, ast.Tuple) else [t])(ast.parse(m.group(1), mode="eval").body)]
    except SyntaxError:
        return ""
    raised = re.sub(r"^\s*raise\b\s*", "", lines[exit_i]).split(" from ")[0].strip()
    if not raised or raised == m.group(2):
        return ""
    ind = _indent(lines[i])
    t = next((k for k in range(i - 1, max(i - MAX_COND_LINES, -1), -1)
              if lines[k].strip() and _indent(lines[k]) <= ind), None)
    if t is None or _indent(lines[t]) != ind or not _TRY.match(lines[t]):
        return ""
    try:
        body = ast.parse(textwrap.dedent("\n".join(lines[t + 1:i])).strip()).body
    except SyntaxError:
        return ""
    call = next((n for n in ast.walk(body[0]) if isinstance(n, ast.Call)), None) if len(body) == 1 else None
    return f"{ast.unparse(call)} raises {' or '.join(names)}" if call is not None else ""


def guard_form(root: str, path: str, start: int, end: int) -> tuple[str, str]:
    """(form, condition) of the guard that sits on lines start..end; ("", "") when the form is not recognised."""
    lines = _lines(root, path)
    if not lines or not 1 <= start <= len(lines):
        return "", ""
    window = range(start - 1, min(max(end, start) + MAX_BLOCK_LOOKAHEAD, len(lines)))
    for i in window:   # assertion form on the fact's own lines
        if i >= max(end, start):
            break
        if m := _ASSERT.match(lines[i]):
            cond = _tidy(_first_arg(m.group(1) or m.group(2) or ""))
            return ("hold", cond) if cond else ("", "")
    exit_i = next((i for i in window if _EXIT_START.match(lines[i]) or _INLINE_EXIT.search(lines[i])), None)
    if exit_i is None:
        return "", ""
    if m := _JS_ONE_LINE.match(lines[exit_i]):   # `if (cond) return;` without braces
        return "reject", _tidy(m.group(1))
    same = _HEADER.match(lines[exit_i])
    if same:   # `if cond: raise X` on one line
        cond, last = _balanced_cond(lines, exit_i, same.group(1))
        return ("reject", cond) if cond and last == exit_i else ("", "")
    target = _indent(lines[exit_i])
    for i in range(exit_i - 1, max(exit_i - MAX_COND_LINES - 6, -1), -1):
        line = lines[i]
        if not line.strip() or _indent(line) >= target or line.lstrip().startswith((")", "]", "}")) and not _HEADER.match(line):
            continue
        m = _HEADER.match(line)
        if not m:
            if (x := _EXCEPT.match(line)) and (cond := _except_form(lines, i, exit_i, x)):
                return "reject", cond
            return "", ""
        cond, last = _balanced_cond(lines, i, m.group(1))
        return ("reject", cond) if cond and last < exit_i else ("", "")
    return "", ""


def excerpt(root: str, path: str, start: int, end: int, around: int = 5) -> str:
    """The source lines of a guard with `around` lines on each side, for the phrasing input."""
    lines = _lines(root, path)
    if not lines:
        return ""
    lo, hi = max(start - 1 - around, 0), min(max(end, start) + around, len(lines))
    return "\n".join(lines[lo:hi])
