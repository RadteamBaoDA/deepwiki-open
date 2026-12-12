"""O4: the condition of the branch a guard sits in, read from source lines by indentation. Pure code, no model.

ponytail: indentation only (`if`/`elif` headers of Python and formatted TS/JS); `else`, `match`, early returns and
ternaries give no qualifier. The extraction records carry no branch information, so this reads the file again.
"""
import re
from functools import lru_cache
from pathlib import Path

_HEADER = re.compile(r"^\s*(?:\}\s*)?(?:else\s+)?(?:elif|if)\b\s*\(?(.*)$")
MAX_WHEN = 120


@lru_cache(maxsize=256)
def _lines(root: str, path: str) -> tuple[str, ...]:
    try:
        return tuple((Path(root) / path).read_text(encoding="utf-8", errors="replace").splitlines())
    except OSError:
        return ()


def _indent(line: str) -> int:
    return len(line) - len(line.lstrip(" \t"))


def _flat(text: str) -> str:
    return re.sub(r"[^a-z0-9]", "", text.lower())


def _condition(lines: tuple[str, ...], i: int) -> str:
    """Condition text of the `if` header on line i (0-based), joined over continuation lines up to `:` or `{`."""
    m = _HEADER.match(lines[i])
    if not m:
        return ""
    text, j = m.group(1), i
    while not re.search(r"[:{]\s*(?:#.*|//.*)?$", text.rstrip()) and j + 1 < len(lines) and j - i < 8:
        j += 1
        text += " " + lines[j].strip()
    text = re.sub(r"\s*(?:#.*|//.*)$", "", text).strip()
    text = re.sub(r"\s*[:{]$", "", text).strip()
    return re.sub(r"\)\s*$", "", text).strip() if text.count("(") < text.count(")") else text


def branch_when(root: str, path: str, start: int, fn_start: int, own: str = "") -> str:
    """Conditions of the `if`/`elif` headers that enclose line `start` inside the function that starts at `fn_start`
    (outermost first, joined by ` and `); a header that is the fact's own condition (`own`) does not count."""
    lines = _lines(root, path)
    if not lines or not 1 <= start <= len(lines):
        return ""
    cur = _indent(lines[start - 1])
    out: list[str] = []
    for i in range(start - 2, max(fn_start - 1, 0), -1):
        line = lines[i]
        if not line.strip() or _indent(line) >= cur:
            continue
        cur = _indent(line)
        cond = _condition(lines, i)
        if cond and not (own and (_flat(own) in _flat(cond) or _flat(cond) in _flat(own))):
            out.append(cond)
    when = " and ".join(reversed(out))
    return when if len(when) <= MAX_WHEN else ""


_VALUE_END = re.compile(r",\s*(?:\w+\s*:|\.\.\.)|\}")


def sent_values(root: str, path: str, line: int, field: str, states: list[str], window: int = 10) -> list[str]:
    """P3: the literal values a client call site passes for `field`, in source order: `status: 'done'` or
    `status: checked ? 'done' : 'todo'`, found within `window` lines from the call line. Only literals that are
    states of the field count. Any other value (a variable, a spread, a nested choice) gives nothing."""
    lines = _lines(root, path)
    if not lines or not 1 <= line <= len(lines):
        return []
    text = " ".join(x.strip() for x in lines[line - 1:line - 1 + window + 1])
    depth = 0
    for k, ch in enumerate(text):   # only the call itself: up to the parenthesis that closes its first `(`
        depth += (ch == "(") - (ch == ")")
        if depth == 0 and ch == ")":
            text = text[:k]
            break
    m = re.search(r"(?<![\w.])" + re.escape(field) + r"\s*:\s*", text)
    if not m:
        return []
    rest = text[m.end():]
    end = _VALUE_END.search(rest)
    value = rest[:end.start()] if end else rest
    tern = re.fullmatch(r"(?:[^?:]+\?\s*)?(['\"])([\w\- ]+)\1(?:\s*:\s*(['\"])([\w\- ]+)\3)?\s*", value.strip())
    if not tern:
        return []
    got = [x for x in (tern.group(2), tern.group(4)) if x]
    return got if got and all(x in states for x in got) else []
