"""Use cases (FA section 4.1): candidates, ids, steps from a fixed grammar, exceptions and postconditions.

Pure code, no model call. Ids, steps and exceptions are assigned here; a later task only phrases the records.
"""
import ast
import re
from collections import defaultdict, deque
from pathlib import Path
from typing import Any, Literal

from pydantic import BaseModel, Field

from api.services.wiki.understanding.actors import (
    EXTERNAL_CLIENT,
    UNKNOWN_USER,
    ActorClassifier,
    is_role_subject,
)
from api.services.wiki.understanding.branches import _lines, branch_when
from api.services.wiki.understanding.catches import Catches, Remap, Swallow
from api.services.wiki.understanding.fn_rules import STATUS_RE, Rule, caught_types, is_code, norm_target
from api.services.wiki.understanding.graph import (
    WRITE_OPS,
    validator_fns,
    back_walk,
    call_screen_fn,
    class_facts,
    is_call_entry,
    norm_http_path,
)
from api.services.wiki.understanding.guards import guard_form
from api.services.wiki.understanding.textutil import norm_ws
from api.services.wiki.understanding.labels import screen_name, text_for_key, top_business_label
from api.services.wiki.understanding.model import Brief, Edge, Entry, Fact, Understanding
from api.services.wiki.understanding.reach import Reach
from api.services.wiki.understanding.textutil import STOPWORDS, ident_words, is_constant_name, stem, text_words
from api.services.wiki.understanding.ui_errors import UI_EXTS, assigned_error_text, enable_info, fallback_ui_text, find_ui_text, markers, one_error_text, type_statuses, ui_files

STEP_ORDER = {"actor_action": 1, "validate_input": 2, "check": 3, "read": 4, "calculate": 5, "write": 6,
              "transition": 7, "notify": 8, "publish": 8, "call_external": 8, "result": 9}
WALK_KINDS = ("rule.guard", "data.effect", "rule.calculation", "rule.state_transition", "notify.send",
              "messaging.producer", "contract.http.consumes")
FACT_STEP = {"rule.calculation": "calculate", "rule.state_transition": "transition", "notify.send": "notify",
             "messaging.producer": "publish", "contract.http.consumes": "call_external"}
MAX_CALL_VARIANTS = 4   # M7: use cases made from one client call used by several screens
MAX_GUARD_STEPS = 3   # L4: guard checks that stay main-flow steps; the others are exceptions and rules only
SUBMIT_WORDS = ("submit", "save", "confirm")
MAX_STEPS = 12  # FA-UC: more steps than this merge their check steps into one
MAX_EXCEPTIONS = 25
UI_COMPONENT_EXTS = (".tsx", ".jsx", ".vue", ".svelte")
ENDPOINT_ACTOR = EXTERNAL_CLIENT
TIMER_ACTOR = "Timer"
MESSAGE_ACTOR = "Message producer"
GENERIC_CAP = "GEN"  # entries outside every capability
CALL_VERBS = {  # J1: verbs a client call's trigger must agree with, by HTTP method
    "POST": ("create", "add", "new", "submit", "save", "send", "start", "invite", "upload", "import", "confirm"),
    "PUT": ("update", "edit", "save", "change", "rename", "mark", "toggle", "set", "move", "complete", "apply"),
    "PATCH": ("update", "edit", "save", "change", "rename", "mark", "toggle", "set", "move", "complete", "apply"),
    "DELETE": ("delete", "remove", "clear", "revoke", "discard", "cancel"),
    "GET": ("view", "open", "load", "show", "refresh", "search", "filter", "export", "download", "list", "review"),
}
ITEM_ONLY_VERBS = ("review", "open")   # O2: a GET of one item; a list call is not triggered by "Review current task"


class Step(BaseModel):
    id: str
    type: str
    slots: dict[str, Any] = Field(default_factory=dict)
    facts: list[str] = Field(default_factory=list)
    evidence: list[str] = Field(default_factory=list)
    exact: bool = True


class UCException(BaseModel):
    id: str
    kind: Literal["guard", "validation", "permission", "error_handler"]
    rule: str | None = None
    field: str | None = None
    condition: str = ""
    outcome: str
    no_data_change: bool
    facts: list[str] = Field(default_factory=list)
    evidence: list[str] = Field(default_factory=list)
    error_type: str = ""   # L5: exception type as words, when the guard has no message
    when: str = ""   # O4: condition of the branch the guard sits in ("" = on every call)
    status: int = 0   # W3: HTTP status the use case answers with when a catcher on the way remaps the rejection
    caught_by: list[str] = Field(default_factory=list)   # W3: `path:line` of the handlers that changed the result
    ui_text: str = ""   # Q1-C: the text the client shows for this rejection, from its catalogue
    ui_key: str = ""
    ui_evidence: list[str] = Field(default_factory=list)
    redirect: str = ""   # X2/13: the step fails and the person is sent to this location
    checks: int = 0   # X2/13: how many checks end in that redirect
    after: list[Step] = Field(default_factory=list)   # X2/12: failure-path actions the handler of this rejection runs
    envelope: str = ""   # X3/7: the application's literal message of the validation-error answer (the validator text is a detail)
    validator: bool = False   # X2/9: the rejection comes from the validation of a request type (its status is the framework's)
    stored: bool = False   # X1: a consistency check on stored data: no input of this request can trigger it
    also_checked: list[str] = Field(default_factory=list)   # X1/B1b: citations of the same check made again further down
    preempted_by: str = ""   # X1/A3: id of the exception that normally fires first for the same fact
    rule_ref: str = Field(default="", exclude=True)   # X7/1: `rule` before a remapped rule id was dropped from it (the row still words itself from those rules)


class UseCase(BaseModel):
    id: str
    kind: Literal["command", "query"]
    cap: str
    handler: str | None = None
    entries: list[str]
    screen: str | None = None
    entity: str | None = None
    actors: list[str]
    trigger: dict[str, str]
    inputs: list[str] = Field(default_factory=list)
    preconditions: list[dict] = Field(default_factory=list)
    steps: list[Step] = Field(default_factory=list)
    exceptions: list[UCException] = Field(default_factory=list)
    postconditions: list[dict] = Field(default_factory=list)
    rules: list[str] = Field(default_factory=list)
    confidence: str = "confirmed"
    notes: list[str] = Field(default_factory=list)
    title: str = ""
    goal: str = ""
    reach: list[str] = Field(default_factory=list)
    trigger_mode: str = ""   # L3: chooses | submits | starts, for a UI trigger; "" for any other entry
    side_effects: list[str] = Field(default_factory=list)   # L1: entities written after the primary one
    conditional_effects: list[str] = Field(default_factory=list)   # M4: entities written only far away or on a branch
    pre_evidence: dict[str, list[str]] = Field(default_factory=dict)   # O5: precondition kind -> citation labels
    internal_checks: list[str] = Field(default_factory=list)   # Q1: rule ids of guards with no message, code or status
    rule_info: dict[str, dict[str, str]] = Field(default_factory=dict, exclude=True)   # S5: set by phrase_rules
    unreachable: list[str] = Field(default_factory=list)   # Q1: facts the source proves this entry cannot reach, with the proof


def _as_list(v: Any) -> list:
    if v is None:
        return []
    return list(v) if isinstance(v, (list, tuple)) else [v]


def _route_component(u: Understanding, target: str) -> str | None:
    if not target:
        return None
    want = norm_http_path(target)
    for r in u.facts_of("ui.route"):
        comp = r.attrs.get("component")
        if comp and norm_http_path(r.key) == want:
            return str(comp)
    return None


def nav_target(u: Understanding, to: str) -> str | None:
    """M-a: the screen a navigation target opens; a path no `ui.route` fact names at all is an external node `ext:<path>`
    (a route fact without a component keeps the edge out)."""
    if (comp := _route_component(u, to)) or not to:
        return comp
    want = norm_http_path(to)
    return None if any(norm_http_path(r.key) == want for r in u.facts_of("ui.route")) else f"ext:{to.split('?', 1)[0]}"


def screen_graph(u: Understanding) -> tuple[str | None, dict[str, list[str]]]:
    """Root screen (component of route `/`, or of its redirect target) and screen -> screen navigation edges."""
    root = None
    for r in u.facts_of("ui.route"):
        if norm_http_path(r.key) == "":
            target = r.attrs.get("redirect_to")
            root = _route_component(u, str(target)) if target else (str(r.attrs["component"]) if r.attrs.get("component") else None)
            break
    own_ts = {s.path: s.key for s in u.facts_of("ui.screen")}
    graph: dict[str, set[str]] = defaultdict(set)
    for f in u.facts_of("ui.navigation"):
        src = f.attrs.get("screen") or own_ts.get(f.path)
        dst = nav_target(u, str(f.attrs.get("to", "")))
        if src and dst and src != dst:
            graph[str(src)].add(dst)
    return root, {k: sorted(v) for k, v in graph.items()}


def nav_path(root: str | None, graph: dict[str, list[str]], screen: str | None) -> list[str]:
    """Shortest screen path from root (BFS, neighbours in sorted order); [] when unreachable."""
    if root is None or screen is None:
        return []
    if screen == root:
        return [root]
    prev: dict[str, str | None] = {root: None}
    queue = deque([root])
    while queue:
        cur = queue.popleft()
        for nxt in sorted(graph.get(cur, [])):
            if nxt in prev:
                continue
            prev[nxt] = cur
            if nxt == screen:
                path = [nxt]
                while prev[path[-1]] is not None:
                    path.append(prev[path[-1]])  # type: ignore[arg-type]
                return list(reversed(path))
            queue.append(nxt)
    return []


class _Ctx:
    def __init__(self, u: Understanding, rules: list[Rule], language: str = "en"):
        self.u = u
        self.rules = rules
        self.language = language
        self.clause_votes: dict[str, list[frozenset[str]]] = {}   # X3/6: per walk, the dead or-clauses of a kept guard
        self.functions = u.functions
        self.facts_by_fn: dict[str, list[Fact]] = defaultdict(list)
        self.fact_by_id: dict[str, Fact] = {}
        self.fn_of: dict[str, str | None] = {}
        self.fields: dict[str, list[Fact]] = defaultdict(list)
        for f in u.facts:
            self.fact_by_id.setdefault(f.id, f)
            self.fn_of.setdefault(f.id, f.fn)
            if f.fn:
                self.facts_by_fn[f.fn].append(f)
            if f.kind == "ui.field":
                self.fields[str(f.attrs.get("screen"))].append(f)
        for fs in self.fields.values():
            fs.sort(key=lambda g: g.start)
        self.out: dict[str, list[Edge]] = defaultdict(list)
        for e in u.edges:
            self.out[e.src].append(e)
        self.linked = {(e.src, e.line) for e in u.edges if e.kind == "link"}
        self.rule_of: dict[str, Rule] = {}
        for r in rules:
            for fid in r.facts:
                self.rule_of.setdefault(fid, r)
        cf = class_facts(u.facts, u.functions, lambda p: _lines(u.root, p))   # K3: facts of the request/response types a function names
        self.type_facts: dict[str, list[Fact]] = {}
        for fid, pairs in u.type_uses.items():
            hit = {f.id: f for p, c in pairs for f in cf.get((p, c), [])}
            if hit:
                self.type_facts[fid] = sorted(hit.values(), key=lambda f: (f.path, f.start, f.id))
        self.root, self.screens = screen_graph(u)
        self.call_triggers: dict[str, tuple[str, bool, bool, bool, str]] = {}
        self.actor_cls = ActorClassifier(u)
        self.type_status = type_statuses(u)   # Q1-C: exception type -> HTTP status of its error mapping
        self.type_status_by_fn = {fid: type_statuses(u, {fid}) for fid in {f.fn for f in u.facts_of("rule.guard") if f.fn}}
        self.redirects: dict[str, str] = {}   # X2/13: swallowed guard id -> location the handler redirects to
        self.validators = validator_fns(u.functions, lambda p: _lines(u.root, p))   # X1: methods decorated as validators
        self.catches = Catches(u)   # W3: what a catcher on the way to the entry makes of a rejection
        self.endpoint_handlers = {str(f.attrs["handler"]) for f in u.facts_of("contract.http.provides")
                                  if f.attrs.get("handler")}

    def label(self, f: Fact) -> str:
        key = f.attrs.get("label_key")
        if key:
            hit = text_for_key(self.u, str(key), self.language, f.path)   # wave G: the using file names the namespace
            if hit:
                return hit[0]
        return str(f.attrs.get("label") or "")

    def trigger_of_call(self, e: Entry) -> tuple[str, bool, bool, bool, str]:
        if e.id not in self.call_triggers:
            self.call_triggers[e.id] = _call_trigger(self, e)
        return self.call_triggers[e.id]

    def text_of_key(self, key: Any, path: str | None = None) -> str | None:
        hit = text_for_key(self.u, str(key), self.language, path) if key else None
        return hit[0] if hit else None


_TRIGGER_NOISE = frozenset({"on", "handle", "click", "action", "button"})


def _trigger_words(*parts: tuple[str, bool]) -> set[str]:
    """Stemmed words of identifiers (ident=True) and free texts, minus stop words and UI noise words."""
    out: set[str] = set()
    for text, ident in parts:
        for w in (ident_words(text) if ident else text_words(text)):
            if len(w) >= 2 and not w.isdigit() and w not in STOPWORDS and w not in _TRIGGER_NOISE:
                out.add(stem(w))
    return out


def _call_vocab(ctx: "_Ctx", e: Entry) -> tuple[dict[str, tuple[int, bool]], set[str], set[str], list[str]]:
    """The backward walk of a client-call entry, the words its trigger should share, the verbs it must agree with
    (J1) and the client function's name words."""
    u = ctx.u
    fn = ctx.functions.get(e.handler)
    c = ctx.fact_by_id.get(e.fact)
    name_words = ident_words(fn.name) if fn else []
    walk = back_walk(e.handler, u.edges)
    segs = [x for x in norm_http_path(str(c.attrs.get("path", ""))).split("/") if x and "{" not in x] if c else []
    want = _trigger_words((" ".join(name_words), False), *[(x, True) for x in segs])
    # J1: the verb set = the method's class, the function's first word, the literal segments after a `{}`
    method = str(c.attrs.get("method", "") or "").upper() if c else ""
    tail = []
    seen_param = False
    for x in norm_http_path(str(c.attrs.get("path", "")) if c else "").split("/"):
        if x == "{}":
            seen_param = True
        elif x and seen_param:
            tail.append((x, True))
    base = CALL_VERBS.get(method, ())
    if method == "GET" and not seen_param:   # O2: the J1 verb "review" passed for a list call
        base = tuple(v for v in base if v not in ITEM_ONLY_VERBS)
    verbs = _trigger_words((" ".join(base), False), (" ".join(name_words[:1]), False), *tail)
    return walk, want, verbs, name_words


def _call_trigger(ctx: "_Ctx", e: Entry) -> tuple[str, bool, bool, bool, str]:
    """D2.3 trigger of a client-call entry: (label, found in code, path from the screen exact, label is a text of
    the UI (L3), the handler's name words).
    The `ui.action` fact (located in a function of the backward walk or in the screen's file) sharing most words with
    the client function's name and the path's literal segments; no match: the function's name as words."""
    u = ctx.u
    walk, want, verbs, name_words = _call_vocab(ctx, e)
    _, screen_fn = call_screen_fn(e.handler, u.facts, ctx.functions, u.edges)
    exact = screen_fn is not None and walk.get(screen_fn, (0, False))[1]
    screen_path = ctx.functions[screen_fn].path if screen_fn in ctx.functions else None
    best: tuple | None = None
    for a in u.facts_of("ui.action"):
        if a.fn not in walk and not (screen_path and a.path == screen_path):
            continue
        text = ctx.label(a)
        have = _trigger_words((a.key, True), (str(a.attrs.get("label_key") or ""), True), (text, False))
        shared = len(want & have)
        if not have & verbs:  # J2: a candidate must share a verb; shared words only rank the candidates
            continue
        dist = min((abs(a.start - ed.line) for ed in u.edges if ed.kind == "call" and ed.dst in walk
                    and ed.src in ctx.functions and ctx.functions[ed.src].path == a.path), default=10 ** 9)
        rank = (-shared, dist, a.key)
        if best is None or rank < best[0]:
            best = (rank, text or " ".join(ident_words(str(a.attrs.get("label_key") or ""))) or " ".join(ident_words(a.key)),
                    bool(text), " ".join(ident_words(a.key)))
    if best:
        return best[1], True, bool(exact), best[2], best[3]
    return " ".join(name_words), False, bool(exact), False, " ".join(name_words)


def call_variants(ctx: "_Ctx", e: Entry) -> list[tuple[str | None, tuple[str, bool, bool, bool, str]]]:
    """M7: the distinct (screen, trigger action) groups among the callers of a client function, best first, at most
    MAX_CALL_VARIANTS; each is (screen, trigger tuple as `_call_trigger`). Callers are grouped by file; the screen
    is the file's `ui.screen`, else its outermost caller; the trigger is the file's `ui.action` that agrees with the
    call's verbs, else a submit action in the walk. A group with no such action is not a use case."""
    u = ctx.u
    walk, want, verbs, _ = _call_vocab(ctx, e)
    own = ctx.functions[e.handler].path if e.handler in ctx.functions else None
    by_path: dict[str, list[str]] = defaultdict(list)
    for fid, (dist, _) in walk.items():
        fn = ctx.functions.get(fid)
        if dist and fn is not None and fn.path != own:
            by_path[fn.path].append(fid)
    found: list[tuple[tuple, str | None, tuple[str, bool, bool, bool, str]]] = []
    for path, fids in by_path.items():
        top = min(fids, key=lambda f: (-walk[f][0], f))
        screens = sorted(f.key for f in u.facts_of("ui.screen") if f.path == path)
        screen = screens[0] if screens else ctx.functions[top].qualified
        best: tuple | None = None
        for a in u.facts_of("ui.action"):
            if a.path != path and a.fn not in fids:
                continue
            text = ctx.label(a)
            have = _trigger_words((a.key, True), (str(a.attrs.get("label_key") or ""), True), (text, False))
            handle = " ".join(ident_words(a.key))
            tier = 0 if have & verbs else (1 if a.fn in walk and any(w.startswith(SUBMIT_WORDS) for w in ident_words(a.key)) else 2)
            if tier == 2:
                continue
            rank = (tier, -len(want & have), walk.get(a.fn, (99, False))[0], a.key)
            label = text or " ".join(ident_words(str(a.attrs.get("label_key") or ""))) or handle
            if best is None or rank < best[0]:
                best = (rank, (label, True, walk[top][1], bool(text), handle))
        if best:
            found.append((best[0], screen, best[1]))
    found.sort(key=lambda x: (x[0], str(x[1])))
    return [(scr, trig) for _, scr, trig in found[:MAX_CALL_VARIANTS]]


def _fact_step(f: Fact) -> str:
    if f.kind in ("rule.guard", "rule.validation"):
        return "check"
    if f.kind == "data.effect":
        return "write" if f.attrs.get("op") in WRITE_OPS else "read"
    return FACT_STEP[f.kind]


def _visit(ctx: _Ctx, fid: str, seen: list[str], out: list[tuple[str, Fact | Edge]],
           allowed: set[str] | None = None, taken: set[str] | None = None) -> None:
    """DFS over call and link edges; each function once. Events of one function: facts, then edges (PC-20).
    `allowed` = functions inside the entry's reach (depth <= 6, I-2); edges to other functions are not followed.
    K3: the validation and guard facts of the types the function names come first (before its own facts), each
    fact once per walk (`taken`)."""
    if fid in seen:
        return
    seen.append(fid)
    taken = set() if taken is None else taken
    events: list[tuple[tuple, Fact | Edge]] = []
    for f in ctx.type_facts.get(fid, []):
        if f.id not in taken:
            taken.add(f.id)
            events.append(((-1, 0, STEP_ORDER["check"], f.id), f))
    for f in ctx.facts_by_fn.get(fid, []):
        if f.kind in WALK_KINDS and f.id not in taken:
            taken.add(f.id)
            events.append(((f.start, 0, STEP_ORDER[_fact_step(f)], f.id), f))
    for e in ctx.out.get(fid, []):
        if allowed is None or e.dst in allowed:
            events.append(((e.line, 1, 0, e.dst), e))
    events.sort(key=lambda item: item[0])
    for _, ev in events:
        out.append((fid, ev))
        if isinstance(ev, Edge):
            _visit(ctx, ev.dst, seen, out, allowed, taken)


def walk(u: Understanding, handler_id: str, rules: list[Rule]) -> list[tuple[str, Fact | Edge]]:
    out: list[tuple[str, Fact | Edge]] = []
    _visit(_Ctx(u, rules), handler_id, [], out)
    return out


def primary_entity(uc_entries: list[Entry]) -> str | None:
    sums: dict[str, int] = defaultdict(int)
    for e in uc_entries:
        for name, weight in e.entities.items():
            sums[name] += weight
    if not sums:
        return None
    return min(sums, key=lambda n: (-sums[n], n))


def _qualified(ctx: _Ctx, fid: str) -> str | None:
    fn = ctx.functions.get(fid)
    if fn:
        return fn.qualified
    return fid or None


def _is_status_guard(f: Fact) -> bool:
    return any(STATUS_RE.search(str(s)) for s in f.attrs.get("subjects") or [])


def _subjects(ctx: _Ctx, entries: list[Entry]) -> list[str]:
    """Permission subjects whose object is the action key, the screen, or an endpoint handler in reach (or its class)."""
    objects: set[str] = set()
    for e in entries:
        act = ctx.fact_by_id.get(e.fact)
        if e.kind == "ui_action" and act:
            objects.add(act.key)
        if e.screen:
            objects.add(e.screen)
        for fid in e.reach:
            fn = ctx.functions.get(fid)
            if fn and fn.qualified in ctx.endpoint_handlers:
                objects.add(fn.qualified)
                if "." in fn.qualified:
                    objects.add(fn.qualified.rsplit(".", 1)[0])
    return sorted({str(f.attrs["subject"]) for f in ctx.u.facts_of("auth.permission")
                   if f.attrs.get("object") in objects and f.attrs.get("subject")})


def _actors(ctx: _Ctx, entries: list[Entry], subjects: list[str], reach: set[str]) -> list[str]:
    """Q1-B: roles of permission facts first; then the handler chain decides (see actors.py)."""
    roles = [x for x in subjects if is_role_subject(x)]
    if roles:
        return roles
    first = entries[0]
    if first.kind == "job":
        return [TIMER_ACTOR]
    if first.kind == "consumer":
        fact = ctx.fact_by_id.get(first.fact)
        return [str((fact.attrs.get("broker") if fact else None) or MESSAGE_ACTOR)]
    return [ctx.actor_cls.of(entries, reach)]


def _state_preconditions(ctx: _Ctx, reach: set[str]) -> list[dict]:
    values: dict[tuple[str, str], set[str]] = defaultdict(set)
    for r in ctx.rules:
        if r.source == "transition" and any(ctx.fn_of.get(fid) in reach for fid in r.facts):
            values[(r.entity or "", r.field or "")].update(r.from_)
    for f in ctx.u.facts_of("rule.guard"):
        if f.fn not in reach:
            continue
        for subj in f.attrs.get("subjects") or []:
            if STATUS_RE.search(str(subj)) and "." in str(subj):
                entity, field = str(subj).rsplit(".", 1)
                values.setdefault((entity, field), set())
    return [{"kind": "state", "entity": ent, "field": fld, "values": sorted(vals)}
            for (ent, fld), vals in sorted(values.items())]


def _merge_slots(a: dict[str, Any], b: dict[str, Any]) -> dict[str, Any]:
    out = dict(a)
    for k, v in b.items():
        if k not in out:
            out[k] = v
        elif out[k] != v:
            out[k] = sorted({*_as_list(out[k]), *_as_list(v)}, key=str)
    if "entity" in out and out["entity"] is not None:
        out["entity"] = _as_list(out["entity"])
    return out


def _merge_steps(a: Step, b: Step) -> Step:
    return Step(id=a.id, type=a.type, slots=_merge_slots(a.slots, b.slots),
                facts=list(dict.fromkeys(a.facts + b.facts)),
                evidence=list(dict.fromkeys(a.evidence + b.evidence)), exact=a.exact and b.exact)


def _both_request_checks(a: Step, b: Step) -> bool:
    return a.slots.get("kind") == "request" and b.slots.get("kind") == "request"


def _compact(steps: list[Step]) -> list[Step]:
    """More than MAX_STEPS: all check steps become one check with a count; then adjacent same-type steps merge."""
    if len(steps) > MAX_STEPS:
        checks = [s for s in steps if s.type == "check"]
        if checks:
            merged = Step(id="", type="check",
                          slots={"count": len(checks),
                                 "rules": sorted({str(s.slots.get("rule")) for s in checks if s.slots.get("rule")})},
                          facts=list(dict.fromkeys(f for s in checks for f in s.facts)),
                          evidence=list(dict.fromkeys(x for s in checks for x in s.evidence)),
                          exact=all(s.exact for s in checks))
            rest: list[Step] = []
            for s in steps:
                if s.type != "check":
                    rest.append(s)
                elif not any(r.type == "check" for r in rest):
                    rest.append(merged)
            steps = rest
    out: list[Step] = []
    for s in steps:
        if (out and out[-1].type == s.type and (s.type != "check" or _both_request_checks(out[-1], s))
                and out[-1].slots.get("conditional") == s.slots.get("conditional")):
            out[-1] = _merge_steps(out[-1], s)
        else:
            out.append(s)
    return out


def _labels(ctx: _Ctx, fids: list[str]) -> list[str]:
    return [ctx.fact_by_id[fid].label for fid in fids if fid in ctx.fact_by_id]


def _depths(ctx: _Ctx, entries: list[Entry]) -> dict[str, int]:
    """Call depth from the entries' handlers; a link edge to the provider handler costs 0 (L1)."""
    dist: dict[str, int] = {}
    todo: deque[str] = deque()
    for e in entries:
        if e.handler:
            dist[e.handler] = 0
            todo.append(e.handler)
    while todo:
        cur = todo.popleft()
        for ed in ctx.out.get(cur, []):
            w = 0 if ed.kind == "link" else 1
            if ed.dst not in dist or dist[cur] + w < dist[ed.dst]:
                dist[ed.dst] = dist[cur] + w
                (todo.appendleft if w == 0 else todo.append)(ed.dst)
    return dist


def _conditional_write(ctx: _Ctx, ev: Fact, handler_comps: set[str]) -> bool:
    """M4: a write in another component than the provider handlers, or after a branch (a guard that does not throw)
    in its own function, may not run on every call of the use case."""
    fn = ctx.functions.get(ev.fn) if ev.fn else None
    if fn is None:
        return False
    meta = ctx.u.files.get(fn.path)
    if meta is not None and handler_comps and meta.component not in handler_comps:
        return True
    return any(g.kind == "rule.guard" and g.start < ev.start and g.attrs.get("outcome") != "throw"
               for g in ctx.facts_by_fn.get(ev.fn or "", []))


_BOOKKEEPING = frozenset({"revision", "version", "updated_at", "modified_at", "updated"})
_FLAG = re.compile(r"(?:^|_)(?:changed|modified|dirty|updated|stale)$|^(?:needs?|should)_", re.I)


def _write_detail(ctx: _Ctx, ev: Fact) -> tuple[list[str], str]:
    """X2/1: the attributes the lines of a write assign (`row.a = ..`, `row.n += 1`) and the gate it sits behind: the
    plain-name condition of the `if not X: continue/return` before it or of the `if X:` around it ("" when the
    condition is more than plain names, nothing is guessed)."""
    from api.services.wiki.understanding.reach import _parents
    reach = ctx.__dict__.setdefault("_plain_reach", Reach(ctx.u, set(), []))
    info = reach.fn_ast(ev.fn) if ev.fn else None
    if info is None:
        return [], ""
    lo, hi = ev.start - info.offset, ev.end - info.offset
    assigns = [n for n in ast.walk(info.node) if isinstance(n, (ast.Assign, ast.AugAssign)) and lo <= n.lineno <= hi]
    fields: list[str] = []
    for n in sorted(assigns, key=lambda a: a.lineno):
        for t in (n.targets if isinstance(n, ast.Assign) else [n.target]):
            if isinstance(t, ast.Attribute) and t.attr not in fields:
                fields.append(t.attr)
    if not assigns:
        return fields, ""
    parents = _parents(info)
    first = min(assigns, key=lambda a: a.lineno)

    def plain(test: ast.AST) -> list[str] | None:
        if isinstance(test, ast.Name):
            return [test.id]
        if isinstance(test, ast.UnaryOp) and isinstance(test.op, ast.Not):
            return plain(test.operand)
        if isinstance(test, ast.BoolOp):
            got = [plain(v) for v in test.values]
            return None if any(g is None for g in got) else [x for g in got for x in g]   # type: ignore[union-attr]
        return None

    names: list[str] | None = None
    child: ast.AST = first
    while child in parents and child is not info.node and names is None:
        parent = parents[child]
        body = getattr(parent, "body", None)
        if isinstance(body, list) and child in body:
            for prev in body[:body.index(child)]:   # `if not X: continue` before it
                if isinstance(prev, ast.If) and not prev.orelse and prev.body and isinstance(
                        prev.body[-1], (ast.Continue, ast.Return, ast.Raise)) and (got := plain(prev.test)) is not None:
                    names = got
            if names is None and isinstance(parent, ast.If) and (got := plain(parent.test)) is not None:   # `if X:` around it
                names = got
        child = parent
    if not names:
        return fields, ""
    shown = [f for f in fields if f not in _BOOKKEEPING]
    if len(names) == 1 and _FLAG.search(names[0]) and shown:
        return fields, " or ".join(shown) + " changed"
    return fields, " or ".join(" ".join(ident_words(x)) for x in dict.fromkeys(names))


INVARIANT_TYPES = frozenset({"RuntimeError", "AssertionError", "ValueError", "Exception"})


def _internal_check(rule: Rule, ev: Fact) -> bool:
    """Q1: only a guard that says nothing to a person is internal: no message, no error code, no HTTP-status
    outcome (a bare `assert`, an invariant `raise RuntimeError` / `ValueError()` without text). An access guard is
    never internal; any other guard with a message or a domain exception is an exception of the use case."""
    if rule.cls == "authorization" or rule.message or rule.code or ev.attrs.get("message"):
        return False
    etype = str(ev.attrs.get("exception_type") or "").split(".")[-1]
    return rule.form == "hold" or (ev.attrs.get("outcome") == "throw" and etype in INVARIANT_TYPES)


def _handler_components(ctx: _Ctx, depth: dict[str, int]) -> set[str]:
    return {m.component for fid, d in depth.items() if d == 0 and fid in ctx.functions
            and (m := ctx.u.files.get(ctx.functions[fid].path)) is not None}


def _entity_and_side_effects(ctx: _Ctx, kind: str, entries: list[Entry],
                             out: list[tuple[str, Fact | Edge]]) -> tuple[str | None, list[str], list[str]]:
    """L1: the primary entity of a command is the first write in walk order whose function is the nearest to the
    provider handler; entities written later are side effects. No write: the entry weights (queries always).
    M4: a conditional write is never the primary entity; its entity is listed apart (third item)."""
    if kind == "query":
        return primary_entity(entries), [], []
    depth = _depths(ctx, entries)
    comps = _handler_components(ctx, depth)
    writes = [(depth.get(fid, 10 ** 6), i, str(ev.attrs["entity"]), _conditional_write(ctx, ev, comps))
              for i, (fid, ev) in enumerate(out)
              if isinstance(ev, Fact) and ev.kind == "data.effect" and ev.attrs.get("op") in WRITE_OPS
              and ev.attrs.get("entity")]
    firm = [w for w in writes if not w[3]]
    if not firm:
        return primary_entity(entries), [], list(dict.fromkeys(w[2] for w in writes))
    entity = min(firm)[2]
    return (entity, list(dict.fromkeys(w[2] for w in sorted(firm, key=lambda w: w[1]) if w[2] != entity)),
            list(dict.fromkeys(w[2] for w in sorted(writes, key=lambda w: w[1]) if w[3] and w[2] != entity)))


def _walk_events(ctx: _Ctx, entries: list[Entry]
                 ) -> tuple[list[str], list[tuple[str, Fact | Edge]], dict[str, str], dict[str, Remap], dict[str, str],
                            dict[str, str], Reach]:
    """The walk of the entries without what the source proves unreachable for them (Q1-A): the third item maps the
    dropped fact ids to the proof. A function only reached through dead calls is dropped with all its events.
    W3: a guard whose every path to the entry ends in a handler that does not raise is dropped too (with the handler);
    one whose every path ends in the same `HTTPException` of a handler maps to its `Remap` (the fourth item)."""
    seen: list[str] = []
    out: list[tuple[str, Fact | Edge]] = []
    in_reach = {fid for e in entries for fid in e.reach}
    taken: set[str] = set()
    for e in entries:
        if e.handler:
            _visit(ctx, e.handler, seen, out, in_reach, taken)
    reach = Reach(ctx.u, {e.handler for e in entries if e.handler}, [ev for _, ev in out if isinstance(ev, Edge)])
    provided = {(f.path, str(f.attrs.get("handler") or "")) for f in ctx.u.facts_of("contract.http.provides")}
    routes = {e.handler for e in entries if e.handler} | {   # X2/9: the HTTP handlers the walk reaches (a UI entry calls them)
        fid for fid in seen if (fn := ctx.functions.get(fid)) is not None and (fn.path, fn.name) in provided}
    reach.route_fns = set(routes)   # X3/3c
    declared = [d for h in sorted(routes) if (d := reach.param_classes(h)) is not None]
    inputs_of: set[str] = reach.input_closure({c for d in declared for c in d}
                                              | {c for h in routes for c in reach._request_built(h)})   # type: ignore[attr-defined]   # request types (declared, or built from the parameters), nested ones, bases
    if not declared:   # not Python: nothing is known about the inputs
        inputs_of = {fn.qualified.split(".")[0] for fn in ctx.functions.values()}
    dropped: dict[str, str] = {}
    remapped: dict[str, Remap] = {}
    ctx.redirects = {}
    stored: dict[str, str] = {}   # X1: guard id -> why it tests only data read from storage
    kept: list[tuple[str, Fact | Edge]] = []
    for fid, ev in out:
        if isinstance(ev, Edge):
            if not reach.dead_fn(fid) and not reach.dead_edge(ev):
                kept.append((fid, ev))
            continue
        why = "its function is only reached through calls that cannot run" if reach.dead_fn(fid) else reach.dead_fact(ev)
        if why:
            dropped.setdefault(ev.id, reach.why(fid, why) if not why.startswith("its ") else why)
            continue
        if ev.kind in ("rule.calculation", "rule.state_transition", "notify.send") and (why := reach.failure_path(ev)):   # type: ignore[attr-defined]
            dropped.setdefault(ev.id, why)   # X1/D-29: a failure-path action is not a main-flow step
            continue
        if ev.kind == "data.effect" and is_constant_name(ev.attrs.get("entity")):
            continue   # X4/2d: a constant or config name (a cookie name) is not an entity
        if ev.kind == "rule.guard" and not caught_types(ev):
            if why := reach.stored_only(ev):
                stored[ev.id] = why
            elif ev.fn in ctx.validators and (cls := ctx.functions[ev.fn].qualified.split(".")[0]) not in inputs_of:
                stored[ev.id] = f"`{cls}` is not an input of this entry"   # a validator of an internal or response type
            verdict = ctx.catches.verdict(reach, fid, ev)
            if isinstance(verdict, Swallow):
                dropped.setdefault(ev.id, verdict.why)
                if verdict.redirect:
                    ctx.redirects[ev.id] = verdict.redirect
                continue
            if isinstance(verdict, Remap):
                remapped[ev.id] = verdict
            ctx.clause_votes.setdefault(ev.id, []).append(frozenset(reach._dead_clauses(ev)))   # type: ignore[attr-defined]
        kept.append((fid, ev))
    for fid in seen:   # W2: a validation fact of a function on the walk (no walk event) behind a branch that cannot run
        for f in ctx.facts_by_fn.get(fid, []):
            if f.kind == "rule.validation" and f.id not in dropped:
                why = "its function is only reached through calls that cannot run" if reach.dead_fn(fid) else reach.dead_fact(f)
                if why:
                    dropped[f.id] = reach.why(fid, why) if not why.startswith("its ") else why
    guards = [ev for _, ev in kept if isinstance(ev, Fact) and ev.kind == "rule.guard"]
    preempted: dict[str, str] = {}   # X1/A3: later guard id -> id of the earlier guard that normally fires first
    for i, late in enumerate(guards):
        early = next((g for g in guards[:i] if reach.preempted(g, late)), None)   # type: ignore[attr-defined]
        if early is not None:
            preempted[late.id] = early.id
    return [f for f in seen if not reach.dead_fn(f)], kept, dropped, remapped, stored, preempted, reach


def _trigger_mode(has_text: bool, handle: str) -> str:
    if has_text:
        return "chooses"
    return "submits" if any(w.startswith(SUBMIT_WORDS) for w in ident_words(handle)) else "starts"


def _build(ctx: _Ctx, uc_id: str, cap: str, kind: Literal["command", "query"], entries: list[Entry],
           variant: tuple[str | None, tuple[str, bool, bool, bool, str]] | None = None) -> UseCase:
    u = ctx.u
    if variant is not None:   # M7: the same walk, the trigger and screen of one caller group
        ctx.call_triggers[entries[0].id] = variant[1]
        entries = [entries[0].model_copy(update={"screen": variant[0]}), *entries[1:]]
    first = entries[0]
    is_query = kind == "query"
    screen = first.screen
    seen, out, dropped, remapped, stored, preempted, walk_reach = _walk_events(ctx, entries)
    entity, side_effects, conditional = _entity_and_side_effects(ctx, kind, entries, out)
    subjects = _subjects(ctx, entries)
    notes: list[str] = []

    reach = set(seen)
    actors = _actors(ctx, entries, subjects, reach)
    walk_paths = {ctx.functions[fid].path for fid in reach if fid in ctx.functions}
    walk_paths.update(ctx.fact_by_id[e.fact].path for e in entries if e.fact in ctx.fact_by_id)
    walk_paths.update(g.path for e in entries if e.screen for g in ctx.fields.get(str(e.screen), []))
    walk_dirs = {str(Path(p).parent) for p in walk_paths}
    walk_facts = {ev.id for _, ev in out if isinstance(ev, Fact)}

    req_types = {t for e in entries if e.kind != "ui_action" for t in _request_types(ctx, e)}

    def on_walk(r: Rule, by_name: bool = False) -> bool:
        """K4: a rule is part of this use case through a fact on its own walk (call reach, link, K3 type use) or a
        fact of one of its request types. `by_name` (rules picked by input name) also accepts a validation fact whose
        target names no owner class; a fact of another class (`ResetPassword.password`) is never attached by name."""
        for fid in r.facts:
            if fid in dropped:   # Q1: a fact the source proves unreachable for this entry
                continue
            f = ctx.fact_by_id.get(fid)
            target = str(f.attrs.get("target") or "") if f is not None else ""
            if fid in walk_facts or ctx.fn_of.get(fid) in reach or (target and target.rsplit(".", 1)[0] in req_types):
                return True
            if (by_name and f is not None and f.kind == "rule.validation" and target and "." not in target
                    and not f.fn   # X1: a check inside a function counts only when that function is on the walk
                    and (f.attrs.get("layer") != "ui" or str(Path(f.path).parent) in walk_dirs)):
                return True   # M1: a bare UI field name of a screen far from this walk is not on it
        return False

    inputs: list[str] = []
    for e in entries:
        act = ctx.fact_by_id.get(e.fact)
        if e.kind == "ui_action" and act and act.attrs.get("form"):
            for g in ctx.fields.get(str(e.screen), []):
                name = str(g.attrs.get("name") or "")
                if name and name not in inputs:
                    inputs.append(name)
        elif e.kind != "ui_action":
            inputs.extend(n for n in _api_inputs(ctx, e) if n not in inputs)

    action_keys = {ctx.fact_by_id[e.fact].key for e in entries if e.fact in ctx.fact_by_id and e.kind == "ui_action"}
    pre: list[dict] = []
    pre_evidence: dict[str, list[str]] = {}
    if any(is_role_subject(x) for x in subjects):
        pre.append({"kind": "permission", "roles": [x for x in subjects if is_role_subject(x)]})
    path = nav_path(ctx.root, ctx.screens, screen) if screen else []
    if path:
        pre.append({"kind": "navigation", "path": path})
    pre.extend(_state_preconditions(ctx, reach))
    guards = sorted((f for f in u.facts_of("auth.permission")
                     if not f.attrs.get("subject") and f.attrs.get("action") and f.fn in reach),
                    key=lambda f: (f.path, f.start, f.id))
    required = sorted({str(f.attrs.get("action") or "") for f in guards})
    if required:   # M8: framework guards (no role named); O5: cited at the guard's declaration
        pre.append({"kind": "requires", "actions": required})
        pre_evidence["requires"] = list(dict.fromkeys(f.label for f in guards))
    for f in u.facts_of("ui.enable_condition"):
        if f.attrs.get("action") in action_keys:
            prop, expr = enable_info(u, f)   # X7/4: the source's whole expression when the fact kept the first operands
            pre.append({"kind": "enable", "condition": expr, "prop": prop})

    call_entries = [e for e in entries if is_call_entry(e)]
    if is_call_entry(first):   # the trigger of the use case (D2.3, L3)
        label, found, _, has_text, handle = ctx.trigger_of_call(first)
    elif first.kind == "ui_action" and first.fact in ctx.fact_by_id:
        act0 = ctx.fact_by_id[first.fact]
        label, found = ctx.label(act0), True
        has_text, handle = bool(label), f"{act0.key} {_fn_name(ctx, first.handler)}"
    else:
        label, found, has_text, handle = _trigger_text(ctx, first), True, False, ""   # FA-UC-03
    mode = _trigger_mode(has_text, handle) if first.kind == "ui_action" else ""
    title = _title(ctx, first, label if found else "", entity, uc_id, is_query)
    if variant is not None and screen:   # M7: named after its own trigger (when it has a text) and screen
        title = f"{label if has_text else title} ({screen_name(u, screen)})"

    steps: list[Step] = []
    for e in entries:
        act = ctx.fact_by_id.get(e.fact)
        ui = act is not None and e.kind == "ui_action"
        if is_call_entry(e):
            t = ctx.trigger_of_call(e)
            step_label: str | None = t[0] or None
            e_mode = _trigger_mode(t[3], t[4])
        else:
            step_label = (ctx.label(act) or None) if ui else (_trigger_text(ctx, e) or None)
            e_mode = _trigger_mode(bool(step_label), f"{act.key} {_fn_name(ctx, e.handler)}") if ui else ""
        steps.append(Step(id="", type="actor_action",
                          slots={"actor": ", ".join(actors),
                                 "label": step_label,
                                 "screen": e.screen, "inputs": inputs,
                                 "trigger_kind": None if e.kind == "ui_action" else e.kind,
                                 "mode": e_mode, "title": title},
                          facts=[act.id] if act else [], evidence=[act.label] if act else [], exact=True))

    norm_inputs = {norm_target(i) for i in inputs}
    val_rules = [r for r in rules_for_inputs(ctx.rules, norm_inputs, entity)
                 if set(r.enforced_at) & {"ui", "api"} and on_walk(r, True)]
    val_ids = sorted(r.id for r in val_rules)
    if val_ids:
        val_facts = sorted({fid for r in val_rules for fid in r.facts})
        steps.append(Step(id="", type="validate_input", slots={"rules": val_ids}, facts=val_facts,
                          evidence=_labels(ctx, val_facts)))

    exceptions: list[UCException] = []
    guard_rules: set[str] = set()
    write_pos = [i for i, (_, ev) in enumerate(out) if isinstance(ev, Fact) and ev.kind == "data.effect"
                 and ev.attrs.get("op") in WRITE_OPS]
    inferred = False
    depth = _depths(ctx, entries)
    handler_comps = _handler_components(ctx, depth)
    internal_rules: set[str] = set()   # Q1: guards with no message, code or status
    guard_steps: list[tuple[int, int, Step]] = []   # L4: (depth of its function, walk position, step)
    request_at: tuple[int, str] | None = None        # L4: (index in steps, function) of the open request check
    for i, (fid, ev) in enumerate(out):
        if isinstance(ev, Edge):
            inferred = inferred or ev.conf == "inferred"
            continue
        inferred = inferred or ev.conf == "inferred"
        rule = ctx.rule_of.get(ev.id)
        rid = rule.id if rule else None
        if ev.kind == "rule.guard":
            if caught_types(ev):   # M3: an error mapping; the raising fact on the walk is the item, not this one
                continue
            if rule is not None and rule.id not in guard_rules and _internal_check(rule, ev):
                internal_rules.add(rule.id)
            elif rule is not None and rule.id not in guard_rules:
                guard_rules.add(rule.id)
                outcome = rule.message or str(ev.attrs.get("message") or "")
                code = rule.code or (outcome if is_code(outcome) else "")
                if is_code(outcome):   # M5: an error code is never the message shown to the person
                    outcome = ""
                rm = remapped.get(ev.id)   # W3: a catcher on the way answers with its own status and message
                if rm is not None:
                    outcome = rm.message or outcome
                etype = " ".join(ident_words(str(ev.attrs.get("exception_type") or ""))) or " ".join(ident_words(code))
                if outcome or etype:   # L5: no message and no exception type: no exception item
                    exceptions.append(UCException(
                        id="", kind="guard", rule=rule.id, condition=str(ev.attrs.get("condition_text") or ""),
                        outcome=outcome, error_type="" if outcome else etype,
                        no_data_change=not write_pos or i < write_pos[0], facts=[ev.id],
                        evidence=[ev.label, *[f"{x}-{x.rsplit(':', 1)[1]}" for x in (rm.sites if rm else ()) if ":" in x]],
                        when=_when(ctx, ev), status=rm.status if rm else (ctx.catches.validation_status() or 0 if ev.fn in ctx.validators and ev.id not in stored else 0), caught_by=list(rm.sites) if rm else [], validator=ev.fn in ctx.validators and ev.id not in stored,
                        envelope=(ctx.catches.validation_message() or "") if not rm and ev.fn in ctx.validators and ev.id not in stored else "",
                        stored=ev.id in stored and not _is_status_guard(ev) and rule.cls != "authorization"))
            if not _is_status_guard(ev):  # PC-20: a status guard is a precondition, not a step
                shown = remapped[ev.id].message if ev.id in remapped else ""   # X1/B3: the catcher's message, not the inner one
                st = Step(id="", type="check", slots={"kind": "condition", "rule": rid, "shown": shown,
                                                      "subjects": ev.attrs.get("subjects") or []},
                          facts=[ev.id], evidence=[ev.label], exact=ev.conf == "exact")
                guard_steps.append((depth.get(fid, 10 ** 6), i, st))
                steps.append(st)
        elif ev.kind == "rule.validation":   # K3: a rule of a type the walk names; L4: one step per function
            if request_at == (len(steps) - 1, fid):
                steps[-1] = _merge_steps(steps[-1], Step(id="", type="check", facts=[ev.id], evidence=[ev.label],
                                                         slots={"kind": "request"}, exact=ev.conf == "exact"))
            else:
                steps.append(Step(id="", type="check", slots={"kind": "request", "rule": rid},
                                  facts=[ev.id], evidence=[ev.label], exact=ev.conf == "exact"))
                request_at = (len(steps) - 1, fid)
        elif ev.kind == "data.effect":
            entity_name = str(ev.attrs.get("entity") or "")
            op = ev.attrs.get("op")
            if op in WRITE_OPS:
                slots: dict[str, Any] = {"entity": entity_name, "op": op}
                if _conditional_write(ctx, ev, handler_comps) and entity_name != entity:
                    slots["conditional"] = True   # M4: the step reads `may`
                    slots["fields"], slots["gate"] = _write_detail(ctx, ev)   # X2/1: by template only
                kind_step = "write"
            elif entity_name and entity_name != entity:
                slots, kind_step = {"entity": entity_name}, "read"
            else:
                continue
            steps.append(Step(id="", type=kind_step, slots=slots, facts=[ev.id], evidence=[ev.label],
                              exact=ev.conf == "exact"))
        elif ev.kind == "rule.calculation":
            steps.append(Step(id="", type="calculate", slots={"target": ev.attrs.get("target"), "rule": rid},
                              facts=[ev.id], evidence=[ev.label], exact=ev.conf == "exact"))
        elif ev.kind == "rule.state_transition" and ev.attrs.get("to") and not re.fullmatch(r"[\w\- ]+", str(ev.attrs.get("to") or "")):
            # X2/D-1: the new value is an expression (a clock, a request value), not a state of the entity: a write of that field
            steps.append(Step(id="", type="write", slots={"entity": ev.attrs.get("entity"), "op": "update",
                                                           "fields": [ev.attrs["field"]] if ev.attrs.get("field") else []},
                              facts=[ev.id], evidence=[ev.label], exact=ev.conf == "exact"))
        elif ev.kind == "rule.state_transition":
            steps.append(Step(id="", type="transition",
                              slots={"entity": ev.attrs.get("entity"), "from": _as_list(ev.attrs.get("from")),
                                     "to": ev.attrs.get("to")},
                              facts=[ev.id], evidence=[ev.label], exact=ev.conf == "exact"))
        elif ev.kind == "notify.send":
            steps.append(Step(id="", type="notify", slots={"channel": ev.attrs.get("channel")},
                              facts=[ev.id], evidence=[ev.label], exact=ev.conf == "exact"))
        elif ev.kind == "messaging.producer":
            steps.append(Step(id="", type="publish", slots={"topic": ev.attrs.get("topic") or ev.key},
                              facts=[ev.id], evidence=[ev.label], exact=ev.conf == "exact"))
        elif ev.kind == "contract.http.consumes" and (ev.fn, ev.start) not in ctx.linked:
            steps.append(Step(id="", type="call_external",
                              slots={"system": f"{ev.attrs.get('method', '')} {ev.attrs.get('path', '')}".strip()},
                              facts=[ev.id], evidence=[ev.label], exact=ev.conf == "exact"))

    for e in entries:
        if not e.handler:
            continue
        nav = next((f for f in u.facts_of("ui.navigation") if f.fn == e.handler), None)
        target = _route_component(u, str(nav.attrs.get("to", ""))) if nav else None
        ok = next((f for f in u.facts_of("ui.message") if f.fn == e.handler
                   and f.attrs.get("severity") in ("success", "info")), None)
        message = (ctx.text_of_key(ok.attrs.get("key"), ok.path) or (str(ok.attrs.get("text") or "") or None)) if ok else None
        if target or message:
            facts = [f.id for f in (nav, ok) if f is not None]
            steps.append(Step(id="", type="result", slots={"screen": target, "message": message},
                              facts=facts, evidence=_labels(ctx, facts), exact=True))

    keep = {id(g[2]) for g in sorted(guard_steps, key=lambda g: (g[0], g[1]))[:MAX_GUARD_STEPS]}
    drop = {id(g[2]) for g in guard_steps} - keep   # L4: the other guards stay exceptions and rules, not steps
    steps = _compact([x for x in steps if id(x) not in drop])
    steps = [s.model_copy(update={"id": f"S{i}"}) for i, s in enumerate(steps, 1)]

    vals = sorted((r for r in rules_for_inputs(ctx.rules, norm_inputs, entity) if r.message and on_walk(r, True)),
                  key=lambda r: r.id)
    by_field: dict[str, list[Rule]] = {}
    for r in vals:
        by_field.setdefault(str(r.target), []).append(r)
    for field, rs in by_field.items():
        facts = sorted({fid for r in rs for fid in r.facts})
        exceptions.append(UCException(
            id="", kind="validation", rule=", ".join(r.id for r in rs), field=field,
            outcome="; ".join(str(r.message) for r in rs), no_data_change=True, facts=facts,
            evidence=_labels(ctx, facts)))
    if subjects:
        exceptions.append(UCException(id="", kind="permission", outcome="denied", no_data_change=True))
    for e in entries:
        for f in sorted((g for g in u.facts_of("ui.message") if g.fn == e.handler and g.fn
                         and g.attrs.get("severity") == "error"), key=lambda g: g.start):
            text = ctx.text_of_key(f.attrs.get("key"), f.path) or str(f.attrs.get("text") or "")
            if text:   # L5: an exception item with no message is dropped
                exceptions.append(UCException(id="", kind="error_handler", outcome=text, no_data_change=False,
                                              facts=[f.id], evidence=[f.label]))
    internal_rules -= guard_rules
    for loc in dict.fromkeys(ctx.redirects.values()):   # X2/13: a swallowed rejection that visibly ends in a redirect: one row
        ids = [i for i, there in ctx.redirects.items() if there == loc]
        exceptions.append(UCException(id="", kind="guard", outcome=f"Redirect to {loc}", no_data_change=True, facts=ids,
                                      evidence=_labels(ctx, ids), redirect=loc, checks=len(ids)))
    exceptions = _merge_remapped(exceptions)
    exceptions, twin_rules = _merge_validator_twins(ctx, exceptions)
    exceptions.sort(key=lambda x: (x.stored, bool(x.when)))   # O4: the ones that hold on every call come first (stable)
    if len(exceptions) > MAX_EXCEPTIONS:
        notes.append(f"+{len(exceptions) - MAX_EXCEPTIONS} more in the rule catalogue")
        exceptions = exceptions[:MAX_EXCEPTIONS]
    exceptions = [x.model_copy(update={"id": f"E{i}"}) for i, x in enumerate((x for x in exceptions if not x.stored), 1)]         + [x.model_copy(update={"id": f"C{i}"}) for i, x in enumerate((x for x in exceptions if x.stored), 1)]
    first_row = {fid: x.id for x in reversed(exceptions) for fid in x.facts}
    exceptions = [x.model_copy(update={"preempted_by": first_row[preempted[x.facts[0]]]})
                  if x.facts and x.facts[0] in preempted and preempted[x.facts[0]] in first_row and not x.stored else x
                  for x in exceptions]   # X1/A3: labelled, not dropped
    exceptions = _failure_actions(ctx, walk_reach, dropped, exceptions)
    exceptions = _with_ui_texts(ctx, entries, reach, exceptions)

    postconditions = [{"kind": s.type, **s.slots} for s in steps
                      if s.type in ("write", "transition", "notify", "publish")
                      or (s.type == "call_external" and not str(s.slots.get("system", "")).startswith("GET "))]

    rule_ids = {r.id for r in ctx.rules if on_walk(r)}   # K4: only what the walk found; val_ids are added below
    rule_ids.update(val_ids)
    rule_ids -= twin_rules - {r for x in exceptions for r in (x.rule or "").split(", ")}   # X3/3a: a pre-empted inner twin is not listed
    if any(e.truncated for e in entries):
        notes.append("flow may be incomplete")

    if call_entries:  # D2.3: the trigger and the path from the screen are guesses unless proven
        triggers = [ctx.trigger_of_call(e) for e in call_entries]
        inferred = inferred or not all(t[2] for t in triggers)
        if not all(t[1] for t in triggers):
            notes.append("trigger not found in code")
    return UseCase(
        id=uc_id, kind=kind, cap=cap, handler=None if is_query else _qualified(ctx, first.handler),
        entries=[e.id for e in entries], screen=screen, entity=entity, actors=actors,
        trigger={"screen": screen or "", "label": label}, inputs=inputs, preconditions=pre, steps=steps,
        exceptions=exceptions, postconditions=postconditions, rules=sorted(rule_ids),
        confidence="inferred" if inferred else "confirmed", notes=notes, title=title, reach=seen,
        trigger_mode=mode, side_effects=side_effects, conditional_effects=conditional, pre_evidence=pre_evidence,
        internal_checks=sorted(internal_rules),
        unreachable=[f"{fid}: {why}" for fid, why in sorted(dropped.items())])


class _Receiver(ast.NodeTransformer):
    """`self.a` and `task.a` are the same operand: both become `a`."""

    def visit_Attribute(self, node: ast.Attribute) -> ast.AST:
        self.generic_visit(node)
        return ast.Name(id=node.attr, ctx=ast.Load()) if isinstance(node.value, ast.Name) else node


def _norm_cond(text: str, alias: tuple[str, str] | None = None) -> tuple | None:
    """The operands of a condition without their receivers, order of `and`/`or` operands ignored. `alias` renames the
    parameter of a field validator to the field it validates (X3/3a)."""
    try:
        tree = _Receiver().visit(ast.parse(text.strip(), mode="eval").body)
    except SyntaxError:
        return None
    if alias is not None:
        class _Alias(ast.NodeTransformer):
            def visit_Name(self, node: ast.Name) -> ast.AST:
                return ast.Name(id=alias[1], ctx=node.ctx) if node.id == alias[0] else node
        tree = _Alias().visit(tree)
    if isinstance(tree, ast.BoolOp):
        return (type(tree.op).__name__, frozenset(ast.unparse(v) for v in tree.values))
    return ("one", ast.unparse(tree))


_FIELD_VALIDATOR = re.compile(r"@(?:\w+\.)?(?:field_validator|validator)\(\s*[\"'](\w+)[\"']")
_FIRST_PARAM = re.compile(r"def\s+\w+\(\s*(?:cls|self)\s*,\s*(\w+)")


def _field_alias(ctx: "_Ctx", fn_id: str) -> tuple[str, str] | None:
    """X3/3a: (parameter, field) of a `@field_validator("field")` method: its parameter is the field's value."""
    fn = ctx.functions.get(fn_id)
    if fn is None:
        return None
    lines = _lines(ctx.u.root, fn.path)
    block = chr(10).join(lines[max(fn.start - 5, 0):fn.start + 3])
    deco, param = _FIELD_VALIDATOR.search(block), _FIRST_PARAM.search(block)
    return (param.group(1), deco.group(1)) if deco and param else None


def _failure_actions(ctx: _Ctx, reach: Reach, dropped: dict[str, str], exceptions: list[UCException]) -> list[UCException]:
    """X2/12: an action that only runs after a failure (D-29) is attached to the rejection rows its handler serves; one
    that no row can be tied to is not shown (it stays in the `unreachable` list)."""
    by_fact = {f.id: f for f in ctx.u.facts}
    out = list(exceptions)
    for fid in sorted(dropped):
        f = by_fact.get(fid)
        if f is None or f.kind not in ("rule.calculation", "rule.state_transition", "notify.send")                 or not dropped[fid].startswith("it only runs after a failure"):
            continue
        site = reach.failure_site(f)   # type: ignore[attr-defined]
        if site is None:
            continue
        rule = ctx.rule_of.get(fid)
        step = (Step(id="", type="calculate", slots={"target": f.attrs.get("target"), "rule": rule.id if rule else None}, facts=[fid])
                if f.kind == "rule.calculation" else
                Step(id="", type="transition", slots={"entity": f.attrs.get("entity"), "from": _as_list(f.attrs.get("from")),
                                                       "to": f.attrs.get("to")}, facts=[fid])
                if f.kind == "rule.state_transition" else Step(id="", type="notify", slots={"channel": f.attrs.get("channel")}, facts=[fid]))
        for i, x in enumerate(out):
            if x.kind == "guard" and not x.stored and x.facts and any(
                    (g := by_fact.get(y)) is not None and reach.serves(g, *site[:2])   # type: ignore[attr-defined]
                    and (site[2] is None or (x.status or g.attrs.get("status")) == site[2]) for y in x.facts):
                out[i] = x.model_copy(update={"after": [*x.after, step.model_copy(update={"id": f"{x.id}.a{len(x.after) + 1}"})]})
    return out


def _merge_validator_twins(ctx: _Ctx, exceptions: list[UCException]) -> tuple[list[UCException], set[str]]:
    """X1/B1b: a validator of an internal type that checks what the request validator of the entry already checked
    (same condition once receivers are dropped) is not a second exception: its citation joins the first row as
    "also checked later". No data flow is proven; the shared condition and the order of the two checks are the evidence.
    X3/3a: the rule ids of a merged twin come back as the second item (they are not listed for the use case)."""
    def cond(x: UCException) -> tuple | None:
        f = ctx.fact_by_id.get(x.facts[0]) if x.facts else None
        if f is None or f.fn not in ctx.validators:
            return None
        return _norm_cond(guard_form(ctx.u.root, f.path, f.start, f.end)[1], _field_alias(ctx, f.fn))

    out = list(exceptions)
    removed: set[str] = set()
    for twin in [x for x in exceptions if x.kind == "guard" and x.stored and cond(x) is not None]:
        first = next((y for y in out if y is not twin and y.kind == "guard" and not y.stored and cond(y) == cond(twin)), None)
        if first is None:
            continue
        i = out.index(first)
        out[i] = first.model_copy(update={"also_checked": [*first.also_checked, *twin.evidence[:1]],
                                          "facts": [*first.facts, *twin.facts]})
        out.remove(twin)
        removed.update(x for x in (twin.rule or "").split(", ") if x)
    return out, removed


def _merge_remapped(exceptions: list[UCException]) -> list[UCException]:
    """W3: guards a catcher turns into the same status and message are one result for the person: one row, all rules."""
    out: list[UCException] = []
    at: dict[tuple[int, str, str], int] = {}
    for x in exceptions:
        key = (x.status, x.outcome, x.when)
        if x.status and key in at:
            first = out[at[key]]
            out[at[key]] = first.model_copy(update={
                "rule": ", ".join(dict.fromkeys([*(first.rule or "").split(", "), *(x.rule or "").split(", ")])),
                "facts": list(dict.fromkeys([*first.facts, *x.facts])),
                "evidence": list(dict.fromkeys([*first.evidence, *x.evidence]))})
            continue
        if x.status:
            at[key] = len(out)
        out.append(x)
    return out


def _with_ui_texts(ctx: _Ctx, entries: list[Entry], reach: set[str], exceptions: list[UCException]) -> list[UCException]:
    """Q1-C: attach the client's text for a rejection (code, message or status found in the screens' UI files)."""
    u = ctx.u
    paths = {ctx.fact_by_id[e.fact].path for e in entries if e.kind == "ui_action" and e.fact in ctx.fact_by_id}
    keys = {e.screen for e in entries if e.screen}
    paths.update(s.path for s in u.facts_of("ui.screen") if s.key in keys)
    paths.update(ctx.functions[fid].path for fid in reach if fid in ctx.functions and ctx.functions[fid].path.endswith(UI_EXTS))
    ui_fns = {fid for fid in reach if fid in ctx.functions and ctx.functions[fid].path.endswith(UI_EXTS)}
    for e in u.edges if not any(x.endswith(UI_COMPONENT_EXTS) for x in paths) else ():   # S2: no screen known: its callers
        if e.kind == "call" and e.dst in ui_fns and (c := ctx.functions.get(e.src)) and c.path.endswith(UI_EXTS):
            paths.add(c.path)
    # X6/1: a screen with no `ui.screen` fact is found by the name of its component (`TaskForm` -> task-form.tsx)
    comp_files = {p for p in {s.path for s in u.facts_of("ui.screen") if s.key in keys} | {ctx.fact_by_id[e.fact].path for e in entries if e.kind == "ui_action" and e.fact in ctx.fact_by_id}
                  if p.endswith(UI_COMPONENT_EXTS)} or {
        fn.path for fn in ctx.functions.values() if fn.name in keys and fn.path.endswith(UI_COMPONENT_EXTS)}
    paths.update(comp_files)
    if not paths:
        return exceptions
    files = ui_files(u, paths)
    out = []
    # U1(b): a status-only match counts only inside a UI function the use case reaches, or a direct UI caller of one
    allowed = set(ui_fns) | {e.src for e in u.edges if e.kind == "call" and e.dst in ui_fns}
    allowed |= {fid for fid, fn in ctx.functions.items() if fn.name in keys and fn.path.endswith(UI_EXTS)}   # the screen's own component
    screen_files = {ctx.fact_by_id[e.fact].path for e in entries if e.kind == "ui_action" and e.fact in ctx.fact_by_id}
    screen_files.update(s.path for s in u.facts_of("ui.screen") if s.key in keys)

    def in_scope(path: str, line: int) -> bool:
        around = [fid for fid, fn in ctx.functions.items() if fn.path == path and fn.start <= line <= fn.end]
        return bool(allowed.intersection(around)) if around else path in screen_files

    # X5/1: the component whose control starts this use case, and what it imports (one hop): a text bound to the call
    # counts only there; none found (a call with no screen) means no borrowed text
    trigger = set(ui_files(u, comp_files)) if comp_files else set()
    walk_names = {ctx.functions[fid].name for fid in ui_fns}   # X2/E: the client functions this use case calls
    known_names = {fn.name for fn in ctx.functions.values() if fn.path.endswith(UI_EXTS)}
    by_type: dict[str, int] = {}
    for fid in sorted(reach):   # W3: only the error mappings on this use case's own walk (not those of another route)
        by_type.update(ctx.type_status_by_fn.get(fid, {}))
    one: object = False
    for x in exceptions:
        hit = None
        if x.kind in ("guard", "validation") and files and not x.stored:
            facts = [f for fid in x.facts if (f := ctx.fact_by_id.get(fid))]
            hit = (find_ui_text(u, ctx.language, files, [], x.outcome, None, in_scope, [x.status], walk_names, known_names, screen_files, trigger)
                   if x.status else
                   find_ui_text(u, ctx.language, files, facts, x.outcome, by_type, in_scope, None, walk_names, known_names, screen_files, trigger))
        if hit is None and x.status == 500 and x.kind == "guard" and files:   # X1/B4: nothing tests 500; the helper's fallback
            hit = fallback_ui_text(u, ctx.language, files)
        if hit is None and x.status and x.kind in ("guard", "validation") and files and not x.stored:   # X6/1: `const e = t(helper(mutation.error, 'a', 'b'))`
            hit = assigned_error_text(u, ctx.language, files, x.status, walk_names, known_names, trigger)
        if hit is None and x.kind in ("guard", "validation") and files:   # X4/1b: the one text the client shows for every error of the call
            if one is False:
                one = one_error_text(u, ctx.language, files, walk_names, known_names, trigger)
            hit = one
        out.append(x.model_copy(update={"ui_text": hit[0], "ui_key": hit[1], "ui_evidence": hit[2]}) if hit else x)
    return out


def _title(ctx: _Ctx, first: Entry, label: str, entity: str | None, uc_id: str, is_query: bool) -> str:
    """D2.6, never empty: the trigger's label text; the handler's top business label; the handler (or client
    function) name as words with its entity's business name; for non-UI entries `METHOD path` / schedule / topic."""
    if is_query and entity:
        return f"View/Search {entity}"
    if first.kind != "ui_action":
        return label or uc_id
    client_command = is_call_entry(first) and not is_query  # J3: named after the client function, not the trigger
    if not client_command:
        if label:
            return label
        top = top_business_label(ctx.u.labels.get(first.handler, []))
        if top:
            return top.text
    fn = ctx.functions.get(first.handler)
    words = " ".join(ident_words(fn.name if fn else first.handler.split("::")[-1]))
    brief = ctx.u.brief
    name = ""
    if entity and brief:
        ent = next((x for x in brief.entities if x.name == entity), None)
        name = entity
        if ent:   # U3: a description sentence is not a name; it would end up in titles and diagram labels
            bn = ent.business_name or ""
            name = bn if bn and len(bn.split()) <= 4 and not bn.endswith(".") else ent.name
    if name and name.lower() not in words.lower():
        words = f"{words} {name}".strip()
    return words or uc_id


def _when(ctx: _Ctx, ev: Fact) -> str:
    """O4: the branch condition around a guard fact (see branches.py)."""
    fn = ctx.functions.get(ev.fn) if ev.fn else None
    return branch_when(ctx.u.root, ev.path, ev.start, fn.start, str(ev.attrs.get("condition_text") or "")) if fn else ""


def _fn_name(ctx: _Ctx, fid: str) -> str:
    fn = ctx.functions.get(fid)
    return fn.name if fn else fid.split("::")[-1]


def _trigger_text(ctx: _Ctx, e: Entry) -> str:
    """Trigger of a non-UI entry, from its fact: `METHOD path`, the schedule expression, the topic or queue."""
    f = ctx.fact_by_id.get(e.fact)
    if f is None:
        return ""
    if e.kind == "endpoint":
        method, path = str(f.attrs.get("method") or "").strip(), str(f.attrs.get("path") or "").strip()
        return f"{method} {path}".strip() if path else f.key
    if e.kind == "job":
        return str(f.attrs.get("schedule") or f.attrs.get("cron") or f.key)
    return str(f.attrs.get("topic") or f.attrs.get("queue") or f.key)


def _handler_source(u: Understanding, fid: str | None) -> str:
    """Source lines of a function, read from the repository root (as fn_phrase does for excerpts)."""
    fn = u.functions.get(fid) if fid else None
    if fn is None:
        return ""
    try:
        lines = (Path(u.root) / fn.path).read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return ""
    return "\n".join(lines[fn.start - 1:fn.end])


def _request_types(ctx: _Ctx, e: Entry) -> set[str]:
    f = ctx.fact_by_id.get(e.fact)
    types = {str(f.attrs[k]) for k in ("request_type", "request", "body", "dto") if f is not None and f.attrs.get(k)}
    src = _handler_source(ctx.u, e.handler)
    if src:
        for v in ctx.u.facts_of("rule.validation"):
            owner = str(v.attrs.get("target") or "").rsplit(".", 1)[0]
            if "." in str(v.attrs.get("target") or "") and re.search(
                    r"(?<![\w.])" + re.escape(owner.split(".")[-1]) + r"(?!\w)", src):
                types.add(owner)
    return types


def _api_inputs(ctx: _Ctx, e: Entry) -> list[str]:
    """Inputs of an endpoint, job or consumer: targets of validation facts located in the handler function, plus
    those of the request type. The request type is the attrs request_type/request/body/dto of the entry fact, or,
    for FastAPI-style models (R-4), the owner of a validation target whose name appears in the handler's own
    source lines (`def create_task(task: TaskCreate)`)."""
    types = _request_types(ctx, e)
    out: list[str] = []
    for v in ctx.u.facts_of("rule.validation"):
        target = str(v.attrs.get("target") or "")
        owner = target.rsplit(".", 1)[0] if "." in target else ""
        if target and ((v.fn and v.fn == e.handler) or (owner and owner in types)):
            name = target.split(".")[-1]
            if name not in out:
                out.append(name)
    return out


def rules_for_inputs(rules: list[Rule], norm_inputs: set[str], entity: str | None) -> list[Rule]:
    """Validation rules on the given (normalized) input names. When one field and constraint has rules of
    several entities (I-3), only the rules of this use case's entity, or with no entity, are used."""
    cand = [r for r in rules if r.source == "validation" and r.target in norm_inputs]
    return [r for r in cand
            if r.entity in (None, entity)
            or sum(1 for x in cand if (x.target, x.constraint) == (r.target, r.constraint)) == 1]


def _cap_code(ctx: _Ctx, brief: Brief, entries: list[Entry], entity: str | None = None) -> str:
    """L1: the capability that owns the use case's first entry. A client-call entry takes the capability of the
    provider endpoint it links to; when that endpoint is no entry, the capability of the primary entity. Entities
    reached deeper in the walk do not move a use case."""
    def owner(eid: str) -> str | None:
        return next((c.code for c in brief.capabilities if eid in c.entries), None)

    first = entries[0]
    if is_call_entry(first):
        link = next((ed for ed in ctx.out.get(first.handler, []) if ed.kind == "link"), None)
        if link is not None:
            ep = next((x for x in ctx.u.entries if x.handler == link.dst and x.id != first.id), None)
            code = owner(ep.id) if ep is not None else None
            if code is None and entity:   # the capability that mostly works on this entity, then the narrower one
                by_id = {x.id: x for x in ctx.u.entries}
                owners = [c for c in brief.capabilities if f"data.entity:{entity}" in c.entities]
                best = max(owners, key=lambda c: (sum(1 for eid in c.entries if eid in by_id
                                                      and primary_entity([by_id[eid]]) == entity), -len(c.entities)),
                           default=None)
                code = best.code if best is not None else None
            if code:
                return code
    return owner(first.id) or GENERIC_CAP


def _named_groups(ctx: _Ctx, brief: Brief, variants: bool = False) -> list[tuple]:
    """(capability code, kind, use case id, entries, variant) of every use case, ids numbered per capability.
    `variants` (M7): a client call whose callers sit in several (screen, trigger) groups gives one use case each."""
    u = ctx.u
    groups: dict[tuple[str, str], list[Entry]] = defaultdict(list)
    for e in sorted(u.entries, key=lambda e: e.id):
        if e.kind == "ui_action" and not e.write:
            groups[("query", e.screen or e.id)].append(e)
        else:
            groups[("command", e.handler or e.id)].append(e)

    def numbering_key(item: tuple[tuple[str, str], list[Entry]]) -> tuple[int, str]:
        (kind, key), entries = item
        name = (_qualified(ctx, entries[0].handler) or key) if kind == "command" else key
        return (0 if kind == "command" else 1, name)

    counters: dict[str, int] = defaultdict(int)
    named: list[tuple] = []
    for (kind, _), entries in sorted(groups.items(), key=numbering_key):
        entity = _entity_and_side_effects(ctx, kind, entries, _walk_events(ctx, entries)[1])[0]
        code = _cap_code(ctx, brief, entries, entity)
        calls = call_variants(ctx, entries[0]) if variants and kind == "command" and is_call_entry(entries[0]) else []
        for var in (calls if len(calls) >= 2 else [None]):
            counters[code] += 1
            named.append((code, kind, f"UC-{code}-{counters[code]:02d}", entries, var))
    return named


def entry_capabilities(u: Understanding, brief: Brief) -> dict[str, str]:
    """M6: entry id -> capability code of its use case (no rules needed)."""
    return {e.id: code for code, _, _, entries, _ in _named_groups(_Ctx(u, []), brief) for e in entries}


def _drop_dead_clauses(ctx: _Ctx) -> None:
    """X3/6: a guard rule's condition loses an `or` clause that every walk of every one of its facts proves impossible
    (the collection is de-duplicated on every caller); the rest of the condition stays."""
    whole: Reach | None = None   # X5/5: a guard no walk reaches is judged on every caller of its function in the call graph
    for r in ctx.rules:
        if r.source != "guard" or not r.condition_text or r.form == "hold":
            continue
        votes = [ctx.clause_votes.get(fid) for fid in r.facts]
        if any(not v for v in votes):
            whole = whole or Reach(ctx.u, set(), ctx.u.edges)
            votes = [v or ([frozenset(whole._dead_clauses(f))] if (f := ctx.fact_by_id.get(fid)) is not None else None)   # type: ignore[attr-defined]
                     for fid, v in zip(r.facts, votes)]
        if not votes or any(not v for v in votes):
            continue
        common = frozenset.intersection(*(x for v in votes for x in v))   # type: ignore[arg-type]
        if not common:
            continue
        try:
            body = ast.parse(r.condition_text.strip(), mode="eval").body
        except SyntaxError:
            continue
        if not isinstance(body, ast.BoolOp) or not isinstance(body.op, ast.Or):
            continue
        keep = [seg for v in body.values if (seg := ast.get_source_segment(r.condition_text.strip(), v)) and seg not in common]
        if keep and len(keep) < len(body.values):
            old = r.condition_text
            r.dead_clauses = sorted(common)
            r.condition_text = " or ".join(keep)
            if r.statement and norm_ws(r.statement).lower() == norm_ws(old).lower():
                r.statement = r.condition_text


def build_use_cases(u: Understanding, brief: Brief, rules: list[Rule], *, language: str = "en") -> list[UseCase]:
    """FA-UC-01..05. Command use cases first, then queries; each group is one use case."""
    ctx = _Ctx(u, rules, language)
    named = _named_groups(ctx, brief, variants=True)
    named.sort(key=lambda item: (item[1] != "command", item[3][0].id, item[2]))
    out: list[UseCase] = []
    for code, kind, uc_id, entries, var in named:
        out.append(_build(ctx, uc_id, code, kind, entries, var))   # type: ignore[arg-type]
        if var is not None:
            ctx.call_triggers.pop(entries[0].id, None)
    _drop_dead_clauses(ctx)
    return out
