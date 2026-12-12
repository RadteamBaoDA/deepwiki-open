"""Fix wave X2: validator status and input closure, stored origin of loop variables, failure-path action under its
exception row, swallow with a visible redirect, conditional write wording, UI texts, mock facts, navigation."""
import re

import pytest

from api.services.wiki.understanding.fn_usecases import build_use_cases
from api.services.wiki.understanding.brief import build_skeleton
from api.services.wiki.understanding.fn_rules import merge_rules
from api.services.wiki.understanding.graph import find_entries
from api.services.wiki.understanding.files import SourceFile
from api.services.wiki.understanding.model import Brief, Edge, Fact, Function, Understanding
from api.services.wiki.understanding.parsers import sniff_controls

from test_und_fixwave_w import CATCH_G, CATCH_SVC, H, _uc, _world


def _validator_world(tmp_path, app_lines=()):
    """POST /x takes `body: Plan`; `Plan.items` holds `Item` (nested input); `Resp` is only returned."""
    (tmp_path / "app").mkdir()
    (tmp_path / "app" / "schemas.py").write_text("\n".join([
        "class Item(BaseModel):", "    n: int", "    @model_validator(mode='after')", "    def chk(self):",
        "        if self.n > 5:", "            raise ValueError('n too big')", "        return self",
        "class Plan(BaseModel):", "    items: list[Item]", "    @model_validator(mode='after')", "    def chk(self):",
        "        if not self.items:", "            raise ValueError('no items')", "        return self",
        "class Resp(BaseModel):", "    @model_validator(mode='after')", "    def chk(self):",
        "        if self.n > 7:", "            raise ValueError('resp too big')", "        return self"]), encoding="utf-8")
    (tmp_path / "app" / "routes.py").write_text("async def create(body: Plan) -> Resp:\n    return 1\n", encoding="utf-8")
    if app_lines:
        (tmp_path / "app" / "main.py").write_text("\n".join(app_lines), encoding="utf-8")
    mk_fn = lambda q, a, b: Function(id=f"app/schemas.py::{q}", name="chk", qualified=q, path="app/schemas.py", start=a, end=b)
    fns = {H: Function(id=H, name="create", qualified="create", path="app/routes.py", start=1, end=2),
           "app/schemas.py::Item.chk": mk_fn("Item.chk", 4, 7), "app/schemas.py::Plan.chk": mk_fn("Plan.chk", 11, 14),
           "app/schemas.py::Resp.chk": mk_fn("Resp.chk", 17, 20)}
    mk = lambda key, q, a, msg: Fact(kind="rule.guard", key=key, path="app/schemas.py", start=a, end=a + 1, fn=f"app/schemas.py::{q}",
                                     attrs={"condition_text": "x", "outcome": "throw", "exception_type": "ValueError",
                                            "message": msg, "subjects": ["x"]})
    facts = [Fact(kind="contract.http.provides", key="POST /x", path="app/routes.py", start=1, end=2, fn=H,
                  attrs={"method": "POST", "path": "/x", "handler": "create"}),
             mk("g1", "Item.chk", 5, "n too big"), mk("g2", "Plan.chk", 12, "no items"), mk("g3", "Resp.chk", 18, "resp too big")]
    u = Understanding(root=str(tmp_path), facts=facts, functions=fns, entries=find_entries(facts, fns, []),
                      type_uses={H: [["app/schemas.py", "Plan"], ["app/schemas.py", "Item"], ["app/schemas.py", "Resp"]]})
    from api.services.wiki.understanding.model import FileMeta
    for name in ("schemas", "routes", *(["main"] if app_lines else [])):
        u.files[f"app/{name}.py"] = FileMeta(lines=1, sha256="x", kind="code", component="c", is_test=False)
    return _uc(u)


# ---------- 9 / 10: validator guards ----------

def test_x9_validator_guard_of_an_input_or_nested_input_type_has_the_framework_status(tmp_path):
    uc = _validator_world(tmp_path, ["from fastapi import FastAPI", "app = FastAPI()"])
    by = {x.outcome: x for x in uc.exceptions}
    assert by["n too big"].status == 422 and not by["n too big"].stored   # nested in the request body type
    assert by["no items"].status == 422 and not by["no items"].stored


def test_x9_an_app_level_handler_of_the_validation_error_decides_the_status(tmp_path):
    uc = _validator_world(tmp_path, ["from fastapi import FastAPI", "app = FastAPI()", "@app.exception_handler(RequestValidationError)",
                                     "async def on_invalid(request, exc):",
                                     "    return JSONResponse(status_code=400, content={'detail': 'bad'})"])
    assert {x.status for x in uc.exceptions if x.kind == "guard" and not x.stored} == {400}


def test_x9_a_status_nobody_knows_is_not_zero(tmp_path):
    uc = _validator_world(tmp_path)   # no fastapi/starlette in the repository: the framework is unknown
    assert all(x.status == 0 for x in uc.exceptions)   # no status is claimed ...
    from api.services.wiki.understanding.fn_pages import PageBuilder
    assert PageBuilder.status_cell(0) == "—" and PageBuilder.status_cell(422) == "422"


def test_x10_validator_of_a_type_the_handler_does_not_take_is_a_stored_check(tmp_path):
    uc = _validator_world(tmp_path, ["from fastapi import FastAPI", "app = FastAPI()"])
    by = {x.outcome: x for x in uc.exceptions}
    assert by["resp too big"].stored and by["resp too big"].id.startswith("C")


# ---------- 11: an element of a loaded collection is a stored value ----------

LOOP_SVC = ["def svc(limit):",
            "    rows = list((session.scalars(select(Goal).limit(limit + 1))).all())",
            "    more, rows = len(rows) > limit, rows[:limit]",
            "    for goal in rows:",
            "        check(ids_of(goal.milestones or []))",
            "def ids_of(ms):", "    return [m['id'] for m in ms]",
            "def check(task_ids):", "    if len(task_ids) > 100:", "        raise ValueError('too many stored')"]


def test_x11_loop_variable_over_loaded_rows_and_its_attributes_are_stored(tmp_path):
    uc = _uc(_world(tmp_path, ["async def create(body):", "    await svc(body.limit)"], LOOP_SVC,
                    [("svc", 2), ("svc", "check", 5), ("svc", "ids_of", 5)], {"g": ("check", 9, 10, "too many stored")}))
    assert [(x.id, x.stored) for x in uc.exceptions] == [("C1", True)]


def test_x11_a_loop_over_a_request_collection_is_not_stored(tmp_path):
    svc = ["def svc(items):", "    for it in items:", "        check(it.ids)",
           "def check(task_ids):", "    if len(task_ids) > 100:", "        raise ValueError('too many')"]
    uc = _uc(_world(tmp_path, ["async def create(body):", "    await svc(body.items)"], svc,
                    [("svc", 2), ("svc", "check", 3)], {"g": ("check", 5, 6, "too many")}))
    assert [(x.id, x.stored) for x in uc.exceptions] == [("E1", False)]


def test_x11_the_size_of_a_sliced_row_list_is_not_stored(tmp_path):
    svc = ["def svc(limit):", "    rows = list((session.scalars(select(Goal))).all())", "    rows = rows[:limit]",
           "    if len(rows) > 3:", "        raise ValueError('too many rows')"]
    uc = _uc(_world(tmp_path, ["async def create(body):", "    await svc(body.limit)"], svc, [("svc", 2)],
                    {"g": ("svc", 4, 5, "too many rows")}))
    assert [(x.id, x.stored) for x in uc.exceptions] == [("E1", False)]


# ---------- 12: a failure-path action under the row its handler serves ----------

def _failure_world(tmp_path, routes, record_lines=(5, 7), guard_status=None):
    svc = ["def svc(b):", "    if b:", "        raise ValueError('bad input')", "def record(success):", "    if success:",
           "        return", "    delay = 2 ** 3"]
    svc_line = next(i + 1 for i, ln in enumerate(routes) if "svc(" in ln)
    u = _world(tmp_path, routes, svc, [("svc", svc_line), *[("record", n) for n in record_lines]], {"g": ("svc", 2, 3, "bad input")})
    for g in u.facts_of("rule.guard"):
        if guard_status:
            g.attrs["status"] = guard_status
    u.facts.append(Fact(kind="rule.calculation", key="delay", path="app/svc.py", start=7, end=7, fn="app/svc.py::record",
                        attrs={"target": "delay"}))
    return _uc(u)


FAIL_ROUTES = ["async def create(body):", "    try:", "        await svc(body)", "    except ValueError:",
               "        record(False)", "        raise HTTPException(status_code=401, detail='Wrong login')"]


def test_x12_failure_path_action_is_attached_to_the_row_its_handler_serves(tmp_path):
    uc = _failure_world(tmp_path, [*FAIL_ROUTES, "    record(True)"])
    assert not any(s.type == "calculate" for s in uc.steps)
    assert [(x.outcome, len(x.after)) for x in uc.exceptions] == [("Wrong login", 1)]


def test_x12_the_result_cell_says_what_the_system_then_does(tmp_path):
    from api.services.wiki.understanding.fn_phrase import then_clause
    uc = _failure_world(tmp_path, [*FAIL_ROUTES, "    record(True)"])
    u = Understanding(root=".")
    assert then_clause(u, uc.exceptions[0].after[0], "en") == "recalculates delay"


def test_x12_an_action_no_row_can_be_tied_to_is_not_rendered(tmp_path):
    routes = ["async def create(body):", "    try:", "        await svc(body)", "    except ValueError:", "        pass",
              "    try:", "        raise OSError()", "    except OSError:", "        record(False)", "    record(True)"]
    uc = _failure_world(tmp_path, routes, (9, 10))
    assert not any(x.after for x in uc.exceptions)
    assert any("only runs after a failure" in x for x in uc.unreachable)


# ---------- 13: swallowed rows that visibly end in a redirect ----------

REDIRECT_SVC = ["def svc(b):", "    if b:", "        raise ValueError('bad one')", "    if b > 1:", "        raise KeyError('bad two')"]
REDIRECT_G = {"g1": ("svc", 2, 3, "bad one"), "g2": ("svc", 4, 5, "bad two")}


def _redirect_uc(tmp_path, make, handler="    except (ValueError, KeyError):", ret="        return response"):
    routes = ["async def create(body):", f"    response = {make}", "    try:", "        await svc(body)", handler, *ret.split(chr(10))]
    return _uc(_world(tmp_path, routes, REDIRECT_SVC, [("svc", 4)], REDIRECT_G))


def test_x13_swallowed_rows_become_one_redirect_row(tmp_path):
    uc = _redirect_uc(tmp_path, "Response(status_code=303, headers={'location': '/login?error=1'})")
    assert [(x.outcome, x.checks, x.redirect) for x in uc.exceptions] == [("Redirect to /login?error=1", 2, "/login?error=1")]
    from api.services.wiki.understanding.fn_phrase import template_sentence
    assert template_sentence(uc.exceptions[0], {"outcome": "x", "checks": "2"}, "en") == "any of the 2 checks of this step fails"


def test_x13_a_redirect_helper_with_a_literal_location_counts_too(tmp_path):
    uc = _redirect_uc(tmp_path, "RedirectResponse('/home')")
    assert [x.outcome for x in uc.exceptions] == ["Redirect to /home"]


def test_x13_a_non_literal_or_non_redirect_response_keeps_the_swallow_without_a_row(tmp_path):
    for n, make in enumerate(("Response(status_code=200, headers={'location': '/x'})", "Response(status_code=303, headers={'location': where})")):
        (tmp_path / str(n)).mkdir()
        uc = _redirect_uc(tmp_path / str(n), make)
        assert not uc.exceptions and any("does not raise" in x for x in uc.unreachable)


def test_x12_an_action_under_a_status_test_of_the_handler_goes_only_to_rows_with_that_status(tmp_path):
    def routes(code):
        return ["async def create(body):", "    try:", "        await svc(body)", "    except ValueError as exc:",
                "        if exc.status_code == 401:", "            record(False)",
                f"        raise HTTPException(status_code={code}, detail='Wrong login')", "    record(True)"]
    same = _failure_world(tmp_path, routes(401), (6, 8), 401)
    assert [len(x.after) for x in same.exceptions] == [1]
    (tmp_path / "o").mkdir()
    other = _failure_world(tmp_path / "o", routes(403), (6, 8), 401)
    assert [len(x.after) for x in other.exceptions] == [0]


def test_x13_the_location_set_in_the_handler_may_be_one_of_two_literals(tmp_path):
    uc = _redirect_uc(tmp_path, "Response(status_code=303, headers={'location': '/a'})",
                      ret="        response.headers['location'] = '/b' if body else '/a'\n        return response")
    assert [x.outcome for x in uc.exceptions] == ["Redirect to /a or /b"]


# ---------- 1: a conditional write is worded by template: fields and gate ----------

RECON_SVC = ["def create_thing(body):", "    return 1",
             "def reconcile(goals):", "    for goal in goals:", "        changed = goal.progress != 1",
             "        if not changed:", "            continue",
             "        goal.milestones = []", "        goal.progress = 1", "        goal.revision += 1"]


def _recon_world(tmp_path, svc=RECON_SVC):
    from api.services.wiki.understanding.model import FileMeta
    u = _world(tmp_path, ["async def create(body):", "    await create_thing(body)", "    await reconcile([1])"], svc,
               [("create_thing", 2), ("reconcile", 3)], {})
    u.facts.append(Fact(kind="data.effect", key="g", path="app/svc.py", start=8, end=10, fn="app/svc.py::reconcile",
                        attrs={"entity": "Goal", "op": "update"}))
    u.files["app/routes.py"] = FileMeta(lines=3, sha256="x", kind="code", component="web", is_test=False)
    u.files["app/svc.py"] = FileMeta(lines=len(svc), sha256="x", kind="code", component="goals", is_test=False)
    return u


def test_x1_conditional_write_carries_the_assigned_fields_and_the_gate(tmp_path):
    uc = _uc(_recon_world(tmp_path))
    step = next(s for s in uc.steps if s.type == "write" and s.slots.get("entity") == "Goal")
    assert step.slots["conditional"] and step.slots["fields"] == ["milestones", "progress", "revision"]
    assert step.slots["gate"] == "milestones or progress changed"


def test_x1_the_sentence_is_the_template_never_the_models_purpose_clause(tmp_path):
    from api.services.wiki.understanding.fn_phrase import slot_text, template_sentence
    uc = _uc(_recon_world(tmp_path))
    step = next(s for s in uc.steps if s.type == "write" and s.slots.get("entity") == "Goal")
    sl = slot_text(uc, Understanding(root="."))[step.id]
    assert template_sentence(step, sl, "en") == \
        "The system may update Goal (milestones, progress, revision) when milestones or progress changed."


def test_x1_a_gate_that_is_not_made_of_plain_names_is_left_out(tmp_path):
    svc = [*RECON_SVC[:4], "        changed = goal.progress != 1", "        if goal.progress != 1 and len(goal.milestones) > 2:",
           "            continue", *RECON_SVC[7:]]
    uc = _uc(_recon_world(tmp_path, svc))
    step = next(s for s in uc.steps if s.type == "write" and s.slots.get("entity") == "Goal")
    assert step.slots["fields"] and not step.slots.get("gate")


def test_x1_the_conditional_side_effect_entry_says_fields_and_gate(tmp_path):
    from api.services.wiki.understanding.fn_phrase import conditional_effect_text
    uc = _uc(_recon_world(tmp_path))
    assert conditional_effect_text(Understanding(root="."), uc, "Goal", "Goal", "en") ==         "Goal (milestones, progress, revision) when milestones or progress changed"
    assert conditional_effect_text(Understanding(root="."), uc, "Other", "Other", "en") == "Other"


# ---------- 2: D-1 / D-37 ----------

def test_d1_a_transition_to_an_expression_is_a_write_of_the_field(tmp_path):
    from api.services.wiki.understanding.fn_phrase import slot_text, template_sentence
    u = _world(tmp_path, ["async def create(body):", "    await svc(body)"], ["def svc(task):", "    task.deleted_at = now()"],
               [("svc", 2)], {})
    u.facts += [Fact(kind="rule.state_transition", key="t", path="app/svc.py", start=2, end=2, fn="app/svc.py::svc",
                     attrs={"entity": "Task", "field": "deleted_at", "from": [], "to": "datetime.now(UTC)"}),
                Fact(kind="rule.state_transition", key="t2", path="app/svc.py", start=2, end=2, fn="app/svc.py::svc",
                     attrs={"entity": "Task", "field": "status", "from": [], "to": "done"})]
    uc = _uc(u)
    write = next(s for s in uc.steps if s.type == "write" and s.slots.get("fields"))
    assert write.slots["fields"] == ["deleted_at"]
    assert [s.slots["to"] for s in uc.steps if s.type == "transition"] == ["done"]   # a real state stays a transition
    sl = slot_text(uc, Understanding(root="."))
    assert template_sentence(write, sl[write.id], "en").endswith("(deleted at).")


def test_d37_a_merged_actor_step_prints_text_not_a_list(tmp_path):
    from api.services.wiki.understanding.fn_phrase import _step_slots
    from api.services.wiki.understanding.fn_usecases import Step
    step = Step(id="S1", type="actor_action", slots={"actor": "User", "label": ["Review task", "fetch tasks"],
                                                      "mode": ["chooses", "starts"], "screen": None})
    sl = _step_slots(Understanding(root="."), None, step)
    assert sl["label"] == "Review task or fetch tasks" and sl["mode"] == "chooses"


# ---------- 3: the status test is bound to the client function that makes the error ----------

DETAIL = ["function useWrites() {",
          "  const remove = useMutation({ mutationFn: (i) => deleteGoal(i.id) });",
          "  const conflict = remove.error instanceof ApiError && remove.error.status === 409;",
          "  <p>{conflict ? t('goal.deleteConflict') : null}</p>",
          "  const milestone = useMutation({ mutationFn: (m) => updateGoal(m) });",
          "  const milestoneConflict = milestone.error instanceof ApiError && milestone.error.status === 409;",
          "  <p>{milestoneConflict ? t('milestone.updateFailed') : null}</p>",
          "}"]
FORM = ["function GoalForm() {",
        "  const mutation = useMutation({ mutationFn: (v) => updateGoal(v) });",
        "  const conflict = mutation.error instanceof ApiError && mutation.error.status === 409;",
        "  return <p>{conflict ? t('goal.conflictDraftRetained') : saveError}</p>;",
        "}"]


def _ui_world(tmp_path, files):
    from api.services.wiki.understanding.model import FileMeta
    (tmp_path / "ui").mkdir()
    for name, lines in files.items():
        (tmp_path / "ui" / name).write_text("\n".join(lines), encoding="utf-8")
    texts = [Fact(kind="ui.text", key=f"k{i}", path="l/en.json", start=i, end=i, attrs={"key": k, "text": t, "lang": "en"})
             for i, (k, t) in enumerate([("goal.deleteConflict", "Delete conflict."), ("milestone.updateFailed", "Milestone failed."),
                                         ("goal.conflictDraftRetained", "Draft kept.")], 1)]
    u = Understanding(root=str(tmp_path), facts=texts)
    u.files = {f"ui/{n}": FileMeta(lines=len(v), sha256="x", kind="code", component="ui", is_test=False) for n, v in files.items()}
    return u


def _text(u, paths, walk, prefer=None):
    from api.services.wiki.understanding.ui_errors import find_ui_text
    hit = find_ui_text(u, "en", paths, [], "x", None, None, [409], walk, {"deleteGoal", "updateGoal"}, prefer)
    return hit[0] if hit else None


def test_x3_a_status_test_on_the_error_of_another_action_is_not_used(tmp_path):
    u = _ui_world(tmp_path, {"detail.tsx": DETAIL})
    assert _text(u, ["ui/detail.tsx"], {"updateGoal"}) == "Milestone failed."   # not the delete mutation's text
    assert _text(u, ["ui/detail.tsx"], {"deleteGoal"}) == "Delete conflict."


def test_x3_the_trigger_component_wins_when_two_components_test_the_same_status(tmp_path):
    u = _ui_world(tmp_path, {"detail.tsx": DETAIL, "form.tsx": FORM})
    paths = ["ui/detail.tsx", "ui/form.tsx"]
    assert _text(u, paths, {"updateGoal"}, {"ui/form.tsx"}) == "Draft kept."
    both = _text(u, paths, {"updateGoal"})   # no preference: both, with their sources
    assert both == "Milestone failed. / Draft kept."


def test_x3_a_hook_defined_in_another_file_is_read_one_hop_and_unresolved_keeps_the_behaviour(tmp_path):
    hook = ["export function useSave() {", "  return useMutation({ mutationFn: (v) => updateGoal(v) });", "}"]
    page = ["function Page() {", "  const save = useSave();",
            "  const conflict = save.error instanceof ApiError && save.error.status === 409;",
            "  return <p>{conflict ? t('goal.conflictDraftRetained') : null}</p>;", "}"]
    u = _ui_world(tmp_path, {"hook.ts": hook, "page.tsx": page})
    assert _text(u, ["ui/hook.ts", "ui/page.tsx"], {"updateGoal"}) == "Draft kept."
    assert _text(u, ["ui/hook.ts", "ui/page.tsx"], {"deleteGoal"}) is None
    odd = ["function Page(props) {", "  const conflict = props.thing.status === 409;",
           "  return <p>{conflict ? t('goal.conflictDraftRetained') : null}</p>;", "}"]
    assert _text(_ui_world(tmp_path / "o", {"odd.tsx": odd}) if (tmp_path / "o").mkdir() is None else None,
                 ["ui/odd.tsx"], {"deleteGoal"}) == "Draft kept."   # cannot be resolved: as before


# ---------- 4: the class of a row bound through a tuple target or a helper's return annotation ----------

ROUTES_F = ["async def lock_owner(request) -> tuple[Owner, AuthSession]:",
            "    return get(), get()",
            "async def change_password(request, body):",
            "    owner, auth_session = await lock_owner(request)",
            "    owner.password_hash = hash(body.new)",
            "    other = await find(request)",
            "    other.name = 'x'"]


def _sniff_f(src):
    from api.services.wiki.understanding.files import SourceFile
    from api.services.wiki.understanding.parsers import sniff_writes
    snap = {"app/r.py": SourceFile(path="app/r.py", text="\n".join(src), lines=src, sha256="x", kind="code", component="c", is_test=False)}
    fns = {}
    for i, ln in enumerate(src, 1):
        if m := re.match(r"(?:async )?def (\w+)", ln):
            fns[f"app/r.py::{m.group(1)}"] = Function(id=f"app/r.py::{m.group(1)}", name=m.group(1), qualified=m.group(1),
                                                     path="app/r.py", start=i, end=i + 3 if m.group(1) != "find" else i)
    facts = [Fact(kind="data.entity", key=k, path="app/m.py", start=1, end=1, attrs={}) for k in ("Owner", "AuthSession")]
    return sniff_writes(snap, fns, facts)


def test_x4_tuple_target_and_return_annotation_give_the_class_of_the_row():
    got = _sniff_f(ROUTES_F)
    assert [(f.attrs["entity"], f.attrs["op"]) for f in got] == [("Owner", "update")]   # `other` has no annotated source


def test_x4_an_unknown_class_or_a_wrong_position_gives_no_fact():
    src = [ln.replace("tuple[Owner, AuthSession]", "tuple[Plain, Owner]") for ln in ROUTES_F]
    assert _sniff_f(src) == []


# ---------- 5 (G): from-state by dominance ----------

def _origin_world(tmp_path, src, fns, edges=()):
    from api.services.wiki.understanding.model import FileMeta
    from api.services.wiki.understanding.origins import transition_from
    from api.services.wiki.understanding.reach import Reach
    (tmp_path / "app").mkdir()
    (tmp_path / "app" / "w.py").write_text(src, encoding="utf-8")
    functions = {f"app/w.py::{n}": Function(id=f"app/w.py::{n}", name=n, qualified=n, path="app/w.py", start=a, end=b)
                 for n, a, b in fns}
    u = Understanding(root=str(tmp_path), functions=functions, edges=list(edges))
    u.files["app/w.py"] = FileMeta(lines=1, sha256="x", kind="code", component="c", is_test=False)
    reach = Reach(u, set(), u.edges)

    def origin(fn, line, to, field="status", universe=("queued", "running", "failed", "succeeded")):
        f = Fact(kind="rule.state_transition", key="t", path="app/w.py", start=line, end=line, fn=f"app/w.py::{fn}",
                 attrs={"entity": "Op", "field": field, "to": to})
        return transition_from(reach, f, list(universe))
    return origin


def test_x5_an_early_exit_test_gives_the_from_states_without_the_self_loop(tmp_path):
    src = ("async def run(op):\n    if op is None or op.status == 'succeeded':\n        return False\n"
           "    op.status = 'running'\n")
    origin = _origin_world(tmp_path, src, [("run", 1, 4)])
    assert origin("run", 4, "running") == ["queued", "failed"]


def test_x5_a_then_branch_test_and_no_test(tmp_path):
    src = ("def a(op):\n    if op.status in {'queued', 'running'}:\n        op.status = 'failed'\n"
           "def b(op):\n    op.status = 'failed'\n")
    origin = _origin_world(tmp_path, src, [("a", 1, 3), ("b", 4, 5)])
    assert origin("a", 3, "failed") == ["queued", "running"]
    assert origin("b", 5, "failed") == []   # no constraining test: no origin


def test_x5_a_write_or_commit_between_the_test_and_the_assignment_drops_the_test(tmp_path):
    src = ("async def a(session, op):\n    if op.status != 'queued':\n        return\n    await session.commit()\n"
           "    op.status = 'running'\n")
    origin = _origin_world(tmp_path, src, [("a", 1, 5)])
    assert origin("a", 5, "running") == []


def test_x5_one_caller_hop_gives_the_state_the_caller_tests(tmp_path):
    src = ("def finish(op):\n    op.status = 'succeeded'\n"
           "def work(op):\n    if op.status != 'running':\n        raise RuntimeError('x')\n    finish(op)\n")
    edge = Edge(src="app/w.py::work", dst="app/w.py::finish", line=6, kind="call", conf="exact")
    origin = _origin_world(tmp_path, src, [("finish", 1, 2), ("work", 3, 6)], [edge])
    assert origin("finish", 2, "succeeded") == ["running"]


def test_x5_a_test_against_a_variable_gives_no_origin(tmp_path):
    src = "def a(op, phase):\n    if op.phase != phase:\n        return\n    op.phase = 'complete'\n"
    origin = _origin_world(tmp_path, src, [("a", 1, 4)])
    assert origin("a", 4, "complete", field="phase", universe=()) == []


def test_x5_diagram_has_no_any_edge_and_the_page_says_the_order_is_unknown():
    from api.services.wiki.understanding.fn_rules import StateMachine, render_state_diagram
    sm = StateMachine(entity="Op", field="phase", states=["a", "b"], transitions=[
        {"from": None, "to": "b", "use_cases": [], "rule": "BR-X-01"}])
    d = render_state_diagram(sm, {})
    assert "ANY" not in d and "-->" not in d and 'as a' in d and 'as b' in d


# ---------- 6 (H): client rule on its field, disabled prop, field limits ----------

def test_x6_h1_a_ui_rule_in_the_screen_file_reaches_its_field_and_its_key_message_is_resolved(tmp_path):
    from api.services.wiki.understanding.fn_mock import build_mock
    from api.services.wiki.understanding.fn_usecases import UseCase
    texts = [Fact(kind="ui.text", key="t1", path="l/en.json", start=1, end=1,
                  attrs={"key": "password.mismatch", "text": "The passwords do not match.", "lang": "en"}),
             Fact(kind="ui.text", key="t2", path="l/en.json", start=2, end=2, attrs={"key": "confirm", "text": "Confirm", "lang": "en"})]
    facts = [*texts,
             Fact(kind="ui.screen", key="S", path="ui/f.tsx", start=1, end=1, attrs={}),
             Fact(kind="ui.field", key="S.confirm", path="ui/f.tsx", start=3, end=4, attrs={"name": "confirm", "label_key": "confirm", "control": "text"}),
             Fact(kind="rule.validation", key="v", path="ui/f.tsx", start=2, end=2,
                  attrs={"target": "confirm", "constraint": "custom", "layer": "ui", "message": "password.mismatch"})]
    u = Understanding(root=".", facts=facts)
    rules, _ = merge_rules(u, Brief())
    r = next(x for x in rules if x.source == "validation")
    assert r.statement == "The passwords do not match."
    uc = UseCase(id="UC-1", kind="command", cap="X", entries=[], screen="S", trigger={}, actors=[], inputs=[], title="Go",
                 trigger_mode="submits", rules=[])   # the use case does not hold the rule
    m = build_mock("S", u, "en", rules=rules, ucs=[uc])
    assert m.fields[0].rules == [r.id]


def test_x6_h2_the_disabled_prop_of_a_control_is_read_and_shown():
    from api.services.wiki.understanding.fn_mock import MockField, MockScreen, mock_table
    lines = ['<Checkbox id="done"', '  checked={t.status === "done"}', '  disabled={isAdmin || m.isPending}', '  onCheckedChange={go} />']
    sf = SourceFile("a.tsx", "\n".join(lines), lines, "0" * 64, "code", "a", False, None)
    f = Fact(kind="ui.field", key="done", path="a.tsx", start=1, end=1, attrs={"name": "done", "control": "checkbox"})
    sniff_controls({"a.tsx": sf}, [f])
    assert f.attrs["disabled_when"] == "isAdmin || m.isPending"
    m = MockScreen(key="S", label="S", route="")
    m.fields = [MockField("done", "Done", "checkbox", False, [], [], [], "x", f.attrs["disabled_when"])]
    row = mock_table(m, lambda x: str(x), lambda x: f"`{x}`", lambda x: x)[2]
    assert "Disabled when admin is set or m is in progress" in row


def test_x6_m_b_wrapper_control_kinds():
    lines = ['<PasswordInput id="p" />', '<MyTextarea id="n" />', '<Wrapped id="w" />',
             'const Wrapped = (props) => (', '  <input type="number" {...props} />', ')']
    sf = SourceFile("a.tsx", "\n".join(lines), lines, "0" * 64, "code", "a", False, None)
    mk = lambda n, at: Fact(kind="ui.field", key=n, path="a.tsx", start=at, end=at, attrs={"name": n, "control": "text"})
    fs = [mk("p", 1), mk("n", 2), mk("w", 3)]
    sniff_controls({"a.tsx": sf}, fs)
    assert [x.attrs["control"] for x in fs] == ["password", "textarea", "number"]


# ---------- 7 (N): goal fallback, bullets, `x is None`, message constants ----------

@pytest.mark.asyncio
async def test_x7_llm_part_keeps_a_bullet_on_its_own_line():
    from api.services.wiki.understanding.fn_pages import llm_part

    class Run:
        async def call(self, prompt, step=""):
            return "- First thing [E1].\n- Second thing [E2]."
    text, removed = await llm_part(Run(), "x", "", [("a", ["a.py:1-1"]), ("b", ["b.py:1-1"])], "en")
    assert removed == 0 and text.startswith("- First thing") and "\n- Second thing" in text


def test_x7_a_reject_on_none_is_worded_as_existence():
    from api.services.wiki.understanding.fn_phrase import template_sentence
    from api.services.wiki.understanding.fn_usecases import Step
    st = Step(id="S1", type="check", slots={"kind": "condition", "subjects": ["task"]}, facts=[])
    assert template_sentence(st, {"subject": "task", "kind": "condition", "rule": "", "rejected_when": "task is None"}, "en") \
        == "The system verifies that task exists."
    assert template_sentence(st, {"subject": "task", "kind": "condition", "rule": "", "rejected_when": "task.x > 3"}, "en") \
        == "The system checks task."


def test_x7_a_message_constant_is_resolved_to_its_literal(tmp_path):
    from api.services.wiki.understanding.parsers import resolve_message_constants
    src = '_BAD = {"message": "Password is incorrect", "code": "password_incorrect"}\n_PLAIN = "Not allowed"\nOTHER = compute()\n'
    sf = SourceFile("app/r.py", src, src.split("\n"), "0" * 64, "code", "a", False, None)
    mk = lambda m: Fact(kind="rule.guard", key=m, path="app/r.py", start=1, end=1, attrs={"message": m})
    fs = [mk("_BAD"), mk("_PLAIN"), mk("OTHER")]
    assert resolve_message_constants({"app/r.py": sf}, fs) == 2
    assert fs[0].attrs["message"] == "Password is incorrect" and fs[0].attrs["code"] == "password_incorrect"
    assert fs[1].attrs["message"] == "Not allowed" and fs[2].attrs["message"] == "OTHER"


@pytest.mark.asyncio
async def test_x7_goal_fallback_skips_check_steps_and_records_why():
    from api.services.wiki.understanding.fn_phrase import phrase_use_case
    from api.services.wiki.understanding.fn_usecases import Step, UseCase

    class Run:
        async def call(self, *a, **k):
            raise RuntimeError("down")
    uc = UseCase(id="UC-1", kind="command", cap="X", entries=[], title="Change password", trigger={}, actors=["Member"],
                 steps=[Step(id="S1", type="actor_action", slots={"actor": "Member", "label": "Save"}),
                        Step(id="S2", type="check", slots={"kind": "condition", "rule": "R", "subjects": ["x"], "shown": "BAD_THING"})])
    out = await phrase_use_case(Run(), uc, Understanding(root="."), None, "en")
    assert out["goal_reason"] == "no_model_goal"
    assert "BAD_THING" not in out["goal"] and "does not break" not in out["goal"] and out["goal"].endswith(".")


# ---------- 8 (M): navigation sniffer, external node ----------

def test_x8_navigation_sniffer_reads_links_router_calls_and_redirects():
    from api.services.wiki.understanding.parsers import sniff_navigation
    lines = ['<Link href="/privacy">P</Link>', '<a href="/api/v1/exports" download>x</a>', '<a href="https://x.io/y">x</a>',
             "router.push(`/tasks/${task.id}`);", "navigate('/login');", "redirect(path)", '<Link', '  to="/knowledge/memory">m</Link>']
    sf = SourceFile("ui/a.tsx", "\n".join(lines), lines, "0" * 64, "code", "a", False, None)
    fns = {"f": Function(id="ui/a.tsx::f", name="f", qualified="f", path="ui/a.tsx", start=1, end=8)}
    got = sniff_navigation({"ui/a.tsx": sf}, fns, [])
    assert [f.attrs["to"] for f in got] == ["/privacy", "/tasks/{id}", "/login", "/knowledge/memory"]
    assert got[0].fn == "ui/a.tsx::f"


def test_x8_a_path_no_route_names_is_an_external_node_and_a_route_without_component_is_dropped():
    from api.services.wiki.understanding.fn_usecases import nav_target
    u = Understanding(root=".", facts=[Fact(kind="ui.route", key="/known", path="r.tsx", start=1, end=1, attrs={"component": "Known"}),
                                       Fact(kind="ui.route", key="/bare", path="r.tsx", start=2, end=2, attrs={})])
    assert nav_target(u, "/known") == "Known"
    assert nav_target(u, "/privacy") == "ext:/privacy"
    assert nav_target(u, "/bare") is None
