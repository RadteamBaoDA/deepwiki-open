"""System Brief skeleton (FA section 3.2): actors, capabilities, entities, external systems, key flows,
deployment units, stack and glossary candidates. Pure code, no model call.

Names, descriptions and confidences are filled later by brief_naming (Task 9).
"""
import fnmatch
import hashlib
import posixpath
import re
import unicodedata
from collections import Counter, defaultdict
from collections.abc import Collection
from dataclasses import dataclass, field, replace
from urllib.parse import urlparse

from api.services.wiki.understanding.actors import EXTERNAL_CLIENT, UNKNOWN_USER, ActorClassifier
from api.services.wiki.understanding.graph import norm_http_path
from api.services.wiki.understanding.labels import top_business_label
from api.services.wiki.understanding.model import (
    Actor,
    Brief,
    BriefEntity,
    Capability,
    Entry,
    ExternalSystem,
    Fact,
    GlossaryEntry,
    Label,
    Understanding,
)
from api.services.wiki.understanding.textutil import jaccard, text_words

OTHER = "OTH"
MAX_WRITE_ENTRIES = 12  # FA-BRF-03 rule 5
MAX_GROUPS = 25  # FA-BRF-03 rule 6
MERGE_MIN = 0.3  # FA-BRF-03 rule 4
KEY_FLOWS = 3  # FA-BRF-06
GLOSSARY_MAX = 40  # PC-13
STATUS_RE = re.compile(r"status|state|stage|phase", re.IGNORECASE)
DB_CONFIG_RE = re.compile(r"datasource|database|db\.url|database_url", re.IGNORECASE)
PLACEHOLDER_RE = re.compile(r"\$\{([^}]+)\}")
_VERSION_SEG = re.compile(r"v\d+", re.IGNORECASE)  # G6: api/v1/... prefixes
# same split as textutil._IDENT_RE, but case is kept so upper-case tokens can be told apart
TOKEN_RE = re.compile(r"[A-Z]+(?=[A-Z][a-z])|[A-Z]?[a-z]+|[A-Z]+|\d+")
LANGUAGES = {".py": "Python", ".ts": "TypeScript", ".tsx": "TypeScript", ".js": "JavaScript",
             ".jsx": "JavaScript", ".java": "Java", ".kt": "Kotlin", ".cs": "C#", ".go": "Go",
             ".sql": "SQL", ".html": "HTML"}
BUILD_FILES = ("package.json", "pom.xml", "build.gradle", "build.gradle.kts", "pyproject.toml", "go.mod",
               "Cargo.toml", "*.csproj", "Dockerfile", "docker-compose*.yml")


def _letters(name: str) -> str:
    s = name.replace("đ", "d").replace("Đ", "D")
    s = "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.category(c).startswith("M"))
    return re.sub(r"[^A-Z]", "", s.upper())


def capability_code(name: str, taken: set[str]) -> str:
    """PC-11: first 3 letters, else first 4, else first 3 + digit; short names padded with X."""
    base = _letters(name).ljust(4, "X")
    # ponytail: digits 2..9 per PC-11, then 10..99 so a crowded prefix cannot crash the brief
    options = [base[:3], base[:4]] + [f"{base[:3]}{d}" for d in range(2, 100)]
    for code in options:
        if code not in taken:
            return code
    raise ValueError(f"no free capability code for {name!r}")


def capability_id(basis: str) -> str:
    return "cap-" + hashlib.sha1(basis.encode("utf-8")).hexdigest()[:8]


def status_field(entity: Fact, enums: Collection[str] = frozenset()) -> str | None:
    """First field whose type is an enum key (`enums`) or whose name looks like a status."""
    for item in entity.attrs.get("fields") or []:
        if not isinstance(item, dict):
            continue
        name = str(item.get("name", ""))
        if item.get("type") in enums or STATUS_RE.search(name):
            return name
    return None


@dataclass
class _Group:
    basis: str
    kind: str  # entity | route | component | other
    entity: str | None = None
    route: str | None = None
    hint: str = ""  # last word of the basis, used for the code when there is no entity
    entries: list[Entry] = field(default_factory=list)


class _Ctx:
    def __init__(self, u: Understanding):
        self.u = u
        self.facts = {f.id: f for f in u.facts}
        self._top: dict[str, Label | None] = {}
        self.classifier = ActorClassifier(u)
        self.entry_actor: dict[str, str] = {}   # Q1-B: entry id -> actor name read from its handler chain

    def top_label(self, node: str) -> Label | None:
        if node not in self._top:
            self._top[node] = top_business_label(self.u.labels.get(node, []))
        return self._top[node]

    def component_of_path(self, path: str) -> str:
        meta = self.u.files.get(path)
        return meta.component if meta else (posixpath.dirname(path) or ".")

    def component_of_fn(self, fid: str) -> str | None:
        fn = self.u.functions.get(fid)
        return self.component_of_path(fn.path) if fn else None


def _primary_entity(ctx: _Ctx, e: Entry) -> str | None:
    """FA-BRF-03 rule 1: max weight; ties by word overlap with the entry's top label; then name."""
    if not e.entities:
        return None
    top = ctx.top_label(e.handler)
    top_words = set(text_words(top.text)) if top else set()

    def rank(name: str) -> tuple[int, int, str]:
        words: set[str] = set()
        for lb in ctx.u.labels.get(f"data.entity:{name}", []):
            words |= set(text_words(lb.text))
        return (-e.entities[name], -len(words & top_words), name)

    return min(e.entities, key=rank)


def _route_prefix(ctx: _Ctx, e: Entry) -> str | None:
    fact = ctx.facts.get(e.fact)
    raw = fact.attrs.get("path") if fact else None
    if not raw:
        return None
    path = norm_http_path(str(raw))
    segs = [s for s in path.split("/") if s]
    if not path.startswith("/") or not segs:
        return None
    k = 0  # leading api / rest / v<n> segments: the resource comes after them
    while k < len(segs) and (segs[k].lower() in ("api", "rest") or _VERSION_SEG.fullmatch(segs[k])):
        k += 1
    return "/" + "/".join(segs[:max(2, k + 1)])


def _component_of_entry(ctx: _Ctx, e: Entry) -> str:
    fn = ctx.u.functions.get(e.handler)
    if fn:
        return ctx.component_of_path(fn.path)
    fact = ctx.facts.get(e.fact)
    return ctx.component_of_path(fact.path) if fact else "."


def _initial_groups(ctx: _Ctx) -> dict[str, _Group]:
    """Rules 1 and 2: primary entity; no entity -> screen majority; else route; else component."""
    entries = sorted(ctx.u.entries, key=lambda e: e.id)
    primary = {e.id: _primary_entity(ctx, e) for e in entries}
    votes: dict[str, Counter] = defaultdict(Counter)
    for e in entries:
        if primary[e.id] and e.screen:
            votes[e.screen][primary[e.id]] += 1
    groups: dict[str, _Group] = {}

    def put(group: _Group, e: Entry) -> None:
        groups.setdefault(group.basis, group).entries.append(e)

    for e in entries:
        ent = primary[e.id]
        if ent is None and e.screen in votes:
            ent = min(votes[e.screen], key=lambda n: (-votes[e.screen][n], n))
        if ent:
            put(_Group(f"data.entity:{ent}", "entity", entity=ent, hint=ent), e)
            continue
        prefix = _route_prefix(ctx, e)
        if prefix:
            put(_Group(f"route:{prefix}", "route", route=prefix, hint=prefix.rsplit("/", 1)[-1]), e)
        else:
            comp = _component_of_entry(ctx, e)
            put(_Group(f"component:{comp}", "component", hint=comp.rsplit("/", 1)[-1]), e)
    return groups


def _owners(ctx: _Ctx) -> dict[str, list[str]]:
    owners: dict[str, list[str]] = defaultdict(list)
    for f in ctx.u.facts_of("data.entity"):
        for rel in f.attrs.get("relations") or []:
            if isinstance(rel, dict) and rel.get("kind") == "composition" and rel.get("target"):
                owners[str(rel["target"])].append(f.key)
    return owners


def _nearest_owner_group(name: str, owners: dict[str, list[str]], groups: dict[str, _Group]) -> _Group | None:
    seen = {name}
    cur = name
    while True:  # ponytail: follows the first owner only; fine for the single-owner trees the model emits
        up = [o for o in sorted(owners.get(cur, [])) if o not in seen]
        if not up:
            return None
        cur = up[0]
        seen.add(cur)
        if f"data.entity:{cur}" in groups:
            return groups[f"data.entity:{cur}"]


def _merge_composition(ctx: _Ctx, groups: dict[str, _Group]) -> None:
    """Rule 3: an entity composed by an owner joins the owner's group."""
    owners = _owners(ctx)
    for basis in sorted(groups):
        g = groups.get(basis)
        if g is None or g.kind != "entity":
            continue
        target = _nearest_owner_group(g.entity or "", owners, groups)
        if target is not None:
            target.entries.extend(g.entries)
            del groups[basis]


def _ents(g: _Group) -> set[str]:
    out = {n for e in g.entries for n in e.entities}
    if g.entity:
        out.add(g.entity)
    return out


def _words(ctx: _Ctx, g: _Group) -> set[str]:
    out: set[str] = set()
    for e in g.entries:
        top = ctx.top_label(e.handler)
        if top:
            out |= set(text_words(top.text))
    return out


def _comps(ctx: _Ctx, g: _Group) -> set[str]:
    out: set[str] = set()
    for e in g.entries:
        for fid in e.reach:
            comp = ctx.component_of_fn(fid)
            if comp:
                out.add(comp)
    return out


def _similarity(ctx: _Ctx, a: _Group, b: _Group) -> float:
    return (0.5 * jaccard(_ents(a), _ents(b))
            + 0.3 * jaccard(_words(ctx, a), _words(ctx, b))
            + 0.2 * jaccard(_comps(ctx, a), _comps(ctx, b)))


def _other(groups: dict[str, _Group]) -> _Group:
    return groups.setdefault(OTHER_BASIS, _Group(OTHER_BASIS, "other", hint="other"))


OTHER_BASIS = "other"


def _merge_singletons(ctx: _Ctx, groups: dict[str, _Group]) -> None:
    """Rule 4: a one-entry group joins its most similar group (>= 0.3), else the Other group."""
    for basis in sorted(groups):
        g = groups.get(basis)
        if g is None or g.kind == "other" or len(g.entries) != 1:
            continue
        best: _Group | None = None
        best_sim = -1.0
        for other in sorted(groups.values(), key=lambda h: h.basis):
            if other is g or other.kind == "other":
                continue
            sim = _similarity(ctx, g, other)
            if sim > best_sim:
                best, best_sim = other, sim
        del groups[basis]
        target = best if best is not None and best_sim >= MERGE_MIN else _other(groups)
        target.entries.extend(g.entries)


def _split_by_screen(groups: dict[str, _Group]) -> None:
    """Rule 5: more than 12 write entries -> one group per screen; screenless entries stay together."""
    for basis in sorted(groups):
        g = groups[basis]
        if g.kind == "other" or sum(e.write for e in g.entries) <= MAX_WRITE_ENTRIES:
            continue
        del groups[basis]
        rest: list[Entry] = []
        by_screen: dict[str, list[Entry]] = defaultdict(list)
        for e in g.entries:
            if e.screen:
                by_screen[e.screen].append(e)
            else:
                rest.append(e)
        if rest:
            groups[basis] = replace(g, entries=rest)
        for screen in sorted(by_screen):
            key = f"{basis}#{screen}"
            groups[key] = replace(g, basis=key, entries=by_screen[screen])


def _cap_groups(ctx: _Ctx, groups: dict[str, _Group]) -> None:
    """Rule 6: while more than 25 groups, merge the smallest into its most similar group."""
    while len(groups) > MAX_GROUPS:
        small = min(groups.values(), key=lambda g: (len(g.entries), g.basis))
        others = sorted((h for h in groups.values() if h is not small), key=lambda h: h.basis)
        best = max(others, key=lambda h: _similarity(ctx, small, h))
        best.entries.extend(small.entries)
        del groups[small.basis]


def _actors(ctx: _Ctx) -> list[Actor]:
    u = ctx.u
    out: list[Actor] = []
    roles: dict[str, list[str]] = defaultdict(list)
    for f in u.facts_of("auth.role"):
        roles[f.key].append(f.id)
    for name in sorted(roles):  # one human actor per role
        out.append(Actor(id=f"actor-{name.lower()}", name=name, kind="human", roles=[name],
                         confidence="confirmed", evidence=sorted(set(roles[name]))))
    ctx.entry_actor = {e.id: ctx.classifier.of([e], set(e.reach)) for e in u.entries if e.kind in ("ui_action", "endpoint")}
    named: dict[str, set[str]] = defaultdict(set)
    for e in u.entries:
        if e.id in ctx.entry_actor:
            named[ctx.entry_actor[e.id]].add(e.fact)
    screen_ev = {f.id for f in u.facts_of("ui.screen")} | {e.fact for e in u.entries if e.screen}
    if screen_ev and not roles and (not named or UNKNOWN_USER in named):
        out.append(Actor(id="actor-user", name="User", kind="human", confidence="inferred",
                         evidence=sorted(screen_ev)))
    for name in sorted(named):   # Q1-B: who the handler chain says performs it
        if name == EXTERNAL_CLIENT:
            out.append(Actor(id="actor-external-client", name=name, kind="system", confidence="inferred",
                             evidence=sorted(named[name])))
        elif name != UNKNOWN_USER:
            out.append(Actor(id=f"actor-{re.sub(r'[^a-z0-9]+', '-', name.lower()).strip('-')}", name=name, kind="human",
                             confidence="inferred", evidence=sorted(named[name])))
    job_ev = {f.id for f in u.facts_of("job.scheduled")} | {e.fact for e in u.entries if e.kind == "job"}
    if job_ev:
        out.append(Actor(id="actor-timer", name="Timer", kind="timer", confidence="confirmed",
                         evidence=sorted(job_ev)))
    return out


def _actors_for(ctx: _Ctx, g: _Group, actors: list[Actor]) -> list[str]:
    kinds = {e.kind for e in g.entries}
    names = {ctx.entry_actor.get(e.id) for e in g.entries}
    return [a.id for a in actors
            if (a.kind == "human" and "ui_action" in kinds and (a.roles or a.id == "actor-user"))
            or a.name in names
            or (a.kind == "timer" and "job" in kinds)]


def _entity_name(ctx: _Ctx, name: str) -> str:
    thing = [lb for lb in ctx.u.labels.get(f"data.entity:{name}", []) if lb.cls == "thing"]
    top = top_business_label(thing)
    return top.text if top else name


def _flow_rank(ctx: _Ctx, e: Entry) -> tuple[bool, float, int, str]:
    top = ctx.top_label(e.handler)
    return (not e.write, -(top.score if top else 0.0), -len(e.reach), e.id)


def _capabilities(ctx: _Ctx, groups: dict[str, _Group], actors: list[Actor]) -> list[Capability]:
    """Rule 7: ids from the basis; codes in order of entry count (desc), then id."""
    ordered = sorted(groups.values(), key=lambda g: (-len(g.entries), capability_id(g.basis)))
    taken = {OTHER}
    caps: list[Capability] = []
    for g in ordered:
        if g.kind == "other":
            code = OTHER
        else:
            code = capability_code(g.entity or g.hint, taken)
            taken.add(code)
        entries = sorted(g.entries, key=lambda e: e.id)
        ents = _ents(g)
        caps.append(Capability(
            id=capability_id(g.basis), code=code,
            name=_entity_name(ctx, g.entity) if g.entity else "",
            actors=_actors_for(ctx, g, actors),
            entries=[e.id for e in entries],
            screens=sorted({e.screen for e in entries if e.screen}),
            entities=[f"data.entity:{n}" for n in sorted(ents)],
            key_flows=[e.id for e in sorted(entries, key=lambda e: _flow_rank(ctx, e))[:KEY_FLOWS]],
            evidence=sorted({e.fact for e in entries}),
            primary_entity=g.entity, route_prefix=g.route))
    return caps


def _strs(v) -> list[str]:
    if v is None:
        return []
    if isinstance(v, str):
        return [v]
    return [str(x) for x in v]


def _entities(ctx: _Ctx) -> list[BriefEntity]:
    u = ctx.u
    enums = {f.key: [str(v) for v in f.attrs.get("values") or []] for f in u.facts_of("data.enum")}
    transitions = u.facts_of("rule.state_transition")
    counts = Counter(n for e in u.entries for n in e.entities)
    out: list[BriefEntity] = []
    seen: set[str] = set()
    for f in u.facts_of("data.entity"):
        if f.key in seen:
            continue
        seen.add(f.key)
        states: set[str] = set()
        status = status_field(f, frozenset(enums))
        if status:
            for item in f.attrs.get("fields") or []:
                if isinstance(item, dict) and item.get("name") == status:
                    states |= set(enums.get(item.get("type"), []))
        for t in transitions:
            if t.attrs.get("entity") == f.key:
                states |= set(_strs(t.attrs.get("from"))) | set(_strs(t.attrs.get("to")))
        out.append(BriefEntity(id=f.id, name=f.key, states=sorted(states), confidence="confirmed",
                               evidence=[f.id]))
    return sorted(out, key=lambda b: (-counts[b.name], b.name))


def _external(ctx: _Ctx) -> list[ExternalSystem]:
    """FA-BRF-05: unlinked consumers by host or placeholder, mail/SMS channels, brokers, datasources."""
    u = ctx.u
    linked = {(e.src, e.line) for e in u.edges if e.kind == "link"}
    acc: dict[str, dict] = {}

    def add(name: str, kind: str, direction: str, contract: str, fact_id: str) -> None:
        slot = acc.setdefault(f"ext-{name.lower()}", {"name": name, "kind": kind, "dirs": set(),
                                                       "contracts": set(), "evidence": set()})
        slot["dirs"].add(direction)
        slot["contracts"].add(contract)
        slot["evidence"].add(fact_id)

    for f in u.facts_of("contract.http.consumes"):
        if (f.fn, f.start) in linked:
            continue
        raw = str(f.attrs.get("path", ""))
        host = urlparse(raw).netloc
        ph = PLACEHOLDER_RE.search(raw)
        name = host if host and "$" not in host else (ph.group(1) if ph else "")
        if name:
            add(name, "http", "out", f.key, f.id)
    for f in u.facts_of("notify.send"):
        channel = str(f.attrs.get("channel") or "")
        if channel:
            add(channel, "mail" if channel == "email" else "other", "out", f.key, f.id)
    for kind, direction in (("messaging.producer", "out"), ("messaging.consumer", "in")):
        for f in u.facts_of(kind):
            if u.declared_only(f):   # a declaration is not a connection to an external queue
                continue
            name = str(f.attrs.get("broker") or f.attrs.get("topic") or "")
            if name:
                add(name, "queue", direction, f.key, f.id)
    for f in u.facts_of("config.value"):
        name = str(f.attrs.get("name", ""))
        if name and DB_CONFIG_RE.search(name):
            add(name, "db", "out", f.key, f.id)

    out: list[ExternalSystem] = []
    for ext_id in sorted(acc):
        a = acc[ext_id]
        dirs = a["dirs"]
        out.append(ExternalSystem(
            id=ext_id, name=a["name"], kind=a["kind"],
            direction="both" if len(dirs) > 1 else next(iter(dirs)),
            contracts=sorted(a["contracts"]), confidence="confirmed", evidence=sorted(a["evidence"])))
    return out


def glossary_candidates(u: Understanding) -> list[GlossaryEntry]:
    """PC-13: upper-case tokens (2-5 letters) inside identifiers, in >= 5 identifiers over >= 2 files."""
    idents: set[tuple[str, str]] = set()
    for fn in u.functions.values():
        idents.add((fn.path, fn.name))
    for f in u.facts_of("data.entity"):
        idents.add((f.path, f.key))
    for f in u.facts_of("data.column"):
        idents.add((f.path, f.key.split(".")[-1]))
    for f in u.facts_of("ui.field"):
        idents.add((f.path, str(f.attrs.get("name") or f.key.split(".")[-1])))
    hits: dict[str, set[tuple[str, str]]] = defaultdict(set)
    for path, ident in idents:
        for tok in set(TOKEN_RE.findall(ident)):
            if 2 <= len(tok) <= 5 and tok.isupper():
                hits[tok].add((path, ident))
    cands = [(tok, s) for tok, s in hits.items() if len(s) >= 5 and len({p for p, _ in s}) >= 2]
    cands.sort(key=lambda t: (-len(t[1]), t[0]))
    return [GlossaryEntry(term=tok, meaning="", source="identifiers", confidence="unknown")
            for tok, _ in cands[:GLOSSARY_MAX]]


def _stack(u: Understanding) -> list[str]:
    langs = set()
    for path, meta in u.files.items():
        ext = posixpath.splitext(path)[1].lower()
        if not meta.skipped and ext in LANGUAGES:
            langs.add(LANGUAGES[ext])
    return sorted(langs)


def _deployment_units(u: Understanding) -> list[str]:
    units = set()
    for path, meta in u.files.items():
        name = posixpath.basename(path)
        if not meta.skipped and any(fnmatch.fnmatchcase(name, pat) for pat in BUILD_FILES):
            units.add(posixpath.dirname(path) or ".")
    return sorted(units)


def build_skeleton(u: Understanding) -> Brief:
    ctx = _Ctx(u)
    groups = _initial_groups(ctx)
    _merge_composition(ctx, groups)
    _merge_singletons(ctx, groups)
    _split_by_screen(groups)
    _cap_groups(ctx, groups)
    actors = _actors(ctx)
    caps = _capabilities(ctx, groups, actors)
    entities = _entities(ctx)
    external = _external(ctx)
    glossary = glossary_candidates(u)
    return Brief(
        actors=actors, capabilities=caps, entities=entities, external_systems=external,
        deployment_units=_deployment_units(u), stack=_stack(u), glossary=glossary,
        stats={"entries": len(u.entries), "actors": len(actors), "capabilities": len(caps),
               "entities": len(entities), "external_systems": len(external),
               "glossary_candidates": len(glossary)})
