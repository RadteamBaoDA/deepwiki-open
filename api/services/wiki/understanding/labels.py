"""Business labels (FA section 2): user-visible wording moved along the graph with a per-hop weight.

Pure code, no model call. Labels are not propagated from test names or guard messages (PC-10).
"""
import re
from collections import defaultdict

from api.services.wiki.understanding.graph import resolve_action_handler
from api.services.wiki.understanding.model import Fact, Label, Understanding
from api.services.wiki.understanding.textutil import ident_words, jaccard, text_words

HOP_WEIGHT = 0.7
MAX_HOPS = 4
IDENT_WEIGHT = 0.3
SHARED_ACTIONS = 5  # FA-LBL-04: a function reached from more actions keeps only its identifier label
TOP_LABELS = 3  # FA-LBL-05
FIELD_TO_COLUMN = 0.49  # field -> DTO -> entity attribute -> column: 2 hops (PC-10)
TITLE_TO_ENTITY = 0.7  # screen title -> entity: 1 hop (FA-LBL-03)

_Key = tuple[str, str, str]  # (node id, class, text)


def node_of(f: Fact) -> str:
    return f.id


def _primary(lang: str) -> str:
    """Primary language subtag, lower-cased: 'en-us' and 'en_US' -> 'en'."""
    return re.split(r"[-_]", lang, maxsplit=1)[0].lower()


def _candidates(u: Understanding, key: str, path: str | None) -> list[Fact]:
    """Catalog facts for a key: exact key; else the file's namespaces; else a suffix match (one key only)."""
    texts = [f for f in u.facts if f.kind == "ui.text" and "text" in f.attrs]
    hits = [f for f in texts if f.attrs.get("key") == key]
    if hits:
        return hits
    for ns in (u.i18n_ns.get(path, []) if path else []):
        hits = [f for f in texts if f.attrs.get("key") == f"{ns}.{key}"]
        if hits:
            return hits
    hits = [f for f in texts if str(f.attrs.get("key", "")).endswith("." + key)]
    return hits if len({f.attrs["key"] for f in hits}) == 1 else []


def fact_for_key(u: Understanding, key: str, language: str, path: str | None = None) -> Fact | None:
    """The catalogue fact `text_for_key` takes its text from (same order of choice); None when the key has none."""
    hits = sorted(_candidates(u, key, path), key=lambda f: f.path)
    if not hits:
        return None
    default = "en" if any(_primary(str(f.attrs.get("lang", ""))) == "en" for f in hits) else "default"
    for want in (language, default):
        for f in hits:
            if _primary(str(f.attrs.get("lang", ""))) == _primary(want):
                return f
    return hits[0]


def text_for_key(u: Understanding, key: str, language: str, path: str | None = None) -> tuple[str, str] | None:
    """(text, lang) of the i18n ui.text with this key: wiki language, then default locale, then any."""
    hits = sorted(_candidates(u, key, path), key=lambda f: f.path)
    if not hits:
        return None
    default = "en" if any(_primary(str(f.attrs.get("lang", ""))) == "en" for f in hits) else "default"
    for want in (language, default):
        for f in hits:
            if _primary(str(f.attrs.get("lang", ""))) == _primary(want):
                return f.attrs["text"], want
    return hits[0].attrs["text"], hits[0].attrs.get("lang", "")


def _text(u: Understanding, attrs: dict, key_attr: str | None, text_attr: str,
          language: str, path: str | None = None) -> tuple[str, str] | None:
    key = attrs.get(key_attr) if key_attr else None
    if key:
        hit = text_for_key(u, key, language, path)
        if hit:
            return hit
    text = attrs.get(text_attr)
    return (text, language) if text else None


def _is_ident(label: Label) -> bool:
    return label.lang == "" and label.origin == IDENT_WEIGHT


def _rank(lb: Label) -> tuple[int, float, str]:
    """Tier 1 = user-visible wording (origin >= 0.9), tier 2 = messages, test names, doc headings."""
    return (1 if lb.origin >= 0.9 else 2, -lb.score, lb.text)


def top_business_label(labels: list[Label]) -> Label | None:
    """FA-LBL-05 / PC-10: first by tier, then highest score, identifier labels excluded."""
    cands = [lb for lb in labels if not _is_ident(lb)]
    if not cands:
        return None
    return min(cands, key=_rank)


def screen_name(u: Understanding, key: str) -> str:
    """L2: the label of a screen: its title text (`ui.text` role title), else its route, else the component name as
    words (`TaskForm` -> `Task form`). A message or any other text is never a screen label."""
    top = top_business_label(u.labels.get(f"ui.screen:{key}", []))
    if top:
        return top.text
    bare = re.sub(r"^screen[:.]", "", str(key))
    route = next((r.key for r in u.facts_of("ui.route") if str(r.attrs.get("component") or "") in (key, bare)
                  and r.key), None)
    if route:
        return str(route)
    words = " ".join(ident_words(bare))
    return (words[:1].upper() + words[1:]) or str(key)


def _spread(out: dict[str, list[str]], node: str, hop: int, path: set[str],
            found: list[tuple[str, int]]) -> None:
    """Simple paths from `node` (reached at `hop`) along call/link edges; every path counts (FA-LBL-04)."""
    # ponytail: enumerates every simple path up to MAX_HOPS; exponential only in very high fan-out.
    for dst in out.get(node, []):
        if dst in path or hop >= MAX_HOPS:
            continue
        found.append((dst, hop + 1))
        _spread(out, dst, hop + 1, path | {dst}, found)


def compute_labels(u: Understanding, *, language: str = "en") -> dict[str, list[Label]]:
    functions = u.functions
    out: dict[str, list[str]] = defaultdict(list)
    for e in u.edges:
        out[e.src].append(e.dst)
    for targets in out.values():
        targets[:] = sorted(set(targets))
    columns = u.facts_of("data.column")
    entities = u.facts_of("data.entity")
    acc: dict[_Key, dict] = {}
    titles: list[tuple[str, str, str, str]] = []  # (screen, text, lang, fact id)

    def add(node: str, cls: str, text: str, lang: str, weight: float, origin: float, src: str) -> None:
        a = acc.setdefault((node, cls, text), {"miss": 1.0, "origin": 0.0, "sources": set(), "lang": lang})
        a["miss"] *= 1 - weight
        a["origin"] = max(a["origin"], origin)
        a["sources"].add(src)

    messages = {(f.path, f.attrs.get("key")) for f in u.facts if f.kind == "ui.message" and f.attrs.get("key")}
    for f in u.facts:
        a = f.attrs
        if f.kind == "ui.action":  # FA-LBL-01 button/menu label; FA-LBL-03 action -> handler -> ...
            got = _text(u, a, "label_key", "label", language, f.path)
            if not got:
                continue
            text, lang = got
            add(f.id, "operation", text, lang, 1.0, 1.0, f.id)
            handler = resolve_action_handler(f, functions)
            if handler:
                found: list[tuple[str, int]] = [(handler, 1)]
                _spread(out, handler, 1, {handler}, found)
                for node, hop in found:
                    add(node, "operation", text, lang, HOP_WEIGHT ** hop, 1.0, f.id)
        elif (f.kind == "ui.text" and a.get("role") == "title" and a.get("screen")
              and (f.path, a.get("key")) not in messages):   # L2: a message key is never a screen title
            got = _text(u, a, "key", "text", language, f.path)
            if got:
                titles.append((a["screen"], got[0], got[1], f.id))
                add(f"ui.screen:{a['screen']}", "thing", got[0], got[1], 1.0, 1.0, f.id)
        elif f.kind == "ui.field":
            got = _text(u, a, "label_key", "label", language, f.path)
            if not got:
                continue
            text, lang = got
            add(f.id, "thing", text, lang, 1.0, 1.0, f.id)
            name = "".join(ident_words(a.get("name") or f.key.split(".")[-1]))
            for c in columns:
                if name and "".join(ident_words(c.key.split(".")[-1])) == name:
                    add(c.id, "thing", text, lang, FIELD_TO_COLUMN, 1.0, f.id)
        elif f.kind == "data.column":
            got = _text(u, a, None, "comment", language, f.path)
            if got:
                add(f.id, "thing", got[0], got[1], 0.9, 0.9, f.id)
        elif f.kind == "data.table":
            got = _text(u, a, None, "comment", language, f.path)
            if got:
                for e in entities:
                    if e.attrs.get("table") == f.key:
                        add(e.id, "thing", got[0], got[1], 0.9, 0.9, f.id)
        elif f.kind == "rule.guard":
            got = _text(u, a, None, "message", language, f.path)
            if got:
                add(f.id, "operation", got[0], got[1], 0.7, 0.7, f.id)
        elif f.kind == "ui.message":
            got = _text(u, a, "key", "text", language, f.path)
            if got and f.fn:
                add(f.fn, "operation", got[0], got[1], 0.7, 0.7, f.id)
        elif f.kind == "test.case":
            text = " ".join(ident_words(a.get("name") or f.key.split(":")[-1]))
            if text:
                for target in a.get("targets", []):
                    add(target, "operation", text, language, 0.6, 0.6, f.id)
        elif f.kind == "doc.existing":
            for heading in a.get("headings", []):
                words = set(text_words(heading))
                for fn in functions.values():
                    if jaccard(words, set(ident_words(fn.name))) >= 0.5:
                        add(fn.id, "operation", heading, language, 0.4, 0.4, f.id)
                for e in entities:
                    if jaccard(words, set(ident_words(e.key))) >= 0.5:
                        add(e.id, "thing", heading, language, 0.4, 0.4, f.id)

    # FA-LBL-03: screen title -> the entity most used by the screen's entries (summed entry weights).
    for screen, text, lang, src in titles:
        sums: dict[str, int] = defaultdict(int)
        for e in u.entries:
            if e.screen == screen:
                for name, w in e.entities.items():
                    sums[name] += w
        if sums:
            best = max(sorted(sums), key=lambda name: sums[name])
            add(f"data.entity:{best}", "thing", text, lang, TITLE_TO_ENTITY, 1.0, src)

    # Identifier labels: always present on every function (operation) and entity (thing), the fallback.
    ident: dict[str, Label] = {}
    for fn in functions.values():
        text = " ".join(ident_words(fn.name))
        if text:
            ident[fn.id] = Label(text=text, cls="operation", score=IDENT_WEIGHT, origin=IDENT_WEIGHT)
    for e in entities:
        text = " ".join(ident_words(e.key))
        if text:
            ident[e.id] = Label(text=text, cls="thing", score=IDENT_WEIGHT, origin=IDENT_WEIGHT)

    by_node: dict[str, list[Label]] = defaultdict(list)
    for (node, cls, text), a in acc.items():
        by_node[node].append(Label(text=text, lang=a["lang"], cls=cls, score=round(1 - a["miss"], 4),
                                   origin=a["origin"], sources=sorted(a["sources"])))

    result: dict[str, list[Label]] = {}
    for node in sorted(set(by_node) | set(ident)):
        labels = by_node.get(node, [])
        actions = {s for lb in labels if lb.cls == "operation" for s in lb.sources if s.startswith("ui.action:")}
        if len(actions) > SHARED_ACTIONS:  # FA-LBL-04: shared code keeps only its identifier label
            labels = []
        top = sorted(labels, key=_rank)[:TOP_LABELS]
        if node in ident:
            top.append(ident[node])
        if top:
            result[node] = top
    return result
