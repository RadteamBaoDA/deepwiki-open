"""A3/A4: frame of page slots and page budget. Pure code, no model call.

Code decides which wiki pages may exist: core pages, one page per ranked component, and
grouped "other" pages in comprehensive depth. Budget depends on depth (PC-15, PC-17, GA App. A).
"""
import re
from dataclasses import dataclass, field

from api.services.wiki.understanding.files import component_dir
from api.services.wiki.understanding.graph import fan_in
from api.services.wiki.understanding.model import Understanding

SECTIONS = ["Overview", "Architecture", "Components", "Flows", "Topics", "Operations", "Reference"]
SOURCE_KINDS = ("code", "config")


@dataclass
class OutlineSection:
    title: str
    purpose: str
    uses: tuple[str, ...] = ()
    generated: tuple[str, ...] = ()


@dataclass
class Slot:
    key: str
    doc_type: str
    section: str
    title: str
    required: bool
    scope: str | None
    unit: str
    outline: list[OutlineSection]
    cand_files: list[str]
    cand_symbols: list[str]
    facts: list[str]
    generated: list[str]
    purpose: str = ""
    importance: str = "medium"
    aliases: list[str] = field(default_factory=list)
    related: list[str] = field(default_factory=list)
    files: list[str] = field(default_factory=list)
    symbols: list[str] = field(default_factory=list)
    number: int = 0
    issues: list[str] = field(default_factory=list)
    topic_keywords: list[str] = field(default_factory=list)


def slot_key(*parts: str) -> str:
    return "--".join(re.sub(r"[^A-Za-z0-9_-]+", "-", p).strip("-") for p in parts)


def _sec(title, purpose, uses=(), generated=()):
    return OutlineSection(title, purpose, tuple(uses), tuple(generated))


_CONCISE = {
    "overview": [
        _sec("Purpose and Scope", "What the repository is for and what this page covers.", ["doc.existing"]),
        _sec("Repository Layout", "The top-level folders and what each one holds."),
        _sec("Build, Run and Configuration", "How to build, run and configure the repository.", ["config.value"]),
        _sec("Main Flows", "The main user actions, endpoints, jobs and consumers, with links to the flow pages.",
             ["ui.action", "contract.http.provides", "job.scheduled", "messaging.consumer"]),
    ],
    "architecture": [
        _sec("Purpose and Scope", "How the system is divided and how the parts depend on each other."),
        _sec("Components", "The components and how they call each other.", generated=["component_diagram"]),
        _sec("Dependencies", "What each part depends on outside itself.",
             ["contract.http.consumes", "messaging.producer", "messaging.consumer"]),
        _sec("Endpoints", "Endpoints: the HTTP endpoints this repository provides, grouped by resource.",
             ["contract.http.provides"], ["table:http_endpoints"]),
    ],
    "key_flows": [
        _sec("Purpose and Scope", "What the flows cover and how to read them."),
        _sec("Entry Points", "Where each flow starts: UI action, endpoint, job or consumer.",
             ["ui.action", "contract.http.provides", "job.scheduled", "messaging.consumer"]),
        _sec("Main Flows", "The steps each flow runs and what it changes.",
             ["data.effect", "notify.send", "messaging.producer"]),
        _sec("Error Handling", "Guards and messages that stop a flow.", ["rule.guard", "ui.message"]),
    ],
    "component": [
        _sec("Purpose and Scope", "What this component is for and where it sits in the repository."),
        _sec("Responsibilities", "What the component does, as a short list."),
        _sec("Key Files and Symbols", "The files and functions that matter most in this component."),
        _sec("Interfaces and Dependencies", "Interfaces: endpoints, events and calls this component exposes or uses.",
             ["contract.http.provides", "contract.http.consumes", "messaging.producer", "messaging.consumer"]),
    ],
    "topic": [
        _sec("Purpose and Scope", "What the topic is and why it matters."),
        _sec("Details", "How the topic works, with the relevant code."),
        _sec("Related Code", "The files and symbols that implement the topic."),
    ],
}
_COMPREHENSIVE_EXTRA = {
    "overview": [
        _sec("Technology Stack", "The languages, frameworks and services the repository uses."),
        _sec("Where to Start", "The files and pages a new developer should read first."),
    ],
    "architecture": [
        _sec("Data and Persistence", "How data is stored and which tables and entities it uses.",
             ["data.entity", "data.effect", "data.table"]),
        _sec("Cross-cutting Concerns", "Authorization, filtering and configuration that apply across components.",
             ["auth.role", "auth.permission", "auth.filter", "config.value"]),
    ],
    "key_flows": [
        _sec("State Changes", "State transitions and calculations along the flows.",
             ["rule.state_transition", "rule.calculation"]),
    ],
    "component": [
        _sec("Data and State", "How the component stores and changes its data.",
             ["data.entity", "data.effect", "rule.state_transition"]),
        _sec("Error Handling", "Validations and guards that reject bad input or state.",
             ["rule.guard", "rule.validation"]),
    ],
}

OUTLINES: dict[tuple[str, str], list[OutlineSection]] = {}
for _doc, _secs in _CONCISE.items():
    OUTLINES[(_doc, "concise")] = _secs
    OUTLINES[(_doc, "comprehensive")] = _secs + _COMPREHENSIVE_EXTRA.get(_doc, [])
OUTLINES[("other", "concise")] = OUTLINES[("other", "comprehensive")] = _CONCISE["component"]
OUTLINES[("configuration", "comprehensive")] = [
    _sec("Purpose and Scope", "What this page covers: configuration, build and deployment."),
    _sec("Configuration Values", "Every configuration value the code reads, with its default.", ["config.value"]),
    _sec("Build and Deployment", "How the repository is built and deployed."),
    _sec("Environments", "The environments the configuration is set up for."),
]

CORE = {
    "concise": ["overview", "architecture", "key_flows", "glossary"],
    "comprehensive": ["overview", "architecture", "key_flows", "configuration", "glossary"],
}
SECTION_OF = {"overview": "Overview", "architecture": "Architecture", "key_flows": "Flows",
              "configuration": "Operations", "glossary": "Reference", "component": "Components",
              "other": "Components", "topic": "Topics"}
TITLES = {
    "en": {"overview": "Overview", "architecture": "Architecture", "key_flows": "Key Flows",
           "configuration": "Configuration and Deployment", "other": "Other components in {unit}"},
    "vi": {"overview": "Tổng quan", "architecture": "Kiến trúc", "key_flows": "Luồng chính",
           "configuration": "Cấu hình và triển khai", "other": "Các thành phần khác trong {unit}"},
}


def _norm(values: list[float]) -> list[float]:
    lo, hi = min(values), max(values)
    return [0.0 if hi == lo else (v - lo) / (hi - lo) for v in values]


def rank_components(u: Understanding) -> list[str]:
    comps = list(u.components.values())
    if not comps:          # I7: docs-only repo, or every file skipped or a test file
        return []
    locs = _norm([c.loc for c in comps])
    fins = _norm([c.fan_in for c in comps])
    facts = _norm([c.fact_count for c in comps])
    scored = [(-(0.5 * a + 0.3 * b + 0.2 * c), comp.key) for comp, a, b, c in zip(comps, locs, fins, facts)]
    return [key for _, key in sorted(scored)]


def budget(depth: str, n_components: int) -> int:
    if depth == "concise":
        return max(6, min(12, n_components))
    return max(15, min(60, 2 * n_components))


def _in_scope_paths(u: Understanding, scope: str | None) -> set[str] | None:
    if scope is None:
        return None
    keys = set(scope.split(","))
    return {p for p, meta in u.files.items() if meta.component in keys}


def _source_files(u: Understanding, paths: set[str] | None) -> list[str]:
    return [p for p, m in u.files.items()
            if m.kind in SOURCE_KINDS and not m.is_test and not m.skipped and (paths is None or p in paths)]


def _fill_candidates(u: Understanding, slot: Slot, scope: str | None, fanin: dict[str, int]) -> None:
    paths = _in_scope_paths(u, scope)
    uses = {k for sec in slot.outline for k in sec.uses}
    facts = [f for f in u.facts if f.kind in uses and (paths is None or f.path in paths)]
    slot.facts = [f.id for f in facts]
    slot.generated = list(dict.fromkeys(g for sec in slot.outline for g in sec.generated))

    slot_paths = {f.path for f in facts}
    slot_fns = {f.fn for f in facts if f.fn}
    fns_by_path: dict[str, list[str]] = {}
    for fn in u.functions.values():
        fns_by_path.setdefault(fn.path, []).append(fn.id)

    def file_key(p: str):
        fsum = sum(fanin.get(fid, 0) for fid in fns_by_path.get(p, []))
        return (p not in slot_paths, -fsum, -u.files[p].lines, p)

    slot.cand_files = sorted(_source_files(u, paths), key=file_key)[:40]
    in_cand = set(slot.cand_files)
    fn_ids = [fn.id for fn in u.functions.values() if fn.path in in_cand]
    fn_ids.sort(key=lambda fid: (fid not in slot_fns, -fanin.get(fid, 0), fid))
    slot.cand_symbols = fn_ids[:60]


def _core_slot(doc: str, depth: str) -> Slot:
    return Slot(key=doc, doc_type=doc, section=SECTION_OF[doc], title=TITLES["en"][doc], required=True,
                scope=None, unit="", outline=OUTLINES.get((doc, depth), []),
                cand_files=[], cand_symbols=[], facts=[], generated=[])


def build_frame(u: Understanding, depth: str) -> list[Slot]:
    core = [d for d in CORE[depth] if d != "key_flows" or u.entries]
    ranked = rank_components(u)
    k = max(1, budget(depth, len(u.components)) - len(core))
    chosen, rest = ranked[:k], ranked[k:]
    fanin = fan_in(u.edges)

    ranked_slots: list[tuple[int, Slot]] = []
    for doc in core:
        if doc != "glossary":  # budget-only: the glossary page is out of scope (PC-15)
            ranked_slots.append((0, _core_slot(doc, depth)))
    for i, key in enumerate(chosen):
        comp = u.components[key]
        ranked_slots.append((i, Slot(
            key=slot_key("component", key), doc_type="component", section="Components",
            title=component_dir(comp.files, key),
            required=False, scope=key, unit=comp.unit, outline=OUTLINES[("component", depth)],
            cand_files=[], cand_symbols=[], facts=[], generated=[])))

    if depth == "comprehensive":
        groups: dict[tuple[str, str], list[str]] = {}
        for key in rest:  # rank order is kept inside each group
            comp = u.components[key]
            parent = key.rsplit("/", 1)[0] if "/" in key else key
            groups.setdefault((comp.unit, parent), []).append(key)
        for g, ((unit, parent), keys) in enumerate(groups.items()):
            ranked_slots.append((len(ranked) + g, Slot(
                key=slot_key("other", unit, parent), doc_type="other", section="Components",
                title=TITLES["en"]["other"].format(unit=unit), required=False, scope=",".join(keys),
                unit=unit, outline=OUTLINES[("other", depth)],
                cand_files=[], cand_symbols=[], facts=[], generated=[])))

    for _, slot in ranked_slots:
        _fill_candidates(u, slot, slot.scope, fanin)
    ranked_slots.sort(key=lambda rs: (SECTIONS.index(rs[1].section), not rs[1].required, rs[0]))
    return [s for _, s in ranked_slots]
