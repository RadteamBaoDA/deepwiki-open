"""Developer wiki engine v2: understand -> frame -> plan -> per page (context, write, generated parts,
validate, post-process). Index pages are built by code. A page that fails is published with the v1
error placeholder and the wiki still completes (Review Focus 8).
"""
import asyncio
from collections import Counter
from collections.abc import Callable
from dataclasses import dataclass

from api.logger import get_logger
from api.schemas.wiki import WikiPage, WikiSection, WikiStructureModel
from api.services.wiki.content import RepoUrlContext, post_process_wiki_content
from api.services.wiki.prompts import language_name
from api.services.wiki.understanding.context import assemble
from api.services.wiki.understanding.frame import SECTIONS, Slot, build_frame
from api.services.wiki.understanding.generated import insert, render_parts
from api.services.wiki.understanding.llm import PAGE, Run, tok
from api.services.wiki.understanding.model import Understanding
from api.services.wiki.understanding.planner import plan_wiki
from api.services.wiki.understanding.understand import understand
from api.services.wiki.understanding.validate import (
    check, count_citations, dedupe_sections, parse_citations, validate_page)
from api.services.wiki.understanding.writer import DEPTH_LIMITS, SYSTEM_PAGE, fact_shower, prepare_tables, write_page, write_section

logger = get_logger(__name__)
PLACEHOLDER = "Error generating content: {}"  # same text as the v1 placeholder
REMOVED_UNITS_CAP = 500  # Y2-5: entries kept in the run report for the audit of false removals
REWRITTEN_UNITS_CAP = 500  # Y5-1: fact keys rewritten by the checks, kept in the run report


@dataclass
class EngineResult:
    structure: WikiStructureModel
    pages: dict[str, WikiPage]
    report: dict
    understanding: Understanding


@dataclass
class _Out:
    content: str
    issues: list[str]
    mode: str | None = None
    raw: dict[str, int] | None = None
    final: dict[str, int] | None = None
    reason: str | None = None  # set when the page is published as the placeholder
    removed: dict[str, int] | None = None  # fix wave R: diagram edges, identifiers, meta lines removed
    units: list[dict] | None = None        # Y2-5: each removed unit: page, check, text
    pre: str | None = None                 # Y3-4: the page text before the removing checks
    rewrites: list[dict] | None = None     # Y5-1: each fact key rewritten instead of removed: page, from, to


def index_content(page: Slot, pages: list[Slot]) -> str:
    kids = sorted((p for p in pages if p.section == page.section and p.doc_type != "index"),
                  key=lambda p: p.number)
    return "## Purpose and Scope\n\n" + "\n".join(f"- [{p.title}]({p.key}): {p.purpose}" for p in kids)


def to_structure(pages: list[Slot], u: Understanding, depth: str, repo_name: str) -> WikiStructureModel:
    ordered = sorted(pages, key=lambda p: p.number)
    wiki_pages = [WikiPage(id=p.key, title=p.title, content="", filePaths=list(p.files),
                           importance=p.importance, relatedPages=list(p.related)) for p in ordered]
    sections = rooted = None
    if depth == "comprehensive":
        sections = []
        for sec in SECTIONS:
            keys = [p.key for p in ordered if p.section == sec]
            if keys:
                sections.append(WikiSection(id=f"section-{len(sections) + 1}", title=sec, pages=keys))
        rooted = [s.id for s in sections]
    desc = u.repo_summary.purpose if u.repo_summary else ""
    return WikiStructureModel(id="wiki", title=repo_name, description=desc or "", pages=wiki_pages,
                              sections=sections, rootSections=rooted)


def _fixed_tokens(page: Slot, language: str, depth: str) -> int:
    lim = DEPTH_LIMITS[depth]
    system = SYSTEM_PAGE.format(language=language_name(language), h2=lim["h2"], diagrams=lim["diagrams"])
    plan = (f'<page title="{page.title}" purpose="{page.purpose}" doc_type="{page.doc_type}" '
            f'importance="{page.importance}"/>')
    outline = "\n".join(f"- {s.title}: {s.purpose}" for s in page.outline)
    return tok(system + plan + outline)


def is_whole_repo(filters: dict | None) -> bool:
    """Y10b-1 (D-41): the run indexed the whole repository when no included dir or file narrows it."""
    f = filters or {}
    return not (f.get("included_dirs") or f.get("included_files"))


def scope_digest(digest: str, u: Understanding) -> str:
    """Z3-5: the Brief digest plus, on a partial run, the scope lines (the writer must not generalize from them)."""
    if not u.scope_hints:
        return digest
    return "\n".join([digest, "<scope>", *u.scope_hints, "</scope>"] if digest else ["<scope>", *u.scope_hints, "</scope>"])


async def _write_content_page(run: Run, page: Slot, u: Understanding, snap, depth: str,
                              url_ctx: RepoUrlContext, by_key: dict[str, Slot], page_keys: set[str],
                              whole_repo: bool = True) -> _Out:
    digest = scope_digest(u.brief.digest if u.brief else "", u)
    ctx = assemble(page, u, snap, run.settings, fixed_tokens=_fixed_tokens(page, run.settings.language, depth),
                   whole_repo=whole_repo)
    ctx.code_first = run.settings.code_first
    if ctx.code_first:
        prepare_tables(page, ctx, u, snap, whole_repo=whole_repo)
    related = [(by_key[k].title, k) for k in page.related if k in by_key]
    show = fact_shower(u, snap)     # Y5-1: the writer sees real names only
    wr = await write_page(run, page, ctx, digest, depth, related, show=show)
    if not wr.md.strip():
        return _Out(content=PLACEHOLDER.format("empty_output"), issues=["empty_output"], reason="empty_output")

    assigned = {g: s.title for s in page.outline for g in s.generated}
    parts = render_parts(page.generated, u, snap)
    parts.update(ctx.tables)
    assigned.update(ctx.table_sections)
    # Validate generated ranges separately. They must never widen the writer's allowed evidence.
    for key, part in list(parts.items()):
        if part.startswith("|"):
            if any(not check(c, snap, set())[0] for c in parse_citations(part)):
                del parts[key]
                ctx.tables.pop(key, None)
                wr.issues.append("invalid_generated_range:" + key)
            else:
                ctx.tables[key] = part
    raw_writer = count_citations(wr.md, snap, ctx.allowed)
    md = insert(dedupe_sections(wr.md), parts, assigned)

    async def write_missing(sec):
        return await write_section(run, page, ctx, digest, depth, sec, show=show)

    v = await validate_page(run, md, page, ctx, snap, page_keys, depth=depth, write_missing=write_missing, u=u,
                            whole_repo=whole_repo)
    issues = [*wr.issues, *v.issues]
    writer_text = v.md
    for table in ctx.tables.values():
        writer_text = writer_text.replace(table, "", 1)
    final = count_citations(writer_text, snap, ctx.allowed)
    removed = {"diagram_edges": v.diagram_edges_removed, "identifiers": v.unknown_identifiers_removed,
               "meta_lines": v.meta_lines_removed}
    if v.failed:
        return _Out(content=PLACEHOLDER.format("validation_failed"), issues=[*issues, "validation_failed"],
                    reason="validation_failed", raw=raw_writer, final=final, removed=removed,
                    units=v.removed_units, pre=v.pre_check_md, rewrites=v.rewritten_units)
    content = post_process_wiki_content(v.md, page.files, url_ctx)
    return _Out(content=content, issues=issues, mode=wr.mode, raw=raw_writer, final=final, removed=removed,
                units=v.removed_units, pre=v.pre_check_md, rewrites=v.rewritten_units)


def removed_units_report(outs: list["_Out"]) -> tuple[list[dict], int]:
    """Y2-5: the removed units of all pages, in page order, capped for the run report; and their total."""
    units = [u for o in outs for u in (o.units or [])]
    return units[:REMOVED_UNITS_CAP], len(units)


def rewritten_units_report(outs: list["_Out"]) -> list[dict]:
    """Y5-1: the fact keys rewritten by the checks, all pages in page order, capped for the run report."""
    return [r for o in outs for r in (o.rewrites or [])][:REWRITTEN_UNITS_CAP]


def pre_check_report(results: list[tuple[str, "_Out"]]) -> dict[str, str]:
    """Y3-4: each page's text as it was before the removing checks (the content when no check ran)."""
    return {k: (o.content if o.pre is None else o.pre) for k, o in results}


async def generate_v2(run: Run, root: str, *, depth: str, repo_name: str, url_ctx: RepoUrlContext,
                      filters: dict | None = None, readme: bool = True,
                      on_page: Callable[[str], None] | None = None,
                      on_stage: Callable[[str, WikiStructureModel | None], None] | None = None,
                      ) -> EngineResult:
    u, snap = await understand(root, run, filters=filters, readme=readme)
    whole = is_whole_repo(filters)
    if on_stage:
        on_stage("determining_structure", None)
    pages, plan_issues = await plan_wiki(run, u, build_frame(u, depth), depth)
    structure = to_structure(pages, u, depth, repo_name)
    if on_stage:
        on_stage("generating", structure)

    by_key = {p.key: p for p in pages}
    page_keys = set(by_key)

    async def one(page: Slot) -> tuple[str, _Out]:
        PAGE.set(page.key)   # Y8-7f: finish_answer records the page of a cut tail
        try:
            if page.doc_type == "index":
                out = _Out(content=index_content(page, pages), issues=[])
            else:
                out = await _write_content_page(run, page, u, snap, depth, url_ctx, by_key, page_keys,
                                                whole_repo=whole)
        except Exception as e:  # noqa: BLE001 - one page never stops the wiki
            reason = str(e) or type(e).__name__
            logger.warning("Page %s failed: %s", page.key, reason)
            out = _Out(content=PLACEHOLDER.format(reason), issues=[reason], reason=reason)
        if on_page:
            on_page(page.key)
        return page.key, out

    results = await asyncio.gather(*(one(p) for p in pages))

    outs = dict(results)
    out_pages = {p.id: p.model_copy(update={"content": outs[p.id].content}) for p in structure.pages}

    raw: Counter = Counter({"total": 0, "valid": 0, "grounded": 0})
    final: Counter = Counter({"total": 0, "valid": 0, "grounded": 0})
    modes: Counter = Counter({"page": 0, "section": 0})
    removed_total: Counter = Counter({"diagram_edges": 0, "identifiers": 0, "meta_lines": 0})
    for _, o in results:
        raw.update(o.raw or {})
        final.update(o.final or {})
        removed_total.update(o.removed or {})
        if o.mode:
            modes[o.mode] += 1
    kept_units, units_total = removed_units_report([o for _, o in results])

    report = {
        "engine": "v2",
        "depth": depth,
        "pages": len(pages),
        "failed": [k for k, o in results if o.reason],
        "issues": {k: o.issues for k, o in results if o.issues},
        "plan": plan_issues,
        "citations_raw": dict(raw),
        "citations_final": dict(final),
        "modes": dict(modes),
        "removed": dict(removed_total),
        "removed_pages": {k: o.removed for k, o in results if o.removed and any(o.removed.values())},
        "removed_units": kept_units,
        "removed_units_total": units_total,
        "rewritten_units": rewritten_units_report([o for _, o in results]),   # Y5-1
        "pre_check_pages": pre_check_report(results),
        "truncated_tails": run.tails,   # Y8-7f: the cut tails of all pages, {page, text} (text up to 300 chars)
        "code_first": run.settings.code_first,
        "verify": {"enabled": run.settings.verify_pass, **{
            k: run.counters["verify." + k] for k in ("supported", "contradicted", "not_decidable")}},
        "meter": run.meter.summary(),
        "totals": run.meter.totals(),
        "stats": u.stats,
        "failures": dict(run.failures),
    }
    return EngineResult(structure=structure, pages=out_pages, report=report, understanding=u)
