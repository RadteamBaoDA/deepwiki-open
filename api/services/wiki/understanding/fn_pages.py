"""Functional pages (FA section 5, FA-PRF-02..07, PC-24, PC-30, PC-31): page builders, evidence rule, leak check.

LLM-written parts receive numbered records [E1]... and every sentence must cite one of them; code turns the refs
into the records' evidence citations and drops sentences without a valid ref. Everything else is built by code from
records that carry their fact labels.
"""
import re
from collections.abc import Awaitable, Callable
from dataclasses import dataclass, field, replace
from functools import partial
from pathlib import Path
from typing import Any

from api.services.wiki.content import RepoUrlContext, _citation_link
from api.services.wiki.prompts import language_name
from api.services.wiki.understanding.branches import sent_values
from api.services.wiki.understanding.files import Snapshot
from api.services.wiki.understanding.fn_diagrams import (
    data_model,
    feature_map,
    screen_navigation,
    system_overview,
    use_case_flow,
)
from api.services.wiki.understanding.fn_matrix import PermissionMatrix, Scenario, related_tests
from api.services.wiki.understanding.fn_mock import build_mock, mock_table, render_html
from api.services.wiki.understanding.fn_phrase import field_label, _mentions, _tpl, _vocab, conditional_effect_text, then_clause, trigger_label, trigger_text
from api.services.wiki.understanding.fn_rules import Rule, StateMachine, render_state_diagram, state_dependent_rules
from api.services.wiki.understanding.fn_usecases import UseCase, _route_component, nav_target
from api.services.wiki.understanding.labels import screen_name, text_for_key, top_business_label
from api.services.wiki.understanding.llm import Run
from api.services.wiki.understanding.model import Brief, Capability, Understanding, Unknown, label
from api.services.wiki.understanding.textutil import ai_unsupported, cut_label, ident_words, join_and, placeholders_in_words, route_paths_in_code
from api.services.wiki.understanding.validate import PATH, check, parse_citations, remove_bad

FN_SECTIONS = ["System", "Features", "Use Cases", "Business Rules", "Lifecycles", "Test Scenarios", "Open Questions"]
LLM_PAGE_PROMPT = (
    "SYSTEM You write {what} for business readers in {language}. Use only the numbered records. "
    "End every sentence with at least one reference like [E1]. No code identifiers, file paths or framework names.\n"
    "USER <digest>{digest}</digest>\n<records>\n{records}\n</records>"
)
REPAIR_PROMPT = (
    "SYSTEM Rewrite the section without code identifiers, file paths or framework names. Use the business words "
    "of the section. Keep every citation [path:a-b]() and the heading. Output the section only.\n"
    "USER <section>\n{section}\n</section>"
)
# R-6: a citation path may hold parentheses and brackets (`app/(workspace)/[id]/page.tsx`); validate.PATH does not
_CITE_PATH = r"(?:[^\[\]\s:()]|[()]|\[[^\[\]\s]*\])+"
_CITE = re.compile(r"\[(" + _CITE_PATH + r")(?::(\d+)(?:-(\d+))?)?\]\(\)")
_REF = re.compile(r"\s*\[E(\d+)\]")
_NOTE = re.compile(r"\s*\[[A-Z]{1,2}\d+\]")  # brief refs such as [C1], removed from brief text
# R-6: the citation pattern is the first alternative, so a citation is never a leak whatever its path holds
_MOCK = r'<div style="max-width:560px[^\n]*'   # T1: a mock screen is one line of HTML built by code
_SKIP = re.compile(_CITE.pattern + r"|```.*?```|" + _MOCK + r"|`[^`\n]*`|\[[^\[\]\n]*\]\([^()\n]*\)", re.S)
_IDENT = re.compile(r"[A-Za-z_][\w.]*\w")
_LABEL = re.compile(r".+:\d+(?:-\d+)?")


@dataclass
class FnPage:
    key: str
    title: str
    section: str
    md: str
    files: list[str]
    importance: str
    issues: list[str]
    # ponytail: counters set by fix_leaks only ({"fixed", "replaced"}); the engine sums them for the report.
    stats: dict[str, int] = field(default_factory=dict)


@dataclass
class Shell:
    key: str
    title: str
    section: str
    importance: str
    build: Callable[[], Awaitable[str]]


def cites(labels: list[str], limit: int = 2) -> str:
    """Citation groups for running text (F1): the first `limit` distinct labels; `limit=0` keeps all."""
    out = list(dict.fromkeys(labels))
    if limit:
        out = out[:limit]
    return " ".join(f"[{lb}]()" for lb in out)


_CODE_SPAN = re.compile(r"(`+)(.+?)(?<!`)\1(?!`)")   # a code span as CommonMark pairs its backtick runs


def cell(text: Any) -> str:
    """Repo text in Markdown (M-18): `<`, `>` and `|` escaped, line breaks become spaces.
    X10/3: inside a code span `<` and `>` are literal, so only `|` (not yet escaped) is escaped there."""
    t, pos, out = str(text or ""), 0, []
    for m in _CODE_SPAN.finditer(t):
        out.append(t[pos:m.start()].replace("<", "&lt;").replace(">", "&gt;").replace("|", "\\|"))
        out.append(re.sub(r"(?<!\\)\|", "\\\\|", m.group(0)))
        pos = m.end()
    out.append(t[pos:].replace("<", "&lt;").replace(">", "&gt;").replace("|", "\\|"))
    return " ".join("".join(out).split())


def codespan(text: Any) -> str:
    """Inline code span for repo text: no backticks, no line breaks, `|` escaped for table cells."""
    t = " ".join(str(text or "").replace("`", "'").replace("|", "\\|").split())
    return f"`{t}`"


def no_html(text: str) -> str:
    """Model text can carry repository text, and the pages are rendered with raw HTML enabled: no tag may start."""
    return text.replace("<", "&lt;")


def _clean(text: str) -> str:
    return _NOTE.sub("", text or "").strip()


def _first_sentence(text: str) -> str:
    parts = re.split(r"(?<=[.!?])\s", _clean(text))
    return parts[0] if parts and parts[0] else ""


def page_files(md: str) -> list[str]:
    return list(dict.fromkeys(m.group(1) for m in _CITE.finditer(md)))


# ---------- evidence rule (PC-30) ----------

_BAD_ID = re.compile(r"\b(?:BR|UC)-[A-Z0-9]+-\d+\b")
_REF_AFTER = re.compile(r"([.!?])\s*((?:\[E\d+\]\s*)+)")


def _foreign(sentence: str, pool: str, vocab: tuple[set[str], set[str]]) -> bool:
    """FA-PRF-05.4: the sentence names a known role, state, rule id or use case id that no record of the call has."""
    names = {*vocab[0], *vocab[1]}
    if any(_mentions(sentence, n) and not _mentions(pool, n) for n in names):
        return True
    return any(i not in pool for i in _BAD_ID.findall(sentence))


_LIST_ITEM = re.compile(r"\s*(?:[-*+]|\d+[.)])\s+")


async def llm_part(run: Run, what: str, digest: str, records: list[tuple[str, list[str]]],
                   language: str, vocab: tuple[set[str], set[str]] | None = None) -> tuple[str, int]:
    """One model paragraph from numbered records. Returns (paragraph, removed sentences)."""
    if not records:
        return "", 0
    listing = "\n".join(f"[E{i}] {text}" for i, (text, _) in enumerate(records, 1))
    answer = await run.call(LLM_PAGE_PROMPT.format(what=what, language=language_name(language), digest=digest,
                                                   records=listing), step="fn.page")
    sentences: list[tuple[str, str, bool]] = []  # (sentence, its citation group, starts a list item)
    removed = 0
    pool = " ".join(text for text, _ in records)
    for line in answer.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        line = _REF_AFTER.sub(lambda m: f" {m.group(2).strip()}{m.group(1)} ", line)  # I-10: "Text. [E1]" -> "Text [E1]."
        item = bool(_LIST_ITEM.match(line))
        for sent in re.split(r"(?<=[.!?])\s+", line.strip()):
            core = re.sub(r"\s*\[E\d+\]", "", sent).strip()
            if not core:
                continue
            refs = [int(n) for n in re.findall(r"\[E(\d+)\]", sent)]
            valid = list(dict.fromkeys(n for n in refs if 1 <= n <= len(records)))
            if not valid or ai_unsupported(core, pool) or (vocab is not None and _foreign(core, pool, vocab)):   # X12-3
                removed += 1
                continue
            labels = [lb for n in valid for lb in records[n - 1][1]]
            sentences.append((no_html(core), cites(labels), item))
            item = False
    # F3: a run of sentences with the same citation group is cited once, at its end
    out = ""
    for i, (core, group, item) in enumerate(sentences):
        nxt = sentences[i + 1][1] if i + 1 < len(sentences) else None
        out += ("\n" if item and out else (" " if out else "")) + (core if group == nxt else f"{core} {group}")   # N: a bullet keeps its line
    return out, removed


# ---------- leak check (FA-PRF-06) ----------

def _plain_spans(md: str) -> list[tuple[int, int]]:
    """Spans outside fenced code, inline code and links or citations."""
    spans: list[tuple[int, int]] = []
    pos = 0
    for m in _SKIP.finditer(md):
        if m.start() > pos:
            spans.append((pos, m.start()))
        pos = m.end()
    if pos < len(md):
        spans.append((pos, len(md)))
    return spans


def polish(md: str) -> str:
    """X4/2b, 2h: in running text (not code, citations, links or the mock): placeholders `{x}` become `(x)`, `.;` becomes `;`."""
    out, pos = [], 0
    for a, b in _plain_spans(md):   # X5/7: a route path goes into a code span first, so the placeholder pass leaves it alone
        out += [md[pos:a], route_paths_in_code(md[a:b])]
        pos = b
    md = "".join(out) + md[pos:]
    out, pos = [], 0
    for a, b in _plain_spans(md):
        out += [md[pos:a], re.sub(r"\.;", ";", placeholders_in_words(md[a:b]))]
        pos = b
    return "".join(out) + md[pos:]


def _polished(build: Callable[[], Awaitable[str]]) -> Callable[[], Awaitable[str]]:
    async def run() -> str:
        return polish(await build())
    return run


def _sig(text: str) -> tuple[str, ...]:
    return tuple(ident_words(text))


def _leak_index(u: Understanding) -> tuple[set[tuple[str, ...]], dict[tuple[str, ...], list[str]]]:
    """Word signatures (>= 2 words) of function names, qualified names, class names and entities, and the
    node ids whose business label replaces a leaking token."""
    sigs: set[tuple[str, ...]] = set()
    nodes: dict[tuple[str, ...], list[str]] = {}

    def put(text: str, node: str | None) -> None:
        sig = _sig(text)
        if len(sig) < 2:
            return
        sigs.add(sig)
        if node:
            nodes.setdefault(sig, []).append(node)

    for fn in u.functions.values():
        put(fn.name, fn.id)
        put(fn.qualified, fn.id)
        if "." in fn.qualified:
            put(fn.qualified.rsplit(".", 1)[0], None)
    for ent in u.facts_of("data.entity"):
        put(ent.key, ent.id)
    return sigs, nodes


def _identifier_shaped(tok: str) -> bool:
    return "_" in tok or "." in tok or re.search(r"[a-z][A-Z]", tok) is not None


def _leak_matches(md: str, u: Understanding, snap: Snapshot) -> list[tuple[int, int, str]]:
    sigs, _ = _leak_index(u)
    paths = sorted(snap, key=len, reverse=True)
    pattern = re.compile("|".join([*(re.escape(p) for p in paths), _IDENT.pattern]))
    out: list[tuple[int, int, str]] = []
    for a, b in _plain_spans(md):
        for m in pattern.finditer(md[a:b]):
            tok = m.group(0)
            if tok in snap or (_identifier_shaped(tok) and _sig(tok) in sigs):
                out.append((a + m.start(), a + m.end(), tok))
    return out


def find_leaks(md: str, u: Understanding, snap: Snapshot) -> list[str]:
    body = md.split("## Traceability", 1)[0]
    return [tok for _, _, tok in _leak_matches(body, u, snap)]


def _replacement(tok: str, u: Understanding, nodes: dict[tuple[str, ...], list[str]]) -> str:
    for node in nodes.get(_sig(tok), []):
        top = top_business_label(u.labels.get(node, []))
        if top is not None:
            return top.text
    return " ".join(_sig(tok))


# Sections whose text is written by the model; every other section is built by code or locked (FA-UC-07) and
# its leaked tokens are replaced directly, never sent to the repair call.
_REPAIRABLE = ("Purpose and Scope", "What It Is For", "States")
_ITEM = re.compile(r"(?m)^\s*(?:\d+\.|[-*])\s")


def _shape(text: str) -> tuple[list[tuple], int, list[str]]:
    cites_ = [(c.path, c.a, c.b) for c in parse_citations(text)]
    return cites_, len(_ITEM.findall(text)), re.findall(r"(?m)^#+ .*$", text)


def _repairable(sec: str) -> bool:
    head = sec.lstrip().split(chr(10), 1)[0]
    return head.startswith("## ") and head[3:].strip() in _REPAIRABLE and not re.search(r"(?m)^\s*\|", sec)


def _sentences(text: str) -> list[str]:
    """Sentences of the body lines (headings skipped, list markers dropped). A citation written after the full stop
    belongs to the sentence before it (PC-30: `Text. [path:a-b]()`)."""
    out: list[str] = []
    for line in text.splitlines():
        s = re.sub(r"^(?:\d+\.|[-*])\s+", "", line.strip())
        if not s or s.startswith("#") or s.startswith(COVERAGE_LINE):
            continue
        for piece in re.split(r"(?<=[.!?])\s+", s):
            if out and not _CITE.sub("", piece).strip():
                out[-1] += " " + piece
            else:
                out.append(piece)
    return out


def cut_sentences(text: str, n: int) -> str:
    """V3: the first `n` sentences of a paragraph, citations kept. A split needs white space after the full stop, so
    it never falls inside `[path:1-2]()` or `1.5`; a citation written after the stop stays with its sentence."""
    out: list[str] = []
    for piece in re.split(r"(?<=[.!?])\s+", " ".join((text or "").split())):
        while out and (lead := re.match(r"(?:" + _CITE.pattern + r"\s*)+", piece)):   # citations after the stop
            out[-1] += " " + lead.group().strip()
            piece = piece[lead.end():]
        if len(out) >= n and piece.strip():
            break
        if piece.strip():
            out.append(piece)
    return " ".join(out)


def _all_cited(text: str) -> bool:
    """R-1: every sentence of a repaired section carries a citation. Within one paragraph (line) a sentence without
    its own citation is accepted when a later sentence of that paragraph carries one (F3)."""
    for line in text.splitlines():
        cited_later = False
        for sent in reversed(_sentences(line)):
            if _CITE.search(sent):
                cited_later = True
            elif not cited_later and _CITE.sub("", sent).strip():
                return False
    return True


async def fix_leaks(run: Run, page: FnPage, u: Understanding, snap: Snapshot) -> FnPage:
    """Sections with leaks: free-text sections get one repair call, accepted only when citations, list items and
    headings are unchanged and every sentence is cited (R-1); leaks still left (and all leaks of built or locked
    sections) are replaced by the top business label."""
    head, sep, trace = page.md.partition("## Traceability")
    _, nodes = _leak_index(u)
    fixed = replaced = 0
    parts: list[str] = []
    for sec in re.split(r"(?m)^(?=## )", head):
        found = _leak_matches(sec, u, snap)
        if not found:
            parts.append(sec)
            continue
        if _repairable(sec):
            repaired = no_html((await run.call(REPAIR_PROMPT.format(section=sec), step="repair")).strip())
            if (repaired and len(_leak_matches(repaired, u, snap)) <= len(found)
                    and _shape(repaired) == _shape(sec) and _all_cited(repaired)):
                sec = repaired + sec[len(sec.rstrip()):] if sec.endswith(chr(10)) else repaired
        left = _leak_matches(sec, u, snap)
        fixed += len(found) - len(left)
        replaced += len(left)
        for s, e, tok in reversed(left):
            sec = sec[:s] + no_html(_replacement(tok, u, nodes)) + sec[e:]   # label text comes from the repository
        parts.append(sec)
    return replace(page, md="".join(parts) + sep + trace, stats={"fixed": fixed, "replaced": replaced})


# ---------- citations (PC-24) ----------

def check_citations(md: str, u: Understanding, snap: Snapshot) -> str:
    """Removes citations whose file or line range does not exist, or that overlap no fact of that file."""
    cites_ = parse_citations(md)
    if not cites_:
        return md
    paths = {c.path for c in cites_}
    allowed = {f.label for f in u.facts if f.path in paths}
    return remove_bad(md, cites_, [check(c, snap, allowed) for c in cites_])


def render_citations(md: str, url_ctx: RepoUrlContext) -> str:
    """`[path:a-b]()` -> the developer wiki's link (content._citation_link, R-5); unresolvable citations stay as they are."""
    def repl(m: re.Match) -> str:
        link = _citation_link(m.group(1), m.group(2), m.group(3), url_ctx)
        return _short_label(link) if link is not None else m.group(0)
    return _CITE.sub(repl, md)


def _short_label(link: str) -> str:
    """F2: `[core/auth/routes.py:1-2](url)` -> `[auth/routes.py:1-2](url)`; only the visible label is shortened."""
    label, _, target = link.partition("](")
    m = re.match(r"(.*?)((?::\d+(?:-\d+)?)?)$", label[1:])
    path, tail = (m.group(1), m.group(2)) if m else (label[1:], "")
    return f"[{'/'.join(path.split('/')[-2:])}{tail}]({target}"


# ---------- page builders ----------

COVERAGE_LINE = "> Coverage: the analysed code path for this use case is incomplete."
INCOMPLETE_NOTE = "flow may be incomplete"   # note set by fn_usecases when an entry's reach was truncated
MAX_MOCKS = 4   # T1: mock screens per feature page
_POSTCONDITION_STEPS = ("write", "transition", "notify", "publish")


class PageBuilder:
    def __init__(self, run: Run, u: Understanding, brief: Brief, *, caps: list[Capability], rules: list[Rule],
                 ucs: list[UseCase], machines: list[StateMachine], matrix: PermissionMatrix,
                 scenarios: dict[str, list[Scenario]], phrased: dict[str, dict[str, str]],
                 titles: dict[str, str], goals: dict[str, str], unknowns: list[Unknown],
                 standalone: set[str], language: str):
        self.run, self.u, self.brief, self.lang = run, u, brief, language
        self.caps, self.rules, self.ucs, self.machines = caps, rules, ucs, machines
        self.matrix, self.scen, self.phrased = matrix, scenarios, phrased
        self.titles, self.goals, self.unknowns = titles, goals, unknowns
        self.standalone = standalone
        self.removed = 0
        self.word = "Screens" if u.facts_of("ui.screen") else "Interfaces"
        self.word1 = self.word[:-1]
        self.idx: dict[str, Any] = {}
        for f in u.facts:
            self.idx.setdefault(f.id, f)
        self.entries = {e.id: e for e in u.entries}
        self.uc_by_id = {uc.id: uc for uc in ucs}
        self.rule_by_id = {r.id: r for r in rules}
        self.cap_by_code = {c.code: c for c in caps}
        self.uc_by_cap: dict[str, list[UseCase]] = {}
        for uc in ucs:
            self.uc_by_cap.setdefault(uc.cap, []).append(uc)
        self.rules_by_cap: dict[str, list[Rule]] = {}
        for r in rules:
            self.rules_by_cap.setdefault(r.cap, []).append(r)
        self.uc_ev = {uc.id: self.labels_of(uc.entries) for uc in ucs}
        self.route_of: dict[str, str] = {}
        for r in u.facts_of("ui.route"):
            if r.attrs.get("component"):
                self.route_of.setdefault(str(r.attrs["component"]), r.key)
        self.tests = {f.key: f for f in u.facts_of("test.case")}
        self.ent_names = {e.name: (e.business_name or e.name) for e in brief.entities}
        self.actor_name = {a.id: a.name for a in brief.actors}
        self.vocab = _vocab(brief, u)

    async def _part(self, what: str, recs: list[tuple[str, list[str]]]) -> str:
        text, removed = await llm_part(self.run, what, self.brief.digest, recs, self.lang, self.vocab)
        self.removed += removed
        return text

    # helpers
    def actor(self, actor_id: str) -> str:
        """Actor id (`cap.actors`) -> display name; the id itself when the actor has no name."""
        return self.actor_name.get(actor_id) or actor_id

    def titled(self, ucs: list[UseCase]) -> list[UseCase]:
        """Use cases with a title that is not just their id (the rule for every use-case title in running text)."""
        return [uc for uc in ucs if self.uc_title(uc) and self.uc_title(uc) != uc.id]

    def labels_of(self, ids: list[str]) -> list[str]:
        out: list[str] = []
        for i in ids:
            f = self.idx.get(i)
            if f is None and i in self.entries:
                f = self.idx.get(self.entries[i].fact)
            if f is not None:
                out.append(f.label)
            elif _LABEL.fullmatch(i):
                out.append(i)
        return list(dict.fromkeys(out))

    def cap_labels(self, cap: Capability) -> list[str]:
        return self.labels_of(cap.evidence) or self.labels_of(cap.entries)

    def uc_title(self, uc: UseCase) -> str:
        return self.titles.get(uc.id) or uc.title or uc.id

    def entity_name(self, name: str) -> str:
        bare = name.split(":", 1)[-1]
        return self.ent_names.get(bare, bare)

    @staticmethod
    def diagram_entity(name: str) -> str:
        """U3: diagrams name an entity by its entity name; the Brief's `business_name` can be a description sentence."""
        return name.split(":", 1)[-1]

    def screen_label(self, key: str) -> str:
        return key[4:] if key.startswith("ext:") else screen_name(self.u, key)   # M-a: an external path is its own label

    def feature_key(self, cap: Capability) -> str:
        return f"fn-feature--{cap.id}"

    def shells(self) -> list[Shell]:
        out = [Shell("fn-overview", "System Overview", "System", "high", self.overview)]
        for cap in self.caps:
            name = cap.name or cap.code
            out.append(Shell(self.feature_key(cap), name, "Features", "high", partial(self.feature, cap)))
            if self.rules_by_cap.get(cap.code):
                out.append(Shell(f"fn-rules--{cap.id}", f"Business Rules: {name}", "Business Rules", "medium",
                                 partial(self.rules_page, cap)))
            if any(self.scen.get(uc.id) for uc in self.uc_by_cap.get(cap.code, [])):
                out.append(Shell(f"fn-tests--{cap.id}", f"Test Scenarios: {name}", "Test Scenarios", "medium",
                                 partial(self.tests_page, cap)))
        for uc in self.ucs:
            if uc.id in self.standalone:
                out.append(Shell(f"fn-uc--{uc.id}", f"{uc.id}: {self.uc_title(uc)}", "Use Cases", "medium",
                                 partial(self.use_case_page, uc)))
        per_entity: dict[str, int] = {}
        for sm in self.machines:
            per_entity[sm.entity] = per_entity.get(sm.entity, 0) + 1
        for sm in self.machines:
            many = per_entity[sm.entity] > 1
            key = f"fn-lifecycle--{sm.entity}-{sm.field}" if many else f"fn-lifecycle--{sm.entity}"
            title = f"Lifecycle: {self.entity_name(sm.entity)}" + (f" ({sm.field})" if many else "")
            out.append(Shell(key, title, "Lifecycles", "medium", partial(self.lifecycle_page, sm)))
        out.append(Shell("fn-open-questions", "Open Questions", "Open Questions", "medium", self.open_questions_page))
        out.sort(key=lambda s: FN_SECTIONS.index(s.section))  # stable: pages keep their order inside a section
        return [replace(s, title=placeholders_in_words(route_paths_in_code(s.title)), build=_polished(s.build)) for s in out]

    # overview
    async def overview(self) -> str:
        recs: list[tuple[str, list[str]]] = []
        if _clean(self.brief.purpose.text):
            recs.append((_clean(self.brief.purpose.text), self.labels_of(self.brief.purpose.evidence)))
        for cap in self.caps:
            text = f"{cap.name or cap.code}: {_clean(cap.description)}"
            titles = [self.uc_title(uc) for uc in self.titled(self.uc_by_cap.get(cap.code, []))][:6]
            if titles:
                text += " Use cases: " + "; ".join(titles)
            recs.append((text, self.cap_labels(cap)))
        recs = [(t, lb) for t, lb in recs if lb and t.strip(" :")]
        text = cut_sentences(await self._part("the purpose and scope of the system", recs), 3)   # V3
        lines = ["## Purpose and Scope", "", text, ""]
        diagram = system_overview(self.overview_caps(), self.overview_externals())   # T2.6
        if diagram:
            lines += [diagram, "", cites([lb for c in self.caps[:2] for lb in self.cap_labels(c)]), ""]
        lines += ["## Features", "", "| Capability | What it does | Use cases | Page |", "|---|---|---|---|"]
        for cap in self.caps:
            ids = [uc.id for uc in self.uc_by_cap.get(cap.code, [])]
            ucs = (", ".join(ids[:6]) + (f" +{len(ids) - 6}" if len(ids) > 6 else "")) or "—"
            desc = cell(_first_sentence(cap.description))
            lines.append(f"| {cell(cap.name or cap.code)} | {desc} {cites(self.cap_labels(cap))} | {ucs} "
                         f"| [Open]({self.feature_key(cap)}) |")
        if self.matrix.roles:   # K5: no sentence about roles that were not found
            lines += ["", "## Roles and Permissions", ""]
            ucs_ids = list(self.matrix.use_cases)
            lines += ["| " + " | ".join(["Role", *ucs_ids]) + " |", "|" + "---|" * (len(ucs_ids) + 1)]
            for role in self.matrix.roles:
                row = [f"{cell(role)} {cites(self.role_labels(role))}".strip()]
                for uc_id in ucs_ids:
                    if [role, uc_id] in self.matrix.ui_only:
                        row.append("UI only")
                    elif [role, uc_id] in self.matrix.allowed:
                        row.append("allowed")
                    else:
                        row.append("—")
                lines.append("| " + " | ".join(row) + " |")
        lines += ["", "## Traceability", "", "| Item | Code |", "|---|---|"]
        for cap in self.caps:
            handlers = list(dict.fromkeys(codespan(uc.handler) for uc in self.uc_by_cap.get(cap.code, []) if uc.handler))
            lines.append(f"| {cell(cap.name or cap.code)} | {', '.join(handlers) or '—'} "
                         f"{cites(self.cap_labels(cap), limit=0)} |")
        return "\n".join(lines) + "\n"

    def overview_caps(self) -> list[tuple[str, str, list[str], list[str]]]:
        """(key, label, actors, external keys) of the capabilities for the context map."""
        out = []
        for cap in self.caps:
            topics = {str(st.slots.get(k) or "") for uc in self.uc_by_cap.get(cap.code, []) for st in uc.steps
                      for k in ("topic", "channel") if st.type in ("publish", "notify")}
            ext = [e.id for e in self.brief.external_systems
                   if e.name in topics or any(c in topics or c.rsplit(".", 1)[-1] in topics for c in e.contracts)]
            out.append((cap.code, cap.name or cap.code, self.cap_actor_names(cap), ext))
        return out

    def overview_externals(self) -> list[tuple[str, str]]:
        return [(e.id, e.name) for e in self.brief.external_systems]

    def role_labels(self, role: str) -> list[str]:
        ids = [f.id for f in self.u.facts_of("auth.role") if f.key == role]
        ids += [f.id for f in self.u.facts_of("auth.permission") if f.attrs.get("subject") == role]
        return self.labels_of(ids)

    # feature
    def uc_link(self, uc_id: str) -> str:
        return f"[{uc_id}](fn-uc--{uc_id})" if uc_id in self.standalone else uc_id

    def rule_links(self, ids: str) -> str:
        """Rule ids written `BR-A-1, BR-A-2` as links to their rules page."""
        out = []
        for rid in [x.strip() for x in str(ids or "").split(",") if x.strip()]:
            rule = self.rule_by_id.get(rid)
            cap = self.cap_by_code.get(rule.cap) if rule is not None else None
            out.append(f"[{rid}](fn-rules--{cap.id})" if cap is not None and self.rules_by_cap.get(cap.code) else rid)
        return ", ".join(out) or "—"

    _LIMITS = {"max_length": "at most {v} {unit}", "min_length": "at least {v} {unit}", "max": "at most {v}",
               "min": "at least {v}", "range": "between {v}"}

    def field_limits(self, cap: Capability, ucs: list[UseCase]) -> list[str]:
        """H-h3: a table by code of the limits of the fields of the feature's use cases: Field | Limit | Rule. The limit is
        the value of the rule per layer (one text when the layers agree); at most 20 rows, the rest in the rules page."""
        seen: set[str] = set()
        rows: list[tuple[str, str, str, list[str]]] = []
        for rid in dict.fromkeys(i for uc in ucs for i in uc.rules):
            r = self.rule_by_id.get(rid)
            if r is None or r.cls != "validation" or r.constraint not in self._LIMITS or not r.values or rid in seen:
                continue
            seen.add(rid)
            unit = "items" if r.collection else "characters"
            if all(str(v) == "1" for v in r.values.values()):
                unit = unit[:-1]   # "at least 1 character"
            texts: dict[str, list[str]] = {}
            for layer, v in r.values.items():
                val = " and ".join(str(x) for x in v) if isinstance(v, (list, tuple)) else str(v)
                texts.setdefault(self._LIMITS[r.constraint or ""].format(v=val, unit=unit), []).append(layer)
            limit = next(iter(texts)) if len(texts) == 1 else "; ".join(f"{', '.join(ls)}: {t}" for t, ls in texts.items())
            raw = next((str(f.attrs["target"]) for fid in r.facts if (f := self.u.fact(fid)) is not None and f.attrs.get("target")),
                       str(r.target or ""))   # X4/2c: the written name (`expected_revision`), not the flattened target (`expectedrevision`)
            field = field_label(self.u, raw.split(".")[-1], r.facts) or raw
            if " " not in field:
                field = " ".join(ident_words(field)) or field   # a raw field name is worded: `expectedRevision` -> `expected Revision`
            if any(x[0].lower() == field.lower() and x[1] == limit for x in rows):   # X4/3: one row per (field, limit)
                continue
            rows.append((field, limit, rid, self.labels_of(r.facts)))
        if not rows:
            return []
        rows.sort(key=lambda x: (x[0].lower(), x[2]))
        out = ["## Field Limits", "", "| Field | Limit | Rule |", "|---|---|---|"]
        out += [f"| {cell(f)} | {cell(lim)} | {self.rule_links(rid)} {cites(lb, limit=2)} |" for f, lim, rid, lb in rows[:20]]
        if len(rows) > 20:
            out += ["", f"{len(rows) - 20} more limits are listed in [Business Rules: {cell(cap.name or cap.code)}](fn-rules--{cap.id})."]
        return out + [""]

    def cap_actor_names(self, cap: Capability) -> list[str]:
        """Actors of a capability: its own, else those of its use cases (the brief often names none)."""
        names = [self.actor(a) for a in cap.actors]
        return names or list(dict.fromkeys(x for uc in self.uc_by_cap.get(cap.code, []) for x in uc.actors))

    def nav_edges(self, cap: Capability) -> list[tuple[str, str, str]]:
        from api.services.wiki.understanding.fn_mock import screen_files
        files = {k: screen_files(self.u, k) for k in cap.screens}
        label_of: dict[str, str] = {}
        for a in self.u.facts_of("ui.action"):
            hit = text_for_key(self.u, str(a.attrs.get("label_key")), self.lang, a.path) if a.attrs.get("label_key") else None
            if hit and a.fn:
                label_of.setdefault(a.fn, str(hit[0]))
        out: list[tuple[str, str, str]] = []
        own = {s.path: s.key for s in self.u.facts_of("ui.screen")}   # M-a: a link in a screen's own file leaves that screen
        for f in self.u.facts_of("ui.navigation"):
            src = f.attrs.get("screen") or next((k for k, fs in files.items() if f.path in fs), None) or own.get(f.path)
            dst = nav_target(self.u, str(f.attrs.get("to", "")))
            if src and dst and src != dst and (src in cap.screens or dst in cap.screens):
                edge = (str(src), str(dst), label_of.get(f.fn or "", ""))
                if edge not in out:
                    out.append(edge)
        return out

    def data_diagram(self, cap: Capability) -> str:
        ents = []
        for ent in cap.entities:
            fact = self.idx.get(ent)
            if fact is not None and isinstance(fact.attrs.get("fields"), list):
                bare = ent.split(":", 1)[-1]
                if any(x[0] == bare for x in ents):   # X4/3: one node per entity
                    continue
                ents.append((bare, self.diagram_entity(ent), fact.attrs["fields"]))
        status: dict[str, set[str]] = {}
        for sm in self.machines:
            status.setdefault(sm.entity, set()).add(sm.field)
        for bare, _, fields in ents:
            status.setdefault(bare, set()).update(f["name"] for f in fields
                                                  if isinstance(f, dict) and f.get("name") in ("status", "state"))
        return data_model(ents, status)

    async def feature(self, cap: Capability) -> str:
        ucs = self.uc_by_cap.get(cap.code, [])
        name = cap.name or cap.code
        recs = [(_clean(cap.description), self.cap_labels(cap))] if _clean(cap.description) else []
        # F4: use cases and rules are the records the code already computed (not only the description)
        recs += [(f'Use case "{self.uc_title(uc)}": {self.goals.get(uc.id, "")}'
                  if self.goals.get(uc.id, "") else f'Use case "{self.uc_title(uc)}"', self.uc_ev[uc.id])
                 for uc in self.titled(ucs)[:12]]
        recs += [(r.statement, self.labels_of(r.facts))
                 for r in self.rules_by_cap.get(cap.code, []) if r.statement and not r.unworded][:8]
        text = cut_sentences(await self._part(f"what the feature {name} is for", [r for r in recs if r[1]]), 2)   # V3
        lines = ["## What It Is For", "", text, ""]
        fmap, left = feature_map(ucs, title=self.uc_title, entity_name=self.diagram_entity,
                                 screen_label=self.screen_label, language=self.lang)
        if fmap:   # T2.3: one diagram instead of the actor and use case sentences
            ev = [lb for uc in ucs[:2] for lb in self.uc_ev[uc.id]] or self.cap_labels(cap)
            lines += [fmap, "", cites(ev), ""]
            if left:
                lines += [f"> {left} more use cases are listed in the table below.", ""]
        actors = self.cap_actor_names(cap)   # U2: the actors of the use cases when the capability names none
        if actors:   # K5: a section with no item is not printed; T2.3: one line per actor, no use cases
            items = [f"- {cell(a)}" for a in actors]
            if not cap.actors:   # taken from the use cases: cite them on the last item
                items[-1] += " " + cites([lb for uc in ucs[:3] for lb in self.uc_ev[uc.id]][:3])
            lines += ["## Who Uses It", ""] + items + [""]
        short = {uc.id: (cut_label(_first_sentence(g) or g, 100) if g else self.uc_title(uc))   # X4/4: never an empty Goal cell
                 for uc in ucs if (g := self.goals.get(uc.id, "")) or any(self.goals.get(x.id) for x in ucs)}
        head = ["Id", "Use case", *(["Goal"] if short else []), "Trigger", "Page"]
        lines += ["## Use Cases", "", "| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
        for uc in ucs:
            page = f"[Open](fn-uc--{uc.id})" if uc.id in self.standalone else "below"
            row = [uc.id, cell(self.uc_title(uc)), *([cell(short.get(uc.id, ""))] if short else []),
                   cell(self._trigger_line(uc)) or "—", page]
            row[-1] += f" {cites(self.uc_ev[uc.id])}"
            lines.append("| " + " | ".join(row) + " |")
        lines.append("")
        for uc in ucs:
            if uc.id not in self.standalone:
                lines += [f"### {uc.id}: {cell(self.uc_title(uc))}", "", self.uc_body(uc, "####", page=False), ""]
        if cap.screens:
            lines += [f"## {self.word}", "", f"| {self.word1} | Route |", "|---|---|"]
            for key in cap.screens:
                route = self.route_of.get(key, "—")
                lines.append(f"| {cell(self.screen_label(key))} {cites(self.labels_of([f'ui.screen:{key}']))} "
                             f"| {cell(route)} |")
            lines.append("")
            edges = self.nav_edges(cap)   # T2.4
            nav = screen_navigation(edges, self.screen_label) if edges else ""
            if nav:
                nav_ev = [lb for f in self.u.facts_of("ui.navigation") for lb in [f.label] if f.attrs.get("to")][:2]
                lines += [nav, "", cites(nav_ev), ""]
            mocks = [m for k in cap.screens if (m := build_mock(k, self.u, self.lang, rules=self.rules, ucs=self.ucs,
                                                                route=self.route_of.get(k, "")))]
            for m in sorted(mocks, key=lambda x: -x.weight)[:MAX_MOCKS]:   # T1: the busiest screens, in this order
                lines += [f"### {cell(m.label)}", "", render_html(m), "", cites(m.labels), ""]
                lines += mock_table(m, cell, codespan, self.uc_link) + [""]
        lines += self.field_limits(cap, ucs)
        if cap.entities:
            lines += ["## Data", ""]
            er = self.data_diagram(cap)   # T2.5: a diagram instead of the list
            if er:
                lines += [er, "", cites(self.labels_of(cap.entities)), ""]
            else:
                for ent in cap.entities:
                    lines.append(f"- {cell(self.entity_name(ent))} {cites(self.labels_of([ent]))}")
                lines.append("")
        if self.rules_by_cap.get(cap.code):
            rule_labels = self.labels_of([fid for r in self.rules_by_cap[cap.code] for fid in r.facts])
            counts: dict[str, int] = {}
            for r in self.rules_by_cap[cap.code]:
                counts[r.cls] = counts.get(r.cls, 0) + 1
            by_class = ", ".join(f"{n} {c}" for c, n in counts.items() if c)
            lines += ["## Rules", "",
                      f"The business rules of this feature are listed in [Business Rules: {cell(name)}]"
                      f"(fn-rules--{cap.id}){f': {by_class}' if by_class else ''} {cites(rule_labels)}.", ""]
        related = [k for k in self.unknowns if k.status == "open" and self._about(k, cap)]
        if related:
            lines += ["## Open Questions", "", "| Id | Question | Status |", "|---|---|---|"]
            for k in related:
                lines.append(f"| {k.id} | {cell(k.question)} {cites(self.labels_of(k.evidence))} | {k.status} |")
            lines.append("")
        lines += ["## Traceability", "", "| Use case | Code |", "|---|---|"]
        for uc in ucs:
            handler = codespan(uc.handler) if uc.handler else "—"
            lines.append(f"| {uc.id} | {handler} {cites(self.uc_ev[uc.id], limit=0)} |")
        return "\n".join(lines) + "\n"

    def _about(self, k: Unknown, cap: Capability) -> bool:
        names = [e.split(":", 1)[-1] for e in cap.entities]
        return any(n and n in k.subject for n in names) or k.subject == cap.id

    # rules, tests, lifecycle, open questions
    @staticmethod
    def _fact_code(f: Any) -> str:
        """Code reference of a fact; a validation shows its target and constraint, never `Type.field.max_length`."""
        if f.kind == "rule.validation" and f.attrs.get("target") and f.attrs.get("constraint"):
            return f"{f.attrs['target']} ({f.attrs['constraint']})"
        return f.key

    async def rules_page(self, cap: Capability) -> str:
        rules = self.rules_by_cap.get(cap.code, [])
        counts: dict[str, int] = {}
        for r in rules:
            counts[r.cls] = counts.get(r.cls, 0) + 1
        lines = ["## Rules", "", "| Class | Rules |", "|---|---|"]   # T2.7: a summary table opens the page, no diagram
        lines += [f"| {cell(c) or '—'} | {n} |" for c, n in counts.items()]
        lines += ["", "| Id | Statement | Class | Enforced at | Flag |", "|---|---|---|---|---|"]
        for r in rules:
            flag = "Inconsistency" if r.inconsistency else ""
            lines.append(f"| {r.id} | {cell(r.statement)} {cites(self.labels_of(r.facts))} | {r.cls} | "
                         f"{cell(', '.join(r.enforced_at) or '—')} | {flag} |")
        lines += ["", "## Traceability", "", "| Rule | Code |", "|---|---|"]
        for r in rules:
            keys = [codespan(self._fact_code(self.idx[fid])) for fid in r.facts if fid in self.idx]
            cond = ""
            if r.unworded and r.condition_text:  # M-1: the condition lives here, not in the statement
                cond = " " + _tpl(self.lang)["rule_fallback"].format(condition=codespan(r.condition_text).strip("`"))
            if r.user_message and r.message and r.user_message != r.message:   # X1/B3: the raised text is kept here
                cond += f" raised as {codespan(r.message)}"
            lines.append(f"| {r.id} | {', '.join(dict.fromkeys(keys)) or '—'}{cond} "
                         f"{cites(self.labels_of(r.facts), limit=0)} |")
        return "\n".join(lines) + "\n"

    async def tests_page(self, cap: Capability) -> str:
        lines = ["> The Coverage column lists the tests whose names match a scenario. "
                 "Coverage is estimated from names and resolved calls without checking assertions or running tests. "
                 "A dash (—) means coverage is unknown. It does not say that none exists.", ""]
        for uc in self.uc_by_cap.get(cap.code, []):
            scs = self.scen.get(uc.id, [])
            if not scs:
                continue
            lines += [f"## {uc.id}: {cell(self.uc_title(uc))}", "",
                      "| Id | Scenario | Expected | Coverage |", "|---|---|---|---|"]
            for s in scs:
                lines.append(f"| {s.id} | {cell(s.title)} {cites(self.uc_ev[uc.id])} | {cell(s.expected)} "
                             f"| {self.coverage_text(s)} |")
            lines.append("")
            linked = {key for s in scs for key in s.covered_by}
            other = [t for t in related_tests(uc, self.tests.values()) if t.key not in linked]
            if other:
                lines += ["### Related tests with no scenario match", ""]
                lines += [f"- {cell(t.attrs.get('name') or t.key)} {cites([t.label])}" for t in other]
                lines.append("")
            for s in scs:
                if s.kind == "boundary":
                    lines += [f"### {cell(s.title)}", "", "| Value | Result |", "|---|---|"]
                    for value, result in s.rows:
                        lines.append(f"| {cell(value)} | {cell(result)} {cites(self.uc_ev[uc.id])} |")
                    lines.append("")
        return "\n".join(lines) + "\n"

    def coverage_text(self, s: Scenario) -> str:
        if not s.covered_by:
            return "—"   # K5: no sentence about tests that were not found
        parts = []
        for key in s.covered_by:
            t = self.tests.get(key)
            name = t.attrs.get("name", key) if t is not None else key
            parts.append(f"likely covered by {cell(name)} {cites([t.label]) if t is not None else ''}".strip())
        return "; ".join(parts)

    def _sends(self, uc: Any, sm: StateMachine) -> str:
        """P3: `<title> sends: a, b.` when the client call site of the use case passes literals for the field."""
        by_id = {e.id: e for e in self.u.entries}
        stem = re.sub(r"[^a-z0-9]", "", str(uc.screen or "").lower())
        for eid in uc.entries:
            ent = by_id.get(eid)
            for ed in self.u.edges if ent is not None else ():
                fn = self.u.functions.get(ed.src)
                if ed.kind != "call" or ed.dst != ent.handler or fn is None:
                    continue
                if stem and re.sub(r"[^a-z0-9]", "", Path(fn.path).stem.lower()) != stem:
                    continue
                if vals := sent_values(self.u.root, fn.path, ed.line, sm.field, sm.states):
                    return f"{cell(self.uc_title(uc))} sends: {', '.join(cell(v) for v in vals)}. {cites([label(fn.path, ed.line, ed.line)])}"
        return ""

    async def lifecycle_page(self, sm: StateMachine) -> str:
        name = self.entity_name(sm.entity)
        trs = sm.transitions
        tr_rules = [self.rule_by_id[t["rule"]] for t in trs if t["rule"] in self.rule_by_id]
        ent_labels = self.labels_of([f"data.entity:{sm.entity}"]) or self.labels_of(
            [fid for r in tr_rules for fid in r.facts])
        lines = ["## Purpose and Scope", "",
                 f"This page lists the states of {cell(name)} and the changes between them. {cites(ent_labels)}", ""]
        if sm.states:
            enum_labels = self.labels_of(sm.states_evidence) or self.labels_of(
                [fid for r in tr_rules for fid in r.facts]) or ent_labels   # the run after the last bullet is never empty
            lines += ["## States", ""]
            for k, state in enumerate(sm.states):   # P-small: the shared citations once, at the end of the last bullet
                extra = self.labels_of(sm.initial_evidence) if state == sm.initial else []
                tail = (extra + enum_labels) if k == len(sm.states) - 1 else extra
                lines.append(f"- {cell(state)}" + (" (initial)" if state == sm.initial else "")
                             + (f" {cites(tail, limit=0)}" if tail else ""))
            lines.append("")
        restricting = state_dependent_rules(self.u, self.rules, sm)
        done: list[str] = []   # G: template-only sentences; a record with no proven origin never says "from"
        for t in trs:
            names = [self.uc_title(self.uc_by_id[i]) for i in t["use_cases"] if i in self.uc_by_id]
            where = f" in: {', '.join(cell(n) for n in names)}" if names else ""
            text = (f"The state changes from {cell(t['from'])} to {cell(t['to'])}{where}." if t["from"]
                    else f"The state is set to {cell(t['to'])}{where}.")
            rule = self.rule_by_id.get(t["rule"])
            done.append(f"{text} {cites(self.labels_of(rule.facts) if rule else self.labels_of([t.get('cite', '')]))}".strip())
        changes = " ".join(done)
        free = sorted({self.uc_title(self.uc_by_id[i]) for i in sm.free_in if i in self.uc_by_id} - {""})
        sentence = ""
        if free and sm.states:
            field = " ".join(ident_words(sm.field)) or sm.field
            sends = " ".join(x for i in sm.free_in if i in self.uc_by_id for x in [self._sends(self.uc_by_id[i], sm)] if x)
            sentence = (f"The server accepts any of the states above when the {cell(field)} is changed in: "
                        f"{cell(', '.join(free))}. A screen may offer fewer values. "
                        + (f"{sends} " if sends else "")
                        + ("Restrictions are listed under Rules That Depend on the State." if restricting
                           else "The analysed code sets no order between the states.")
                        + f" {cites(self.labels_of(sm.evidence))}")
        if changes or sentence:
            lines += ["## Changes of State", ""] + [x for x in (changes, sentence) if x] + [""]
        if restricting:
            lines += ["## Rules That Depend on the State", ""]
            for r in restricting:
                lines.append(f"- {r.id}: {cell(r.statement)} {cites(self.labels_of(r.facts))}")
            lines.append("")
        if trs:
            titles = {uc.id: self.uc_title(uc) for uc in self.ucs}
            lines += ["## Diagram", ""]
            if not any(t["from"] for t in trs):
                lines += ["The order of these states is not determined from the code.", ""]
            lines += [render_state_diagram(sm, titles), ""]
            lines += ["## Traceability", "", "| Transition | Code |", "|---|---|"]
            for t in trs:
                rule = self.rule_by_id.get(t["rule"])
                labels = self.labels_of(rule.facts) if rule else self.labels_of([t.get("cite", "")])
                change = codespan(f"{t['from']} -> {t['to']}" if t["from"] else f"-> {t['to']}")   # no nested f-string: Python 3.11 in the image
                lines.append(f"| {t['rule'] or '—'} | {change} {cites(labels, limit=0)} |")
        return "\n".join(lines) + "\n"

    async def open_questions_page(self) -> str:
        lines = ["| Id | Kind | Subject | Question | Status |", "|---|---|---|---|---|"]
        if not self.unknowns:
            lines.append("| — | — | — | No open questions. | — |")
        for k in self.unknowns:
            lines.append(f"| {k.id} | {k.kind} | {cell(k.subject)} | {cell(k.question)} "
                         f"{cites(self.labels_of(k.evidence))} | {k.status} |")
        return "\n".join(lines) + "\n"

    # use cases
    async def use_case_page(self, uc: UseCase) -> str:
        return self.uc_body(uc, "##", page=True)

    def _pre_text(self, pre: dict) -> str:
        kind = pre.get("kind")
        if kind == "permission":
            return f"Only {', '.join(pre.get('roles') or []) or 'authorised users'} can run this use case."
        if kind == "navigation":
            path = [self.screen_label(s) for s in pre.get("path") or []]
            return f"The user reaches the screen through {' > '.join(path)}."
        if kind == "requires":
            return f"Requires {', '.join(pre.get('actions') or [])}."
        if kind == "state" and pre.get("values"):
            return f"{self.entity_name(str(pre.get('entity')))} {pre.get('field')} is one of: " \
                   f"{', '.join(pre['values'])}."
        if kind == "enable":
            if pre.get("prop") == "disabled":   # X5/3: the code wrote `disabled={e}`
                return f"The action is disabled when: {pre.get('condition')}."
            return f"The action is enabled only when: {pre.get('condition')}."
        return ""

    def _trigger_line(self, uc: UseCase) -> str:
        label = uc.trigger.get("label", "") or "—"
        screen = self.screen_label(uc.screen) if uc.screen else "—"
        shown = "" if uc.trigger_mode == "chooses" and not uc.screen else trigger_text(
            uc.model_copy(update={"title": self.uc_title(uc)}), screen if uc.screen else "", self.lang)
        return shown or f"{label}{f' on {screen}' if uc.screen else ''}"

    def exc_text(self, x: Any) -> tuple[str, str]:
        """(short condition, text shown) of an exception for the flow diagram."""
        rule = self.rule_by_id.get(str(x.rule or "").split(",")[0].strip())
        if x.kind == "guard":
            # X6/6b: a statement in the "Rejected with ..." form makes no arm label; the message the server answers with does
            # (else every row of one client text was one arm)
            cond = (rule.statement if rule is not None and not rule.unworded and not rule.statement.startswith("Rejected")
                    else x.outcome or x.error_type)
        elif x.kind == "validation":
            cond = f"invalid {' '.join(ident_words(x.field or '')) or 'input'}"
        elif x.kind == "permission":
            cond = "not allowed"
        else:
            cond = x.outcome
        return cond, x.ui_text or x.outcome or x.error_type

    def flow_diagram(self, uc: UseCase) -> str:
        return use_case_flow(uc, title=self.uc_title(uc), actor=(uc.actors[0] if uc.actors else ""),
                             screen_label=self.screen_label(uc.screen) if uc.screen else "",
                             entity_name=self.diagram_entity, exc_text=self.exc_text, language=self.lang,
                             trigger=trigger_label(uc.model_copy(update={"title": self.uc_title(uc)})))

    def exception_rows(self, uc: UseCase, phr: dict[str, str], ev: list[str]) -> list[str]:
        """T2.2: one table row per exception: When, Result, Shown to the user, Rule."""
        lines = ["| # | When | Result | Shown to the user | Rule |", "|---|---|---|---|---|"]
        for x in uc.exceptions:
            if x.stored:   # X1: listed apart (stored_rows)
                continue
            when = cell(phr.get(x.id, ""))
            if x.also_checked:   # X1/B1b: the same check made again by a validator of an internal type
                when += f" (also checked later at {cites(x.also_checked, limit=0).strip()})"
            if x.preempted_by:   # X1/A3: the same fact is normally rejected earlier by another row
                when += f" Normally pre-empted by {x.preempted_by}."
            if x.when and x.when not in phr.get(x.id, ""):
                when += f" (only when {codespan(x.when)})"
            result = cell(x.outcome or x.error_type or ("denied" if x.kind == "permission" else "rejected"))
            if x.status or x.validator:   # W3: a catcher on the way answers with its own status and message
                result = self.validator_result(x, result)
            for a in x.after:   # X2/12: what the handler of this rejection also does
                result = _tpl(self.lang)["exc_then"].format(result=result, action=cell(then_clause(self.u, a, self.lang)))
            shown = f"{cell(x.ui_text)} {cites(x.ui_evidence, limit=0)}".strip() if x.ui_text else "—"   # X6/6c: no text found: a dash, never an empty cell
            lines.append(f"| {x.id} | {when} {cites(x.evidence or ev)} | {result} | {shown} | {self.rule_links(x.rule or '')} |")
        return lines

    @classmethod
    def validator_result(cls, x, result: str | None = None) -> str:
        """The Result cell of a rejection that answers with a status; X3/7: with the application's validation envelope the
        message is the envelope's and the validator text a detail."""
        result = cell(x.outcome or x.error_type or "rejected") if result is None else result
        if x.envelope and x.validator and not x.caught_by:
            return f'{cls.status_cell(x.status)}: "{cell(x.envelope)}" (detail: "{result}")'
        return f"{cls.status_cell(x.status)}: {result}" + (" (framework default)" if "framework default" in x.caught_by else "")

    @staticmethod
    def status_cell(status: int) -> str:
        """X2/9: an unknown status is a dash, never 0."""
        return str(status) if status else "—"

    def stored_rows(self, uc: UseCase, phr: dict[str, str], ev: list[str]) -> list[str]:
        """X1: checks whose tested values all come from stored data: When, Result, Rule (no user input triggers them)."""
        lines = ["| # | When | Result | Rule |", "|---|---|---|---|"]
        for x in uc.exceptions:
            if x.stored:
                result = cell(x.outcome or x.error_type or "rejected")
                lines.append(f"| {x.id} | {cell(phr.get(x.id, ''))} {cites(x.evidence or ev)} | {result} | {self.rule_links(x.rule or '')} |")
        return lines

    def uc_body(self, uc: UseCase, level: str, *, page: bool) -> str:
        ev = self.uc_ev[uc.id]
        phr = self.phrased.get(uc.id, {})
        goal = self.goals.get(uc.id, "")
        screen = self.screen_label(uc.screen) if uc.screen else "—"
        lines: list[str] = []
        if uc.confidence == "inferred":
            lines += ["> Confidence note: part of this flow was inferred from code, not confirmed.", ""]
        lines += [f"{level} Summary", "", "| Id | Goal | Actor | Trigger | Confidence |", "|---|---|---|---|---|",
                  f"| {uc.id} | {cell(goal) or 'not stated'} | {cell(', '.join(uc.actors))} "   # uc.actors holds names
                  f"| {cell(self._trigger_line(uc))} | {uc.confidence} {cites(ev)} |", ""]
        if uc.side_effects:   # L1: entities written after the primary one
            lines.append(f"- Side effects: {cell(join_and([self.entity_name(x) for x in uc.side_effects], self.lang))} {cites(ev)}")
        if uc.conditional_effects:   # M4: written far from the handler or on a branch
            lines.append("- Side effects (conditional): "
                         f"{cell(join_and([conditional_effect_text(self.u, uc, x, self.entity_name(x), self.lang) for x in uc.conditional_effects], self.lang))} {cites(ev)}")
        lines += [""] if uc.side_effects or uc.conditional_effects else []
        notes = [n for n in uc.notes if not n.endswith("not found in code")]   # K5: no absence sentence on a page
        lines += [f"> Note: {cell(n)} {cites(ev)}" for n in notes] + ([""] if notes else [])
        flow = self.flow_diagram(uc)   # T2.1: right after the summary
        if flow:
            lines += [flow, "", cites(ev), ""]
        pre_lines = [f"- {cell(self._pre_text(p))} {cites(uc.pre_evidence.get(str(p.get('kind'))) or ev)}"
                     for p in uc.preconditions if self._pre_text(p)]   # O5: a guard is cited where it is declared
        if pre_lines:   # K5: a subsection with no item is not printed
            lines += [f"{level} Preconditions", ""] + pre_lines + [""]
        lines += [f"{level} Main Flow", ""]
        for i, s in enumerate(uc.steps, 1):
            lines.append(f"{i}. {cell(phr.get(s.id, ''))} {cites(s.evidence or ev)}")
        lines.append("")
        if uc.exceptions or uc.internal_checks:
            lines += [f"{level} Alternative and Exception Flows", ""]
            if any(not x.stored for x in uc.exceptions):   # Q1-C: the client's own text, from its catalogue, is a column
                lines += self.exception_rows(uc, phr, ev) + [""]
            if any(x.stored for x in uc.exceptions):   # X1: not an exception a request can trigger
                lines += [f"{level}# Consistency checks on stored data", ""] + self.stored_rows(uc, phr, ev) + [""]
            if uc.internal_checks:   # P4: checks of helpers below the handler chain; the rules stay in the catalogue
                facts = [fid for rid in uc.internal_checks if (r := self.rule_by_id.get(rid)) for fid in r.facts]
                lines.append(f"- Internal checks: {', '.join(uc.internal_checks)} {cites(self.labels_of(facts) or ev)}")
            lines.append("")
        posts = [s for s in uc.steps if s.type in _POSTCONDITION_STEPS
                 or (s.type == "call_external" and not str(s.slots.get("system", "")).startswith("GET "))]
        if posts:
            lines += [f"{level} Postconditions", ""]
            lines += [f"- {cell(phr.get(s.id, ''))} {cites(s.evidence or ev)}" for s in posts] + [""]
        rules = [self.rule_by_id[r] for r in uc.rules if r in self.rule_by_id]
        if rules:   # T3: ids with links on one line; the statements live in the rules page
            lines += [f"{level} Business Rules", "",
                      f"{self.rule_links(', '.join(r.id for r in rules))} "
                      f"{cites(self.labels_of([fid for r in rules for fid in r.facts]))}", ""]
        cap = self.cap_by_code.get(uc.cap)
        if cap is not None and self.scen.get(uc.id):
            lines += [f"{level} Test Scenarios", "",
                      f"- [Test Scenarios: {cell(cap.name or cap.code)}](fn-tests--{cap.id}) {cites(ev)}", ""]
        if notes:  # FA-PRF-04: a truncated flow or cut exception list is an open question, not silent
            lines += [f"{level} Open Questions", ""] + [f"- {cell(n)} {cites(ev)}" for n in notes] + [""]
        if page:
            lines += [f"{level} Traceability", "", "| Item | Code |", "|---|---|"]
            for x in [*uc.steps, *uc.exceptions]:
                fact = self.idx.get(x.facts[0]) if x.facts else None
                fn = self.u.functions.get(fact.fn) if fact is not None and fact.fn else None
                handler = codespan(fn.qualified) if fn is not None else "—"
                lines.append(f"| {x.id} | {handler} {cites(x.evidence or ev, limit=0)} |")
            lines.append(f"| {uc.id} | {codespan(uc.handler) if uc.handler else '—'} {cites(ev, limit=0)} |")
        if len(uc.steps) < 2 or INCOMPLETE_NOTE in uc.notes:   # K5: say so instead of asserting an absence
            lines += ["", COVERAGE_LINE]
        return "\n".join(lines) + "\n"


def apply_leak_stats(pages: list[FnPage]) -> tuple[int, int]:
    return (sum(p.stats.get("fixed", 0) for p in pages), sum(p.stats.get("replaced", 0) for p in pages))
