"""Q1-C: the text a person sees for a rejection, found in the client code. Pure code, no model.

For an exception that has an error code, a message or an HTTP status, the UI files of the use case (its screens, its
action files, the UI functions of its walk) and the client modules they import (one level) are searched for the code
literal, then the message literal, then a status test (`status === 409`, `case 409:`, `[401, 403].includes(...)`).
Within 6 lines of the hit, a translation key (`t('x.y')`, or a quoted key in a map) that the catalogue resolves
gives the text. A key the catalogue does not know is never used; nothing is matched by word similarity.
"""
import re
from collections.abc import Callable

from api.services.wiki.understanding.branches import _lines
from api.services.wiki.understanding.fn_rules import caught_types, is_code
from api.services.wiki.understanding.imports import parse_imports, resolve_module
from api.services.wiki.understanding.labels import fact_for_key
from api.services.wiki.understanding.model import Fact, Understanding

WINDOW = 6
UI_EXTS = (".ts", ".tsx", ".js", ".jsx", ".vue", ".svelte")
_KEY = re.compile(r"""\bt\(\s*['"]([^'"]+)['"]|['"]([A-Za-z][\w-]*(?:\.[A-Za-z][\w-]*)+|[a-z]+[A-Z]\w*)['"]""")
_STR = re.compile(r"""['"]([^'"\n]{2,})['"]""")
_QUOTED = re.compile(r"""['"`]([^'"`\n]+)['"`]""")
_STATUS = re.compile(r"status_code\s*=\s*(\d{3})|HTTPException\(\s*(?:status_code\s*=\s*)?(\d{3})")


def ui_files(u: Understanding, paths: set[str]) -> list[str]:
    """`paths` plus the modules they import, UI source files only, in a stable order."""
    known = set(u.files)
    out = {p for p in paths if p in known}
    for p in sorted(paths):
        text = "\n".join(_lines(u.root, p))
        for spec, _ in parse_imports(p, text).values():
            hit = resolve_module(spec, p, known)
            if hit:
                out.add(hit)
    return sorted(p for p in out if p.endswith(UI_EXTS) and not u.files[p].is_test)


def _consts(lines: tuple[str, ...], name: str) -> list[str]:
    """String literals of the module constant `NAME = ...` (its line and the three after)."""
    for i, line in enumerate(lines[:600]):
        if re.match(rf"\s*{re.escape(name)}\s*(?::[^=]+)?=", line):
            return [m.group(1) for m in _STR.finditer(" ".join(lines[i:i + 4]))]
    return []


def type_statuses(u: Understanding, fns: set[str] | None = None) -> dict[str, int]:
    """Exception type -> HTTP status, from the error-mapping facts (`except X` / `exc is X` ... `HTTPException(409`);
    `fns`: only the mappings written in these functions (W3: those on one use case's walk)."""
    out: dict[str, int] = {}
    for f in u.facts_of("rule.guard"):
        if fns is not None and f.fn not in fns:
            continue
        types = caught_types(f)
        m = _STATUS.search(" ".join(_lines(u.root, f.path)[f.start - 1:f.end + 1])) if types else None
        if m:
            out.update({t: int(m.group(1) or m.group(2)) for t in types})
    return out


def markers(u: Understanding, facts: list[Fact], outcome: str,
            by_type: dict[str, int] | None = None) -> tuple[list[str], list[str], list[int]]:
    """(error codes, message texts, HTTP statuses) of an exception, from its facts' source lines and attributes."""
    codes: list[str] = []
    msgs: list[str] = []
    statuses: list[int] = []
    for f in facts:
        lines = _lines(u.root, f.path)
        chunk = " ".join(lines[f.start - 1:f.end + 1])
        pool = [m.group(1) for m in _STR.finditer(chunk)]
        for name in re.findall(r"\b_?[A-Z][A-Z0-9_]{2,}\b", chunk):
            pool += _consts(lines, name)
        codes += [x for x in pool if is_code(x)]
        for m in _STATUS.finditer(chunk):
            statuses.append(int(m.group(1) or m.group(2)))
        etype = str(f.attrs.get("exception_type") or "").split(".")[-1]
        if by_type and etype in by_type:
            statuses.append(by_type[etype])
        if f.attrs.get("message"):
            (codes if is_code(str(f.attrs["message"])) else msgs).append(str(f.attrs["message"]))
    msgs += [x.strip() for x in outcome.split(";") if x.strip()]
    msgs = [x for x in dict.fromkeys(msgs) if not is_code(x)]
    return list(dict.fromkeys(codes)), msgs, list(dict.fromkeys(statuses))


def _needles(code_s: list[str], msgs: list[str], statuses: list[int]) -> list[tuple[re.Pattern, bool]]:
    """(pattern, is a status-only test)"""
    out = [(re.compile(r"""['"`]""" + re.escape(c) + r"""['"`]"""), False) for c in code_s]
    out += [(re.compile(r"""['"`]""" + re.escape(m) + r"""['"`]"""), False) for m in msgs]
    for n in statuses:
        out += [(re.compile(rf"\bstatus\s*(?:===?|!==?)\s*{n}\b"), True), (re.compile(rf"\bcase\s+{n}\s*:"), True),
                (re.compile(rf"\[[^\]]*\b{n}\b[^\]]*\]\s*\.includes\("), True)]
    return out


NL = chr(10)


def _condition(lines: tuple[str, ...], i: int) -> str:
    """U1(a): the condition the matched line belongs to: the line plus up to 2 lines each side that belong to the same
    parenthesised condition (more `)` than `(` pulls in lines above, an open `(` lines below)."""
    def bal(t: str) -> int:
        return t.count("(") - t.count(")")
    lo = i
    b = bal(lines[i])
    while b < 0 and i - lo < 2 and lo > 0:
        lo -= 1
        b += bal(lines[lo])
    hi = i
    b = bal(NL.join(lines[lo:i + 1]))
    while b > 0 and hi - i < 2 and hi + 1 < len(lines):
        hi += 1
        b += bal(lines[hi])
    return NL.join(lines[lo:hi + 1])


def _foreign_code(u: Understanding, language: str, path: str, cond: str, codes: list[str]) -> bool:
    """U1(a): the condition holds a code literal (not a catalogue key shown as text) that this exception does not carry."""
    shown = _keys_in(u, language, path, cond)
    return any(is_code(x) and x not in codes and x not in shown for x in _QUOTED.findall(cond))


def _keys_in(u: Understanding, language: str, path: str, text: str) -> dict[str, Fact]:
    out: dict[str, Fact] = {}
    for m in _KEY.finditer(text):
        key = m.group(1) or m.group(2)
        fact = fact_for_key(u, key, language, path)
        if fact is not None:
            out.setdefault(key, fact)
    return out


_DEF = re.compile(r"\b(?:const|let|var)\s+(\w+)\s*(?::[^=]+)?=")
_SETTER = re.compile(r"\bset([A-Z]\w*)\(\s*(?!null\b|undefined\b|false\b|''|\"\"|\))")
_MEMBER_SET = re.compile(r"\b\w+\.(\w+)\s*=\s*['\"][\w.-]+['\"]")
_RETURNED = re.compile(r"""(?:\breturn\s+|=\s*|\bset\w+\(\s*)['"]([A-Za-z][\w-]*)['"]""")
_PROP_PASS = re.compile(r"\b(\w+)=\{\s*!?(\w+)\s*\}")


def _then_part(line: str, name: str) -> str:
    """The part of a line that applies when `name` holds: after `name ?` up to its `:`, else after the name."""
    m = re.search(rf"\b{re.escape(name)}\b\s*(\?|&&)?", line)
    if not m:
        return ""
    rest = line[m.end():]
    if m.group(1) == "?":
        depth = 0
        for k, ch in enumerate(rest):
            depth += (ch in "([{") - (ch in ")]}")
            if ch == ":" and depth == 0:
                return rest[:k]
    return rest


def _reads(u: Understanding, language: str, path: str, lines: tuple[str, ...], name: str, skip: set[int],
           value: str | None = None) -> list[tuple[int, dict[str, Fact]]]:
    """Reads of a flag (`name`, or `name === 'value'`) that decide what is shown; with the keys they show."""
    cond = (re.compile(rf"\b{re.escape(name)}\b\s*[!=]==?\s*['\"]{re.escape(value)}['\"]") if value
            else re.compile(rf"(?<![\w.])!?{re.escape(name)}\b\s*(?:\?(?!\.)|&&|\|\||[!=]==?|\)\s*\{{?\s*$)|\bif\s*\(.*\b{re.escape(name)}\b(?!\.)"))
    out: list[tuple[int, dict[str, Fact]]] = []
    strong = False
    for i, line in enumerate(lines):
        if i in skip or not cond.search(line) or re.search(rf"\w+=\{{[^}}]*\b{re.escape(name)}\b", line):
            continue   # a prop such as `disabled={flag}` shows no text
        and_read = re.search(rf"\b{re.escape(name)}\b\s*&&", line) is not None and not value
        for j in range(i, i + 1 if and_read else min(i + WINDOW + 1, len(lines))):   # `a && (` block: only its own line
            keys = _keys_in(u, language, path, _then_part(lines[j], name) if j == i else lines[j])
            if keys:
                weak = re.search(rf"\b{re.escape(name)}\b\s*&&", line) is not None and not value
                out.append((i, keys if not weak else dict(list(keys.items())[:1])))
                strong = strong or not weak
                break
    if strong:   # `cond ? t('a') : ...` names the text; a block shown under `cond && (` also holds buttons and labels
        out = [(i, k) for i, k in out if not re.search(rf"\b{re.escape(name)}\b\s*&&", lines[i]) or value]
    return out


def _follow(u: Understanding, language: str, files: list[str], path: str, lines: tuple[str, ...], i: int
            ) -> tuple[dict[str, Fact], list[str]] | None:
    """Q-S2: the test at line i stores a name or a value far from the text: follow it in the file, in the component
    that receives it as a prop (one hop) and in a map `value: 'key'`."""
    names: list[str] = []
    values: list[str] = []
    for j in range(max(i - 1, 0), min(i + 4, len(lines))):
        for rx in (_DEF,):
            if j <= i + 0 and (m := rx.search(lines[j])) and j == i:
                names.append(m.group(1))
        for m in _SETTER.finditer(lines[j]):
            names.append(m.group(1)[:1].lower() + m.group(1)[1:])
        for m in _MEMBER_SET.finditer(lines[j]):
            names.append(m.group(1))
        if j >= i and (m := _RETURNED.search(lines[j])) and not _keys_in(u, language, path, lines[j]):
            values.append(m.group(1))
    hits: list[tuple[str, int, dict[str, Fact]]] = []
    for name in dict.fromkeys(names):
        hits += [(path, n, k) for n, k in _reads(u, language, path, lines, name, {i})]
        for n, line in enumerate(lines):   # `<Child prop={name} />`: read the prop in the child's file
            for pm in _PROP_PASS.finditer(line):
                if pm.group(2) != name:
                    continue
                tag = next((t.group(1) for back in range(n, max(n - 6, -1), -1)
                            if (t := re.search(r"<([A-Z]\w*)\b", lines[back]))), None)
                for other in files:
                    olines = _lines(u.root, other)
                    if tag and other != path and any(re.search(rf"\b(?:function|const)\s+{tag}\b", x) for x in olines):
                        hits += [(other, m, k) for m, k in _reads(u, language, other, olines, pm.group(1), set())]
    for value in dict.fromkeys(values):
        hits += [(path, n, k) for n, k in _reads(u, language, path, lines, "", set(), value) if False]
        for n, line in enumerate(lines):
            if n != i and re.search(rf"""\b{re.escape(value)}\b\s*:\s*['"]""", line):   # map `value: 'key'`
                keys = _keys_in(u, language, path, line)
                if keys:
                    hits.append((path, n, keys))
    if not hits:
        return None
    merged: dict[str, Fact] = {}
    cites: list[str] = []
    for hp, n, keys in sorted(hits, key=lambda h: (h[0] != path, h[1])):
        for key, fact in keys.items():
            if key not in merged and len(merged) < 3:
                merged[key] = fact
                cites += [f"{hp}:{n + 1}-{n + 1}"]
    return merged, cites


_TESTED = re.compile(r"\b(\w+)(?:\?\.|\.)(?:error(?:\?\.|\.))?status\b")
_CALL = re.compile(r"\b([A-Za-z_]\w*)\s*\(")
_GENERIC_HOOKS = frozenset({"useMutation", "useQuery", "useInfiniteQuery", "useSWR", "useSWRMutation", "useAsync"})


def _block(lines: tuple[str, ...], i: int, cap: int = 80) -> str:
    """The text from line i to where the brackets opened on it (and after) are closed again."""
    depth, seen, out = 0, False, []
    for line in lines[i:i + cap]:
        out.append(line)
        for ch in line:
            if ch in "({[":
                depth, seen = depth + 1, True
            elif ch in ")}]":
                depth -= 1
        if seen and depth <= 0:
            break
    return NL.join(out)


def _def_line(lines: tuple[str, ...], name: str, before: int) -> int | None:
    rx = re.compile(rf"\b(?:const|let|var)\s+{re.escape(name)}\b\s*(?::[^=]+)?=|\b(?:const|let|var)\s*\{{[^}}]*\b{re.escape(name)}\b[^}}]*\}}\s*=")
    hits = [k for k, line in enumerate(lines) if rx.search(line)]
    return max((k for k in hits if k <= before), default=hits[0] if hits else None)


def _client_calls(u: Understanding, files: list[str], text: str, known: set[str], depth: int) -> set[str]:
    """Client functions (`known`) called in `text`; a custom hook called there is read one hop (its definition in `files`)."""
    out = {m.group(1) for m in _CALL.finditer(text)} & known
    for hook in {m.group(1) for m in _CALL.finditer(text)} - _GENERIC_HOOKS:
        if depth < 2 and re.match(r"use[A-Z]", hook):
            for other in files:
                lines = _lines(u.root, other)
                for k, line in enumerate(lines):
                    if re.search(rf"\b(?:function\s+{hook}\b|(?:const|let)\s+{hook}\s*=)", line):
                        out |= _client_calls(u, files, _block(lines, k, 140), known, depth + 1)
    return out


def _error_source(u: Understanding, files: list[str], path: str, lines: tuple[str, ...], i: int, known: set[str],
                  depth: int = 0) -> set[str] | None:
    """X2/E: the client functions behind the error a status test at line i looks at: the root name of the tested
    expression is a mutation/query/hook defined in the file (its calls), the argument of a `catch` (the calls of its
    `try` body) or a prop of the component (what the parent passes). None when it cannot be resolved."""
    m = _TESTED.search(lines[i])
    if not m or depth > 2:
        return None
    root = m.group(1)
    d = _def_line(lines, root, i)
    if d is not None:
        calls = _client_calls(u, files, _block(lines, d), known, 0)
        return calls or None
    for k in range(i, max(i - 60, -1), -1):   # `catch (root)`: the calls of its try body
        if re.search(rf"\bcatch\s*\(\s*{re.escape(root)}\b", lines[k]):
            t = next((j for j in range(k, max(k - 80, -1), -1) if re.search(r"\btry\s*\{", lines[j])), None)
            return (_client_calls(u, files, NL.join(lines[t:k]), known, 0) or None) if t is not None else None
    comp = None
    for k in range(i, -1, -1):   # the component the test sits in
        if c := re.search(r"\bfunction\s+([A-Z]\w*)|\bconst\s+([A-Z]\w*)\s*[:=]", lines[k]):
            comp = c.group(1) or c.group(2)
            break
    if comp is None:
        return None
    found: set[str] = set()
    for other in files:   # `<Comp ... root={X.error} />`
        olines = _lines(u.root, other)
        for k, line in enumerate(olines):
            if re.search(rf"<{comp}\b", line):
                chunk = NL.join(olines[k:k + 10])
                if (pm := re.search(rf"\b{re.escape(root)}=\{{\s*([\w]+)", chunk)):
                    probe = f"{pm.group(1)}.status"
                    fake = (*olines[:k], probe, *olines[k + 1:])
                    got = _error_source(u, files, other, fake, k, known, depth + 1)
                    found |= got or set()
    return found or None


def find_ui_text(u: Understanding, language: str, files: list[str], facts: list[Fact], outcome: str,
                 by_type: dict[str, int] | None = None, in_scope: Callable[[str, int], bool] | None = None,
                 statuses: list[int] | None = None, walk_fns: set[str] | None = None, known_fns: set[str] | None = None,
                 prefer: set[str] | None = None, trigger: set[str] | None = None) -> tuple[str, str, list[str]] | None:
    """(text, key, evidence labels) the client shows for this rejection, or None.
    X5/1: `trigger` = the files of the component the use case's own trigger reaches; a status test bound to the call
    counts only inside them (two use cases can call one client function; a text of another screen is never borrowed).
    U1: a status-only match is refused (a) when its condition names an error code this exception does not carry,
    (b) when `in_scope(path, line)` (1-based) says the line is outside the use case's UI code."""
    codes, msgs, found = markers(u, facts, outcome, by_type)
    candidates: list[tuple[str, str, str, list[str]]] = []   # X2/E: status-only matches accepted: (path, text, key, evidence)
    for needle, status_only in _needles(codes, msgs, list(dict.fromkeys([*found, *(statuses or [])]))):   # codes first, then messages, then statuses
        for path in files:
            lines = _lines(u.root, path)
            for i, line in enumerate(lines):
                if not needle.search(line):
                    continue
                src = (_error_source(u, files, path, lines, i, known_fns)   # X2/E: the error must come from a call of this walk
                       if status_only and walk_fns is not None and known_fns else None)
                bound = src is not None and bool(src & walk_fns)   # X4/1c: bound by the call itself; the component need not be in the call graph
                if bound and trigger is not None and path not in trigger:
                    bound = False   # X5/1: the component is not one the trigger reaches
                if status_only and (_foreign_code(u, language, path, _condition(lines, i), codes)
                                    or (in_scope is not None and not bound and not in_scope(path, i + 1))):
                    continue
                if status_only and src is not None and not bound:
                    continue
                lo, hi = max(i - WINDOW, 0), min(i + WINDOW + 1, len(lines))
                found: dict[tuple[int, int], dict[str, Fact]] = {}
                for j in range(lo, hi):   # the key follows its condition (`cond ? 'key' :`, `case 409: return 'key'`)
                    for key, fact in _keys_in(u, language, path, lines[j]).items():
                        found.setdefault((0 if j >= i else 1, abs(j - i)), {})[key] = fact
                if found:
                    best = found[min(found)]
                    if len(best) == 1:   # two keys at the same place: no guess
                        key, fact = next(iter(best.items()))
                        hit = (str(fact.attrs["text"]), key, [f"{path}:{i + 1}-{i + 1}", fact.label])
                        if not status_only:
                            return hit
                        candidates.append((path, *hit))
                        continue
                if (via := _follow(u, language, files, path, lines, i)) is not None:
                    keys, cites = via
                    hit = (" / ".join(str(f.attrs["text"]) for f in keys.values()), ", ".join(keys),
                           cites + [f.label for f in keys.values()])
                    if not status_only:
                        return hit
                    candidates.append((path, *hit))
        if candidates:   # X2/E: the same status tested in several components: the text of the use case's own component
            texts = list(dict.fromkeys(c[1] for c in candidates))
            own = [c for c in candidates if prefer and c[0] in prefer]
            if len(texts) > 1 and own and len(dict.fromkeys(c[1] for c in own)) == 1:
                candidates = own
                texts = [own[0][1]]
            if len(texts) == 1:
                c = candidates[0]
                return c[1], c[2], c[3]
            return (" / ".join(texts), ", ".join(dict.fromkeys(c[2] for c in candidates)),
                    [x for c in candidates for x in c[3]])
        candidates = []
    return None


_ERROR_READ = re.compile(r"\b(\w+)(?:\?\.|\.)(?:error|isError)\b\s*(?:&&|\?|\)\s*\{?\s*$)")
_MUTATION_DEF = re.compile(r"\b(?:const|let|var)\s+{name}\b\s*(?::[^=]+)?=")


def one_error_text(u: Understanding, language: str, files: list[str], walk_fns: set[str], known_fns: set[str],
                   trigger: set[str] | None = None) -> tuple[str, str, list[str]] | None:
    """X5/1: only the files of `trigger` (the component the use case's own trigger reaches) are read; None when it is
    empty (no trigger component found: no text is borrowed from another screen).
    X4/1b: the text a client shows for EVERY error of one call, when its handler tests no status or code: a block
    shown under `call.error && (...)`, a `catch { ... }` of a `try` that makes the call, or an `onError` of the mutation
    that makes it. The first text key of the block that the catalogue knows. Two different texts: None."""
    found: dict[str, tuple[str, str, list[str]]] = {}
    if trigger is not None:
        files = [f for f in files if f in trigger]

    def take(path: str, lines: tuple[str, ...], lo: int, text: str) -> None:
        if re.search(r"\bstatus\b|\.code\b|\bcode\s*[!=]==?", text):
            return
        for key, fact in _keys_in(u, language, path, text).items():
            found.setdefault(key, (str(fact.attrs["text"]), key, [f"{path}:{lo + 1}-{lo + 1}", fact.label]))
            return

    for path in files:
        lines = _lines(u.root, path)
        for i, line in enumerate(lines):
            if m := _ERROR_READ.search(line):
                rx = re.compile(_MUTATION_DEF.pattern.replace("{name}", re.escape(m.group(1))))
                d = next((k for k, x in enumerate(lines) if rx.search(x)), None)
                if d is not None and _client_calls(u, files, _block(lines, d), known_fns, 0) & walk_fns:
                    take(path, lines, i, _block(lines, i, WINDOW + 1))   # X6/1: the block the read opens, not the lines after it
            elif re.search(r"\bcatch\b", line):
                t = next((j for j in range(i, max(i - 80, -1), -1) if re.search(r"\btry\s*\{", lines[j])), None)
                if t is not None and _client_calls(u, files, NL.join(lines[t:i]), known_fns, 0) & walk_fns:
                    take(path, lines, i, NL.join(lines[i:i + WINDOW + 1]))
            elif re.search(r"\bonError\b", line):
                top = next((j for j in range(i, max(i - 40, -1), -1) if re.search(r"\buse(?:Mutation|Query)\(", lines[j])), None)
                if top is not None and _client_calls(u, files, _block(lines, top), known_fns, 0) & walk_fns:
                    take(path, lines, i, _block(lines, i))
    return next(iter(found.values())) if len(found) == 1 else None


_FALLBACK_TERNARY = re.compile(
    r"""\?\s*t\(\s*['"][^'"]+['"]\s*\)\s*:\s*t\(\s*(\w+)\(\s*[\w.?]+\s*,\s*['"][^'"]+['"]\s*,\s*['"]([^'"]+)['"]\s*\)\s*\)""")


def _helper_fallback(u: Understanding, name: str, status: int) -> tuple[str, int] | None:
    """(file, 0-based line) of the helper `name(err, 'a', 'b')` that has no test for `status` and returns its third parameter."""
    for other in u.files:
        if not other.endswith(UI_EXTS):
            continue
        lines = _lines(u.root, other)
        for j, line in enumerate(lines):
            if not re.search(rf"\b(?:function\s+{re.escape(name)}|const\s+{re.escape(name)}\s*=)", line):
                continue
            # a generic list and a signature over several lines
            d = re.search(r"\s*(?:<[^>(]*>\s*)?\(([^)]*)\)", " ".join(x.strip() for x in lines[j:j + 8]).split(name, 1)[1])
            if not d:
                continue
            params = [re.split(r"[:=?]", x)[0].strip() for x in d.group(1).split(",") if x.strip()]   # a trailing comma
            body = chr(10).join(lines[j:j + 25])
            if len(params) == 3 and str(status) not in body and re.search(rf"\breturn\s+{re.escape(params[2])}\b", body):
                return other, j
    return None


def fallback_ui_text(u: Understanding, language: str, files: list[str], status: int = 500
                     ) -> tuple[str, str, list[str]] | None:
    """X1/B4 (cheap): the text of a status no test names. Exactly one `cond ? t('a') : t(helper(err, 'b', 'c'))` in the
    UI files, whose `helper` has no test for `status` and returns its third parameter at the end: the text of `'c'`."""
    hits = [(path, i, m) for path in files for i, line in enumerate(_lines(u.root, path))
            if str(status) not in line and (m := _FALLBACK_TERNARY.search(line))]
    if len(hits) != 1:
        return None
    path, i, m = hits[0]
    if (via := _helper_fallback(u, m.group(1), status)) is not None:
        fact = fact_for_key(u, m.group(2), language, path)
        if fact is not None:
            return str(fact.attrs["text"]), m.group(2), [f"{path}:{i + 1}-{i + 1}", f"{via[0]}:{via[1] + 1}-{via[1] + 1}", fact.label]
    return None


_ASSIGNED = re.compile(r"""\b(?:const|let|var)\s+\w+\s*=\s*t\(\s*(\w+)\(\s*(\w+)(?:\?\.|\.)error\s*,\s*['"][^'"]+['"]\s*,\s*['"]([^'"]+)['"]\s*\)\s*\)""")


def assigned_error_text(u: Understanding, language: str, files: list[str], status: int, walk_fns: set[str], known_fns: set[str],
                        trigger: set[str]) -> tuple[str, str, list[str]] | None:
    """X6/1: `const saveError = t(helper(mutation.error, 'a', 'b'))`: the text the client shows for the error value of
    the mutation (a variable it is assigned to). `mutation` is defined in the file by a call of this use case's walk,
    the file is one the trigger reaches, and `helper` has no test for `status` and returns its third parameter."""
    found: dict[str, tuple[str, str, list[str]]] = {}
    for path in files:
        if path not in trigger:
            continue
        lines = _lines(u.root, path)
        for i, line in enumerate(lines):
            m = _ASSIGNED.search(line)
            d = _def_line(lines, m.group(2), i) if m else None
            if not m or d is None or not _client_calls(u, files, _block(lines, d), known_fns, 0) & walk_fns:
                continue
            via, fact = _helper_fallback(u, m.group(1), status), fact_for_key(u, m.group(3), language, path)
            if via is not None and fact is not None:
                found.setdefault(m.group(3), (str(fact.attrs["text"]), m.group(3), [f"{path}:{i + 1}-{i + 1}", f"{via[0]}:{via[1] + 1}-{via[1] + 1}", fact.label]))
    return next(iter(found.values())) if len(found) == 1 else None


_PROP = re.compile(r"(?<![\w-])(?:aria-)?(disabled|enabled)\s*=\s*\{(.+?)\}(?=\s+[\w:-]+\s*=|\s*/?>|\s*$)")


def enable_prop(u: Understanding, f: Fact) -> str:
    return enable_info(u, f)[0]


def enable_info(u: Understanding, f: Fact) -> tuple[str, str]:
    """X5/3: what the fact's condition does to the control, read at its lines (4 before, 12 after: an expression can span lines): "disabled" when it is the expression of
    the control's `disabled=` prop (or of `enabled=` negated), "enabled" when it is the expression of `enabled=` or the
    negation of the `disabled=` one (`!e`, `!(e)`, `not e`); also when the fact holds only the first operands of the
    expression. "" when the source does not say (no matching prop): the caller keeps the extractor's word (enabling)."""
    lines = _lines(u.root, f.path)
    cond = " ".join(str(f.attrs.get("condition_text") or "").split())
    if not lines or not cond:
        return "", cond
    want = re.sub(r"(?:\|\||&&)$", "", "".join(cond.split()).rstrip("…"))   # X7/4: the extractor's own cut (`a || b || …`)
    window = " ".join(x.strip() for x in lines[max(f.start - 4, 0):max(f.end, f.start) + 12])
    for m in _PROP.finditer(window):
        prop, expr = m.group(1), "".join(m.group(2).split())
        negated = {f"!{expr}", f"!({expr})", f"not{expr}", f"not({expr})"}
        if expr.startswith("!") and re.fullmatch(r"!?[\w.?]+", expr):
            negated.add(expr[1:])
        if want == expr:
            return prop, cond
        if len(want) >= 8 and expr.startswith(want) and expr[len(want):].startswith(("||", "&&")):
            return prop, " ".join(m.group(2).split())   # X7/4: the fact kept the first operands: the source's whole expression
        if want in negated:
            return ("enabled" if prop == "disabled" else "disabled"), cond
    return "", cond


def cut_expression(expr: str, limit: int = 160) -> str:
    """X7/4: an enable/disable expression whole when it fits `limit`, else cut at a top-level `||` / `&&` boundary and ended
    with "…" (never inside an operand, never at a fixed operand count)."""
    expr = " ".join(expr.split())
    if len(expr) <= limit:
        return expr
    cuts, depth = [], 0
    for i, ch in enumerate(expr):
        depth += (ch in "([{") - (ch in ")]}")
        if depth == 0 and expr[i:i + 2] in ("||", "&&") and i > 0:
            cuts.append(i)
    fit = [i for i in cuts if len(expr[:i].rstrip()) + 2 <= limit]
    return (expr[:fit[-1]].rstrip() + " …") if fit else expr[:limit].rsplit(" ", 1)[0] + " …"
