"""A5: planner. Pass A (structure) and pass B (file selection) are LLM calls; post-processing and fallback are code.

Model calls go through Run.call_json only. Any answer that is not usable is replaced by a code result,
so the wiki never stops here (GA §6.1-§6.3, AC-13).
"""
import asyncio
import copy
import math
import re
from collections import Counter
from typing import Annotated

from pydantic import BaseModel, BeforeValidator, Field

from api.services.wiki.understanding.frame import (
    OUTLINES,
    SECTIONS,
    TITLES,
    Slot,
    _source_files,
    slot_key,
)
from api.services.wiki.understanding.graph import fan_in
from api.services.wiki.understanding.llm import Run, Settings, tok
from api.services.wiki.understanding.model import Level, StrList, Text, Understanding, obj_list
from api.services.wiki.understanding.textutil import bm25_scores, ident_words, text_words

IMP = {"high": 0, "medium": 1, "low": 2}


class ASlot(BaseModel):
    key: str
    title: Text = ""
    purpose: Text = ""
    importance: Level = "medium"
    merge_into: str | None = None


class ATopic(BaseModel):
    title: str
    purpose: Text = ""
    components: StrList = Field(default_factory=list)
    keywords: StrList = Field(default_factory=list)


class PassA(BaseModel):
    slots: Annotated[list[ASlot], BeforeValidator(obj_list("key"))] = Field(default_factory=list)
    topics: Annotated[list[ATopic], BeforeValidator(obj_list("title"))] = Field(default_factory=list)


class BPage(BaseModel):
    page_key: str
    files: StrList = Field(default_factory=list)
    related: StrList = Field(default_factory=list)


class PassB(BaseModel):
    pages: Annotated[list[BPage], BeforeValidator(obj_list("page_key"))] = Field(default_factory=list)


# ---- shared helpers -------------------------------------------------------------------------

def _union(a: list, b: list) -> list:
    return list(dict.fromkeys([*a, *b]))


def _titles(lang: str) -> dict[str, str]:
    return TITLES.get(lang, TITLES["en"])


def _real_dir(p: Slot, title: str, dirs: dict[str, str]) -> str:
    """Y13-6: a component page title that names the component id shows the real directory instead (`src` kept)."""
    real = dirs.get(p.key)
    if p.doc_type == "component" and real and p.scope and p.scope != real and p.scope in title and real not in title:
        return title.replace(p.scope, real)
    return title


def _template_title(p: Slot, lang: str, dirs: dict[str, str] | None = None) -> str:
    if p.doc_type == "component":
        return (dirs or {}).get(p.key) or p.key
    if p.doc_type == "other":
        return _titles(lang)["other"].format(unit=p.unit)
    if p.doc_type == "topic":
        return p.title
    return _titles(lang).get(p.doc_type, p.title)


def _shared(u: Understanding) -> str:
    digest = u.brief.digest if u.brief else ""
    rs = u.repo_summary
    repo = f"Repository purpose: {rs.purpose}\nArchitecture style: {rs.architecture_style}" if rs else ""
    return f"<shared>\n{digest}\n{repo}\n</shared>"


def _finish(p: Slot, files: list[str], u: Understanding) -> None:
    p.files = files
    fset = set(files)
    syms = [sid for sid in p.cand_symbols if sid in u.functions and u.functions[sid].path in fset]
    p.symbols = syms[:40]


def _components_of(p: Slot, u: Understanding) -> set[str]:
    if p.scope:
        return set(p.scope.split(","))
    return {u.files[f].component for f in p.cand_files if f in u.files}


# ---- A5 pass A ------------------------------------------------------------------------------

def _purposes(s: Slot, u: Understanding) -> str:
    if s.scope is None:
        text = u.repo_summary.purpose if u.repo_summary else ""
    else:
        text = "; ".join(u.component_summaries[k].purpose for k in s.scope.split(",")
                         if k in u.component_summaries and u.component_summaries[k].purpose)
    return text[:200]


def slot_row(s: Slot, u: Understanding) -> str:
    counts = Counter(fid.split(":", 1)[0] for fid in s.facts)
    fact_counts = " ".join(f"{k}={n}" for k, n in sorted(counts.items())) or "-"
    return (f"{s.key} | {s.section} | {s.doc_type} | {s.scope or '-'} | "
            f"{'required' if s.required else 'optional'} | {_purposes(s, u)} | {fact_counts}")


_SYSTEM_A = ("You plan a code wiki. You may only name, describe, rank and merge the given slots, and propose "
             "cross-cutting topic pages. Do not invent slots, files or components. Titles in {language}. JSON only.")
_OUT_A = ('Answer with exactly this JSON shape: {"slots": [{"key": "slot key as given", "title": "string", '
          '"purpose": "string", "importance": "high" | "medium" | "low", "merge_into": "slot key" | null}], '
          '"topics": [{"title": "string", "purpose": "string", "components": ["component key"], '
          '"keywords": ["string"]}]}')


def _prompt_a(u: Understanding, lang: str, depth: str, groups: list[tuple[str, list[str]]]) -> str:
    topics = 5 if depth == "comprehensive" else 0
    slots = "\n".join(f"[{sec}]\n" + "\n".join(rows) for sec, rows in groups)
    return (_SYSTEM_A.format(language=lang) + "\n\n" + _shared(u)
            + "\n<sections>\n" + "\n".join(SECTIONS) + "\n</sections>\n"
            + "<slots>\n" + slots + "\n</slots>\n"
            + "<rules>\nmerge_into only within the same section and doc type, never for required slots; "
              f"topics ≤ {topics}\n</rules>\n" + _OUT_A)


def _group(rows: list[tuple[str, str]]) -> list[tuple[str, list[str]]]:
    out: dict[str, list[str]] = {}
    for sec, row in rows:
        out.setdefault(sec, []).append(row)
    return list(out.items())


async def pass_a(run: Run, slots: list[Slot], u: Understanding, depth: str) -> PassA | None:
    if not slots:
        return PassA()
    lang = run.settings.language
    budget = run.settings.B("planner")
    rows = [(s.section, slot_row(s, u)) for s in slots]

    # ponytail: re-tokenizes the prompt per row; fine for a few hundred slots.
    def fits(groups: list[tuple[str, list[str]]]) -> bool:
        return tok(_prompt_a(u, lang, depth, groups)) <= budget

    whole = _group(rows)
    if len(rows) <= 60 and fits(whole):
        batches = [whole]
    else:
        batches = []
        for sec, sec_rows in _group(rows):
            chunk: list[str] = []
            for row in sec_rows:
                if chunk and not fits([(sec, chunk + [row])]):
                    batches.append([(sec, chunk)])
                    chunk = []
                chunk.append(row)
            batches.append([(sec, chunk)])

    answers = await run.gather(
        "plan.A", [run.call_json(_prompt_a(u, lang, depth, b), PassA, step="plan.A") for b in batches])
    if any(a is None for a in answers):
        return None
    by_key: dict[str, ASlot] = {}
    topics: list[ATopic] = []
    for a in answers:
        for s in a.slots:
            by_key[s.key] = s
        topics.extend(a.topics)
    return PassA(slots=list(by_key.values()), topics=topics)


# ---- A5 pass B ------------------------------------------------------------------------------

_SYSTEM_B = ("You select files for wiki pages. For each page, choose only from its numbered candidates, "
             "and only the files the page needs. Related: only page keys that are listed. JSON only.")
_OUT_B = ('Answer with exactly this JSON shape: {"pages": [{"page_key": "page key as given", '
          '"files": ["candidate path"], "related": ["page key"]}]}')


def _page_block(p: Slot, u: Understanding, limit: int | None = None) -> str:
    lines = [f'<page key="{p.key}" title="{p.title}">']
    for i, path in enumerate(p.cand_files[:limit], 1):
        fs = u.file_summaries.get(path)
        purpose = fs.purpose if fs and fs.purpose else ""
        lines.append(f"{i}. {path} — {purpose}")
    lines.append("</page>")
    return "\n".join(lines)


def _prompt_b(u: Understanding, group: list[Slot], limits: dict[str, int] | None = None) -> str:
    return (_SYSTEM_B + "\n\n" + _shared(u) + "\n"
            + "\n".join(_page_block(p, u, (limits or {}).get(p.key)) for p in group) + "\n" + _OUT_B)


async def _select_group(run: Run, group: list[Slot], u: Understanding, planned: set[str],
                        limits: dict[str, int] | None = None) -> None:
    answer = await run.call_json(_prompt_b(u, group, limits), PassB, step="plan.B")
    got = {bp.page_key: bp for bp in answer.pages} if answer else {}
    for p in group:
        bp = got.get(p.key)
        if bp is None:  # no usable answer for this page: keep the code selection
            continue
        cands = set(p.cand_files)
        _finish(p, list(dict.fromkeys(f for f in bp.files if f in cands))[:25], u)
        p.related = list(dict.fromkeys(r for r in bp.related if r in planned and r != p.key))


async def pass_b(run: Run, pages: list[Slot], u: Understanding, settings: Settings) -> None:
    for p in pages:  # code selection for every page; the model only overrides where it must
        _finish(p, p.cand_files[:25], u)
    need = [p for p in pages if p.doc_type == "topic" or len(p.cand_files) > 25]
    if not need:
        return
    room = settings.B("planner") - tok(_prompt_b(u, []))
    blocks: dict[str, str] = {}
    limits: dict[str, int] = {}
    for p in need:   # a block over the room loses candidates from the tail (they are ranked)
        n = len(p.cand_files)
        blocks[p.key] = _page_block(p, u)
        while n > 1 and tok(blocks[p.key]) + 1 > room:
            n -= max(1, n // 5)
            blocks[p.key] = _page_block(p, u, n)
            limits[p.key] = n
    planned = {p.key for p in pages}
    groups: list[list[Slot]] = []
    cur: list[Slot] = []
    used = 0
    for p in need:
        n = tok(blocks[p.key]) + 1
        if cur and (used + n > room or len(cur) == 8):
            groups.append(cur)
            cur, used = [], 0
        cur.append(p)
        used += n
    groups.append(cur)
    await run.gather("plan.B", [_select_group(run, g, u, planned, limits) for g in groups])   # a failed group keeps the code selection


def related_by_code(pages: list[Slot], u: Understanding) -> None:
    comps = {p.key: _components_of(p, u) for p in pages}
    for p in pages:
        if p.related:
            continue
        scored = []
        for q in pages:
            if q.key == p.key:
                continue
            score = len(comps[p.key] & comps[q.key]) + len(set(p.facts) & set(q.facts))
            if score > 0:
                scored.append((-score, q.key))
        p.related = [k for _, k in sorted(scored)[:5]]


# ---- A5 post-processing and fallback --------------------------------------------------------

def _topic_candidates(u: Understanding, components: list[str], keywords: list[str],
                      file_fan: Counter) -> list[str]:
    src = set(_source_files(u, None))
    files = list(dict.fromkeys(f for c in components for f in u.components[c].files if f in src))
    docs: list[list[str]] = []
    for f in files:
        fs = u.file_summaries.get(f)
        words = text_words(fs.purpose or "") if fs else []
        if fs:
            for ks in fs.key_symbols:
                words += ident_words(ks.name)
        docs.append(words)
    query = [w for kw in keywords for w in ident_words(kw)]
    scores = bm25_scores(query, docs) if query else [0.0] * len(files)
    ranked = sorted(zip(files, scores), key=lambda fs: (-fs[1], -file_fan[fs[0]], fs[0]))
    return [f for f, _ in ranked[:40]]


def _topic_slot(t: ATopic, title: str, components: list[str], u: Understanding, depth: str,
                file_fan: Counter, fanin: dict[str, int], key: str) -> Slot:
    files = _topic_candidates(u, components, t.keywords, file_fan)
    fset = set(files)
    fns = [fn.id for fn in u.functions.values() if fn.path in fset]
    fns.sort(key=lambda fid: (-fanin.get(fid, 0), fid))
    return Slot(key=key, doc_type="topic", section="Topics", title=title, required=False, scope=None,
                unit="", outline=OUTLINES[("topic", depth)], cand_files=files, cand_symbols=fns[:60],
                facts=[], generated=[], purpose=t.purpose.strip()[:300], topic_keywords=list(t.keywords))


def post(pages: list[Slot], plan: PassA | None, u: Understanding, depth: str,
         settings: Settings) -> tuple[list[Slot], list[str]]:
    lang = settings.language
    pages = copy.deepcopy(pages)
    fanin = fan_in(u.edges)
    file_fan: Counter = Counter()
    for fn in u.functions.values():
        file_fan[fn.path] += fanin.get(fn.id, 0)
    by_key = {p.key: p for p in pages}

    merges: dict[str, str] = {}
    dirs = {p.key: p.title for p in pages if p.doc_type == "component"}    # Y13-6: the frame's title is the real directory
    if plan is not None:
        planned = {}
        for e in plan.slots:  # AC-13: names outside the frame are dropped; last answer wins
            if e.key in by_key:
                planned[e.key] = e
        for key, e in planned.items():
            src, tgt = by_key[key], by_key.get(e.merge_into or "")
            if tgt is None or tgt is src:
                continue
            if (src.section, src.doc_type) != (tgt.section, tgt.doc_type):
                continue
            if src.required or tgt.required:
                continue
            merges[key] = tgt.key
        merges = {k: v for k, v in merges.items() if v not in merges}  # no chains

        for key, e in planned.items():
            p = by_key[key]
            if e.title.strip():
                p.title = _real_dir(p, e.title.strip(), dirs)[:80]
            if e.purpose.strip():
                p.purpose = e.purpose.strip()[:300]
            p.importance = e.importance

        for src_key, tgt_key in merges.items():  # target keeps its key, the source key becomes an alias
            src, tgt = by_key[src_key], by_key[tgt_key]
            tgt.aliases = _union(tgt.aliases, [src_key, *src.aliases])
            for name in ("cand_files", "cand_symbols", "facts", "files", "symbols"):
                setattr(tgt, name, _union(getattr(tgt, name), getattr(src, name)))
        pages = [p for p in pages if p.key not in merges]

        if depth == "comprehensive":  # concise: no topics
            used = {p.key for p in pages}
            topics: list[Slot] = []
            for t in plan.topics:
                title = t.title.strip()[:80]
                comps = [c for c in dict.fromkeys(t.components) if c in u.components]
                if not title or not comps:
                    continue
                base = slot_key("topic", title)
                key, n = base, 2
                while key in used:
                    key, n = f"{base}-{n}", n + 1
                used.add(key)
                topics.append(_topic_slot(t, title, comps, u, depth, file_fan, fanin, key))
                if len(topics) == 5:
                    break
            pages.extend(topics)

    pages = [p for p in pages if p.required or p.cand_files or p.facts]

    seen: set[str] = set()
    for p in pages:  # title missing or duplicate -> template title; duplicates get " (n)"
        title = p.title.strip()[:80]
        if not title or title in seen:
            title = _template_title(p, lang, dirs)
        base, n = title, 2
        while title in seen:
            title, n = f"{base} ({n})", n + 1
        p.title = title
        seen.add(title)

    def order(pgs: list[Slot]) -> None:
        pgs.sort(key=lambda p: (SECTIONS.index(p.section), IMP[p.importance], p.title))
        for i, p in enumerate(pgs, 1):
            p.number = i

    order(pages)
    if len(pages) > settings.max_pages:
        excess = len(pages) - settings.max_pages
        removable = sorted((p for p in pages if not p.required),
                           key=lambda p: (p.doc_type != "topic", -IMP[p.importance], -p.number))
        drop = {p.key for p in removable[:excess]}
        pages = [p for p in pages if p.key not in drop]
        order(pages)

    if depth == "comprehensive":
        for sec in SECTIONS:
            if any(p.section == sec for p in pages):
                pages.append(Slot(key=f"index--{sec.lower()}", doc_type="index", section=sec, title=sec,
                                  required=True, scope=None, unit="", outline=[], cand_files=[],
                                  cand_symbols=[], facts=[], generated=[]))
        pages.sort(key=lambda p: (SECTIONS.index(p.section), p.doc_type != "index", IMP[p.importance], p.title))
        for i, p in enumerate(pages, 1):
            p.number = i
    return pages, []


def _fallback_purpose(p: Slot, u: Understanding) -> str:
    if p.scope and "," not in p.scope and p.scope in u.component_summaries and u.component_summaries[p.scope].purpose:
        return u.component_summaries[p.scope].purpose[:300]
    return (u.repo_summary.purpose if u.repo_summary else "")[:300]


def fallback(slots: list[Slot], u: Understanding, lang: str = "en") -> list[Slot]:
    pages = copy.deepcopy(slots)
    ranked = [p for p in pages if not p.required]
    band = math.ceil(len(ranked) / 3) if ranked else 1
    for i, p in enumerate(ranked):
        p.importance = "high" if i < band else "medium" if i < 2 * band else "low"
    dirs = {p.key: p.title for p in pages if p.doc_type == "component"}
    for p in pages:
        p.title = _template_title(p, lang, dirs)
        p.purpose = _fallback_purpose(p, u)
    return pages


async def plan_wiki(run: Run, u: Understanding, slots: list[Slot], depth: str) -> tuple[list[Slot], list[str]]:
    plan = await pass_a(run, slots, u, depth)
    issues: list[str] = []
    if plan is None:
        slots = fallback(slots, u, lang=run.settings.language)
        issues.append("planner_fallback")
    pages, post_issues = post(slots, plan, u, depth, run.settings)
    await pass_b(run, pages, u, run.settings)
    related_by_code(pages, u)
    return pages, issues + post_issues
