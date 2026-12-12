"""Fix wave L: use-case pages a product person can read (capability and goal, screen label, trigger wording,
checks, broken sentences, rules in the catch-all capability)."""
from api.services.wiki.understanding.brief import build_skeleton
from api.services.wiki.understanding.fn_phrase import slot_text, template_sentence, trigger_text
from api.services.wiki.understanding.fn_rules import merge_rules, validation_text
from api.services.wiki.understanding.fn_usecases import Step, UCException, UseCase, build_use_cases
from api.services.wiki.understanding.graph import find_entries
from api.services.wiki.understanding.labels import compute_labels, screen_name
from api.services.wiki.understanding.model import Edge, Fact, Function, Understanding

H = "app/routes.py::create"
WRAP = "app/svc.py::wrap"
RECALC = "app/svc.py::recalc"
MAKE = "app/svc.py::make"


def _fn(fid, start, end):
    path, q = fid.split("::")
    return Function(id=fid, name=q, qualified=q, path=path, start=start, end=end)


def _effect(fid, line, entity, op="update"):
    return Fact(kind="data.effect", key=f"effect:{fid}:{line}", path=fid.split("::")[0], start=line, end=line, fn=fid,
                attrs={"entity": entity, "op": op})


def _create_task_understanding(extra=()):
    """create -> wrap -> recalc (writes Goal, depth 2, first in walk order), create -> make (writes Task, depth 1)."""
    facts = [
        Fact(kind="contract.http.provides", key="POST /api/tasks", path="app/routes.py", start=1, end=9, fn=H,
             attrs={"method": "POST", "path": "/api/tasks", "handler": "create"}),
        _effect(RECALC, 20, "Goal"), _effect(MAKE, 30, "Task", "create"), *extra]
    fns = {f.id: f for f in [_fn(H, 1, 9), _fn(WRAP, 10, 15), _fn(RECALC, 16, 25), _fn(MAKE, 26, 35)]}
    edges = [Edge(src=H, dst=WRAP, line=3, kind="call", conf="exact"),
             Edge(src=WRAP, dst=RECALC, line=11, kind="call", conf="exact"),
             Edge(src=H, dst=MAKE, line=5, kind="call", conf="exact")]
    return Understanding(root=".", facts=facts, functions=fns, edges=edges,
                         entries=find_entries(facts, fns, edges))


# ---------- L1 ----------

def test_l1_primary_entity_is_the_write_nearest_to_the_handler_and_goal_is_a_side_effect():
    u = _create_task_understanding()
    uc = build_use_cases(u, build_skeleton(u), [])[0]
    assert uc.entity == "Task" and uc.side_effects == ["Goal"]
    written = {e for s in uc.steps if s.type == "write" for e in ([s.slots["entity"]] if isinstance(s.slots["entity"], str)
                                                                   else s.slots["entity"])}
    assert written == {"Goal", "Task"}   # the other write stays a step


def test_l1_no_write_keeps_the_entry_entity():
    facts = [Fact(kind="contract.http.provides", key="GET /api/x", path="app/routes.py", start=1, end=9, fn=H,
                  attrs={"method": "GET", "path": "/api/x", "handler": "create"}),
             Fact(kind="data.effect", key="effect:read", path="app/routes.py", start=3, end=3, fn=H,
                  attrs={"entity": "Task", "op": "read"})]
    fns = {H: _fn(H, 1, 9)}
    u = Understanding(root=".", facts=facts, functions=fns, entries=find_entries(facts, fns, []))
    uc = build_use_cases(u, build_skeleton(u), [])[0]
    assert uc.side_effects == []


# ---------- L2 ----------

def _screen_u(extra=()):
    u = Understanding(root=".", facts=list(extra))
    u.labels = compute_labels(u)
    return u


def test_l2_screen_label_title_then_route_then_component_words():
    title = Fact(kind="ui.text", key="t", path="a.tsx", start=1, end=1,
                 attrs={"text": "Create a task", "role": "title", "screen": "TaskForm"})
    route = Fact(kind="ui.route", key="/tasks/new", path="r.tsx", start=1, end=1, attrs={"component": "TaskForm"})
    assert screen_name(_screen_u([title, route]), "TaskForm") == "Create a task"
    assert screen_name(_screen_u([route]), "TaskForm") == "/tasks/new"
    assert screen_name(_screen_u(), "TaskForm") == "Task form"
    assert screen_name(_screen_u(), "screen:ChangePasswordDialog") == "Change password dialog"


def test_l2_a_message_is_never_a_screen_label():
    catalog = Fact(kind="ui.text", key="taskGoal.task.writeFailed", path="en/taskGoal.json", start=1, end=1,
                   attrs={"key": "taskGoal.task.writeFailed", "text": "Could not save the task changes.",
                          "role": "label"})
    msg = Fact(kind="ui.message", key="task.writeFailed", path="a.tsx", start=2, end=2, fn="a.tsx::TaskForm",
               attrs={"key": "task.writeFailed", "severity": "error"})
    misfiled = Fact(kind="ui.text", key="task.writeFailed", path="a.tsx", start=2, end=2,
                    attrs={"key": "task.writeFailed", "text": "Could not save the task changes.", "role": "title",
                           "screen": "TaskForm"})
    u = _screen_u([catalog, msg, misfiled])
    assert "ui.screen:TaskForm" not in u.labels and screen_name(u, "TaskForm") == "Task form"


# ---------- L3 ----------

def _uc(mode, label="", screen="TaskForm", title="create task"):
    return UseCase(id="UC-TAS-01", kind="command", cap="TAS", entries=["e"], actors=["User"], screen=screen,
                   trigger={"screen": screen, "label": label}, trigger_mode=mode, title=title)


def test_l3_trigger_wording():
    assert trigger_text(_uc("chooses", "Save"), "Task form") == 'User chooses "Save" on Task form'
    assert trigger_text(_uc("submits", "action handle submit"), "Task form") == "User submits Task form"
    assert trigger_text(_uc("starts", "action open"), "Task form") == 'User starts "create task" on Task form'
    assert trigger_text(_uc(""), "Task form") == ""


def test_l3_step_one_matches_the_trigger():
    step = Step(id="S1", type="actor_action", slots={"actor": "User", "label": "action handle submit",
                                                       "screen": "TaskForm", "mode": "submits", "title": "t"})
    uc = UseCase(id="UC-1", kind="command", cap="X", entries=["e"], actors=["User"], steps=[step], screen="TaskForm",
                 trigger={"screen": "TaskForm", "label": "action handle submit"}, trigger_mode="submits")
    text = template_sentence(step, slot_text(uc, Understanding(root="."))["S1"], "en")
    assert text == "User submits Task form." and "handle" not in text
    start = step.model_copy(update={"slots": {**step.slots, "mode": "starts", "title": "create task"}})
    assert template_sentence(start, {"actor": "User", "screen": "Task form", "mode": "starts", "title": "create task",
                                     "label": "x"}, "en") == 'User starts "create task" on Task form.'


def test_l3_use_case_modes_from_the_handler_name():
    from api.services.wiki.understanding.fn_usecases import _trigger_mode
    assert _trigger_mode(True, "action handle submit") == "chooses"
    assert _trigger_mode(False, "action.handleSubmit") == "submits"
    assert _trigger_mode(False, "onConfirm") == "submits"
    assert _trigger_mode(False, "action.refreshCurrentGoal") == "starts"


# ---------- L4 ----------

def test_l4_validation_wording():
    both = {"min_length": 1, "max_length": 200}
    assert validation_text("TaskCreate.title", both, "max_length") == "Title must be between 1 and 200 characters long"
    assert validation_text("TaskCreate.title", both, "min_length") == "Title must be between 1 and 200 characters long"
    assert validation_text("TaskCreate.description", {"max_length": 5000}, "max_length") == \
        "Description must be at most 5000 characters long"
    assert validation_text("T.name", {"min_length": 2}, "min_length") == "Name must be at least 2 characters long"
    assert validation_text("T.age", {"min": 1, "max": 9}, "min") == "Age must be between 1 and 9"
    assert validation_text("T.age", {"range": [1, 9]}, "range") == "Age must be between 1 and 9"
    assert validation_text("T.age", {"max": 9}, "max") == "Age must be at most 9"
    assert validation_text("T.due_at", {}, "pattern") == "Due at must match the required format"
    assert validation_text("T.title", {}, "required") == "Title is required"
    assert validation_text("T.title", {"max_length": 5}, "max_length", "title is too long") == "Title is too long"


def _validation(target, constraint, value=None, message=None):
    attrs = {"target": target, "constraint": constraint, "layer": "api"}
    if value is not None:
        attrs["value"] = value
    if message:
        attrs["message"] = message
    return Fact(kind="rule.validation", key=f"api:{target}.{constraint}", path="app/schemas.py", start=1, end=1,
                attrs=attrs)


def test_l4_rule_statements_merge_min_and_max_and_never_show_a_key():
    facts = [_validation("TaskCreate.title", "min_length", 1), _validation("TaskCreate.title", "max_length", 200),
             _validation("TaskCreate.description", "max_length", 5000)]
    u = Understanding(root=".", facts=facts)
    rules, _ = merge_rules(u, build_skeleton(u))
    got = {r.merge_key: r.statement for r in rules}
    assert got["title:min_length"] == got["title:max_length"] == "Title must be between 1 and 200 characters long"
    assert got["description:max_length"] == "Description must be at most 5000 characters long"
    assert not any(".max_length" in r.statement or ".min_length" in r.statement for r in rules)


def test_l4_main_flow_has_one_validate_step_and_at_most_three_condition_checks():
    guards = [Fact(kind="rule.guard", key=f"g{i}", path="app/svc.py", start=12 + i, end=12 + i, fn=WRAP,
                   attrs={"condition_text": f"c{i}", "message": f"Rule {i}", "subjects": [f"v{i}"]}) for i in range(6)]
    u = _create_task_understanding(guards)
    rules, _ = merge_rules(u, build_skeleton(u))
    uc = build_use_cases(u, build_skeleton(u), rules)[0]
    checks = [s for s in uc.steps if s.type == "check"]
    assert len(checks) == 3 and all(s.slots["kind"] == "condition" for s in checks)
    assert len(uc.exceptions) == 6 and len(uc.rules) == 6   # every check stays in the exception flows and rules
    sl = {"kind": "request", "subject": "", "rule": "x"}
    assert template_sentence(Step(id="S2", type="check"), sl, "en") == "The system validates the request."


# ---------- L5 ----------

def test_l5_calculation_text_never_prints_a_list_and_long_expressions_are_cut():
    u = Understanding(root=".", facts=[
        Fact(kind="rule.calculation", key="a", path="p.py", start=1, end=1, attrs={"target": "goal.progress",
             "expression_text": "x" * 80}),
        Fact(kind="rule.calculation", key="b", path="p.py", start=2, end=2, attrs={"target": "progress",
             "expression_text": "y" * 80})])
    step = Step(id="S1", type="calculate", slots={"target": ["goal.progress", "progress"], "rule": ["a", "b"]},
                facts=["rule.calculation:a", "rule.calculation:b"])
    uc = UseCase(id="U", kind="command", cap="X", entries=["e"], actors=["a"], steps=[step], trigger={})
    slots = slot_text(uc, u)["S1"]
    assert "[" not in slots["target"] and slots["target"] == "goal progress"
    assert template_sentence(step, slots, "en") == "The system recalculates goal progress."
    short = {"target": "goal progress", "rule": "a * b"}
    assert template_sentence(step, short, "en") == "The system calculates goal progress (a * b)."


def test_l5_empty_guard_message_uses_the_exception_type_or_drops_the_item():
    typed = Fact(kind="rule.guard", key="typed", path="app/svc.py", start=12, end=12, fn=WRAP,
                 attrs={"condition_text": "bad", "subjects": ["a"], "exception_type": "ValueError"})
    plain = Fact(kind="rule.guard", key="plain", path="app/svc.py", start=13, end=13, fn=WRAP,
                 attrs={"condition_text": "worse", "subjects": ["b"]})
    u = _create_task_understanding([typed, plain])
    rules, _ = merge_rules(u, build_skeleton(u))
    uc = build_use_cases(u, build_skeleton(u), rules)[0]
    assert [(x.outcome, x.error_type) for x in uc.exceptions] == [("", "value error")]
    exc = uc.exceptions[0]
    text = template_sentence(exc, slot_text(uc, u)[exc.id], "en")
    assert text == "If the condition is not met, the request is rejected (value error)." and '""' not in text


# ---------- L6 ----------

def test_l6_rule_without_capability_takes_the_one_whose_walks_touch_its_file():
    extra = [Fact(kind="rule.guard", key="orphan", path="app/svc.py", start=40, end=40, fn=None,
                  attrs={"condition_text": "z", "message": "Orphan", "subjects": ["z"]})]
    u = _create_task_understanding(extra)
    brief = build_skeleton(u)
    rules, _ = merge_rules(u, brief)
    orphan = next(r for r in rules if r.statement == "Orphan")
    assert orphan.cap == "GEN"   # M6: the looser file criterion is gone; a file on a walk is not a rule on it
    other = Fact(kind="rule.guard", key="lonely", path="elsewhere/x.py", start=1, end=1, fn=None,
                 attrs={"condition_text": "q", "message": "Lonely", "subjects": ["q"]})
    u2 = _create_task_understanding([other])
    rules2, _ = merge_rules(u2, build_skeleton(u2))
    assert next(r for r in rules2 if r.statement == "Lonely").cap == "GEN"
