"""Text helpers shared by the understanding stages: words, names, similarity, BM25."""
import math
import re
import unicodedata
from collections import Counter
from typing import Any

_IDENT_RE = re.compile(r"[A-Z]+(?=[A-Z][a-z])|[A-Z]?[a-z]+|[A-Z]+|\d+")
_STEM_SUFFIXES = ("ing", "ed", "es", "e", "s")

STOPWORDS = frozenset(
    "should when then given test it the a an for this that is be can only of to in on and or "
    "with get set has not no reject fail throw error return allow deny succeed work handle check "
    "verify ensure".split()
)


def ident_words(s: str) -> list[str]:
    """Split dotted/camel/Pascal/snake/kebab identifiers into lower-case words."""
    return [w.lower() for w in _IDENT_RE.findall(s)]


def text_words(s: str) -> list[str]:
    return re.findall(r"\w+", s.lower())


def norm_ws(s: str) -> str:
    return " ".join(s.split())


def norm_name(s: str) -> str:
    s = s.replace("đ", "d").replace("Đ", "D")
    s = "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.category(c).startswith("M"))
    words = norm_ws(s.lower()).split(" ")
    return " ".join(w[:-1] if len(w) > 3 and w.endswith("s") else w for w in words if w)


def stem(w: str) -> str:
    w = w.lower()
    for suffix in _STEM_SUFFIXES:
        if w.endswith(suffix) and len(w) - len(suffix) >= 3:
            return w[: -len(suffix)]
    return w


def jaccard(a: set, b: set) -> float:
    if not a and not b:
        return 0.0
    return len(a & b) / len(a | b)


def overlap(a: set, b: set) -> float:
    if not a or not b:
        return 0.0
    return len(a & b) / min(len(a), len(b))


def bm25_scores(query: list[str], docs: list[list[str]], k1: float = 1.2, b: float = 0.75) -> list[float]:
    n = len(docs)
    if n == 0:
        return []
    avgdl = (sum(len(d) for d in docs) / n) or 1.0
    df = Counter(t for d in docs for t in set(d))
    scores: list[float] = []
    for d in docs:
        tf = Counter(d)
        score = 0.0
        for q in query:
            if tf[q] == 0:
                continue
            idf = math.log((n - df[q] + 0.5) / (df[q] + 0.5) + 1)
            score += idf * tf[q] * (k1 + 1) / (tf[q] + k1 * (1 - b + b * len(d) / avgdl))
        scores.append(score)
    return scores


_PATH = re.compile(r"[A-Za-z_$][\w$]*(?:\??\.[A-Za-z_$][\w$]*)*")
_PROGRESS = frozenset({"ispending", "isloading", "isfetching", "issubmitting", "ispending"})
_ADJECTIVES = frozenset({"ready", "valid", "loaded", "dirty", "empty", "busy", "open", "complete", "done"})   # `!ready` -> "not ready"


def _name_words(name: str) -> str:
    """`isAdminViewer` -> "admin viewer"; a dotted path keeps all its segments: `task.title` -> "task title"."""
    words = [w for seg in name.replace("?.", ".").split(".") for w in ident_words(seg)]
    if len(words) > 1 and words[0] == "is" and len(name.split(".")) == 1:
        words = words[1:]
    return " ".join(words)


def _operand_words(op: str) -> str | None:
    op = op.strip()
    while op.startswith("(") and op.endswith(")") and _balanced(op[1:-1]):
        op = op[1:-1].strip()
    if op.startswith("!(") and op.endswith(")") and _balanced(op[2:-1]):
        inner = condition_words(op[2:-1])
        return f"not ({inner})" if inner else None
    neg = 0
    while op.startswith("!"):
        neg, op = neg + 1, op[1:].strip()
    if not _PATH.fullmatch(op):
        return None
    last = op.replace("?.", ".").split(".")[-1]
    if last.lower() in _PROGRESS and neg % 2 == 0:
        owner = _name_words(op.rsplit(".", 1)[0]) if "." in op.replace("?.", ".") else "the action"
        return f"{owner} is in progress"
    if last.lower() in _PROGRESS:
        owner = _name_words(op.replace("?.", ".").rsplit(".", 1)[0]) if "." in op.replace("?.", ".") else "the action"
        return f"{owner} is not in progress"
    words = _name_words(op)
    if "disabled" in words.split():   # a flag that already says "disabled" would read the wrong way round: keep the code
        return None
    if neg % 2 == 1:
        return f"not {words}" if last.lower() in _ADJECTIVES else f"{words} is not set"
    return f"{words} is set"


def _balanced(text: str) -> bool:
    depth = 0
    for ch in text:
        depth += (ch == "(") - (ch == ")")
        if depth < 0:
            return False
    return depth == 0


def _split_top(expr: str, op: str) -> list[str]:
    parts, depth, start, i = [], 0, 0, 0
    while i < len(expr):
        ch = expr[i]
        depth += (ch == "(") - (ch == ")")
        if depth == 0 and expr.startswith(op, i):
            parts.append(expr[start:i])
            start = i = i + len(op)
            continue
        i += 1
    parts.append(expr[start:])
    return parts


def condition_words(expr: str) -> str | None:
    """X4/2a: a UI enable/disable expression in words (`!x` -> "x is not set", `a || b` -> "a or b", `x.isPending` ->
    "x is in progress", `!ready` -> "not ready"). None when any operand is not a plain (negated) name or `||`/`&&` of them:
    the caller keeps the code in a code span."""
    expr = " ".join(str(expr or "").split())
    if expr.startswith("not ") and not expr.startswith("not ("):   # a Python-style `not x`
        expr = "!" + expr[4:].strip()
    if not expr or not _balanced(expr):
        return None
    for sep, word in (("||", " or "), ("&&", " and ")):
        parts = _split_top(expr, sep)
        if len(parts) > 1:
            done = [condition_words(x) for x in parts]
            return word.join(done) if all(done) else None
    return _operand_words(expr)


def join_and(items: list[str], language: str = "en") -> str:
    """`a`, `a and b`, `a, b and c` (X4/2e, 2f)."""
    word = "và" if language.split("-")[0] == "vi" else "and"
    return items[0] if len(items) <= 1 else f"{', '.join(items[:-1])} {word} {items[-1]}"


_PLACEHOLDER = re.compile(r"\{([A-Za-z_][\w]*(?:\.[A-Za-z_]\w*)*)\}")


def placeholders_in_words(text: str) -> str:
    """X4/2b: one style everywhere: a `{name}` placeholder is `(humanised last segment)`: `{task.revision}` -> `(revision)`,
    `{expected_revision}` -> `(expected revision)`. X5/7: `({count})` -> `(count)`; code spans and route paths are not touched."""
    words = lambda m: " ".join(ident_words(m.group(1).split(".")[-1]))   # noqa: E731

    def plain(t: str) -> str:
        t = _PLACEHOLDER_IN_PARENS.sub(lambda m: "(" + words(m) + ")", t)
        return _PLACEHOLDER.sub(lambda m: "(" + words(m) + ")", t)

    out, pos = [], 0
    for m in _KEEP.finditer(text):
        out += [plain(text[pos:m.start()]), m.group(0)]
        pos = m.end()
    return "".join(out) + plain(text[pos:])


_PLACEHOLDER_IN_PARENS = re.compile(r"\(\s*" + _PLACEHOLDER.pattern + r"\s*\)")
_ROUTE_PATH = re.compile(r"\b(?:GET|POST|PUT|PATCH|DELETE|HEAD|OPTIONS)\s+/[\w./:~-]*\{[A-Za-z_]\w*\}[\w./{}:~-]*")
_KEEP = re.compile(r"`[^`\n]*`|" + _ROUTE_PATH.pattern)


def route_paths_in_code(text: str) -> str:
    """X5/7: `DELETE /api/v1/sessions/{session_id}` is a route, not a placeholder: it keeps its `{param}` form in a code span."""
    return _ROUTE_PATH.sub(lambda m: f"`{m.group(0)}`", text)


def cut_label(text: str, limit: int) -> str:
    """X4/2i: at most `limit` characters, cut at a word boundary with `…`; never inside a word."""
    t = " ".join(str(text or "").split())
    if len(t) <= limit:
        return t
    head = t[:limit - 1]
    if not t[limit - 1].isspace() and " " in head:   # the cut falls inside a word: drop the partial word
        head = head.rsplit(" ", 1)[0]
    return head.rstrip(" ,;:-") + "…"


def is_constant_name(name: Any) -> bool:
    """X4/2d: an UPPER_SNAKE constant or config name (`SESSION_COOKIE`): never an entity."""
    return bool(re.fullmatch(r"_?[A-Z][A-Z0-9]*(?:_[A-Z0-9]+)+", str(name or "").strip()))


_AI_PHRASES = (r"\b(?:artificial intelligence|machine[- ]learning|language model|"
               r"ai[- ‐‑](?:proposed|assisted)|(?:proposed|assisted) by ai)\b")
_AI_CLAIM = re.compile(rf"\bAI\b|\bLLM\b|(?i:{_AI_PHRASES})")  # Vietnamese "ai" means "who"
# Match complete provider tokens and identifier components such as llm_client and OpenAIClient.
_AI_EVIDENCE = re.compile(rf"{_AI_CLAIM.pattern}|(?<![^\W_])(?i:openai|anthropic|model_gateway|llm)(?=[A-Z]|[\W_]|$)")


def ai_unsupported(sentence: str, evidence: str) -> bool:
    """X12-3: the sentence says AI / LLM / machine learning and no code-sourced text says so."""
    sentence = re.sub(r"""`[^`\n]+`|(["'])(?:AI|LLM)\1""", "", sentence)
    return bool(_AI_CLAIM.search(sentence)) and not _AI_EVIDENCE.search(evidence)
