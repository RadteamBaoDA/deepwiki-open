"""Functional engine (FA section 5): understand -> rules -> use cases -> lifecycles -> matrix -> scenarios ->
phrasing -> pages -> leak check -> citations. A failed page is published as the v1 error placeholder and the wiki
still completes (same pattern as engine_v2).
"""
import asyncio
from dataclasses import dataclass, field, replace

from api.logger import get_logger
from api.schemas.wiki import WikiPage, WikiSection, WikiStructureModel
from api.services.wiki.content import RepoUrlContext
from api.services.wiki.understanding.engine_v2 import PLACEHOLDER, EngineResult
from api.services.wiki.understanding.fn_matrix import build_matrix, build_scenarios, mark_coverage
from api.services.wiki.understanding.fn_pages import (
    FN_SECTIONS,
    FnPage,
    PageBuilder,
    Shell,
    apply_leak_stats,
    check_citations,
    fix_leaks,
    page_files,
    render_citations,
)
from api.services.wiki.understanding.fn_phrase import exception_sentence, phrase_rules, phrase_use_case, slot_text, template_sentence
from api.services.wiki.understanding.fn_rules import build_state_machines, label_transitions, merge_rules
from api.services.wiki.understanding.fn_usecases import build_use_cases
from api.services.wiki.understanding.llm import Run
from api.services.wiki.understanding.model import Capability
from api.services.wiki.understanding.understand import understand

logger = get_logger(__name__)


@dataclass
class FunctionalResult(EngineResult):
    functional_model: dict = field(default_factory=dict)


def _structure(shells: list[Shell], brief_text: str, depth: str, repo_name: str) -> WikiStructureModel:
    pages = [WikiPage(id=s.key, title=s.title, content="", filePaths=[], importance=s.importance,
                      relatedPages=[]) for s in shells]
    sections: list[WikiSection] = []
    for sec in FN_SECTIONS:
        keys = [s.key for s in shells if s.section == sec]
        if keys:
            sections.append(WikiSection(id=f"section-{len(sections) + 1}", title=sec, pages=keys))
    return WikiStructureModel(id="wiki", title=repo_name, description=brief_text, pages=pages,
                              sections=sections, rootSections=[s.id for s in sections])


async def generate_functional(run: Run, root: str, *, depth: str, repo_name: str, url_ctx: RepoUrlContext,
                              filters: dict | None = None, readme: bool = True,
                              on_stage=None, on_page=None) -> FunctionalResult:
    lang = run.settings.language
    u, snap = await understand(root, run, filters=filters, readme=readme)
    if on_stage:
        on_stage("determining_structure", None)
    brief = u.brief

    rules, rule_unknowns = merge_rules(u, brief)
    ucs = build_use_cases(u, brief, rules, language=lang)
    machines = build_state_machines(u, rules)
    label_transitions(machines, ucs)
    matrix = build_matrix(u, ucs)
    scenarios = build_scenarios(u, ucs, rules, matrix, language=lang)
    mark_coverage(u, ucs, scenarios)

    phrase_errors = await phrase_rules(run, rules, u, lang, ucs)  # I-8: a failed call gives templates, never a failed run
    commands = [uc for uc in ucs if uc.kind == "command"]
    outs = await asyncio.gather(*(phrase_use_case(run, uc, u, brief, lang) for uc in commands))
    phrased: dict[str, dict[str, str]] = {}
    titles: dict[str, str] = {}
    goals: dict[str, str] = {}
    goal_reasons: dict[str, str] = {}   # N: why the model goal was replaced by the template
    goal_refused: dict[str, str] = {}   # X12-2: the model goal that was refused
    templates_used = 0
    phrase_errors += sum(1 for out in outs if out.get("error"))
    for uc, out in zip(commands, outs, strict=True):
        phrased[uc.id] = {**out["steps"], **out["exceptions"]}
        titles[uc.id] = out["title"]
        goals[uc.id] = out["goal"]
        if out.get("goal_reason"):
            goal_reasons[uc.id] = out["goal_reason"]
            if out.get("goal_refused"):
                goal_refused[uc.id] = out["goal_refused"]   # X12-2
        templates_used += out["templates_used"]
    for uc in ucs:
        if uc.kind == "query":  # query use cases have no model phrasing: templates only
            slots = slot_text(uc, u)
            phrased[uc.id] = {x.id: template_sentence(x, slots[x.id], lang) for x in uc.steps} | \
                {x.id: exception_sentence(uc, x, slots[x.id], lang) for x in uc.exceptions}   # X8/2
            templates_used += len(phrased[uc.id])
    ucs = [uc.model_copy(update={"title": titles.get(uc.id) or uc.title}) for uc in ucs]

    caps: list[Capability] = list(brief.capabilities)
    if any(x.cap == "GEN" for x in [*ucs, *rules]):
        caps.append(Capability(id="cap-gen", code="GEN", name="General functions"))
    unknowns = [*brief.unknowns, *rule_unknowns]

    # FA-PRF-03 / PC-31: command use case pages only in comprehensive; fewest steps are folded first
    settings = run.settings
    standalone: set[str] = set()
    if depth == "comprehensive":
        cand = sorted(commands, key=lambda uc: (-len(uc.steps), uc.id))
        standalone = {uc.id for uc in cand[:settings.max_use_case_pages]}
    builder = PageBuilder(run, u, brief, caps=caps, rules=rules, ucs=ucs, machines=machines, matrix=matrix,
                          scenarios=scenarios, phrased=phrased, titles=titles, goals=goals, unknowns=unknowns,
                          standalone=standalone, language=lang)
    shells = builder.shells()
    while len(shells) > settings.functional_max_pages and builder.standalone:
        smallest = min(builder.standalone, key=lambda i: (len(builder.uc_by_id[i].steps), i))
        builder.standalone.discard(smallest)
        shells = builder.shells()

    structure = _structure(shells, brief.purpose.text, depth, repo_name)
    if on_stage:
        on_stage("generating", structure)

    async def one(sh: Shell) -> FnPage:
        try:
            md = await sh.build()
            if not md.strip():
                raise ValueError("empty_output")
            page = FnPage(key=sh.key, title=sh.title, section=sh.section, md=md, files=[],
                          importance=sh.importance, issues=[])
            page = await fix_leaks(run, page, u, snap)
            md = check_citations(page.md, u, snap)
            page = replace(page, md=render_citations(md, url_ctx), files=page_files(md))
        except Exception as e:  # noqa: BLE001 - one page never stops the wiki
            reason = str(e) or type(e).__name__
            logger.warning("Functional page %s failed: %s", sh.key, reason)
            page = FnPage(key=sh.key, title=sh.title, section=sh.section, md=PLACEHOLDER.format(reason),
                          files=[], importance=sh.importance, issues=[reason])
        if on_page:
            on_page(sh.key)
        return page

    pages = await asyncio.gather(*(one(sh) for sh in shells))
    out_pages = {p.key: WikiPage(id=p.key, title=p.title, content=p.md, filePaths=p.files,
                                 importance=p.importance, relatedPages=[]) for p in pages}
    structure = structure.model_copy(update={"pages": [out_pages[s.key] for s in shells]})

    fixed, replaced = apply_leak_stats(pages)
    unknown_counts: dict[str, dict[str, int]] = {}
    for k in unknowns:
        row = unknown_counts.setdefault(k.kind, {"open": 0, "resolved": 0, "report_only": 0})
        row[k.status] = row.get(k.status, 0) + 1
    steps_total = sum(len(uc.steps) for uc in ucs)

    report = {
        "engine": "functional",
        "depth": depth,
        "pages": len(pages),
        "use_cases": len(ucs),
        "failed": [p.key for p in pages if p.issues],
        "templates_used": templates_used,
        "goal_reasons": goal_reasons,
        "goal_refused": goal_refused,   # X12-2
        "rule_repairs": run.counters["rule_repairs"],
        "rule_repairs_ok": run.counters["rule_repairs_ok"],
        "phrase_errors": phrase_errors,
        "steps_total": steps_total,
        "removed_sentences": builder.removed,
        "leaks_fixed": fixed,
        "leaks_replaced": replaced,
        "unknowns": unknown_counts,
        "meter": run.meter.summary(),
        "totals": run.meter.totals(),
        "stats": u.stats,
    }
    functional_model = {
        "use_cases": [uc.model_dump(by_alias=True) for uc in ucs],
        "rules": [r.model_dump(by_alias=True) for r in rules],
        "state_machines": [m.model_dump() for m in machines],
        "permission_matrix": matrix.model_dump(),
        "scenarios": {k: [s.model_dump() for s in v] for k, v in scenarios.items()},
        "unknowns": [k.model_dump() for k in unknowns],
    }
    return FunctionalResult(structure=structure, pages={p.key: out_pages[p.key] for p in pages},
                            report=report, understanding=u, functional_model=functional_model)
