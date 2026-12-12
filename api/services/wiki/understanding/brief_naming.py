"""Brief naming (FA-BRF-10..24, 30..32): consensus names, claim verification, unknowns, self-resolution, digest.

Model calls go through Run.call_json only. Votes are gathered per item; a failed vote is simply absent.
"""
import fnmatch
import posixpath
import re
from collections import Counter
from typing import Annotated, Any

from pydantic import BaseModel, BeforeValidator, Field

from api.logger import get_logger

from api.services.wiki.understanding.brief import build_skeleton
from api.services.wiki.understanding.files import Snapshot
from api.services.wiki.understanding.graph import fan_in
from api.services.wiki.understanding.labels import IDENT_WEIGHT, text_for_key, top_business_label
from api.services.wiki.understanding.llm import Run, tok
from api.services.wiki.understanding.model import (
    StrList,
    Text,
    obj_list,
    ComponentSummary,
    Brief,
    BriefEntity,
    Capability,
    TextItem,
    Understanding,
    Unknown,
)
from api.services.wiki.understanding.textutil import (
    ai_unsupported,
    bm25_scores,
    ident_words,
    jaccard,
    norm_name,
    norm_ws,
    overlap,
    text_words,
)

logger = get_logger(__name__)

# I6: component name segments that are ordinary words; a sentence using them is not out of scope.
SCOPE_GENERIC_NAMES = frozenset(
    "app apps api core common shared service services module modules util utils lib src web server client components models controllers entities domain config helpers types pages views".split())  # + common layer names


class CapVote(BaseModel):
    name: str
    description: Text = ""
    actors: StrList = Field(default_factory=list)


class EntityItem(BaseModel):
    id: str
    business_name: str
    description: Text = ""


class EntityVote(BaseModel):
    items: Annotated[list[EntityItem], BeforeValidator(obj_list("id"))] = Field(default_factory=list)


class PurposeVote(BaseModel):
    purpose: Text
    domain: Text = ""


class GlossItem(BaseModel):
    term: str
    meaning: Text = ""


class GlossVote(BaseModel):
    items: Annotated[list[GlossItem], BeforeValidator(obj_list("term"))] = Field(default_factory=list)


class Answer(BaseModel):
    answer: Text
    quote: Text = ""
    label: Text = ""


PHRASINGS: tuple[str, str, str] = (
    "Name the business capability these items serve.",
    "What business area do these items belong to? Give it a short name.",
    "Summarize, as a capability name and description, what users achieve with these items.",
)

_MSG = frozenset({"messaging.producer", "messaging.consumer"})
_DATA = frozenset({"data.entity", "data.column", "data.table"})
TECH_CLAIMS: dict[str, frozenset[str]] = {
    **{t: _MSG for t in ("kafka", "rabbitmq", "activemq", "sqs", "pubsub")},
    **{t: frozenset({"config.value"}) for t in ("redis", "memcached", "elasticsearch", "opensearch")},
    **{t: _DATA for t in ("postgresql", "postgres", "mysql", "oracle", "sqlite", "mongodb", "sql server")},
    **{t: frozenset({"notify.send"}) for t in ("smtp", "sendgrid")},
}

REF_RE = re.compile(r"\[([EC]\d+)\]")
SENTENCE_SPLIT = re.compile(r"(?<=[.!?])\s+")
CONSENSUS_MIN = 0.4  # FA-BRF-12
ENTITY_CHUNK = 15
GLOSSARY_CHUNK = 20
EXCERPT_FILES = ("docker-compose*.yml", "*.yaml", "*.yml", "application*.properties", "*.env.example",
                 "values*.yaml")
GENERIC_NAMES = frozenset({"util", "common", "helper", "misc", "core", "base", "shared"})
GENERIC_MIN_FILES = 10
RESOLVABLE = ("unresolved_contract", "component_purpose", "capability_naming")  # the only kinds asked
NOT_IN_EXCERPTS = "not in the excerpts"
_VAR_RE = re.compile(r"\$\{([^}]+)\}")


# ---------- shared helpers ----------

def _sentences(text: str) -> list[str]:
    return [s for s in (p.strip() for p in SENTENCE_SPLIT.split(text.strip())) if s]


def _medoid(names: list[str], threshold: float) -> int | None:
    """FA-BRF-12: index of the name with the highest mean pairwise Jaccard (ties: lowest index)."""
    if len(names) < 2:
        return None
    words = [set(text_words(norm_name(n))) for n in names]
    best, best_mean = 0, -1.0
    for i in range(len(words)):
        mean = sum(jaccard(words[i], words[j]) for j in range(len(words)) if j != i) / (len(words) - 1)
        if mean > best_mean:
            best, best_mean = i, mean
    return best if best_mean >= threshold else None


def _rotate(items: list, v: int, n: int) -> list:
    k = v * len(items) // n
    return items[k:] + items[:k]


def _component_of(u: Understanding, path: str) -> str:
    meta = u.files.get(path)
    return meta.component if meta else (posixpath.dirname(path) or ".")


def _reach_components(u: Understanding, cap: Capability) -> set[str]:
    entries = {e.id: e for e in u.entries}
    out: set[str] = set()
    for eid in cap.entries:
        e = entries.get(eid)
        for fid in ([e.handler, *e.reach] if e else []):
            fn = u.functions.get(fid)
            if fn:
                out.add(_component_of(u, fn.path))
    return out


def _exact(u: Understanding, fact_id: str) -> bool:
    f = u.fact(fact_id)
    return f is not None and f.conf == "exact"


def _impact(u: Understanding, brief: Brief, subject: str) -> int:
    caps = sum(1 for c in brief.capabilities
               if subject == c.id or subject in c.entities or subject in c.entries or subject in c.evidence)
    ents = sum(1 for e in u.entries if subject in (e.id, e.fact, e.handler) or subject in e.reach)
    return caps + ents


def _new_unknown(brief: Brief, kind: str, subject: str, *, status: str, question: str = "",
                 impact: int = 0, evidence: list[str] | None = None) -> Unknown:
    n = 1 + sum(1 for k in brief.unknowns if k.kind == kind)
    k = Unknown(id=f"unk-{kind}-{n}", kind=kind, subject=subject, question=question, impact=impact,
                status=status, evidence=list(evidence or []))
    brief.unknowns.append(k)
    return k


# ---------- capability naming (FA-BRF-10..13) ----------

def _entry_line(u: Understanding, e: Any, top: str) -> str:
    """RR3: what the code knows about an entry, so that no two entries of a kind read the same."""
    f = u.fact(e.fact)
    a = f.attrs if f else {}
    fn = u.functions.get(e.handler)
    handler = " ".join(ident_words(fn.qualified or fn.name)) if fn else " ".join(ident_words(str(a.get("handler", ""))))
    details = [f"handler: {handler}"] if handler else []
    if e.kind == "ui_action":
        label = top
        own = None
        if a.get("label_key"):
            hit = text_for_key(u, a["label_key"], "en", f.path if f else None)
            own = hit[0] if hit else " ".join(ident_words(str(a["label_key"])))
        elif a.get("label"):
            own = str(a["label"])
        label = own or top
        if e.screen:
            details.append(f"screen: {e.screen}")
        head = f"{e.kind} {label}" if label else e.kind
    else:
        main = {"endpoint": f"{a.get('method', '')} {a.get('path', '')}".strip(),
                "job": f"schedule {a.get('schedule', '')}".strip() if a.get("schedule") else "",
                "consumer": f"topic {a.get('topic', '')}".strip() if a.get("topic") else ""}.get(e.kind, "")
        head = " ".join(x for x in (e.kind, top + ":" if top and main else top, main) if x)
    return head + (f" ({'; '.join(details)})" if details else "")


def capability_items(u: Understanding, brief: Brief, cap: Capability) -> list[tuple[str, str, bool]]:
    """Numbered evidence (ref, text, exact) for one capability: entries, entities, screen texts, tests,
    component purposes, and doc headings that share words with what is already listed."""
    entries = {e.id: e for e in u.entries}
    picked: list[tuple[str, bool]] = []
    for eid in cap.entries:
        e = entries.get(eid)
        if e is None:
            continue
        top = top_business_label(u.labels.get(e.handler, []))
        picked.append((_entry_line(u, e, top.text if top else ""), _exact(u, e.fact)))
    for eid in cap.entities:
        name = eid.split(":", 1)[-1]
        top = top_business_label(u.labels.get(eid, []))
        picked.append((f"entity {name}: {top.text if top else name}", _exact(u, eid)))
    screens = set(cap.screens)
    for f in [f for f in u.facts_of("ui.text") if f.attrs.get("screen") in screens][:20]:
        txt = f.attrs.get("text") or ""
        if not txt and f.attrs.get("key"):
            hit = text_for_key(u, f.attrs["key"], "en", f.path)
            txt = hit[0] if hit else ""
        if txt:
            picked.append((txt, f.conf == "exact"))
    reach: set[str] = set()
    for eid in cap.entries:
        e = entries.get(eid)
        if e:
            reach |= {e.handler, *e.reach}
    for f in [f for f in u.facts_of("test.case") if reach & set(f.attrs.get("targets") or [])][:10]:
        name = " ".join(ident_words(f.attrs.get("name") or f.key.split(":")[-1]))
        if name:
            picked.append((f"test {name}", f.conf == "exact"))
    seen: set[str] = set()
    for eid in cap.entries:
        e = entries.get(eid)
        fn = u.functions.get(e.handler) if e else None
        if fn is None:
            continue
        key = _component_of(u, fn.path)
        summary = u.component_summaries.get(key)
        if key in seen or summary is None or not summary.purpose:
            continue
        seen.add(key)
        picked.append((f"component {key}: {summary.purpose}", False))
    cap_words: set[str] = set()
    for text, _ in picked:
        cap_words |= set(text_words(text))
    for f in u.facts_of("doc.existing"):
        for heading in f.attrs.get("headings") or []:
            if overlap(set(text_words(heading)), cap_words) >= 0.5:
                picked.append((heading, f.conf == "exact"))
    unique: list[tuple[str, bool]] = []
    shown: set[str] = set()
    for text, exact in picked:      # identical lines are listed once
        if text not in shown:
            shown.add(text)
            unique.append((text, exact))
    return [(f"E{i}", text, exact) for i, (text, exact) in enumerate(unique, 1)]


def _cap_prompt(v: int, items: list[tuple[str, str, bool]], actors: str, language: str) -> str:
    lines = "\n".join(f"[{ref}] {text}" for ref, text, _ in items)
    return (
        "SYSTEM You name one business capability of a software system from evidence. Use only the items. "
        'JSON only: {"name": at most 60 characters in ' + language + ', "description": at most 400 characters, '
        'every sentence ends with at least one reference like [E1], "actors": ids from <actors>}.\n'
        f"USER <phrasing>{PHRASINGS[v % len(PHRASINGS)]}</phrasing>"
        f"<actors>\n{actors}\n</actors><items>\n{lines}\n</items>\n"
        'Answer with exactly this JSON shape: {"name": "string", "description": "string", '
        '"actors": ["actor id"]}'
    )


def _permission_actors(u: Understanding, cap: Capability) -> set[str]:
    entries = {e.id: e for e in u.entries}
    perms = u.facts_of("auth.permission")
    out: set[str] = set()
    for eid in cap.entries:
        e = entries.get(eid)
        if e is None:
            continue
        for p in perms:
            obj = p.attrs.get("object")
            if not p.attrs.get("subject"):   # M8: a guard with no role named is no actor
                continue
            if p.fn == e.handler or (obj and obj in (e.handler, e.screen)):
                out.add(f"actor-{str(p.attrs.get('subject', '')).lower()}")
    return out


def _cap_evidence(u: Understanding, cap: Capability) -> str:
    """X12-3: the code-sourced text of a capability: name, description, entry lines, screen texts (no model-written purposes)."""
    entries = {e.id: e for e in u.entries}
    lines = [cap.name, cap.description] + [_entry_line(u, entries[i], "") for i in cap.entries if i in entries]
    lines += [str(f.attrs.get("text") or f.attrs.get("key") or "") for f in u.facts_of("ui.text") if f.attrs.get("screen") in set(cap.screens)]
    return "\n".join(lines)


def verify_sentence(sentence: str, refs: dict[str, Any], *, u: Understanding, cap: Capability | None) -> bool:
    """FA-BRF-20..23: every ref exists, tech claims have evidence, numbers are explained, names are in scope.

    refs maps "E<n>" to an item text (str) and "C<n>" to a Capability.
    """
    cited = REF_RE.findall(sentence)
    if not cited or any(r not in refs for r in cited):
        return False
    body = REF_RE.sub(" ", sentence)
    for tech in [t for t in TECH_CLAIMS if re.search(rf"\b{re.escape(t)}\b", body, re.IGNORECASE)]:
        kinds = TECH_CLAIMS[tech]
        if not any(f.kind in kinds or tech in f.quote.lower() for f in u.facts):
            return False
    cited_set = set(cited)
    pool = "\n".join(_cap_evidence(u, v) if isinstance(v, Capability) else str(v) for v in (refs[r] for r in cited_set)
                     if cap is None or isinstance(v, Capability))   # a capability's E items carry model-written purposes: its code text is used
    if cap is not None:
        pool += "\n" + _cap_evidence(u, cap)
    if ai_unsupported(body, pool):   # X12-3: "AI-proposed plans" with no AI in the code
        return False
    allowed = {len(cited_set)}
    for r in cited_set:
        v = refs[r]
        if isinstance(v, Capability):
            allowed.add(len(v.entries))
        else:
            allowed.update(int(n) for n in re.findall(r"\d+", str(v)))
    if any(int(n) not in allowed for n in re.findall(r"\d+", body)):
        return False
    if cap is not None:
        own = set(cap.entities)
        for f in u.facts_of("data.entity"):
            if f.id not in own and re.search(rf"\b{re.escape(f.key)}\b", body, re.IGNORECASE):
                return False
        reach = _reach_components(u, cap)
        for key in u.components:
            if key in reach:
                continue
            last = key.rsplit("/", 1)[-1]
            names = ([key] if "/" in key else []) + (
                [last] if len(last) >= 5 and last.lower() not in SCOPE_GENERIC_NAMES else [])
            if any(re.search(rf"(?<![\w/]){re.escape(n)}(?![\w/])", body, re.IGNORECASE) for n in names):
                return False
    return True


def _humanize(text: str) -> str:
    words = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", text)
    words = re.sub(r"[^0-9A-Za-zÀ-ỹ]+", " ", words).strip()
    return words[:1].upper() + words[1:] if words else ""


def _fallback_name(u: Understanding, cap: Capability) -> str:
    """Name from the group hint: entity name, route prefix, else the component of its handlers."""
    if cap.primary_entity:
        return _humanize(cap.primary_entity)[:60]
    if cap.route_prefix and cap.route_prefix.strip("/"):
        return _humanize(cap.route_prefix.strip("/").rsplit("/", 1)[-1])[:60]
    entries = {e.id: e for e in u.entries}
    comps = Counter(_component_of(u, u.functions[entries[eid].handler].path)
                    for eid in cap.entries
                    if eid in entries and entries[eid].handler in u.functions)
    if comps:
        key = sorted(comps.items(), key=lambda kv: (-kv[1], kv[0]))[0][0]
        return _humanize(key.rsplit("/", 1)[-1])[:60]
    return _humanize(cap.code) or "Other"


async def name_capabilities(run: Run, u: Understanding, brief: Brief) -> None:
    brief.stats.setdefault("removed_sentences", 0)
    actor_ids = {a.id for a in brief.actors}
    actor_lines = "\n".join(f"{a.id}: {a.name}" for a in brief.actors)
    n = run.settings.consensus_votes
    for cap in brief.capabilities:
        items = capability_items(u, brief, cap)
        ref_text = {ref: text for ref, text, _ in items}
        exact = {ref: ex for ref, _, ex in items}
        answers: list[CapVote | None] = []
        if items:
            calls = [run.call_json(_cap_prompt(v, _rotate(items, v, n), actor_lines, run.settings.language),
                                   CapVote, step="brief.capability", temperature=0.2) for v in range(n)]
            answers = await run.gather("brief.capability", calls)
        valid = [a for a in answers if a is not None]
        kept: list[list[tuple[str, frozenset[str]]]] = []
        for a in valid:
            row = []
            for s in _sentences(a.description):
                if verify_sentence(s, ref_text, u=u, cap=cap):
                    row.append((s, frozenset(REF_RE.findall(s))))
                else:
                    brief.stats["removed_sentences"] += 1
            kept.append(row)
        names = [a.name.strip() for a in valid]
        m = _medoid(names, CONSENSUS_MIN)
        fallback = False
        # run 5: three wordings of one capability rarely reach 0.4; a vote sharing a word with another vote is kept
        # as an inferred name (votes with no common word still fall back, AC-72)
        loose = _medoid(names, 1e-9) if m is None else None
        if m is not None:
            cap.name = names[m][:60]
        else:
            if loose is not None and names[loose]:
                cap.name = names[loose][:60]     # a model name marked inferred reads better than an entity identifier
            elif not cap.name:                   # I8 / FA-BRF-12: the group's own hint, never an empty name
                cap.name = _fallback_name(u, cap)
                fallback = True
            _new_unknown(brief, "capability_naming", cap.id, status="open",
                         question=f"Which business capability do the labels of {cap.id} describe?",
                         impact=max(1, len(cap.entries)))
        chosen = m if m is not None and kept[m] else next((i for i, row in enumerate(kept) if row), None)
        if chosen is None:
            cap.description = ""
            cap.confidence = "unknown"
        else:
            row = kept[chosen]
            cap.description = " ".join(s for s, _ in row)
            others = {r for i, rows in enumerate(kept) if i != chosen for _, rs in rows for r in rs}
            confirmed = all(all(exact[r] for r in rs) and bool(rs & others) for _, rs in row)
            cap.confidence = "confirmed" if confirmed and m is not None else "inferred"
        if fallback:
            cap.confidence = "unknown"
        counts = Counter(a for v in valid for a in set(v.actors))
        named = {a for a, c in counts.items() if c >= 2}
        cap.actors = sorted((named | _permission_actors(u, cap)) & actor_ids)


# ---------- entity names (FA-BRF-11) ----------

def _entity_block(u: Understanding, ent: BriefEntity) -> str:
    fact = u.fact(ent.id)
    attrs = fact.attrs if fact else {}
    cols = ", ".join(f"{d.get('name', '')} {d.get('type', '')}".strip()
                     for d in attrs.get("fields") or [] if isinstance(d, dict))
    table = attrs.get("table")
    comments = [str(c.attrs["comment"]) for c in u.facts_of("data.column")
                if table and c.attrs.get("table") == table and c.attrs.get("comment")]
    tops = sorted((lb for lb in u.labels.get(ent.id, []) if lb.cls == "thing"),
                  key=lambda lb: (-lb.origin, -lb.score, lb.text))[:2]
    labels = "|".join(lb.text for lb in tops)
    return (f'<entity id="{ent.name}" labels="{labels}">\n'
            f"columns: {cols}\ncomments: {' '.join(comments)}\n</entity>")


def _entity_prompt(body: str, language: str) -> str:
    return (
        "SYSTEM You name the business entities of a software system from evidence. Use only the entity blocks. "
        'JSON only: {"items": [{"id": entity id, "business_name": the name a business user would use, in '
        + language + ', "description": one or two sentences, each ending with the [E<n>] of its entity block}]}.\n'
        f"USER <entities>\n{body}\n</entities>\n"
        'Answer with exactly this JSON shape: {"items": [{"id": "string", "business_name": "string", '
        '"description": "string"}]}'
    )


async def name_entities(run: Run, u: Understanding, brief: Brief) -> None:
    brief.stats.setdefault("removed_sentences", 0)
    n = run.settings.consensus_votes
    for start in range(0, len(brief.entities), ENTITY_CHUNK):
        chunk = brief.entities[start:start + ENTITY_CHUNK]
        blocks = [_entity_block(u, e) for e in chunk]
        body = "\n".join(f"[E{k}] {blk}" for k, blk in enumerate(blocks, 1))
        prompt = _entity_prompt(body, run.settings.language)
        answers = await run.gather("brief.entity", [
            run.call_json(prompt, EntityVote, step="brief.entity", temperature=0.2) for _ in range(n)])
        votes = [a for a in answers if a is not None]
        for k, (ent, blk) in enumerate(zip(chunk, blocks), 1):
            items = [it for v in votes for it in v.items if it.id == ent.name]
            names = [it.business_name.strip() for it in items if it.business_name.strip()]
            counts = Counter(norm_name(x) for x in names)
            shared = [x for x in names if counts[norm_name(x)] >= 2]
            if shared:
                ent.business_name = shared[0]
            else:
                top = top_business_label([lb for lb in u.labels.get(ent.id, []) if lb.cls == "thing"])
                ent.business_name = top.text if top else ent.name
            refs = {f"E{k}": blk}
            for it in items:
                sents = _sentences(it.description)
                ok = [verify_sentence(s, refs, u=u, cap=None) for s in sents]
                brief.stats["removed_sentences"] += ok.count(False)
                if sents and all(ok):
                    ent.description = " ".join(sents)
                    break


# ---------- purpose and domain (FA-BRF-14) ----------

def _purpose_prompt(lines: str, repo_purpose: str, language: str) -> str:
    return (
        "SYSTEM You state the purpose and the business domain of a software system from its capabilities. "
        "Use only the items. Every sentence ends with a [C<n>] reference. "
        'JSON only: {"purpose": one or two sentences in ' + language + ', "domain": one or two sentences}.\n'
        f"USER <capabilities>\n{lines}\n</capabilities><repo>\n{repo_purpose}\n</repo>\n"
        'Answer with exactly this JSON shape: {"purpose": "string", "domain": "string"}'
    )


def _keep_text(text: str, refs: dict[str, Any], u: Understanding, brief: Brief) -> str:
    kept = []
    for s in _sentences(text):
        if verify_sentence(s, refs, u=u, cap=None):
            kept.append(s)
        else:
            brief.stats["removed_sentences"] += 1
    return " ".join(kept)


async def name_purpose(run: Run, u: Understanding, brief: Brief) -> None:
    brief.stats.setdefault("removed_sentences", 0)
    refs: dict[str, Any] = {f"C{i}": c for i, c in enumerate(brief.capabilities, 1)}
    lines = "\n".join(f"[C{i}] {c.name}: {c.description}" for i, c in enumerate(brief.capabilities, 1))
    summary = u.repo_summary
    prompt = _purpose_prompt(lines, summary.purpose if summary else "", run.settings.language)
    answers = await run.gather("brief.purpose", [
        run.call_json(prompt, PurposeVote, step="brief.purpose", temperature=0.2)
        for _ in range(run.settings.consensus_votes)])
    kept = [(_keep_text(a.purpose, refs, u, brief), _keep_text(a.domain, refs, u, brief))
            for a in answers if a is not None]
    with_purpose = [i for i, (p, _) in enumerate(kept) if p]
    m = _medoid([kept[i][0] for i in with_purpose], CONSENSUS_MIN)
    if m is not None:
        purpose, domain = kept[with_purpose[m]]
        brief.purpose = TextItem(text=purpose, confidence="inferred")
        brief.domain = TextItem(text=domain, confidence="inferred")
    else:  # FA-BRF-14 fallback: the repo summary
        brief.purpose = TextItem(text=summary.purpose if summary else "", confidence="inferred")
        brief.domain = TextItem(text=summary.domain if summary else "", confidence="inferred")


# ---------- glossary (FA-BRF-15, PC-13) ----------

GLOSSARY_KINDS = ("data.entity", "data.enum", "data.column", "config.value")


def _term_block(u: Understanding, term: str) -> str:
    """FA-BRF-15: the term with up to 3 identifiers that contain it and up to 2 labels found next to it."""
    found: list[tuple[str, str, str]] = []              # (identifier, path:line, node id for its labels)
    for fn in sorted(u.functions.values(), key=lambda f: f.id):
        if term in fn.qualified:
            found.append((fn.qualified, f"{fn.path}:{fn.start}", fn.id))
    for f in sorted(u.facts, key=lambda f: f.id):
        if f.kind in GLOSSARY_KINDS and term in f.key and len(f.key) <= 80:
            found.append((f.key, f"{f.path}:{f.start}", f.id))
    found = list(dict.fromkeys(found))[:3]
    labels: list[str] = []
    for _, _, node in found:
        for lb in u.labels.get(node, []):
            if not (lb.lang == "" and lb.origin == IDENT_WEIGHT) and lb.text not in labels:
                labels.append(lb.text)
    lines = [f"<term>{term}</term>"]
    lines += [f'<identifier at="{at}">{ident}</identifier>' for ident, at, _ in found]
    lines += [f"<label>{t}</label>" for t in labels[:2]]
    return "\n".join(lines)


async def build_glossary(run: Run, u: Understanding, brief: Brief) -> None:
    brief.stats.setdefault("removed_sentences", 0)
    for start in range(0, len(brief.glossary), GLOSSARY_CHUNK):
        chunk = brief.glossary[start:start + GLOSSARY_CHUNK]
        body = "\n".join(_term_block(u, g.term) for g in chunk)
        prompt = ("SYSTEM You give the meaning of each abbreviation in a software system. Use only the identifiers and labels "
                  'given with each term. JSON only: {"items": [{"term": the term, "meaning": its meaning in '
                  + run.settings.language + '}]}.\nUSER <terms>\n' + body + "\n</terms>\n"
                  'Answer with exactly this JSON shape: {"items": [{"term": "string", "meaning": "string"}]}')
        answers = await run.gather("brief.glossary", [
            run.call_json(prompt, GlossVote, step="brief.glossary", temperature=0.2)
            for _ in range(run.settings.consensus_votes)])
        votes = [{it.term: it.meaning.strip() for it in a.items} for a in answers if a is not None]
        for g in chunk:
            means = [v[g.term] for v in votes if v.get(g.term)]
            counts = Counter(norm_name(m) for m in means)
            win = next((m for m in means if counts[norm_name(m)] >= 2), None)
            if win:
                g.meaning = win
                g.confidence = "inferred"
            else:
                _new_unknown(brief, "abbreviation", g.term, status="open",
                             question=f"What does {g.term} stand for?")


# ---------- unknowns (FA-BRF-30) ----------

def _config_names(u: Understanding) -> list[str]:
    return [str(f.attrs["name"]) for f in u.facts_of("config.value") if f.attrs.get("name")]


def _contract_var(raw: str, config_names: list[str]) -> str:
    m = _VAR_RE.search(raw)
    if m:
        return m.group(1)
    return next((name for name in config_names if name in raw), raw)


def _component_fids(u: Understanding, key: str) -> list[str]:
    out = []
    for fid, fn in u.functions.items():
        meta = u.files.get(fn.path)
        if meta is not None and meta.component == key:
            out.append(fid)
    return out


def _column_default(u: Understanding, table: Any, field_name: str, item: dict) -> str | None:
    if item.get("default") is not None:
        return str(item["default"]).strip("'\"")
    for c in u.facts_of("data.column"):
        if table and c.attrs.get("table") == table and c.key.split(".")[-1] == field_name \
                and c.attrs.get("default") is not None:
            return str(c.attrs["default"]).strip("'\"")
    return None


def _as_list(v: Any) -> list[str]:
    if v is None:
        return []
    return [v] if isinstance(v, str) else [str(x) for x in v]


def raise_unknowns(u: Understanding, brief: Brief) -> None:
    linked = {(e.src, e.line) for e in u.edges if e.kind == "link"}
    config_names = _config_names(u)
    for f in u.facts_of("contract.http.consumes"):
        if (f.fn, f.start) in linked:
            continue
        raw = str(f.attrs.get("path", ""))
        if "${" in raw or any(name in raw for name in config_names):
            var = _contract_var(raw, config_names)
            _new_unknown(brief, "unresolved_contract", f.id, status="open",
                         question=f"What value does {var} have?", impact=_impact(u, brief, f.id),
                         evidence=[f.id])
    for key, comp in u.components.items():
        summary = u.component_summaries.get(key)
        generic = key.rsplit("/", 1)[-1] in GENERIC_NAMES and len(comp.files) >= GENERIC_MIN_FILES
        if (summary is not None and summary.degraded) or generic:
            subject = f"component:{key}"
            _new_unknown(brief, "component_purpose", subject, status="open",
                         question=f"What is the responsibility of {key}?",
                         impact=len(_component_fids(u, key)))
    for ent in u.facts_of("data.entity"):
        if not any(lb.score >= 0.5 for lb in u.labels.get(ent.id, [])):
            _new_unknown(brief, "entity_meaning", ent.id, status="report_only",
                         impact=_impact(u, brief, ent.id))
    for e in sorted(u.entries, key=lambda x: x.id):
        labels = u.labels.get(e.handler, [])
        has_label = any(lb.score > 0.3 and not (lb.lang == "" and lb.origin == IDENT_WEIGHT) for lb in labels)
        if e.write and not e.entities and not has_label:
            _new_unknown(brief, "orphan_entry", e.id, status="report_only", impact=_impact(u, brief, e.id))
    transitions = u.facts_of("rule.state_transition")
    enums = {f.key: [str(v) for v in f.attrs.get("values") or []] for f in u.facts_of("data.enum")}
    for ent in u.facts_of("data.entity"):
        for item in ent.attrs.get("fields") or []:
            if not isinstance(item, dict) or item.get("type") not in enums:
                continue
            field_name = str(item.get("name", ""))
            initial = _column_default(u, ent.attrs.get("table"), field_name, item)
            for value in enums[str(item["type"])]:
                incoming = [t for t in transitions
                            if t.attrs.get("entity") == ent.key and t.attrs.get("field") in (None, field_name)
                            and value in _as_list(t.attrs.get("to"))]
                if value != initial and not incoming:
                    subject = f"{ent.key}.{field_name}:{value}"
                    _new_unknown(brief, "state_gap", subject, status="report_only",
                                 impact=_impact(u, brief, ent.id))
    for t in transitions:
        if not _as_list(t.attrs.get("from")):
            _new_unknown(brief, "state_gap", t.id, status="report_only", impact=_impact(u, brief, t.id))
    perms = u.facts_of("auth.permission")
    enforced = {(p.attrs.get("subject"), p.attrs.get("object")) for p in perms if p.attrs.get("layer") == "api"}
    entries = {e.id: e for e in u.entries}
    for p in perms:
        if p.attrs.get("layer") != "ui":
            continue
        subject, obj = p.attrs.get("subject"), p.attrs.get("object")
        entry = entries.get(f"ui_action:{obj}")
        if entry is None:
            granted = (subject, obj) in enforced
        else:  # FA-BRF-30: the endpoint the action reaches must carry the same role's permission
            names = {u.functions[fid].qualified for fid in entry.reach if fid in u.functions}
            granted = any((subject, n) in enforced for n in names)
        if not granted:
            _new_unknown(brief, "ui_only_permission", p.id, status="report_only")
    for e in u.entries:
        if e.truncated:
            _new_unknown(brief, "truncated_flow", e.id, status="report_only", impact=_impact(u, brief, e.id))


def _windows(snap: Snapshot) -> list[tuple[str, str]]:
    """Seven-line windows (every start line) of the config-like files; `.env*` basenames are skipped."""
    out: list[tuple[str, str]] = []
    for path, f in snap.items():
        name = posixpath.basename(path)
        if name.startswith(".env") or not any(fnmatch.fnmatchcase(name, p) for p in EXCERPT_FILES):
            continue
        n = len(f.lines)
        for a in range(1, max(1, n - 6) + 1):
            b = min(n, a + 6)
            out.append((f"{path}:{a}-{b}", "\n".join(f.lines[a - 1:b])))
    return out


def _top_windows(snap: Snapshot, query: str) -> dict[str, str]:
    windows = _windows(snap)
    if not windows or not query:
        return {}
    scores = bm25_scores(ident_words(query), [ident_words(text) for _, text in windows])
    ranked = sorted(range(len(windows)), key=lambda i: -scores[i])[:5]
    return {windows[i][0]: windows[i][1] for i in ranked if scores[i] > 0}


EXCERPT_LINES = 40     # RR4: an excerpt is the enclosing function, cut to this many lines


def _component_excerpts(u: Understanding, snap: Snapshot, key: str) -> dict[str, str]:
    fids = _component_fids(u, key)
    if not fids:
        return {}
    fidset = set(fids)
    fan = fan_in(u.edges)
    callers = sorted({e.src for e in u.edges if e.kind == "call" and e.dst in fidset},
                     key=lambda s: (-fan.get(s, 0), s))[:10]
    out: dict[str, str] = {}
    for cid in callers:
        fn = u.functions.get(cid)
        f = snap.get(fn.path) if fn else None
        if fn and f and 0 < fn.start <= len(f.lines):
            end = max(fn.start, min(fn.end, fn.start + EXCERPT_LINES - 1, len(f.lines)))
            out[f"{fn.path}:{fn.start}-{end}"] = "\n".join(f.lines[fn.start - 1:end])
    for t in u.facts_of("test.case"):
        if fidset & set(t.attrs.get("targets") or []):
            out[f"{t.path}:{t.start}-{t.end}"] = str(t.attrs.get("name") or t.key.split(":")[-1])
    return out


def _excerpts(u: Understanding, snap: Snapshot, brief: Brief, k: Unknown) -> dict[str, str]:
    if k.kind == "unresolved_contract":
        fact = u.fact(k.subject)
        raw = str(fact.attrs.get("path", "")) if fact else ""
        return _top_windows(snap, _contract_var(raw, _config_names(u)))
    if k.kind == "component_purpose":
        return _component_excerpts(u, snap, k.subject.split(":", 1)[-1])
    cap = next((c for c in brief.capabilities if c.id == k.subject), None)
    if cap is None:
        return {}
    entry_ids = set(cap.entries)
    nodes = {e.handler for e in u.entries if e.id in entry_ids} | set(cap.entities)
    out: dict[str, str] = {}
    for node in sorted(nodes):
        texts = [lb.text for lb in u.labels.get(node, [])]
        if texts:
            out[node] = "\n".join(texts)
    return out


def _question_prompt(question: str, excerpts: dict[str, str]) -> str:
    body = "\n".join(f'<excerpt label="{label}">\n{text}\n</excerpt>' for label, text in excerpts.items())
    return (
        "SYSTEM You answer one question about a software system. Use only the excerpts. "
        'JSON only: {"answer": a short answer, "quote": text copied exactly from one excerpt, '
        '"label": that excerpt\'s label}. If the excerpts do not answer it, answer "' + NOT_IN_EXCERPTS + '".\n'
        f"USER Question: {question}\n{body}\n"
        'Answer with exactly this JSON shape: {"answer": "string", "quote": "string", "label": "string"}'
    )


def _apply_answer(u: Understanding, brief: Brief, k: Unknown) -> None:
    """I8 / FA-BRF-32: a resolved answer reaches the digest and the later prompts, as `inferred`."""
    if k.kind == "capability_naming":
        cap = next((c for c in brief.capabilities if c.id == k.subject), None)
        if cap is not None and k.answer:
            cap.name = k.answer[:60]
            cap.confidence = "inferred"
    elif k.kind == "component_purpose" and k.answer:
        key = k.subject.split(":", 1)[-1]
        cs = u.component_summaries.get(key)
        if cs is None:
            u.component_summaries[key] = ComponentSummary(key=key, purpose=k.answer, degraded=True)
        elif cs.degraded or not cs.purpose:
            cs.purpose = k.answer


async def resolve_unknowns(run: Run, u: Understanding, snap: Snapshot, brief: Brief) -> None:
    """FA-BRF-31: one grounded question each; accepted only with a quote that occurs in its excerpt."""
    open_ks = [k for k in brief.unknowns if k.kind in RESOLVABLE and k.status == "open"]
    for k in sorted(open_ks, key=lambda x: -x.impact)[:run.settings.max_questions]:
        excerpts = _excerpts(u, snap, brief, k)
        budget = run.settings.B("summarizer")
        while excerpts and tok(_question_prompt(k.question, excerpts)) > budget:
            excerpts.pop(next(reversed(excerpts)))      # last excerpts are the least ranked
        try:
            ans = await run.call_json(_question_prompt(k.question, excerpts), Answer,
                                      step="brief.question", temperature=0.2)
        except Exception as e:  # noqa: BLE001 - an unanswered question stays open
            logger.warning("brief.question failed: %s", type(e).__name__)
            run.failures["brief.question"] += 1
            continue
        if ans is None:
            continue
        text = ans.answer.strip()
        if not text or text.lower() == NOT_IN_EXCERPTS:
            continue
        source = excerpts.get(ans.label)
        quote = norm_ws(ans.quote)
        if source is not None and quote and quote in norm_ws(source):
            k.status = "resolved"
            k.answer = text
            k.evidence = [ans.label]
            _apply_answer(u, brief, k)


# ---------- digest (FA-BRF-32) ----------

def _first_sentence(text: str) -> str:
    sents = _sentences(text)
    return sents[0] if sents else ""


def make_digest(brief: Brief, max_tokens: int = 1500) -> str:
    open_questions = sum(1 for k in brief.unknowns if k.status == "open")
    kept = sorted(brief.capabilities, key=lambda c: (-len(c.entries), c.code))

    def render(caps: list[Capability]) -> str:
        lines = [
            f"Purpose: {brief.purpose.text}",
            f"Domain: {brief.domain.text}",
            f"Actors: {', '.join(a.name for a in brief.actors)}",
            "Capabilities:",
            *[f"- {c.code} {c.name}: {_first_sentence(c.description)}" for c in caps],
            f"Entities: {', '.join(e.business_name or e.name for e in brief.entities)}",
            f"External systems: {', '.join(x.name for x in brief.external_systems)}",
            f"Open questions: {open_questions}",
        ]
        return "\n".join(lines)

    text = render(kept)
    while tok(text) > max_tokens and kept:
        kept.pop()  # the list is sorted by entry count, so the last capability has the fewest
        text = render(kept)
    return text


# ---------- orchestration ----------

async def build_brief(run: Run, u: Understanding, snap: Snapshot) -> Brief:
    b = build_skeleton(u)
    await name_capabilities(run, u, b)
    await name_entities(run, u, b)
    await name_purpose(run, u, b)
    await build_glossary(run, u, b)
    raise_unknowns(u, b)
    await resolve_unknowns(run, u, snap, b)
    b.digest = make_digest(b)
    return b
