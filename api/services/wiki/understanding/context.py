"""A6: context assembly for one page. Pure code, no model call.

Seven blocks with a token cap each (CAPS). Unused budget of the other blocks rolls over to
block 4 (symbol bodies). Same input gives byte-identical output: every list is sorted or
taken in page order, never in dict or set order.
"""
import hashlib
import re
from dataclasses import dataclass, field

from api.services.wiki.understanding.files import Snapshot, component_dir
from api.services.wiki.understanding.frame import Slot
from api.services.wiki.understanding.graph import fan_in
from api.services.wiki.understanding.llm import Settings, tok
from api.services.wiki.understanding.model import Fact, RepoSummary, Understanding, label
from api.services.wiki.understanding.page_checks import (
    _guard_exit, decorators_of, enclosing_condition, has_callers, referencing_files)

CAPS = {1: .05, 2: .20, 3: .20, 4: .40, 5: .05, 6: .05, 7: .05}
EVIDENCE_KINDS = ("config.value", "data.table", "data.column", "ui.screen")
_COMMENT_PREFIXES = ("//", "#", "/*", "*", "*/")
_LEADING_SKIP = re.compile(r"^(import\b|package\b|using\b|from\s+\S+\s+import\b)")
_BODY_MAX_LINES = 150
_BODY_HEAD = 120
_BODY_TAIL = 30


@dataclass
class Context:
    blocks: dict[int, list[str]]
    allowed: set[str]
    source_hash: str
    budget: int
    used: dict[int, int]
    complete_1_3: bool
    symbols_included: int
    symbols_total: int
    items: list[tuple[int, str, str]] = field(default_factory=list)
    code_first: bool = True
    tables: dict[str, str] = field(default_factory=dict)
    table_sections: dict[str, str] = field(default_factory=dict)
    covered_sections: set[str] = field(default_factory=set)


SUMMARY_SOURCES = 5        # labels shown per summary; only shown labels are citable


def trim_body(lines: list[str]) -> list[str]:
    """FR-GEN-75 at experiment scope: drop leading blank/comment/import lines, collapse blank runs."""
    i = 0
    while i < len(lines):
        s = lines[i].strip()
        if s and not s.startswith(_COMMENT_PREFIXES) and not _LEADING_SKIP.match(s):
            break
        i += 1
    out: list[str] = []
    for line in lines[i:]:
        if line.strip() == "" and out and out[-1].strip() == "":
            continue
        out.append(line)
    return out


def cut_body(lines: list[str], start: int) -> str:
    """Keep the text of each line as-is; long bodies keep the first 120 and last 30 lines.

    `start` (the original line number of lines[0]) is accepted for the call signature; the
    excerpt label is built by the caller from the function's real range.
    """
    if len(lines) <= _BODY_MAX_LINES:
        return "\n".join(lines)
    omitted = len(lines) - _BODY_HEAD - _BODY_TAIL
    return "\n".join([*lines[:_BODY_HEAD], f"… {omitted} lines omitted …", *lines[-_BODY_TAIL:]])


def excerpt(lbl: str, text: str) -> str:
    return f'<source label="{lbl}">\n{text}\n</source>'


def _span(snap: Snapshot, path: str, a: int, b: int) -> list[str] | None:
    sf = snap.get(path)
    if sf is None:
        return None
    return sf.lines[a - 1:b]


def _repo_text(rs: RepoSummary, *, full: bool) -> str:
    lines = [f"Purpose: {rs.purpose}"]
    if full:
        lines.append(f"Domain: {rs.domain}")
    lines.append(f"Architecture: {rs.architecture_style}")
    if full:
        lines.append("Main flows: " + "; ".join(m.name for m in rs.main_flows))
    return "\n".join(lines)


_DISABLED = re.compile(r"disabled=\{(.+?)\}(?=\s*(?:/?>|$))")


def _disabled_expr(f: Fact, snap: Snapshot) -> str | None:
    """Y7-5c: the expression of `disabled={expr}` on the fact's lines, literally."""
    sf = snap.get(f.path)
    if sf is None or sf.skipped:
        return None
    m = _DISABLED.search("\n".join(sf.lines[max(f.start, 1) - 1:f.end]))
    return " ".join(m.group(1).split()) if m else None


# Y9-4: decorators that do not register a function for callers (a test fixture, an accessor, a plain flag)
_NOT_REGISTRY = re.compile(r"@\s*(?:staticmethod|classmethod|property|\w+\.setter|\w+\.getter|pytest\b|mock\b|patch\b)")


def _registered_by_decorator(fn, snap: Snapshot) -> bool:
    """Y9-4: a decorator such as a route, a tool or a registry entry makes the function reachable from code that
    never names it (the name appears only on its def line)."""
    sf = snap.get(fn.path)
    return any(not _NOT_REGISTRY.match(d) for d in decorators_of(sf, fn.start))


def _test_only(fn, u: Understanding, snap: Snapshot, memo: dict) -> bool:
    """Y7-5a: every caller of the function (or of a method of its class) is in a test file. The call graph gives the
    callers in code; with none there, the snapshot's text gives the files that name it (the owner's file is skipped)."""
    key = fn.qualified or fn.name
    if key in memo:
        return memo[key]
    cls = key.split(".")[0] if "." in key else None
    name = cls or fn.name.split(".")[-1]
    ids = {fid for fid, g in u.functions.items() if cls and (g.qualified or g.name).startswith(cls + ".")} | {fn.id}
    callers = {e.src for e in u.edges if e.kind == "call" and e.dst in ids and e.src not in ids}
    files = {u.functions[c].path if c in u.functions else c.split("::")[0] for c in callers}
    if not callers:
        pat = re.compile(r"(?<!\w)" + re.escape(name) + r"(?!\w)")
        files = {p for p, sf in snap.items() if p != fn.path and not sf.skipped and pat.search(sf.text)}
    # Y9-4: a reference in the owner's own file counts too (a registration table next to the def is a caller)
    values = {p for p in referencing_files(name, snap) if p in snap and not snap[p].is_test}
    result = bool(files) and all(p in snap and snap[p].is_test for p in files) and not values \
        and not _registered_by_decorator(fn, snap)
    memo[key] = result
    return result


def _hints(f: Fact, u: Understanding, snap: Snapshot, memo: dict, *, whole_repo: bool = True) -> list[str]:
    """Y7-5: notes the writer sees on a fact row, from the facts and the code: a function used only by tests, a write
    under an `if` (its condition), a `disabled={expr}` control (the expression). Y10b-1: the two caller hints are
    given only on a whole-repository run (D-41); a partial run may not index the caller."""
    out: list[str] = []
    fn = u.functions.get(f.fn) if f.fn else None
    if whole_repo and fn is not None and _test_only(fn, u, snap, memo):
        out.append("used only by tests")
    if whole_repo and fn is not None and "." in (fn.qualified or fn.name):
        # Y8-6b: a method of a class no code calls: the writer must not present it as a used path
        cls = (fn.qualified or fn.name).split(".")[0]
        fids = {fid for fid, g in u.functions.items() if (g.qualified or g.name).startswith(cls + ".")} | {fn.id}
        if not has_callers(u, snap, fids, cls):
            out.append("no callers found; do not describe as a used path")
    if f.kind == "rule.guard":
        ex = _guard_exit(f, snap)
        if ex:
            out.append(f"exit: {ex[0]}")
            if ex[0] == "return" and ex[1]:
                out.append("returns without an error")
    if f.kind == "data.effect" and str(f.attrs.get("op", "")) in ("create", "update", "delete", "read"):
        cond = enclosing_condition(f, fn, snap)
        if cond:
            out.append(f"only when {cond}")
    expr = _disabled_expr(f, snap)
    if expr:
        out.append(f"disabled when {expr}")
    return out


def _row(f: Fact, declared: bool = False, hints: list[str] | tuple[str, ...] = ()) -> str:
    attrs = ", ".join(f"{k}={v}" for k, v in list(f.attrs.items())[:3])
    notes = (["declared only; no emit call found"] if declared else []) + list(hints)
    return f"| {f.id} | {'; '.join([x for x in [attrs, *notes] if x])} | [{f.label}]() |"


def _more(n: int) -> str:
    return f"+{n} more (generated table)"


def _page_facts(page: Slot, u: Understanding) -> list[Fact]:
    """Facts of the page in page order; every fact carrying an id is kept."""
    groups: dict[str, list[Fact]] = {}
    for f in u.facts:
        groups.setdefault(f.id, []).append(f)
    return [f for fid in dict.fromkeys(page.facts) for f in groups.get(fid, [])]


def assemble(page: Slot, u: Understanding, snap: Snapshot, settings: Settings, *,
             fixed_tokens: int, whole_repo: bool = True) -> Context:
    budget = settings.room("writer") - fixed_tokens   # evidence of the whole page; each call is capped by B
    cap = {b: CAPS[b] * budget for b in CAPS}
    blocks: dict[int, list[str]] = {b: [] for b in CAPS}
    used: dict[int, int] = {b: 0 for b in CAPS}
    items: list[tuple[int, str, str]] = []
    allowed: set[str] = set()
    complete = True

    def put(b: int, name: str, text: str, limit: float | None = None) -> bool:
        t = tok(text)
        if used[b] + t > (cap[b] if limit is None else limit):
            return False
        blocks[b].append(text)
        items.append((b, name, text))
        used[b] += t
        return True

    # Block 1: repo summary; over the cap, purpose and architecture style only.
    rs = u.repo_summary
    if rs is not None:
        if not put(1, "repo", _repo_text(rs, full=True)):
            complete = False
            put(1, "repo", _repo_text(rs, full=False))

    # Block 2: page facts as table rows, sorted by fact id; overflow becomes one "+n more" row.
    facts = _page_facts(page, u)
    memo: dict = {}
    rows = sorted(((f, _row(f, u.declared_only(f), _hints(f, u, snap, memo, whole_repo=whole_repo))) for f in facts),
                  key=lambda fr: (fr[0].id, fr[0].label))
    if sum(tok(r) for _, r in rows) <= cap[2]:
        kept = rows
    else:
        complete = False
        reserve = tok(_more(len(rows)))
        kept = []
        acc = 0
        for fr in rows:
            acc += tok(fr[1])
            if acc + reserve > cap[2]:
                break
            kept.append(fr)
    for f, row in kept:
        put(2, f.id, row)
        allowed.add(f.label)
    if len(kept) < len(rows):
        put(2, "", _more(len(rows) - len(kept)))

    # Block 3: summaries of the page's components, then of its files, in order.
    sums: list[tuple[str, str, list[str]]] = []
    for key in (page.scope.split(",") if page.scope else []):
        cs = u.component_summaries.get(key)
        if cs is not None:
            names = ", ".join(i.name for i in cs.interfaces)
            src = cs.sources[:SUMMARY_SOURCES]
            comp = u.components.get(key)
            where = component_dir(comp.files, key) if comp is not None else key
            at = f' dir="{where}"' if where != key else ""     # Y12-1: the real directory (keeps `src`)
            sums.append((key, f'<summary of="{key}"{at} sources="{"; ".join(src)}">{cs.purpose}; '
                              f'key symbols: {names}</summary>', src))
    for path in page.files:
        fs = u.file_summaries.get(path)
        if fs is not None:
            names = ", ".join(k.name for k in fs.key_symbols)
            src = fs.sources[:SUMMARY_SOURCES]
            sums.append((path, f'<summary of="{path}" sources="{"; ".join(src)}">{fs.purpose or ""}; '
                               f'key symbols: {names}</summary>', src))
    for name, text, sources in sums:
        if not put(3, name, text):
            complete = False
            break
        allowed.update(sources)

    # Block 5: signatures of one-hop callers and callees outside the page, by fan-in then id.
    fanin = fan_in(u.edges)
    syms = set(page.symbols)
    nbrs: set[str] = set()
    for e in u.edges:
        if e.kind != "call":
            continue
        if e.dst in syms and e.src not in syms:
            nbrs.add(e.src)
        if e.src in syms and e.dst not in syms:
            nbrs.add(e.dst)
    for fid in sorted(nbrs, key=lambda i: (-fanin.get(i, 0), i)):
        fn = u.functions.get(fid)
        span = _span(snap, fn.path, fn.start, fn.start) if fn else None
        if not span:
            continue
        lbl = label(fn.path, fn.start, fn.start)
        if not put(5, fid, excerpt(lbl, span[0].strip())):
            break
        allowed.add(lbl)

    # Block 6: evidence ranges of the page's data, config and screen facts, in page order.
    for f in facts:
        if f.kind not in EVIDENCE_KINDS:
            continue
        span = _span(snap, f.path, f.start, f.end)
        if span is None:
            continue
        if not put(6, f.id, excerpt(f.label, "\n".join(span))):
            break
        allowed.add(f.label)

    # Block 7: glossary terms that occur in blocks 1, 2, 3, 5 and 6 (block 4 is built after this).
    haystack = "\n".join(t for b in (1, 2, 3, 5, 6) for t in blocks[b]).lower()
    glossary = u.brief.glossary if u.brief is not None else []
    for g in sorted(glossary, key=lambda g: g.term.lower()):
        if g.term and g.term.lower() in haystack:
            if not put(7, g.term, f"- {g.term}: {g.meaning}"):
                break

    # Block 4: bodies of the page's symbols in order; limit = own cap plus the rolled-over spare.
    spare = sum(cap[b] - used[b] for b in (1, 2, 3, 5, 6, 7))
    symbols_included = 0
    for sid in page.symbols:
        fn = u.functions.get(sid)
        if fn is None:
            continue
        span = _span(snap, fn.path, fn.start, fn.end)
        if span is None:
            continue
        lbl = label(fn.path, fn.start, fn.end)
        body = cut_body(trim_body(span), fn.start)
        if not put(4, sid, excerpt(lbl, body), limit=cap[4] + spare):
            break
        symbols_included += 1
        allowed.add(lbl)

    shas = sorted(snap[p].sha256 for p in page.files if p in snap)
    fact_ids = sorted(f.id for f in facts)
    source_hash = hashlib.sha256(
        "\n".join(sorted(allowed) + fact_ids + shas).encode("utf-8")).hexdigest()
    return Context(blocks=blocks, allowed=allowed, source_hash=source_hash, budget=budget,
                   used=used, complete_1_3=complete, symbols_included=symbols_included,
                   symbols_total=len(page.symbols), items=items)


def render(ctx: Context, digest: str = "") -> tuple[str, str]:
    """(shared, context). shared = block 1, block 7 and the Brief digest; context = blocks 2 to 6."""
    shared_parts = ["\n".join(ctx.blocks[b]) for b in (1, 7) if ctx.blocks[b]]
    if digest:
        shared_parts.append(digest)
    context_parts = ["\n".join(ctx.blocks[b]) for b in (2, 3, 4, 5, 6) if ctx.blocks[b]]
    return "\n\n".join(shared_parts), "\n\n".join(context_parts)
