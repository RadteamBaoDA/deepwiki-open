"""Fix wave X1: reachability from the request schema, stored-data checks, pre-empted rows, validator guards,
hasattr, remaps in steps and catalogue, app-level handlers, swallowing handlers, failure-path actions, by-name rules."""
import pytest

from api.services.wiki.understanding.brief import build_skeleton
from api.services.wiki.understanding.fn_rules import merge_rules
from api.services.wiki.understanding.fn_usecases import build_use_cases
from api.services.wiki.understanding.model import Brief, Fact, Function, Understanding
from api.services.wiki.understanding.graph import find_entries

from test_und_fixwave_w import CATCH_G, CATCH_SVC, H, _uc, _world


def _catch(tmp_path, routes, calls=None, svc=None, guards=None):
    return _uc(_world(tmp_path, routes, svc or CATCH_SVC, calls or [("svc", 3)], guards or CATCH_G))


# ---------- B5: a handler that neither raises nor reads the exception ----------

def test_b5_handler_returning_a_prebuilt_name_without_reading_the_error_swallows(tmp_path):
    uc = _catch(tmp_path, ["async def create(body):", "    response = make()", "    try:", "        await svc(body)",
                           "    except ValueError:", "        return response"], [("svc", 4)])
    assert not uc.exceptions
    assert any("does not raise" in x for x in uc.unreachable)


def test_b5_handler_that_reads_the_exception_keeps_the_row(tmp_path):
    uc = _catch(tmp_path, ["async def create(body):", "    response = make()", "    try:", "        await svc(body)",
                           "    except ValueError as exc:", "        return make(str(exc))"], [("svc", 4)])
    assert [x.outcome for x in uc.exceptions] == ["bad input"]


def test_b5_handler_that_returns_its_own_error_response_is_not_a_swallow(tmp_path):
    uc = _catch(tmp_path, ["async def create(body):", "    try:", "        await svc(body)", "    except ValueError:",
                           "        response = JSONResponse(status_code=400, content={'a': 1})",
                           "        return response"])
    assert uc.exceptions and not any("does not raise" in x for x in uc.unreachable)


# ---------- D-33: a by-name rule whose function is off the walk is not attached ----------

def test_d33_by_name_validation_requires_its_function_on_the_walk():
    ctrl, other = "app/C.py::create", "app/R.py::reset"
    facts = [Fact(kind="contract.http.provides", key="POST /login", path="app/C.py", start=1, end=4,
                  attrs={"method": "POST", "path": "/login", "handler": "create"}),
             Fact(kind="rule.validation", key="api:password.min", path="app/C.py", start=2, end=2, fn=ctrl,
                  attrs={"target": "password", "constraint": "min_length", "layer": "api", "message": "Password required"}),
             Fact(kind="rule.validation", key="domain:password.len", path="app/R.py", start=2, end=2, fn=other,
                  attrs={"target": "password", "constraint": "length", "layer": "domain", "message": "12 to 128 characters"}),
             Fact(kind="rule.validation", key="form:password.len", path="app/F.ts", start=2, end=2,
                  attrs={"target": "password", "constraint": "max_length", "layer": "api", "message": "Too long"})]
    fns = {ctrl: Function(id=ctrl, name="create", qualified="create", path="app/C.py", start=1, end=4),
           other: Function(id=other, name="reset", qualified="reset", path="app/R.py", start=1, end=4)}
    u = Understanding(root=".", facts=facts, functions=fns, entries=find_entries(facts, fns, []))
    rules, _ = merge_rules(u, Brief())
    uc = build_use_cases(u, build_skeleton(u), rules)[0]
    messages = {str(r.message) for r in rules if r.id in uc.rules}
    assert "Password required" in messages and "Too long" in messages   # own function; a bare fact with no function
    assert "12 to 128 characters" not in messages


# ---------- B1a: a guard of a validator method belongs to its class ----------

def test_b1a_guard_in_a_validator_method_is_a_fact_of_its_class(tmp_path):
    (tmp_path / "app").mkdir()
    (tmp_path / "app" / "schemas.py").write_text("\n".join([
        "class Plan(BaseModel):", "    @model_validator(mode='after')", "    def check(self):",
        "        if self.a is not None and self.b is not None:", "            raise ValueError('a and b are exclusive')",
        "        return self", "    def helper(self):", "        if self.c:", "            raise ValueError('not a validator')"]), encoding="utf-8")
    (tmp_path / "app" / "routes.py").write_text("async def create(body: Plan):\n    return 1\n", encoding="utf-8")
    chk, helper = "app/schemas.py::Plan.check", "app/schemas.py::Plan.helper"
    fns = {H: Function(id=H, name="create", qualified="create", path="app/routes.py", start=1, end=2),
           chk: Function(id=chk, name="check", qualified="Plan.check", path="app/schemas.py", start=3, end=6),
           helper: Function(id=helper, name="helper", qualified="Plan.helper", path="app/schemas.py", start=7, end=9)}
    mk = lambda key, fn, a, b, msg: Fact(kind="rule.guard", key=key, path="app/schemas.py", start=a, end=b, fn=fn,
                                         attrs={"condition_text": "x", "outcome": "throw", "exception_type": "ValueError",
                                                "message": msg, "subjects": ["x"]})
    facts = [Fact(kind="contract.http.provides", key="POST /x", path="app/routes.py", start=1, end=2, fn=H,
                  attrs={"method": "POST", "path": "/x", "handler": "create"}),
             mk("guard:schemas:4", chk, 4, 5, "a and b are exclusive"), mk("guard:schemas:8", helper, 8, 9, "not a validator"),
             Fact(kind="rule.validation", key="api:Plan.name.required", path="app/schemas.py", start=1, end=1,
                  attrs={"target": "Plan.name", "constraint": "required", "layer": "api", "message": "Name required"})]
    u = Understanding(root=str(tmp_path), facts=facts, functions=fns, entries=find_entries(facts, fns, []),
                      type_uses={H: [["app/schemas.py", "Plan"]]})
    uc = _uc(u)
    shown = {x.outcome for x in uc.exceptions}
    assert "a and b are exclusive" in shown      # the validator's guard now joins the walk through its class
    assert "not a validator" not in shown        # a service method of the same class stays out


# ---------- A1-a / A2: a size bound from the request schema ----------

SCHEMA = ["class GoalUpdate(BaseModel):",
          "    milestones: list[dict] | None = Field(default=None, max_length=100)"]
BOUND_SVC_X = ["def validate(task_ids):", "    if len(task_ids) > 100 or len(set(task_ids)) != len(task_ids):",
               "        raise ValueError('at most 100 unique')"]
G_X = {"g": ("validate", 2, 3, "at most 100 unique")}


def _bound_world(tmp_path, routes, schema=SCHEMA, svc=BOUND_SVC_X, extra_calls=()):
    from api.services.wiki.understanding.reach import Reach
    u = _world(tmp_path, routes, svc, [("validate", 4), *extra_calls], G_X)
    (tmp_path / "app" / "schemas.py").write_text("\n".join(schema), encoding="utf-8")
    u.facts.append(Fact(kind="rule.validation", key="api:GoalUpdate.milestones.max", path="app/schemas.py", start=2, end=2,
                        attrs={"target": "GoalUpdate.milestones", "constraint": "max_length", "layer": "api"}))
    reach = Reach(u, {H}, u.edges)
    return u, reach, {f.key for f in u.facts_of("rule.guard") if reach.dead_fact(f)}


ROUTES_X = ["async def create(payload: GoalUpdate):",
            "    items = [dict(m) for m in (payload.milestones or [])]",
            "    ids = list(dict.fromkeys(UUID(str(x['task_id'])) for x in items if x.get('task_id')))",
            "    await validate(ids)"]


def test_a1a_field_max_length_of_the_request_model_bounds_the_collection(tmp_path):
    u, reach, dead = _bound_world(tmp_path, ROUTES_X)
    assert dead == {"g"}   # both halves are false: at most 100 items, no duplicates
    assert "at most 100 items" in " ".join(reach.proof.values()) and "GoalUpdate.milestones" in " ".join(reach.proof.values())


def test_a1a_a_larger_limit_a_missing_limit_or_a_plain_class_keep_the_guard(tmp_path):
    assert _bound_world(tmp_path, ROUTES_X, ["class GoalUpdate(BaseModel):", "    milestones: list[dict] = Field(max_length=101)"])[2] == set()
    assert _bound_world(tmp_path, ROUTES_X, ["class GoalUpdate(BaseModel):", "    milestones: list[dict] = Field(default=None)"])[2] == set()
    assert _bound_world(tmp_path, ROUTES_X, ["class GoalUpdate:", "    milestones: list[dict] = Field(max_length=100)"])[2] == set()


def test_a1a_a_model_built_without_validation_on_the_walk_keeps_the_guard(tmp_path):
    routes = [ROUTES_X[0], "    payload = payload.model_copy(update={'milestones': []})", *ROUTES_X[1:]]
    assert _bound_world(tmp_path, routes)[2] == set()


def test_a1a_bound_flows_through_a_call_argument_and_annotated_fields(tmp_path):
    routes = ["async def create(payload: GoalUpdate):", "    await wrap(payload)"]
    svc = ["def wrap(p):", "    ids = list(dict.fromkeys(m['id'] for m in p.milestones))", "    validate(ids)",
           *["def validate(task_ids):", "    if len(task_ids) > 100 or len(set(task_ids)) != len(task_ids):",
             "        raise ValueError('at most 100 unique')"]]
    schema = ["class GoalUpdate(BaseModel):", "    milestones: Annotated[list[dict], Field(max_length=100)]"]
    from api.services.wiki.understanding.reach import Reach
    u = _world(tmp_path, routes, svc, [("wrap", 2), ("wrap", "validate", 3)], {"g": ("validate", 5, 6, "m")})
    (tmp_path / "app" / "schemas.py").write_text("\n".join(schema), encoding="utf-8")
    u.facts.append(Fact(kind="rule.validation", key="api:x", path="app/schemas.py", start=2, end=2, attrs={"target": "GoalUpdate.m"}))
    reach = Reach(u, {H}, u.edges)
    assert [f.key for f in u.facts_of("rule.guard") if reach.dead_fact(f)] == ["g"]


def test_a1a_loop_append_is_bounded_by_the_loop_source(tmp_path):
    from api.services.wiki.understanding.reach import Reach
    routes = ["async def create(payload: GoalUpdate):", "    await build(payload.milestones or [])"]
    svc = ["def build(ms):", "    ids = []", "    for m in ms:", "        if m:", "            ids.append(m['id'])",
           "    validate(list(dict.fromkeys(ids)))",
           "def validate(task_ids):", "    if len(task_ids) > 100 or len(set(task_ids)) != len(task_ids):",
           "        raise ValueError('at most 100 unique')"]
    u = _world(tmp_path, routes, svc, [("build", 2), ("build", "validate", 6)], {"g": ("validate", 8, 9, "m")})
    (tmp_path / "app" / "schemas.py").write_text("\n".join(SCHEMA), encoding="utf-8")
    u.facts.append(Fact(kind="rule.validation", key="api:x", path="app/schemas.py", start=2, end=2, attrs={"target": "GoalUpdate.m"}))
    reach = Reach(u, {H}, u.edges)
    assert [f.key for f in u.facts_of("rule.guard") if reach.dead_fact(f)] == ["g"]
    # two loops, or an append in a nested loop: no bound
    nested = list(svc)
    nested[3:5] = ["    for k in ms:", "        for m in ms:", "            ids.append(m['id'])"]
    nested[2] = "    for m in ms:"
    u2 = _world(tmp_path, routes, nested, [("build", 2), ("build", "validate", 7)], {"g": ("validate", 9, 10, "m")})
    u2.facts.append(Fact(kind="rule.validation", key="api:x", path="app/schemas.py", start=2, end=2, attrs={"target": "GoalUpdate.m"}))
    r2 = Reach(u2, {H}, u2.edges)
    assert not [f for f in u2.facts_of("rule.guard") if r2.dead_fact(f)]


# ---------- B2: hasattr(p, "m") is true when the program relies on p.m ----------

HAS_ROUTES = ["async def create(session: AsyncSession):", "    if hasattr(session, 'scalar'):",
              "        v = await session.scalar(1)", "    else:", "        v = await lock(session)",
              "    try:", "        await lock(session)", "    except HTTPException:",
              "        raise HTTPException(status_code=503, detail='busy')"]


def _has_world(tmp_path, lock_body):
    svc = ["def lock(session: AsyncSession):", *lock_body, "        raise HTTPException(409, 'state changed')"]
    return _uc(_world(tmp_path, HAS_ROUTES, svc, [("lock", 5), ("lock", 7)], {"g": ("lock", 3, 4, "state changed")},
                      etype="HTTPException"))


def test_b2_hasattr_true_removes_the_test_double_branch_and_the_remap_applies(tmp_path):
    uc = _has_world(tmp_path, ["    s = session.scalar(1)", "    if s:"])
    [x] = uc.exceptions
    assert (x.status, x.outcome) == (503, "busy")


def test_b2_without_an_unconditional_use_of_the_attribute_nothing_is_decided(tmp_path):
    uc = _has_world(tmp_path, ["    s = 1", "    if s:"])
    [x] = uc.exceptions
    assert x.status == 0 and x.outcome == "state changed"


def test_b2_a_use_under_a_hasattr_test_does_not_count(tmp_path):
    uc = _has_world(tmp_path, ["    s = session.scalar(1) if hasattr(session, 'scalar') else 0", "    if s:"])
    [x] = uc.exceptions
    assert x.status == 0


# ---------- B3: the remap reaches the step text and the rule catalogue ----------

REMAP_ROUTES = ["async def create(body):", "    try:", "        await svc(body)", "    except ValueError:",
                "        raise HTTPException(status_code=422, detail='Invalid filters')"]


def _remap_world(tmp_path, routes=REMAP_ROUTES):
    u = _world(tmp_path, routes, CATCH_SVC, [("svc", 3)], CATCH_G)
    rules, _ = merge_rules(u, build_skeleton(u))
    return u, rules, build_use_cases(u, build_skeleton(u), rules)


def test_b3_check_step_names_the_catchers_message(tmp_path):
    from api.services.wiki.understanding.fn_phrase import slot_text
    u, rules, ucs = _remap_world(tmp_path)
    uc = ucs[0]
    step = next(s for s in uc.steps if s.type == "check")
    assert step.slots["shown"] == "Invalid filters"
    assert slot_text(uc, u)[step.id]["rule"] == "Invalid filters"      # not "bad input"


def test_b3_catalogue_states_the_answer_and_keeps_the_raised_text_for_traceability(tmp_path):
    from api.services.wiki.understanding.fn_phrase import _apply_remaps
    u, rules, ucs = _remap_world(tmp_path)
    [rule] = [r for r in rules if r.source == "guard"]
    rule.statement = 'Rejected with "bad input" when the value is empty'
    _apply_remaps(rules, ucs, "en")
    assert rule.statement == 'Rejected with "Invalid filters" (HTTP 422) when the value is empty'
    assert rule.user_message == "Invalid filters" and rule.message == "bad input"


def test_b3_catalogue_is_unchanged_where_the_use_cases_disagree(tmp_path):
    from api.services.wiki.understanding.fn_phrase import _apply_remaps
    u, rules, ucs = _remap_world(tmp_path)
    [rule] = [r for r in rules if r.source == "guard"]
    rule.statement = 'Rejected with "bad input" when the value is empty'
    other = ucs[0].model_copy(deep=True, update={"id": "UC-GEN-99", "exceptions": []})   # walks the rule, no remap row
    _apply_remaps(rules, [ucs[0], other], "en")
    assert rule.statement.startswith('Rejected with "bad input" when') and not rule.user_message
    assert "shown as" not in rule.statement   # X3/2: the Shown column is the only place of a client text


# ---------- B4: the application's exception handlers ----------

B4_ROUTES = ["async def create(body):", "    await svc(body)", "from fastapi import APIRouter"]
B4_SVC = ["def svc(b):", "    if b:", "        raise TaskConflict('occupied')"]
APP_HEAD = ["class TaskConflict(Exception):", "    pass", "app = FastAPI()"]
CATCH_ALL = ["@app.exception_handler(Exception)", "async def internal_error(request, exc):",
             "    return JSONResponse(status_code=500, content={'error': {'code': 'E', 'message': 'The request could not be completed'}})"]


def _b4(tmp_path, errors, extra=None):
    from api.services.wiki.understanding.model import FileMeta
    u = _world(tmp_path, B4_ROUTES, B4_SVC, [("svc", 2)], {"g": ("svc", 2, 3, "occupied")}, etype="TaskConflict")
    (tmp_path / "app" / "errors.py").write_text("\n".join(errors), encoding="utf-8")
    for name in ("routes", "svc", "errors", *(extra or {})):
        if extra and name in extra:
            (tmp_path / "app" / f"{name}.py").write_text(extra[name], encoding="utf-8")
        u.files[f"app/{name}.py"] = FileMeta(lines=1, sha256="x", kind="code", component="c", is_test=False)
    return _uc(u)


def test_b4_the_catch_all_handler_of_the_app_answers_an_unmapped_exception(tmp_path):
    uc = _b4(tmp_path, [*APP_HEAD, *CATCH_ALL])
    [x] = uc.exceptions
    assert (x.status, x.outcome) == (500, "The request could not be completed")
    assert x.caught_by == ["app/errors.py:5"]


def test_b4_no_handler_at_all_is_the_framework_default_and_says_so(tmp_path):
    [x] = _b4(tmp_path, APP_HEAD).exceptions
    assert (x.status, x.outcome, x.caught_by) == (500, "Internal Server Error", ["framework default"])


def test_b4_the_nearest_type_in_mro_order_wins(tmp_path):
    specific = ["@app.exception_handler(TaskConflict)", "async def conflict(request, exc):",
                "    return JSONResponse(status_code=409, content={'message': 'Task conflict'})"]
    [x] = _b4(tmp_path, [*APP_HEAD, *CATCH_ALL, *specific]).exceptions
    assert (x.status, x.outcome) == (409, "Task conflict")


def test_b4_handler_registered_with_add_exception_handler_counts(tmp_path):
    reg = ["async def conflict(request, exc):", "    return JSONResponse(status_code=409, content={'message': 'Task conflict'})",
           "app.add_exception_handler(TaskConflict, conflict)"]
    [x] = _b4(tmp_path, [*APP_HEAD, *reg]).exceptions
    assert (x.status, x.outcome) == (409, "Task conflict")


def test_b4_a_handler_that_passes_the_exception_on_and_a_catching_middleware_give_no_verdict(tmp_path):
    passes = ["@app.exception_handler(TaskConflict)", "async def conflict(request, exc):", "    return render(exc)"]
    assert _b4(tmp_path, [*APP_HEAD, *passes]).exceptions[0].status == 0
    mw = ["class M:", "    async def dispatch(self, request, call_next):", "        try:",
          "            return await call_next(request)", "        except Exception:", "            return None"]
    [x] = _b4(tmp_path, [*APP_HEAD, *CATCH_ALL, *mw]).exceptions
    assert x.status == 0


def test_b4_ui_text_of_a_status_no_test_names_is_the_helpers_fallback_key(tmp_path):
    from api.services.wiki.understanding.model import FileMeta
    from api.services.wiki.understanding.ui_errors import fallback_ui_text
    (tmp_path / "ui").mkdir()
    page = ["const conflict = err.status === 409;",
            "<p>{conflict ? t('proposal.conflict') : t(ownerFailureKey(err, 'goal.missing', 'proposal.acceptFailed'))}</p>"]
    helper = ["export function ownerFailureKey(error: unknown, missingKey: string, fallbackKey: string) {",
              "  if (error.status === 404) return missingKey;", "  if (error.status === 403) return 'denied';",
              "  return fallbackKey;", "}"]
    (tmp_path / "ui" / "page.tsx").write_text("\n".join(page), encoding="utf-8")
    (tmp_path / "ui" / "helper.ts").write_text("\n".join(helper), encoding="utf-8")
    texts = [Fact(kind="ui.text", key="k", path="locales/en/x.json", start=1, end=1,
                  attrs={"key": "proposal.acceptFailed", "text": "Could not accept this proposal.", "lang": "en"})]
    u = Understanding(root=str(tmp_path), facts=texts)
    u.files = {p: FileMeta(lines=5, sha256="x", kind="code", component="ui", is_test=False) for p in ("ui/page.tsx", "ui/helper.ts")}
    hit = fallback_ui_text(u, "en", ["ui/page.tsx"])
    assert hit is not None and hit[:2] == ("Could not accept this proposal.", "proposal.acceptFailed")
    (tmp_path / "ui" / "helper2.ts").write_text("\n".join(helper).replace("403", "500"), encoding="utf-8")   # the helper tests 500
    u.files = {p: FileMeta(lines=5, sha256="x", kind="code", component="ui", is_test=False) for p in ("ui/page.tsx", "ui/helper2.ts")}
    assert fallback_ui_text(u, "en", ["ui/page.tsx"]) is None


# ---------- stored-data checks ----------

STORED_ROUTES = ["async def create(body):", "    await svc(body.id)"]
STORED_SVC = ["def svc(goal_id):",
              "    goal = session.scalar(select(Goal).where(Goal.id == goal_id))",
              "    if goal is None:", "        raise ValueError('missing')",
              "    ids = [m['id'] for m in goal.milestones]",
              "    if len(ids) > 100:", "        raise ValueError('too many stored')",
              "    if len(goal_id) > 100:", "        raise ValueError('too long')",
              "    if goal.expires_at < datetime.now():", "        raise ValueError('expired')"]
STORED_G = {"missing": ("svc", 3, 4, "missing"), "stored": ("svc", 6, 7, "too many stored"),
            "request": ("svc", 8, 9, "too long"), "clock": ("svc", 10, 11, "expired")}


def test_stored_check_only_when_every_tested_value_comes_from_a_loaded_row(tmp_path):
    uc = _uc(_world(tmp_path, STORED_ROUTES, STORED_SVC, [("svc", 2)], STORED_G))
    by = {x.outcome: x for x in uc.exceptions}
    assert by["too many stored"].stored and by["too many stored"].id.startswith("C")
    assert not by["missing"].stored      # that the row exists depends on the key the request gave
    assert not by["too long"].stored     # a request value
    assert not by["expired"].stored      # a clock
    assert all(x.id.startswith("E") for x in uc.exceptions if not x.stored)


def test_stored_check_follows_a_loop_append_through_a_helper(tmp_path):
    svc = ["def svc(goal_id):", "    goal = session.scalar(select(Goal).where(Goal.id == goal_id))",
           "    check(milestone_ids(goal.milestones or []))",
           "def milestone_ids(ms):", "    ids = []", "    for m in ms:", "        ids.append(m['id'])",
           "    return list(dict.fromkeys(ids))",
           "def check(task_ids):", "    if len(task_ids) > 100:", "        raise ValueError('too many stored')"]
    uc = _uc(_world(tmp_path, STORED_ROUTES, svc, [("svc", 2), ("svc", "check", 3), ("svc", "milestone_ids", 3)],
                    {"g": ("check", 10, 11, "too many stored")}))
    assert [(x.id, x.stored) for x in uc.exceptions] == [("C1", True)]


def test_stored_check_is_not_claimed_for_a_value_that_comes_from_the_request(tmp_path):
    svc = ["def svc(ids):", "    check(ids)", "def check(task_ids):", "    if len(task_ids) > 100:", "        raise ValueError('too many')"]
    uc = _uc(_world(tmp_path, ["async def create(body):", "    await svc(body.ids)"], svc, [("svc", 2), ("svc", "check", 2)],
                    {"g": ("check", 4, 5, "too many")}))
    assert [(x.id, x.stored) for x in uc.exceptions] == [("E1", False)]


@pytest.mark.asyncio
async def test_stored_rows_are_a_separate_table_and_leave_the_diagram_and_tests():
    b, ucs = await _fixture_builder_x1()
    uc = ucs[1]
    assert uc.exceptions
    keep = uc.exceptions[0]
    stored = keep.model_copy(update={"id": "C1", "stored": True, "outcome": "Stored data is inconsistent"})
    uc = uc.model_copy(update={"exceptions": [*uc.exceptions[1:], stored] if len(uc.exceptions) > 1 else [stored]})
    md = b.uc_body(uc, "##", page=False)
    assert "Consistency checks on stored data" in md
    head, _, tail = md.partition("Consistency checks on stored data")
    assert "Stored data is inconsistent" in tail and "Stored data is inconsistent" not in head
    assert "| # | When | Result | Rule |" in tail
    assert "Stored data is inconsistent" not in b.flow_diagram(uc)
    from api.services.wiki.understanding.fn_matrix import build_matrix, build_scenarios
    scen = build_scenarios(b.u, [uc], b.rules, build_matrix(b.u, [uc]))
    assert not any("Stored data is inconsistent" in str(s) for s in scen[uc.id])


async def _fixture_builder_x1():
    from test_und_fixwave_t import _fixture_builder
    return await _fixture_builder()


# ---------- B1b: the validator of an internal type repeats the request validator ----------

def _twin_world(tmp_path, with_outer=True):
    from api.services.wiki.understanding.model import Edge
    (tmp_path / "app").mkdir(exist_ok=True)
    (tmp_path / "app" / "schemas.py").write_text("\n".join([
        "class Plan(BaseModel):", "    @model_validator(mode='after')", "    def check(self):", "        for item in self.items:",
        "            if item.a is not None and item.b is not None:", "                raise ValueError('a and b are exclusive')",
        "        return self",
        "class Inner(BaseModel):", "    @model_validator(mode='after')", "    def check(self):",
        "        if self.b is not None and self.a is not None:", "            raise ValueError('a and b are exclusive')",
        "        return self"]), encoding="utf-8")
    (tmp_path / "app" / "routes.py").write_text("async def create(body: Plan):\n    await svc(body)\n", encoding="utf-8")
    (tmp_path / "app" / "svc.py").write_text("def svc(b):\n    return Inner(a=1)\n", encoding="utf-8")
    outer, inner, svc = "app/schemas.py::Plan.check", "app/schemas.py::Inner.check", "app/svc.py::svc"
    fns = {H: Function(id=H, name="create", qualified="create", path="app/routes.py", start=1, end=2),
           svc: Function(id=svc, name="svc", qualified="svc", path="app/svc.py", start=1, end=2),
           outer: Function(id=outer, name="check", qualified="Plan.check", path="app/schemas.py", start=3, end=7),
           inner: Function(id=inner, name="check", qualified="Inner.check", path="app/schemas.py", start=10, end=13)}
    mk = lambda key, fn, a, b: Fact(kind="rule.guard", key=key, path="app/schemas.py", start=a, end=b, fn=fn,
                                    attrs={"condition_text": "x", "outcome": "throw", "exception_type": "ValueError",
                                           "message": "proposal a and b are exclusive" if fn.endswith("Plan.check") else "a and b are exclusive",
                                           "subjects": ["x"]})
    facts = [Fact(kind="contract.http.provides", key="POST /x", path="app/routes.py", start=1, end=2, fn=H,
                  attrs={"method": "POST", "path": "/x", "handler": "create"}),
             mk("guard:s:5", outer, 5, 6), mk("guard:s:11", inner, 11, 12)]
    if not with_outer:
        facts.pop(1)
    edges = [Edge(src=H, dst=svc, line=2, kind="call", conf="exact")]
    return Understanding(root=str(tmp_path), facts=facts, functions=fns, edges=edges, entries=find_entries(facts, fns, edges),
                         type_uses={H: [["app/schemas.py", "Plan"]], svc: [["app/schemas.py", "Inner"]]})


def test_b1b_the_inner_validator_joins_the_outer_row_as_also_checked(tmp_path):
    uc = _uc(_twin_world(tmp_path))
    [x] = uc.exceptions
    assert x.id == "E1" and not x.stored and x.also_checked and len(x.facts) == 2


def test_b1b_without_the_outer_check_the_internal_validator_is_a_consistency_check(tmp_path):
    uc = _uc(_twin_world(tmp_path, with_outer=False))
    assert [(x.id, x.stored) for x in uc.exceptions] == [("C1", True)]


# ---------- A3: a later "not found" the earlier state guard normally pre-empts ----------

A3_SVC = ["def svc(row_id):",
          "    row = session.scalar(select(Item).where(Item.id == row_id))",
          "    if row.status != 'open':", "        raise ValueError('not open')",
          "    accept(row.id)",
          "def accept(item_id):",
          "    item = session.scalar(select(Item).where(Item.id == item_id, Item.status == 'open'))",
          "    if item is None:", "        raise ValueError('gone')"]
A3_G = {"state": ("svc", 3, 4, "not open"), "gone": ("accept", 8, 9, "gone")}


def test_a3_later_none_check_on_the_row_the_state_guard_loaded_is_labelled_preempted(tmp_path):
    uc = _uc(_world(tmp_path, ["async def create(body):", "    await svc(body.id)"], A3_SVC,
                    [("svc", 2), ("svc", "accept", 5)], A3_G))
    by = {x.outcome: x for x in uc.exceptions}
    assert by["gone"].preempted_by == by["not open"].id
    assert not by["not open"].preempted_by


def test_a3_no_label_when_the_second_query_looks_up_another_row(tmp_path):
    svc = [*A3_SVC[:4], "    accept(body_id)", *A3_SVC[5:]]
    svc[0] = "def svc(row_id, body_id):"
    uc = _uc(_world(tmp_path, ["async def create(body):", "    await svc(body.id, body.other)"], svc,
                    [("svc", 2), ("svc", "accept", 5)], A3_G))
    assert not any(x.preempted_by for x in uc.exceptions)


# ---------- D-29: an action that only runs after a failure is not a main-flow step ----------

def _calc_world(tmp_path, routes):
    svc = ["def svc(body):", "    return body", "def record(success):", "    if success:", "        return",
           "    delay = 2 ** 3"]
    u = _world(tmp_path, routes, svc, [("svc", 3), ("record", 4)], {})
    u.facts.append(Fact(kind="rule.calculation", key="delay", path="app/svc.py", start=6, end=6, fn="app/svc.py::record",
                        attrs={"target": "delay"}))
    u.edges = [e for e in u.edges if e.dst != "app/svc.py::record"]
    return u


def _record_edges(u, lines):
    from api.services.wiki.understanding.model import Edge
    u.edges += [Edge(src=H, dst="app/svc.py::record", line=n, kind="call", conf="exact") for n in lines]
    return u


def test_d29_action_reached_only_from_the_except_handler_is_not_a_main_step(tmp_path):
    routes = ["async def create(body):", "    try:", "        await svc(body)", "    except ValueError:",
              "        record(False)", "    record(True)"]
    uc = _uc(_record_edges(_calc_world(tmp_path, routes), [5, 6]))
    assert not any(s.type == "calculate" for s in uc.steps)
    assert any("only runs after a failure" in x for x in uc.unreachable)


def test_d29_action_also_reached_from_the_main_path_stays_a_step(tmp_path):
    routes = ["async def create(body):", "    try:", "        await svc(body)", "    except ValueError:",
              "        record(False)", "    record(False)"]
    uc = _uc(_record_edges(_calc_world(tmp_path, routes), [5, 6]))
    assert any(s.type == "calculate" for s in uc.steps)
