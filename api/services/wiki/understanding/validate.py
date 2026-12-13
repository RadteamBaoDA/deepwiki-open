"""A9: validation and one repair round for one written page. Code checks citations, links, Mermaid
blocks and section titles; the model is asked only to rewrite the sections that still fail.

Citation rule (PC-18): a citation is removed when its file or line range does not exist (invalid)
or when no allowed label of the same file overlaps it (not grounded). Both counts are reported.
"""
import asyncio
import re
import unicodedata
from collections.abc import Awaitable, Callable
from dataclasses import dataclass, field

from api.services.wiki.understanding.context import Context
from api.services.wiki.understanding.files import Snapshot
from api.services.wiki.understanding.frame import OutlineSection, Slot
from api.services.wiki.understanding.llm import Run
from api.services.wiki.understanding.verify import verify_batch
from api.services.wiki.understanding.model import Understanding
from api.services.wiki.understanding.page_checks import (
    ONE_SUBJECT, _log, _map_sentences, apply_edits, check_call_pairs, check_caller_claims, check_diagrams, check_endpoint_counts, check_exclusive,
    check_guard_exits, check_identifiers, check_listed_symbols, check_raise_claims, check_stored_claims,
    check_triggers, check_unused_paths, check_verb_families, check_way_claims, drop_duplicate_sentences, merge_sources,
    check_export_claims, check_file_attribution, check_generalisations, check_soft_delete, check_table_counts, collapse_blank_runs, realign_sources, repoint_citations, strip_internal_labels, strip_meta, strip_raw_labels, strip_sources_prose, tidy_after_removal)
from api.services.wiki.understanding.writer import finish_answer, norm_title, strip_fence

PATH = r"(?:[^\[\]\s:()]|\[[^\[\]\s]*\]|\([^()\[\]\s:]*\))+"       # RR6: (group) segments of Next.js routes
MERMAID_TYPES = ("graph", "flowchart", "sequenceDiagram", "classDiagram", "stateDiagram", "stateDiagram-v2",
                 "erDiagram", "gantt", "pie", "journey", "mindmap", "timeline")
REPAIR_PROMPT = (
    "SYSTEM You fix one section of a wiki page. Keep its meaning; fix only the listed problems. "
    "Cite only labels from <allowed> as [label](). Output the section only, starting with its \"## \" heading.\n"
    "USER <problems>{problems}</problems>\n<allowed>{labels}</allowed>\n<section>\n{draft}\n</section>"
)
REPAIR_SYSTEM = REPAIR_PROMPT.split("\nUSER", 1)[0]   # the system line, reused by a repair continuation (Y4-1)
MAX_LABELS = 200
DIAGRAM_NOTE = "Diagram could not be checked and is shown as text."
_LINK = re.compile(r"\[(" + PATH + r")(?::(\d+)(?:-(\d+))?)?\]\(\)")
_SOURCES_BRACKET = re.compile(r"\[Sources:((?:[^\[\]\n]|\[[^\[\]\n]*\])*)\]\(\)")
_ITEM = re.compile(r"(" + PATH + r")(?::(\d+)(?:-(\d+))?)?")
_BARE = re.compile(r"(?<![\w./\-\[\]])([\w./\-]+):(\d+)(?:-(\d+))?(?![\w\]])")
_FENCE = re.compile(r"```.*?```", re.S)
_INLINE = re.compile(r"`[^`\n]*`")
_SOURCES_LINE = re.compile(r"^Sources:.*$", re.M)
_H2 = re.compile(r"^## .*$", re.M)
_MERMAID = re.compile(r"```mermaid\n(.*?)\n```", re.S)
_FACT = re.compile(r"\[F:([^\]\n]+)\]")
_LINK_ANY = re.compile(r"\[([^\[\]\n]*)\]\(([^()\n]*)\)")

WriteMissing = Callable[[OutlineSection], Awaitable[str]]


@dataclass
class Citation:
    span: tuple[int, int]
    path: str
    a: int | None
    b: int | None
    form: str  # sources_line | link | bare | whole_file


@dataclass
class Validation:
    md: str
    counts_raw: dict[str, int]
    counts_final: dict[str, int]
    issues: list[str] = field(default_factory=list)
    failed: bool = False
    diagram_edges_removed: int = 0          # R1: drawn edges no import or exact call backs
    unknown_identifiers_removed: int = 0    # R2: sentences, rows or items with a name not in the repository
    meta_lines_removed: int = 0             # R3: meta-text lines and cut section ends
    removed_units: list[dict] = field(default_factory=list)   # Y2-5: {page, check, text} per removed unit
    pre_check_md: str = ""                  # Y3-4: the page text as it was before the removing checks
    rewritten_units: list[dict] = field(default_factory=list)  # Y5-1: {page, from, to} per rewritten fact key


def _in(spans: list[tuple[int, int]], pos: int) -> bool:
    return any(s <= pos < e for s, e in spans)


def _blank(text: str, spans: list[tuple[int, int]]) -> str:
    out = list(text)
    for s, e in spans:
        for i in range(s, e):
            if out[i] != "\n":
                out[i] = " "
    return "".join(out)


def _code_ranges(md: str) -> list[tuple[int, int]]:
    spans = [m.span() for m in _FENCE.finditer(md)]
    spans += [m.span() for m in _INLINE.finditer(md) if not _in(spans, m.start())]
    return sorted(spans)


def _label_span(lbl: str) -> tuple[str, int, int]:
    path, rng = lbl.rsplit(":", 1)
    a, _, b = rng.partition("-")
    return path, int(a), int(b or a)


def _make(md: str, span: tuple[int, int], token: str, form: str) -> Citation | None:
    m = _ITEM.fullmatch(token)
    if m is None:
        return None
    path, g2, g3 = m.group(1), m.group(2), m.group(3)
    if g2 is None:
        if "/" not in path and "." not in path:
            return None
        return Citation(span, path, None, None, "whole_file")
    a = int(g2)
    return Citation(span, path, a, int(g3) if g3 else a, form)


def parse_citations(md: str, snap: Snapshot | None = None) -> list[Citation]:
    """Every citation form. With `snap`, a bare `path:a-b` token counts only when `path` is in the snapshot."""
    work = _blank(md, _code_ranges(md))
    line_spans = [m.span() for m in _SOURCES_LINE.finditer(work)]
    cites: list[Citation] = []

    bracket_spans = [m.span() for m in _SOURCES_BRACKET.finditer(work)]
    for m in _SOURCES_BRACKET.finditer(work):
        base = m.start(1)
        for im in re.finditer(r"[^,]+", m.group(1)):
            raw = im.group(0)
            token = raw.strip()
            if not token:
                continue
            s = base + im.start() + (len(raw) - len(raw.lstrip()))
            c = _make(md, (s, s + len(token)), token, "sources_line")
            if c is not None:
                cites.append(c)
    work = _blank(work, bracket_spans)

    link_cites: list[Citation] = []
    for m in _LINK.finditer(work):
        path, g2, g3 = m.group(1), m.group(2), m.group(3)
        if g2 is None:
            if "/" not in path and "." not in path:
                continue
            link_cites.append(Citation(m.span(), path, None, None, "whole_file"))
            continue
        a = int(g2)
        form = "sources_line" if _in(line_spans, m.start()) else "link"
        link_cites.append(Citation(m.span(), path, a, int(g3) if g3 else a, form))
    cites += link_cites
    work = _blank(work, [c.span for c in link_cites])

    for m in _BARE.finditer(work):
        path = m.group(1)
        if "/" not in path and "." not in path:
            continue
        if snap is not None and path not in snap:      # I4: `0.0.0.0:8001` or `1.2:3` is text, not a citation
            continue
        a = int(m.group(2))
        cites.append(Citation(m.span(), path, a, int(m.group(3)) if m.group(3) else a, "bare"))
    return sorted(cites, key=lambda c: c.span[0])


def check(c: Citation, snap: Snapshot, allowed: set[str]) -> tuple[bool, bool]:
    sf = snap.get(c.path)
    if sf is None or sf.skipped:
        return False, False
    spans = [_label_span(lbl) for lbl in allowed]
    if c.a is None:
        return True, any(p == c.path for p, _, _ in spans)
    if not 1 <= c.a <= c.b <= len(sf.lines):
        return False, False
    return True, any(p == c.path and a <= c.b and c.a <= b for p, a, b in spans)


def remove_bad(md: str, cites: list[Citation], results: list[tuple[bool, bool]],
               log: list | None = None) -> str:
    ok = [valid and grounded for valid, grounded in results]
    if all(ok):
        return md
    for i, c in enumerate(cites):
        if not ok[i]:
            _log(log, "citation", md[c.span[0]:c.span[1]])
    code = _code_ranges(md)
    edits: list[tuple[int, int, str]] = []
    grouped: set[int] = set()
    containers = [(m.start(), m.end(), "line") for m in _SOURCES_LINE.finditer(md) if not _in(code, m.start())]
    containers += [(m.start(), m.end(), "bracket") for m in _SOURCES_BRACKET.finditer(md)
                   if not _in(code, m.start())]
    for s, e, kind in containers:
        inside = [i for i, c in enumerate(cites) if s <= c.span[0] and c.span[1] <= e]
        if not inside:
            continue
        grouped.update(inside)
        if all(ok[i] for i in inside):
            continue
        keep = [md[cites[i].span[0]:cites[i].span[1]] for i in inside if ok[i]]
        if kind == "line":
            if keep:
                edits.append((s, e, "Sources: " + ", ".join(keep)))
            else:
                end = e + 1 if e < len(md) and md[e] == "\n" else e
                edits.append((s, end, ""))
        else:
            edits.append((s, e, ("[Sources: " + ", ".join(keep) + "]()") if keep else ""))
    for i, c in enumerate(cites):
        if i not in grouped and not ok[i]:
            edits.append((c.span[0], c.span[1], ""))
    return apply_edits(md, edits)


def _outside_code(md: str, fn: Callable[[str], str]) -> str:
    out: list[str] = []
    pos = 0
    for s, e in _code_ranges(md):
        out.append(fn(md[pos:s]))
        out.append(md[s:e])
        pos = e
    out.append(fn(md[pos:]))
    return "".join(out)


def fix_links(md: str, page_keys: set[str]) -> str:
    def repl(m: re.Match) -> str:
        text, target = m.group(1), m.group(2).strip()
        if not target or target.startswith(("http://", "https://", "#")) or target in page_keys:
            return m.group(0)
        return text

    return _outside_code(md, lambda seg: _LINK_ANY.sub(repl, seg))


def mermaid_ok(block: str) -> bool:
    lines = [ln.strip() for ln in block.splitlines() if ln.strip()]
    if not lines or lines[0].split()[0] not in MERMAID_TYPES:
        return False
    if block.count('"') % 2:
        return False
    return all(block.count(o) == block.count(c) for o, c in ("()", "[]", "{}"))


def _chunks(md: str) -> list[str]:
    """Raw text pieces: the text before the first H2 (if any), then one piece per H2 with its heading."""
    code = _code_ranges(md)
    starts = [m.start() for m in _H2.finditer(md) if not _in(code, m.start())]
    if not starts or starts[0] != 0:
        starts.insert(0, 0)
    ends = starts[1:] + [len(md)]
    return [md[s:e] for s, e in zip(starts, ends)]


def _title(chunk: str) -> str | None:
    return chunk.split("\n", 1)[0][3:].strip() if chunk.startswith("## ") else None


def _body(chunk: str) -> str:
    if chunk.startswith("## "):
        return chunk.split("\n", 1)[1] if "\n" in chunk else ""
    return chunk


def sections(md: str) -> list[tuple[str, str]]:
    return [(_title(c) or "", _body(c)) for c in _chunks(md)]


_norm_title = norm_title


def missing_sections(md: str, page: Slot, language: str) -> list[str]:
    """Outline titles with no H2 in the page. A heading matches by normalized title (case, spaces,
    punctuation, accents; the outline titles are English) or by containment. A page with at least as many
    H2 headings as the outline has no missing section. Otherwise, an outline title without a text match
    is matched by position: the unmatched headings pair with the unmatched outline titles in order
    (translated or reworded headings). Only the titles left over are missing."""
    titles = [t for t, _ in sections(md) if t]
    if len(titles) >= len(page.outline):
        return []

    def same(h: str, n: str) -> bool:
        return h == n or (len(h) >= 4 and (h in n or n in h))

    norms = [_norm_title(s.title) for s in page.outline]
    have = [_norm_title(t) for t in titles]
    text_hit = [any(same(h, n) for h in have) for n in norms]
    spare = sum(1 for h in have if not any(same(h, n) for n in norms))
    out = []
    for hit, s in zip(text_hit, page.outline):
        if hit:
            continue
        if spare > 0:                       # a heading of its own, matched by position
            spare -= 1
            continue
        out.append(s.title)
    return out


def dedupe_sections(md: str) -> str:
    """No two H2 sections with the same normalized title: the first non-empty one stays (RR5)."""
    chunks = _chunks(md)
    first: dict[str, int] = {}
    chosen: dict[str, int] = {}
    for i, c in enumerate(chunks):
        t = _title(c)
        if t is None:
            continue
        n = _norm_title(t)
        first.setdefault(n, i)
        if n not in chosen or (not _body(chunks[chosen[n]]).strip() and _body(c).strip()):
            chosen[n] = i
    out = []
    for i, c in enumerate(chunks):                  # the kept text stands where the heading first appeared
        t = _title(c)
        if t is None:
            out.append(c)
        elif first[_norm_title(t)] == i:
            out.append(chunks[chosen[_norm_title(t)]])
    return "".join(out)


def strip_fact_markers(md: str, page: Slot) -> str:
    keep = set(page.facts)
    return _outside_code(md, lambda seg: _FACT.sub(lambda m: m.group(0) if m.group(1) in keep else "", seg))


def _counts(md: str, snap: Snapshot, allowed: set[str]) -> dict[str, int]:
    cites = parse_citations(md, snap)
    res = [check(c, snap, allowed) for c in cites]
    return {"total": len(cites), "valid": sum(v for v, _ in res), "grounded": sum(g for _, g in res)}


def count_citations(md: str, snap: Snapshot, allowed: set[str]) -> dict[str, int]:
    return _counts(md, snap, allowed)


def _clean(md: str, page: Slot, snap: Snapshot, allowed: set[str], page_keys: set[str],
           u: Understanding | None = None, acc: dict[str, int] | None = None, *, whole_repo: bool = True,
           tables: dict[str, str] | None = None) -> str:
    # Y12-4a: a component page has one subject: "Its ..." there never leans on the sentence before it
    scope = getattr(page, "scope", None) or ""
    one = getattr(page, "doc_type", None) == "component" and bool(scope) and "," not in scope
    token = ONE_SUBJECT.set(one)
    try:
        # Isolate code-built tables from prose cleanup, including identifier heuristics.
        protected = {}
        for i, table in enumerate((tables or {}).values()):
            if table and table in md:
                marker = f"<!-- generated-table-{i} -->"
                while marker in md:
                    marker = marker.replace(" -->", "- -->")
                md = md.replace(table, marker, 1)
                protected[marker] = table
        text = _clean_page(md, page, snap, allowed, page_keys, u, acc, whole_repo=whole_repo)
        for marker, table in protected.items():
            text = text.replace(marker, table)
        if protected:
            text, _ = check_table_counts(text, u, acc["units"] if acc else None, tables=tables)
        return text
    finally:
        ONE_SUBJECT.reset(token)


def _clean_page(md: str, page: Slot, snap: Snapshot, allowed: set[str], page_keys: set[str],
                u: Understanding | None = None, acc: dict[str, int] | None = None, *, whole_repo: bool = True) -> str:
    """One clean step: meta-text (R3), duplicate sentences, bad citations, unknown identifiers (R2), call pairs
    (Y2-3), unbacked diagram edges (R1), links, fact markers, then the tidy pass (Y2-1). Removal counts are added
    to `acc` when given; every removed unit goes to acc["units"] (Y2-5)."""
    acc = acc if acc is not None else {"meta": 0, "identifiers": 0, "edges": 0}
    units = acc.setdefault("units", [])
    entered = md                             # Y8b-2: the page as it entered the cleanup (tidy keeps H2s with content)
    md, _ = strip_raw_labels(md, units)      # Y11-4b/4c/4d: raw [C1]/[E5] labels go before any check reads them
    md, _ = strip_sources_prose(md, units, snap)   # Y8-7a, Y12-5
    md, _ = realign_sources(md, u)           # Y8-7a
    md, n = strip_meta(md, units)
    acc["meta"] += n
    md, n = drop_duplicate_sentences(md, units)
    acc["meta"] += n
    md, _ = strip_internal_labels(md, units)  # Y8-7b/7c
    cites = parse_citations(md, snap)
    md = remove_bad(md, cites, [check(c, snap, allowed) for c in cites], units)
    md, _ = repoint_citations(md, u, snap, units, acc.setdefault("rewrites", []), allowed)   # Z3-1
    md, n = check_identifiers(md, u, snap, units, acc.setdefault("rewrites", []), whole_repo=whole_repo)  # Y11-1b
    acc["identifiers"] += n
    if u is not None:   # Y8 claim checks: each one needs the understanding
        md, _ = check_raise_claims(md, u, snap, units)                  # Y8-1a/1b
        md, _ = check_exclusive(md, u, snap, units)                     # Y8-3
        md, _ = check_triggers(md, u, snap, units)                      # Y8-5
        md, _ = check_listed_symbols(md, u, snap, units)                # Y8-6a
        md, _ = check_unused_paths(md, u, snap, units, whole_repo=whole_repo)   # Y8-6b
        md, _ = check_verb_families(md, u, snap, units)                 # Y8-2b
        md, _ = check_guard_exits(md, u, snap, units, acc.setdefault("rewrites", []))  # Y9-3
        md, _ = check_caller_claims(md, u, snap, units)                 # Y9-5
        md, _ = check_way_claims(md, u, snap, units, whole_repo=whole_repo)   # Y10-1b
        md, _ = check_stored_claims(md, u, units)                       # Y10-4
        md, _ = check_endpoint_counts(md, page, u, snap, units)         # Y10-3
        md, _ = check_table_counts(md, u, units)                        # Z3-3
        md, _ = check_export_claims(md, u, snap, units)                 # Z3-4
        md, _ = check_file_attribution(md, u, snap, units)              # Z4-3
        md, _ = check_soft_delete(md, u, snap, units)                   # Z5-5
        md, _ = check_generalisations(md, snap, units)                  # Z5-3
    md, n = check_call_pairs(md, u, snap, units)
    acc["identifiers"] += n
    md, n = check_diagrams(md, page.files, u, snap, units)
    acc["edges"] += n
    md = strip_fact_markers(fix_links(md, page_keys), page)
    md, _ = merge_sources(md, units)                                    # Y10-6b/6c
    return collapse_blank_runs(tidy_after_removal(md, units, before=entered))   # Z4-6


def _valid_count(text: str, snap: Snapshot, allowed: set[str]) -> int:
    return sum(1 for c in parse_citations(text, snap) if check(c, snap, allowed)[0])


def _is_table_only(body: str) -> bool:
    lines = [ln for ln in body.splitlines() if ln.strip() and not ln.lstrip().startswith("#")]
    return bool(lines) and all(ln.lstrip().startswith("|") for ln in lines)


def _scan(md: str, snap: Snapshot, allowed: set[str]) -> dict[int, list[tuple[str, str]]]:
    """Per H2 piece index: (kind, message) problems. kind is `cite` or `mermaid`."""
    out: dict[int, list[tuple[str, str]]] = {}
    for i, chunk in enumerate(_chunks(md)):
        if _title(chunk) is None:
            continue
        body = _body(chunk)
        probs: list[tuple[str, str]] = []
        if body.strip() and not _is_table_only(body) and _valid_count(body, snap, allowed) == 0:
            probs.append(("cite", "The section has no valid citation: cite it with Sources lines "
                                  "using labels from <allowed>."))
        if any(not mermaid_ok(block) for block in _MERMAID.findall(body)):
            probs.append(("mermaid", "A Mermaid diagram does not parse: fix its syntax."))
        if probs:
            out[i] = probs
    return out


def _labels(allowed: set[str], draft: str) -> list[str]:
    paths = {c.path for c in parse_citations(draft)}
    ordered = sorted(allowed)
    same = [lbl for lbl in ordered if _label_span(lbl)[0] in paths]
    others = [lbl for lbl in ordered if lbl not in same]
    return (same + others)[:MAX_LABELS]


def _section_text(title: str, answer: str, fallback: str) -> str:
    """The answer as the H2 section `title`; the answer's own heading is dropped, the text kept."""
    body = strip_fence(answer).strip()
    if not body:
        return fallback
    first, _, rest = body.partition("\n")
    if first.startswith("## "):
        body = rest.strip()
    return f"## {title}\n\n{body}\n\n"


def _mermaid_as_text(md: str) -> str:
    def repl(m: re.Match) -> str:
        block = m.group(1)
        if mermaid_ok(block):
            return m.group(0)
        return f"```text\n{block}\n```\n\n{DIAGRAM_NOTE}"

    return _MERMAID.sub(repl, md)


async def _verify_page(run: Run, text: str, snap: Snapshot, u: Understanding | None,
                       allowed: set[str], units: list) -> str:
    """Check 41. Never turn an unverified model rewrite into published content."""
    by_name = {}
    for fn in u.functions.values() if u else ():
        by_name.setdefault(fn.name, []).append(fn)
    chunks = []
    for chunk in _chunks(text):
        sentences = []

        def collect(sentence):
            sentences.append(sentence)
            return sentence

        _map_sentences(chunk, collect)
        rows = []
        cursor = 0
        for i, sentence in enumerate(sentences, 1):
            pos = chunk.find(sentence, cursor)
            if pos < 0:
                continue
            cursor = pos + len(sentence)
            # A repeated sentence can refer to different sources. Leave it undecided.
            if chunk.count(sentence) != 1 or sentence.startswith("<!--"):
                continue
            start = chunk.rfind("\n", 0, pos) + 1
            line, _, rest = chunk[start:].partition("\n")
            source_line = rest.lstrip().split("\n", 1)[0]
            context = sentence if parse_citations(sentence, snap) else line
            if source_line.startswith("Sources:"):
                context += "\n" + source_line
            sources = {}
            for c in parse_citations(context, snap):
                if c.a and all(check(c, snap, allowed)):
                    sources[f"{c.path}:{c.a}-{c.b}"] = "\n".join(snap[c.path].lines[c.a-1:c.b])
            for name in dict.fromkeys(re.findall(r"\b[A-Za-z_]\w*\b", sentence)):
                matches = by_name.get(name, [])
                if len(matches) != 1:
                    continue
                fn = matches[0]
                sf = snap.get(fn.path)
                if sf and not sf.skipped and 1 <= fn.start <= fn.end <= len(sf.lines):
                    sources[f"{fn.path}:{fn.start}-{fn.end}"] = "\n".join(sf.lines[fn.start-1:fn.end])
            rows.append({"id": i, "sentence": sentence, "sources": sources})
        removed = {sentences[i-1] for i in await verify_batch(run, rows)}

        def keep(sentence):
            if sentence in removed:
                _log(units, "verify", sentence)
                return None
            return sentence

        chunks.append(_map_sentences(chunk, keep, units)[0] if removed else chunk)
    out = "".join(chunks)
    return tidy_after_removal(out, units, before=text) if out != text else text


async def validate_page(run: Run, md: str, page: Slot, ctx: Context, snap: Snapshot, page_keys: set[str], *,
                        depth: str, write_missing: WriteMissing, u: Understanding | None = None,
                        whole_repo: bool = True) -> Validation:
    """`depth` is accepted for the call signature; no rule in this stage depends on it. `u` is the
    Understanding that the R1 and R2 checks read; without it those two checks are skipped. `whole_repo` is False on a
    partial run (Y10b-1): the zero-caller rules do not fire."""
    allowed = ctx.allowed
    counts_raw = _counts(md, snap, allowed)
    acc = {"meta": 0, "identifiers": 0, "edges": 0, "units": [], "rewrites": []}
    text = _clean(md, page, snap, allowed, page_keys, u, acc, whole_repo=whole_repo, tables=ctx.tables)
    problems = _scan(text, snap, allowed)
    missing = missing_sections(text, page, run.settings.language)
    if problems or missing:
        text = await _repair_round(run, text, page, allowed, problems, missing, write_missing, tables=ctx.tables)
        text = _clean(text, page, snap, allowed, page_keys, u, acc, whole_repo=whole_repo, tables=ctx.tables)
        problems = _scan(text, snap, allowed)
        missing = missing_sections(text, page, run.settings.language)
    if run.settings.verify_pass:
        text = await _verify_page(run, text, snap, u, allowed, acc["units"])
        problems = _scan(text, snap, allowed)
        missing = missing_sections(text, page, run.settings.language)
    cite_titles = [_title(c) for i, c in enumerate(_chunks(text))
                   if any(kind == "cite" for kind, _ in problems.get(i, []))]
    text = _mermaid_as_text(text)
    issues = [f"missing_section:{t}" for t in missing] + [f"no_citation_section:{t}" for t in cite_titles]
    if len(text) < run.settings.min_chars:
        issues.append("short_page")
    return Validation(md=text, counts_raw=counts_raw, counts_final=_counts(text, snap, allowed),
                      issues=issues, failed=_valid_count(text, snap, allowed) == 0,
                      diagram_edges_removed=acc["edges"], unknown_identifiers_removed=acc["identifiers"],
                      meta_lines_removed=acc["meta"],
                      removed_units=[{"page": page.key, **unit} for unit in acc["units"]], pre_check_md=md,
                      rewritten_units=[{"page": page.key, **r} for r in acc["rewrites"]])


async def _repair_answer(run: Run, prompt: str) -> str:
    """Y4-1: a repair answer that stopped at its output limit gets the same continuation and cut as a writer answer."""
    raw = await run.call(prompt, step="repair")
    md, _ = await finish_answer(run, REPAIR_SYSTEM, raw, raw, run.settings.out("repair"))
    return md


async def _repair_round(run: Run, text: str, page: Slot, allowed: set[str],
                        problems: dict[int, list[tuple[str, str]]], missing: list[str],
                        write_missing: WriteMissing, *, tables: dict[str, str] | None = None) -> str:
    chunks = _chunks(text)
    jobs = []
    for i, probs in problems.items():
        draft = chunks[i]
        for table in (tables or {}).values():
            draft = draft.replace(table, "")
        prompt = REPAIR_PROMPT.format(
            problems="\n".join(msg for _, msg in probs),
            labels="\n".join(_labels(allowed, draft)),
            draft=draft.rstrip("\n"),
        )
        jobs.append((i, prompt))
    outline = {s.title: s for s in page.outline}
    answers = await asyncio.gather(*(_repair_answer(run, p) for _, p in jobs))
    written = await asyncio.gather(*(write_missing(outline[t]) for t in missing))

    new_chunks = list(chunks)
    for (i, _), answer in zip(jobs, answers):
        if answer.strip():
            new_chunks[i] = _section_text(_title(chunks[i]) or "", answer, chunks[i])
            for table in (tables or {}).values():
                if table in chunks[i] and table not in new_chunks[i]:
                    new_chunks[i] += table + "\n\n"
    order = {s.title: k for k, s in enumerate(page.outline)}
    for title, answer in zip(missing, written):
        piece = _section_text(title, answer, "")
        if not piece:
            continue
        pos = next((k for k, c in enumerate(new_chunks)
                    if (_title(c) or "") in order and order[_title(c)] > order[title]), len(new_chunks))
        new_chunks.insert(pos, piece)
    return "".join(new_chunks)
