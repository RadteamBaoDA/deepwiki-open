"""Fix wave X3: fresh identity, shown notes, catch-and-reraise, provenance of stored values, origin of request checks,
dedupe wording, validator envelope, lifecycles."""
import re

import pytest

from api.services.wiki.understanding.model import Fact
from api.services.wiki.understanding.reach import Reach

from test_und_fixwave_w import H, _uc, _world


# ---------- 1: a freshly generated id is not in stored data ----------

FRESH_ROUTES = ["async def create(body):", "    result = await make(body)", "    await reconcile(result.id)"]


def _fresh_svc(maker, other="Goal"):
    return ["async def make(body):", *maker, "    return Out.model_validate(row)",
            "async def reconcile(task_id):",
            f"    goal = await session.scalar(select({other}))",
            "    changed = False",
            "    ms = deepcopy(goal.milestones or [])",
            "    for m in ms:",
            "        if m.get('task_id') == str(task_id):",
            "            m['done'] = True",
            "            changed = True",
            "    if not changed:",
            "        return",
            "    if goal.revision >= MAX:",
            "        raise Conflict('exhausted')",
            "    goal.revision += 1"]


MK_UUID = ["    row = Task(id=uuid4(), title=body.t)"]
MK_DEFAULT = ["    row = Task(title=body.t)"]
CLS = ["class Task:", "    id = mapped_column(Uuid, primary_key=True, default=uuid7)"]


def _fresh_world(tmp_path, svc, calls=None, extra_src=()):
    u = _world(tmp_path, FRESH_ROUTES, svc, calls or [("make", 2), ("reconcile", 3)], {"g": ("reconcile", 14, 15, "exhausted")})
    path = "app/svc.py"
    start = next(i + 1 for i, ln in enumerate(svc) if "goal.revision += 1" in ln)
    rec = f"app/svc.py::reconcile"
    u.facts.append(Fact(kind="data.effect", key="eff2", path=path, start=start, end=start, fn=rec,
                        attrs={"entity": "Goal", "op": "update"}))
    return u


def _dead_keys(u):
    reach = Reach(u, {H}, u.edges)
    return {f.key for f in u.facts if reach.dead_fact(f)}


def test_x3_1_generated_id_carried_to_a_membership_gate_drops_effect_and_guard(tmp_path):
    u = _fresh_world(tmp_path, _fresh_svc(MK_UUID))
    assert {"g", "eff2"} <= _dead_keys(u)


def test_x3_1_column_default_generator_counts(tmp_path):
    u = _fresh_world(tmp_path, _fresh_svc(MK_DEFAULT) + CLS)
    assert {"g", "eff2"} <= _dead_keys(u)


def test_x3_1_unproven_carry_keeps_the_text(tmp_path):
    u = _fresh_world(tmp_path, _fresh_svc(["    row = Task(id=body.t)"]))
    assert not ({"g", "eff2"} & _dead_keys(u))


def test_x3_1_a_stored_row_of_the_entity_that_holds_the_id_keeps_the_text(tmp_path):
    u = _fresh_world(tmp_path, _fresh_svc(MK_UUID, other="Task"))
    assert not ({"g", "eff2"} & _dead_keys(u))


def test_x3_1_use_case_loses_the_conditional_effect_and_guard_row(tmp_path):
    uc = _uc(_fresh_world(tmp_path, _fresh_svc(MK_UUID)))
    assert not uc.conditional_effects and "Goal" not in uc.side_effects
    assert not [x for x in uc.exceptions if x.outcome == "exhausted"]
    assert not [s for s in uc.steps if s.type == "write" and s.slots.get("entity") == "Goal"]


# ---------- 2: no "(shown as ...)" note in rule statements, When cells or other use cases ----------

def test_x3_2_no_shown_as_note_where_use_cases_disagree(tmp_path):
    from api.services.wiki.understanding.brief import build_skeleton
    from api.services.wiki.understanding.fn_phrase import _apply_remaps
    from api.services.wiki.understanding.fn_rules import merge_rules
    from api.services.wiki.understanding.fn_usecases import build_use_cases
    from test_und_fixwave_x1 import REMAP_ROUTES
    u = _world(tmp_path, REMAP_ROUTES, ["def svc(b):", "    if b:", "        raise ValueError('bad input')"], [("svc", 3)],
               {"g": ("svc", 2, 3, "bad input")})
    rules, _ = merge_rules(u, build_skeleton(u))
    ucs = build_use_cases(u, build_skeleton(u), rules)
    [rule] = [r for r in rules if r.source == "guard"]
    rule.statement = 'Rejected with "bad input" when the value is empty'
    other = ucs[0].model_copy(deep=True, update={"id": "UC-GEN-99", "exceptions": []})
    _apply_remaps(rules, [ucs[0], other], "en")
    assert "shown as" not in rule.statement and not rule.shown_as


# ---------- 3a: a pre-empted inner twin is not listed among the Business Rules of the use case ----------

NL = chr(10)
ROUTE_PLAN = "async def create(body: Plan):" + chr(10) + "    await svc(body)" + chr(10)


def _twin_src(tmp_path, outer_lines, inner_lines, outer_msg, inner_msg, route=ROUTE_PLAN):
    from api.services.wiki.understanding.graph import find_entries
    from api.services.wiki.understanding.model import Edge, Function, Understanding
    (tmp_path / "app").mkdir(exist_ok=True)
    src = ["class Plan(BaseModel):", *outer_lines]
    inner_at = len(src) + 1
    src += ["class Inner(BaseModel):", *inner_lines]
    (tmp_path / "app" / "schemas.py").write_text("\n".join(src), encoding="utf-8")
    (tmp_path / "app" / "routes.py").write_text(route, encoding="utf-8")
    (tmp_path / "app" / "svc.py").write_text("def svc(b):\n    return Inner(a=1)\n", encoding="utf-8")
    outer, inner, svc = "app/schemas.py::Plan.check", "app/schemas.py::Inner.check", "app/svc.py::svc"
    og = next(i + 1 for i, ln in enumerate(src) if "raise" in ln)
    ig = next((i + 1 for i, ln in enumerate(src) if "raise" in ln and i + 1 > inner_at), None)
    fns = {H: Function(id=H, name="create", qualified="create", path="app/routes.py", start=1, end=2),
           svc: Function(id=svc, name="svc", qualified="svc", path="app/svc.py", start=1, end=2),
           outer: Function(id=outer, name="check", qualified="Plan.check", path="app/schemas.py", start=2, end=inner_at - 1),
           inner: Function(id=inner, name="check", qualified="Inner.check", path="app/schemas.py", start=inner_at, end=len(src))}
    mk = lambda key, fn, a, msg: Fact(kind="rule.guard", key=key, path="app/schemas.py", start=a - 1, end=a, fn=fn,
                                      attrs={"condition_text": "x", "outcome": "throw", "exception_type": "ValueError",
                                             "message": msg, "subjects": ["x"]})
    facts = [Fact(kind="contract.http.provides", key="POST /x", path="app/routes.py", start=1, end=2, fn=H,
                  attrs={"method": "POST", "path": "/x", "handler": "create"}),
             mk("outer", outer, og, outer_msg), *([mk("inner", inner, ig, inner_msg)] if ig else [])]
    edges = [Edge(src=H, dst=svc, line=2, kind="call", conf="exact")]
    return Understanding(root=str(tmp_path), facts=facts, functions=fns, edges=edges, entries=find_entries(facts, fns, edges),
                         type_uses={H: [["app/schemas.py", "Plan"]], svc: [["app/schemas.py", "Inner"]]})


EXCL_OUTER = ["    @model_validator(mode='after')", "    def check(self):", "        for item in self.items:",
              "            if item.a is not None and item.b is not None:", "                raise ValueError('proposal a and b are exclusive')"]
EXCL_INNER = ["    @model_validator(mode='after')", "    def check(self):",
              "        if self.b is not None and self.a is not None:", "            raise ValueError('a and b are exclusive')"]


def test_x3_3a_merged_twin_rule_is_not_listed_for_the_use_case(tmp_path):
    uc = _uc(_twin_src(tmp_path, EXCL_OUTER, EXCL_INNER, "proposal a and b are exclusive", "a and b are exclusive"))
    [x] = uc.exceptions
    assert x.also_checked and len(x.facts) == 2
    assert len(uc.rules) == 1


def test_x3_3a_field_validator_value_is_the_field(tmp_path):
    outer = ["    @model_validator(mode='after')", "    def check(self):", "        for t in self.items:",
             "            if t.due is not None and (t.due.tz is None or t.due.off() is None):",
             "                raise ValueError('proposal due must carry a zone')"]
    inner = ["    @field_validator('due')", "    @classmethod", "    def check(cls, value):",
             "        if value is not None and (value.tz is None or value.off() is None):",
             "            raise ValueError('due must carry a zone')"]
    uc = _uc(_twin_src(tmp_path, outer, inner, "proposal due must carry a zone", "due must carry a zone"))
    [x] = uc.exceptions
    assert x.also_checked and not x.stored and len(uc.rules) == 1


# ---------- 3b: catch-and-reraise on the path (a `session.add(..)` call does not hide the parameter's class) ----------

LOCK_ROUTES = ["async def create(body, session: AsyncSession):", "    await verify(session)"]
LOCK_SVC = ["async def verify(session: AsyncSession):",
            "    if hasattr(session, 'scalar'):",
            "        row = await session.scalar(1)",
            "    else:",
            "        row = await lock(session)",
            "    session.add(row)",
            "    try:",
            "        await lock(session)",
            "    except (HTTPException, DomainError) as exc:",
            "        if exc.status_code != 409:",
            "            raise",
            "        raise HTTPException(status_code=503, detail='Sign-in is temporarily busy')",
            "async def lock(session: AsyncSession):",
            "    await busy()",
            "    return await session.scalar(2)",
            "async def busy():",
            "    raise HTTPException(status_code=409, detail='state changed')"]


def _lock_world(tmp_path):
    u = _world(tmp_path, LOCK_ROUTES, LOCK_SVC, [("verify", 2), ("verify", "lock", 5), ("verify", "lock", 8), ("lock", "busy", 14)],
               {"g": ("busy", 17, 17, "state changed")}, etype="HTTPException")
    for g in u.facts_of("rule.guard"):
        g.attrs["status"] = 409
    return u


def test_x3_3b_mutating_call_on_a_typed_parameter_keeps_its_class(tmp_path):
    u = _lock_world(tmp_path)
    reach = Reach(u, {H}, u.edges)
    assert reach._param_class("app/svc.py::verify", "session") == "AsyncSession"
    assert reach._has_attr("app/svc.py::verify", "session", "scalar")


def test_x3_3b_reraise_as_503_reaches_the_row_when_the_hasattr_branch_is_dead(tmp_path):
    uc = _uc(_lock_world(tmp_path))
    [x] = uc.exceptions
    assert (x.status, x.outcome) == (503, "Sign-in is temporarily busy")


# ---------- 3c: an exception no handler maps leaves the route as a 500, also when a screen calls the route ----------

def test_x3_3c_unmapped_exception_is_a_500_when_the_route_is_reached_from_a_screen(tmp_path):
    from api.services.wiki.understanding.catches import Catches
    from api.services.wiki.understanding.model import FileMeta
    from test_und_fixwave_x1 import APP_HEAD, B4_ROUTES, B4_SVC, CATCH_ALL
    u = _world(tmp_path, B4_ROUTES, B4_SVC, [("svc", 2)], {"g": ("svc", 2, 3, "occupied")}, etype="TaskConflict")
    (tmp_path / "app" / "errors.py").write_text("\n".join([*APP_HEAD, *CATCH_ALL]), encoding="utf-8")
    for name in ("routes", "svc", "errors"):
        u.files[f"app/{name}.py"] = FileMeta(lines=1, sha256="x", kind="code", component="c", is_test=False)
    guard = next(f for f in u.facts if f.kind == "rule.guard")
    svc = "app/svc.py::svc"
    screen_reach = Reach(u, {"ui/page.tsx::go"}, u.edges)   # the entry is the client function; the route is only linked
    assert Catches(u).verdict(screen_reach, svc, guard) is None
    screen_reach.route_fns = {H}
    got = Catches(u).verdict(screen_reach, svc, guard)
    assert (got.status, got.message) == (500, "The request could not be completed")


def test_x3_3c_a_try_finally_around_call_next_does_not_catch(tmp_path):
    from test_und_fixwave_x1 import APP_HEAD, CATCH_ALL, _b4
    mw = ["class M:", "    async def dispatch(self, request, call_next):", "        try:",
          "            return await call_next(request)", "        finally:", "            cleanup()"]
    [x] = _b4(tmp_path, [*APP_HEAD, *CATCH_ALL, *mw]).exceptions
    assert (x.status, x.outcome) == (500, "The request could not be completed")


def test_x3_3c_app_handlers_outside_the_analysed_directories_still_decide(tmp_path):
    from api.services.wiki.understanding.model import FileMeta
    from test_und_fixwave_x1 import APP_HEAD, B4_ROUTES, B4_SVC, CATCH_ALL
    u = _world(tmp_path, B4_ROUTES, B4_SVC, [("svc", 2)], {"g": ("svc", 2, 3, "occupied")}, etype="TaskConflict")
    (tmp_path / "core").mkdir()
    (tmp_path / "core" / "errors.py").write_text("\n".join([*APP_HEAD, *CATCH_ALL]), encoding="utf-8")   # not in u.files
    for name in ("routes", "svc"):
        u.files[f"app/{name}.py"] = FileMeta(lines=1, sha256="x", kind="code", component="c", is_test=False)
    [x] = _uc(u).exceptions
    assert (x.status, x.outcome) == (500, "The request could not be completed")


# ---------- 4: a stored value written only from a bounded request value is bounded for every reader ----------

PROV_ROUTES = ["async def create(payload: Plan):", "    goal = await session.scalar(select(Goal))",
               "    await accept(payload, goal)", "    await replay(goal)"]
PROV_SVC = ["async def accept(plan, goal):", "    ids = []", "    for t in plan.tasks:", "        ids.append(t.id)",
            "    goal.manifest = {'task_ids': [str(i) for i in ids]}",
            "async def replay(goal):", "    previous = goal.manifest",
            "    await check([UUID(i) for i in previous.get('task_ids', [])])",
            "async def check(task_ids):", "    if len(task_ids) > 100:", "        raise ValueError('too many')"]


def _prov_world(tmp_path, limit=100, svc=PROV_SVC, extra_writer=()):
    u = _world(tmp_path, PROV_ROUTES, [*svc, *extra_writer], [("accept", 3), ("replay", 4), ("replay", "check", 8)],
               {"g": ("check", 10, 11, "too many")})
    (tmp_path / "app" / "schemas.py").write_text(f"class Plan(BaseModel):\n    tasks: list[dict] = Field(max_length={limit})", encoding="utf-8")
    u.facts.append(Fact(kind="rule.validation", key="api:Plan.tasks.max", path="app/schemas.py", start=2, end=2,
                        attrs={"target": "Plan.tasks", "constraint": "max_length", "layer": "api"}))
    return u


def test_x3_4_stored_json_key_written_only_from_a_bounded_request_value(tmp_path):
    assert "g" in _dead_keys(_prov_world(tmp_path))


def test_x3_4_a_larger_request_bound_keeps_the_guard(tmp_path):
    assert "g" not in _dead_keys(_prov_world(tmp_path, limit=101))


def test_x3_4_one_unproven_write_site_means_no_bound(tmp_path):
    other = ["def other(body):", "    return {'task_ids': body.ids}"]
    assert "g" not in _dead_keys(_prov_world(tmp_path, extra_writer=other))


def test_x3_4_a_read_of_a_request_value_is_not_a_stored_read(tmp_path):
    svc = [ln.replace("previous = goal.manifest", "previous = payload") for ln in PROV_SVC]
    svc[5] = "async def replay(payload):"
    routes = [*PROV_ROUTES[:3], "    await replay(payload)"]
    u = _world(tmp_path, routes, svc, [("accept", 3), ("replay", 4), ("replay", "check", 8)], {"g": ("check", 10, 11, "too many")})
    (tmp_path / "app" / "schemas.py").write_text("class Plan(BaseModel):\n    tasks: list[dict] = Field(max_length=100)", encoding="utf-8")
    assert "g" not in _dead_keys(u)


def test_x3_4_tuple_unpack_enumerate_helper_row_and_filtered_pick(tmp_path):
    routes = ["async def create(payload: Plan):", "    goal = await lock(payload)", "    out, ids = await build(payload)",
              "    goal.manifest = [{'p': payload.p, 'task_ids': [str(i) for i in ids]}]", "    await replay(payload, goal)"]
    svc = ["async def lock(payload):", "    row = await session.scalar(select(Goal))", "    return row",
           "async def build(plan):", "    ids = []", "    for n, t in enumerate(plan.tasks):", "        ids.append(t.id)",
           "    return 1, ids",
           "async def replay(payload, goal):",
           "    previous = next((m for m in goal.manifest if m.get('p') == payload.p), None)",
           "    await check([UUID(i) for i in previous.get('task_ids', [])])",
           "async def check(task_ids):", "    if len(task_ids) > 100:", "        raise ValueError('too many')"]
    u = _world(tmp_path, routes, svc, [("lock", 2), ("build", 3), ("replay", 5), ("replay", "check", 11)], {"g": ("check", 13, 14, "too many")})
    (tmp_path / "app" / "schemas.py").write_text("class Plan(BaseModel):\n    tasks: list[dict] = Field(max_length=100)", encoding="utf-8")
    u.facts.append(Fact(kind="rule.validation", key="api:Plan.tasks.max", path="app/schemas.py", start=2, end=2,
                        attrs={"target": "Plan.tasks", "constraint": "max_length", "layer": "api"}))
    assert "g" in _dead_keys(u)


# ---------- 5: a check is classified by origin first (a model built from route parameters is request data) ----------

def test_x3_5_validator_of_a_model_built_from_route_parameters_is_a_request_check(tmp_path):
    outer = ["    @field_validator('due')", "    @classmethod", "    def check(cls, value):",
             "        if value is not None and value.tz is None:", "            raise ValueError('due must carry a zone')"]
    route = NL.join(["async def create(due):", "    f = Plan(due=due)", "    await svc(f)", ""])
    [x] = _uc(_twin_src(tmp_path, outer, ["    x: int = 1"], "due must carry a zone", "", route)).exceptions
    assert not x.stored and x.validator


def test_x3_5_validator_of_a_model_never_built_from_the_request_stays_stored(tmp_path):
    outer = ["    @field_validator('due')", "    @classmethod", "    def check(cls, value):",
             "        if value is not None and value.tz is None:", "            raise ValueError('due must carry a zone')"]
    route = NL.join(["async def create(body):", "    f = Plan(due=load())", "    await svc(f)", ""])
    [x] = _uc(_twin_src(tmp_path, outer, ["    x: int = 1"], "due must carry a zone", "", route)).exceptions
    assert x.stored


# ---------- 6: a clause that a proven dedupe makes impossible is not part of the rule's condition ----------

def _rules_after_use_cases(u):
    from api.services.wiki.understanding.fn_rules import merge_rules
    from api.services.wiki.understanding.fn_usecases import build_use_cases
    from api.services.wiki.understanding.brief import build_skeleton
    rules, _ = merge_rules(u, build_skeleton(u))
    build_use_cases(u, build_skeleton(u), rules)
    return rules


DEDUPE_SVC = ["def dup(ids):", "    if len(ids) > 100 or len(set(ids)) != len(ids):", "        raise ValueError('too many')"]


def test_x3_6_dedupe_proven_on_every_caller_drops_the_repeat_clause(tmp_path):
    routes = ["async def create(body, xs):", "    await dup(sorted(set(xs)))"]
    u = _world(tmp_path, routes, DEDUPE_SVC, [("dup", 2)], {"dup": ("dup", 2, 3, "too many")})
    [r] = [r for r in _rules_after_use_cases(u) if r.source == "guard"]
    assert r.condition_text == "len(ids) > 100"


def test_x3_6_one_caller_without_dedupe_keeps_the_clause(tmp_path):
    routes = ["async def create(body, xs):", "    await dup(sorted(set(xs)))", "    await dup(xs)"]
    u = _world(tmp_path, routes, DEDUPE_SVC, [("dup", 2), ("dup", 3)], {"dup": ("dup", 2, 3, "too many")})
    [r] = [r for r in _rules_after_use_cases(u) if r.source == "guard"]
    assert "set(ids)" in r.condition_text


# ---------- 7: the validation envelope: the app's literal message with the validator text as a detail ----------

ENVELOPE_APP = ["from fastapi import FastAPI", "app = FastAPI()", "@app.exception_handler(RequestValidationError)",
                "async def on_invalid(request, exc):",
                "    return JSONResponse(status_code=422, content={'error': {'message': 'Request validation failed', 'details': exc.errors()}})"]


def test_x3_7_validator_row_carries_the_envelope_message_and_the_validator_text(tmp_path):
    from test_und_fixwave_x2 import _validator_world
    from api.services.wiki.understanding.fn_pages import PageBuilder
    uc = _validator_world(tmp_path, ENVELOPE_APP)
    by = {x.outcome: x for x in uc.exceptions}
    assert by["no items"].status == 422 and by["no items"].envelope == "Request validation failed"
    assert PageBuilder.validator_result(by["no items"]) == '422: "Request validation failed" (detail: "no items")'


def test_x3_7_a_handler_that_echoes_the_validator_text_has_no_envelope(tmp_path):
    from test_und_fixwave_x2 import _validator_world
    uc = _validator_world(tmp_path, ["from fastapi import FastAPI", "app = FastAPI()", "@app.exception_handler(RequestValidationError)",
                                     "async def on_invalid(request, exc):",
                                     "    return JSONResponse(status_code=422, content={'message': str(exc)})"])
    assert {x.envelope for x in uc.exceptions} == {""}


# ---------- 8: lifecycles ----------

def _move(key, entity, field, to, frm=None, fn="app/svc.py::f", start=1):
    attrs = {"entity": entity, "field": field, "to": to}
    if frm:
        attrs["from"] = frm
    return Fact(kind="rule.state_transition", key=key, path="app/svc.py", start=start, end=start, fn=fn, attrs=attrs)


def test_x3_8c_a_field_assigned_only_non_literal_values_has_no_transition_rule():
    from api.services.wiki.understanding.fn_rules import _transition_rules
    rules = _transition_rules([_move("a", "Task", "deleted_at", "datetime.now(UTC)")])
    assert rules == []


def test_x3_8c_a_field_with_a_literal_keeps_its_rules_next_to_a_computed_one():
    from api.services.wiki.understanding.fn_rules import _transition_rules
    rules = _transition_rules([_move("a", "Task", "status", "done"), _move("b", "Task", "status", "compute(x)", start=2)])
    assert {r.to for r in rules} == {"done", "compute(x)"}


LIFE_SRC = ["async def step(operation, ctx):", "    phase = operation.phase", "    await run(ctx, phase)",
            "    operation.phase = 'complete'",
            "async def run(ctx, phase):", "    if phase == 'queued':", "        phase = 'auxiliary'",
            "    if phase == 'auxiliary':", "        return await stage(phase, 'remote')",
            "    if phase == 'remote':", "        return await stage(phase, 'bogus_code')",
            "    if phase in ('verify', 'other'):", "        return None",
            "async def stage(phase, nxt):", "    return nxt"]


def _life_machine(tmp_path, src=LIFE_SRC, entity_fields=None):
    from api.services.wiki.understanding.fn_rules import _transition_rules, build_state_machines
    from api.services.wiki.understanding.model import FileMeta, Understanding
    (tmp_path / "app").mkdir(exist_ok=True)
    (tmp_path / "app" / "worker.py").write_text("\n".join(src), encoding="utf-8")
    ent = Fact(kind="data.entity", key="AccountDeletionOperation", path="app/models.py", start=1, end=3,
               attrs={"fields": entity_fields or [{"name": "phase", "type": "str", "default": "queued"}]})
    mv = _move("m", "AccountDeletionOperation", "phase", "complete", fn="app/worker.py::step", start=4)
    mv.path = "app/worker.py"
    u = Understanding(root=str(tmp_path), facts=[ent, mv])
    u.files["app/worker.py"] = FileMeta(lines=len(src), sha256="x", kind="code", component="c", is_test=False)
    rules = _transition_rules([mv])
    [sm] = build_state_machines(u, rules)
    return sm


def test_x3_8a_states_are_assigned_compared_and_passed_literals(tmp_path):
    sm = _life_machine(tmp_path)
    assert set(sm.states) == {"queued", "complete", "auxiliary", "remote", "verify", "other"}   # 'bogus_code' is no state


def test_x3_8b_branch_guarded_by_the_field_draws_the_edge(tmp_path):
    sm = _life_machine(tmp_path)
    edges = {(t["from"], t["to"]) for t in sm.transitions if t["from"]}
    assert edges == {("queued", "auxiliary"), ("auxiliary", "remote")}


def test_x3_8b_an_unrelated_attribute_of_the_same_name_is_ignored(tmp_path):
    sm = _life_machine(tmp_path, [*LIFE_SRC, "def other(job):", "    if job.phase == 'zzz':", "        job.phase = 'yyy'"])
    assert "zzz" not in sm.states and "yyy" not in sm.states
