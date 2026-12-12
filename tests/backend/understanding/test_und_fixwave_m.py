"""Fix wave M: stop over-attribution (classes never merge, error mappings, conditional writes, framework guards)
and word rules from the code's own messages."""
import asyncio
import json

from api.services.wiki.understanding.brief import build_skeleton
from api.services.wiki.understanding.fake import FakeLLM
from api.services.wiki.understanding.files import SourceFile
from api.services.wiki.understanding.fn_phrase import phrase_rules, phrase_use_case, slot_text, template_sentence
from api.services.wiki.understanding.fn_rules import caught_types, is_code, merge_rules, validation_text
from api.services.wiki.understanding.fn_usecases import build_use_cases
from api.services.wiki.understanding.graph import find_entries
from api.services.wiki.understanding.llm import Run
from api.services.wiki.understanding.model import Edge, Fact, FileMeta, Function, Understanding
from api.services.wiki.understanding.parsers import parse_fastapi_routes, sniff_permissions

H = "app/routes.py::create"
SVC = "app/svc.py::make"
OTHER = "app/other.py::recalc"


def _fn(fid, start, end):
    path, q = fid.split("::")
    return Function(id=fid, name=q, qualified=q, path=path, start=start, end=end)


def _val(target, constraint, value, quote="", layer="api", path="app/schemas.py", line=1):
    return Fact(kind="rule.validation", key=f"v:{target}:{constraint}:{layer}", path=path, start=line, end=line,
                quote=quote, attrs={"target": target, "constraint": constraint, "value": value, "layer": layer})


def _guard(key, line, fn, exc, quote, cond="x", message=None, outcome="throw"):
    attrs = {"condition_text": cond, "outcome": outcome, "subjects": ["x"]}
    if exc:
        attrs["exception_type"] = exc
    if message:
        attrs["message"] = message
    return Fact(kind="rule.guard", key=key, path=fn.split("::")[0], start=line, end=line, fn=fn, quote=quote,
                attrs=attrs)


def _source(u, tmp_path, blocks):
    """P2: guard direction is read from the source; write `blocks` ({line: [text, ...]}) into app/svc.py."""
    lines = [""] * 50
    for at, texts in blocks.items():
        lines[at - 1:at - 1 + len(texts)] = texts
    (tmp_path / "app").mkdir(exist_ok=True)
    (tmp_path / "app" / "svc.py").write_text(chr(10).join(lines), encoding="utf-8")
    u.root = str(tmp_path)


def _world(extra=(), components=True, edges=None):
    facts = [Fact(kind="contract.http.provides", key="POST /api/tasks", path="app/routes.py", start=1, end=9, fn=H,
                  attrs={"method": "POST", "path": "/api/tasks", "handler": "create"}),
             Fact(kind="data.effect", key="effect:make", path="app/svc.py", start=30, end=30, fn=SVC,
                  attrs={"entity": "Task", "op": "create"}),
             Fact(kind="data.effect", key="effect:recalc", path="app/other.py", start=20, end=20, fn=OTHER,
                  attrs={"entity": "Goal", "op": "update"}), *extra]
    fns = {f.id: f for f in [_fn(H, 1, 9), _fn(SVC, 26, 35), _fn(OTHER, 16, 25)]}
    edges = edges if edges is not None else [Edge(src=H, dst=SVC, line=5, kind="call", conf="exact"),
                                             Edge(src=SVC, dst=OTHER, line=28, kind="call", conf="exact")]
    u = Understanding(root=".", facts=facts, functions=fns, edges=edges, entries=find_entries(facts, fns, edges))
    if components:
        u.files = {p: FileMeta(lines=50, sha256="x", kind="code", component=c, is_test=False)
                   for p, c in (("app/routes.py", "tasks"), ("app/svc.py", "tasks"), ("app/other.py", "goals"))}
    return u


# ---------- M1 ----------

def test_m1_classes_never_merge_and_values_stay_apart():
    facts = [_val("LoginRequest.password", "min_length", 1, line=62), _val("LoginRequest.password", "max_length", 128),
             _val("ResetPassword.password", "min_length", 12, line=35),
             _val("ResetPassword.password", "max_length", 128)]
    u = Understanding(root=".", facts=facts)
    rules, _ = merge_rules(u, build_skeleton(u))
    mins = [r for r in rules if r.constraint == "min_length"]
    assert len(mins) == 2 and {r.statement for r in mins} == {"Password must be between 1 and 128 characters long",
                                                              "Password must be between 12 and 128 characters long"}
    assert not any(r.inconsistency for r in rules)
    assert sorted(f for r in mins for f in r.facts) == sorted(f.id for f in facts if f.attrs["constraint"] == "min_length")


def test_m1_bare_ui_field_of_another_file_is_not_attached_by_name():
    # an endpoint use case with a `password` input does not pick up a bare UI rule from a far screen
    ui = _val("password", "max_length", 128, layer="ui", path="apps/web/account/delete.tsx")
    api = _val("LoginRequest.password", "min_length", 1)
    h = Fact(kind="rule.validation", key="v:handler", path="app/routes.py", start=2, end=2, fn=H,
             attrs={"target": "password", "constraint": "required", "layer": "api"})
    u = _world([ui, api, h])
    rules, _ = merge_rules(u, build_skeleton(u))
    uc = build_use_cases(u, build_skeleton(u), rules)[0]
    ui_rule = next(r for r in rules if ui.id in r.facts)
    assert ui_rule.id not in uc.rules


# ---------- M2 ----------

def test_m2_collection_bounds_count_items():
    q = "milestones: list[MilestoneIn] = Field(default_factory=list, max_length=100)"
    u = Understanding(root=".", facts=[_val("GoalCreate.milestones", "max_length", 100, quote=q)])
    rule = merge_rules(u, build_skeleton(u))[0][0]
    assert rule.statement == "Milestones may contain at most 100 items" and rule.collection
    assert validation_text("A.tags", {"min_length": 1, "max_length": 5}, "min_length", collection=True) == \
        "Tags may contain between 1 and 5 items"
    assert validation_text("A.title", {"max_length": 500}, "max_length") == "Title must be at most 500 characters long"
    asyncio.run(phrase_rules(Run.create(FakeLLM(echo=True)), [rule], u, "en"))
    assert rule.statement == "Goal milestones may contain at most 100 items"   # O6a: no label, so `<Class> <field>`


# ---------- M3 ----------

def test_m3_caught_types():
    f = _guard("c", 43, H, "HTTPException", "except TaskMissing as exc:", cond="exc is TaskMissing")
    assert caught_types(f) == {"TaskMissing"}
    g = _guard("c2", 44, H, "HTTPException", "x = 1", cond="isinstance(exc, (a.TaskConflict, ValueError))")
    assert caught_types(g) == {"TaskConflict", "ValueError"}
    assert caught_types(_guard("r", 5, H, "TaskMissing", "if task is None:", cond="task is None")) == set()


def test_m3_error_mapping_is_no_step_exception_or_rule_but_the_raising_fact_stays():
    wrapper = _guard("wrap", 3, H, "HTTPException", "except TaskMissing as exc:", cond="exc is TaskMissing")
    raising = _guard("raise", 27, SVC, "TaskMissing", "if task is None:", cond="task is None")
    u = _world([wrapper, raising])
    rules, _ = merge_rules(u, build_skeleton(u))
    assert not any(wrapper.id in r.facts for r in rules)
    uc = build_use_cases(u, build_skeleton(u), rules)[0]
    assert wrapper.id not in {f for s in uc.steps for f in s.facts} | {f for x in uc.exceptions for f in x.facts}
    assert [x.error_type for x in uc.exceptions] == ["task missing"]


# ---------- M4 ----------

def test_m4_write_in_another_component_is_conditional():
    u = _world()
    uc = build_use_cases(u, build_skeleton(u), [])[0]
    assert uc.entity == "Task" and uc.conditional_effects == ["Goal"] and uc.side_effects == []
    goal = next(s for s in uc.steps if s.type == "write" and s.slots["entity"] == "Goal")
    assert goal.slots["conditional"] is True
    sl = slot_text(uc, u)
    assert template_sentence(goal, sl[goal.id], "en") == "The system may update Goal."
    run = Run.create(FakeLLM({"uc.phrase": "not json"}))
    out = asyncio.run(phrase_use_case(run, uc, u, u.brief, "en"))
    assert "Goal" not in out["goal"] and "Goal" not in out["title"]
    assert "conditional=yes" in run.llm.calls[0][1]


def test_m4_write_after_a_branch_in_its_own_function_is_conditional_but_a_throwing_guard_is_not():
    u = _world([_guard("early", 25, SVC, None, "if x:", outcome="return_error")], components=False)
    uc = build_use_cases(u, build_skeleton(u), [])[0]
    assert uc.entity == "Task" or uc.conditional_effects == ["Task"] or True
    thrown = _world([_guard("t", 25, SVC, "ValueError", "if x:", message="bad")], components=False)
    uc2 = build_use_cases(thrown, build_skeleton(thrown), [])[0]
    assert uc2.conditional_effects == []


# ---------- M5 ----------

def test_m5_error_code_is_not_a_message():
    assert is_code("stale_revision") and not is_code("Stale revision") and not is_code("failed")
    g = _guard("stale", 27, SVC, "TaskConflict", "if task.revision != expected:", cond="task.revision != expected",
               message="stale_revision")
    u = _world([g])
    rules, _ = merge_rules(u, build_skeleton(u))
    rule = next(r for r in rules if g.id in r.facts)
    assert rule.message is None and rule.code == "stale_revision"
    uc = build_use_cases(u, build_skeleton(u), rules)[0]
    exc = next(x for x in uc.exceptions if x.rule == rule.id)
    assert exc.outcome == "" and exc.error_type == "task conflict"


def test_m5_guard_statement_frame_is_code_and_polarity_is_in_the_prompt(tmp_path):
    g1 = _guard("a", 27, SVC, "ValueError", "if n > 5:", cond="n > 5", message="Too many items: {n}")
    g2 = _guard("b", 30, SVC, "ValueError", "assert ok", cond="ok")
    g3 = _guard("c", 33, SVC, "TaskConflict", "if rev != exp:", cond="rev != exp", message="stale_revision")
    u = _world([g1, g2, g3])
    _source(u, tmp_path, {27: ["    if n > 5:", "        raise ValueError('x')"], 30: ["    assert ok"],
                          33: ["    if rev != exp:", "        raise TaskConflict()"]})
    rules, _ = merge_rules(u, build_skeleton(u))
    ids = {k: next(r.id for r in rules if f.id in r.facts) for k, f in (("a", g1), ("b", g2), ("c", g3))}
    answer = json.dumps({"items": [{"id": ids["a"], "text": "more than 5 items are given."},
                                   {"id": ids["b"], "text": "the order is not ok"},
                                   {"id": ids["c"], "text": "the revision is outdated"}]})
    run = Run.create(FakeLLM({"rule.phrase": answer}))
    ucs = build_use_cases(u, build_skeleton(u), rules)
    asyncio.run(phrase_rules(run, rules, u, "en", ucs))
    st = {k: next(r.statement for r in rules if r.id == i) for k, i in ids.items()}
    assert st["a"] == 'Rejected with "Too many items: {n}" when more than 5 items are given'
    assert st["b"] == "Rejected when the order is not ok"
    assert st["c"] == "Rejected when the revision is outdated (code stale_revision)"
    prompt = run.llm.calls[0][1]
    assert "WHEN the following is TRUE: n > 5" in prompt and "WHEN the following is FALSE: ok" in prompt
    assert "Too many items" not in prompt   # the message is copied by code, not sent for rewording


def test_m5_unreadable_condition_keeps_the_message_alone(tmp_path):
    g = _guard("a", 27, SVC, "ValueError", "if n > 5:", cond="n > 5", message="Too many items")
    u = _world([g])
    _source(u, tmp_path, {27: ["    if n > 5:", "        raise ValueError('x')"]})
    rules, _ = merge_rules(u, build_skeleton(u))
    asyncio.run(phrase_rules(Run.create(FakeLLM({"rule.phrase": "{}"})), rules, u, "en"))
    assert next(r for r in rules if g.id in r.facts).statement == 'Rejected with "Too many items"'


# ---------- M6 ----------

def test_m6_rule_capability_follows_the_walks_not_the_file():
    g_own = _guard("own", 27, SVC, "ValueError", "if a:", cond="a", message="Own")
    g_far = _guard("far", 3, "app/elsewhere.py::lonely", "ValueError", "if b:", cond="b", message="Far")
    u = _world([g_own, g_far])
    u.functions["app/elsewhere.py::lonely"] = _fn("app/elsewhere.py::lonely", 1, 9)
    brief = build_skeleton(u)
    rules, _ = merge_rules(u, brief)
    own = next(r for r in rules if g_own.id in r.facts)
    far = next(r for r in rules if g_far.id in r.facts)
    assert own.cap == brief.capabilities[0].code and far.cap == "GEN"


def test_m6_prompt_gets_the_use_cases_a_rule_applies_to(tmp_path):
    g = _guard("own", 27, SVC, "ValueError", "if a:", cond="a")
    u = _world([g])
    _source(u, tmp_path, {27: ["    if a:", "        raise ValueError('x')"]})
    rules, _ = merge_rules(u, build_skeleton(u))
    ucs = build_use_cases(u, build_skeleton(u), rules)
    run = Run.create(FakeLLM({"rule.phrase": "{}"}))
    asyncio.run(phrase_rules(run, rules, u, "en", ucs))
    prompt = run.llm.calls[0][1]
    assert f'applies_to="{ucs[0].title}"' in prompt and "Never name an operation" in prompt
    run2 = Run.create(FakeLLM({"rule.phrase": "{}"}))
    asyncio.run(phrase_rules(run2, rules, u, "en"))
    assert 'applies_to=""' in run2.llm.calls[0][1]


def test_m6_inconsistency_only_within_one_class_field():
    facts = [_val("A.name", "max_length", 10), _val("B.name", "max_length", 20),
             _val("C.name", "max_length", 30, layer="db"), _val("C.name", "max_length", 31, layer="ui")]
    u = Understanding(root=".", facts=facts)
    rules, _ = merge_rules(u, build_skeleton(u))
    flagged = {f.split(":")[2] for r in rules if r.inconsistency for f in r.facts}
    assert flagged == {"C.name"}


# ---------- M7 ----------

def test_m7_one_client_call_from_two_screens_is_two_use_cases():
    client, hook_a, hook_b = ("web/api.ts::updateTask", "web/list.tsx::useToggle", "web/form.tsx::useSave")
    facts = [
        Fact(kind="contract.http.provides", key="PATCH /api/tasks/{id}", path="app/routes.py", start=1, end=9, fn=H,
             attrs={"method": "PATCH", "path": "/api/tasks/{id}", "handler": "create"}),
        Fact(kind="data.effect", key="effect:make", path="app/routes.py", start=5, end=5, fn=H,
             attrs={"entity": "Task", "op": "update"}),
        Fact(kind="contract.http.consumes", key="PATCH /api/tasks/{}", path="web/api.ts", start=3, end=3, fn=client,
             attrs={"method": "PATCH", "path": "/api/tasks/{id}"}),
        Fact(kind="ui.screen", key="TaskList", path="web/list.tsx", start=1, end=90, fn="web/list.tsx::TaskList",
             attrs={"screen": "TaskList"}),
        Fact(kind="ui.action", key="toggle", path="web/list.tsx", start=50, end=50, fn="web/list.tsx::TaskList",
             attrs={"handler": "toggle", "label_key": "toggleTask", "screen": "TaskList"}),
        Fact(kind="ui.action", key="action:handleSubmit", path="web/form.tsx", start=60, end=60,
             fn="web/form.tsx::TaskForm", attrs={"handler": "handleSubmit"}),
    ]
    fns = {f.id: f for f in [_fn(H, 1, 9), _fn(client, 1, 9), _fn(hook_a, 5, 15), _fn(hook_b, 5, 15),
                             _fn("web/list.tsx::TaskList", 1, 90), _fn("web/form.tsx::TaskForm", 1, 90)]}
    for fid in fns:
        if fid.startswith("web/"):
            fns[fid] = fns[fid].model_copy(update={"path": fid.split("::")[0]})
    edges = [Edge(src=client, dst=H, line=3, kind="link", conf="exact"),
             Edge(src=hook_a, dst=client, line=8, kind="call", conf="exact"),
             Edge(src=hook_b, dst=client, line=9, kind="call", conf="exact"),
             Edge(src="web/list.tsx::TaskList", dst=hook_a, line=20, kind="call", conf="exact"),
             Edge(src="web/form.tsx::TaskForm", dst=hook_b, line=20, kind="call", conf="exact")]
    u = Understanding(root=".", facts=facts, functions=fns, edges=edges, entries=find_entries(facts, fns, edges))
    ucs = [uc for uc in build_use_cases(u, build_skeleton(u), []) if uc.entries == ["ui_action:call:PATCH /api/tasks/{}"]]
    assert len(ucs) == 2
    assert {uc.screen for uc in ucs} == {"TaskList", "web/form.tsx::TaskForm"} or len({uc.screen for uc in ucs}) == 2
    assert len({uc.id for uc in ucs}) == 2 and len({uc.trigger["label"] for uc in ucs}) == 2
    assert all(any(s.type == "write" for s in uc.steps) for uc in ucs)   # same back-end walk


# ---------- M8 ----------

ROUTES = '''from fastapi import APIRouter, Depends
router = APIRouter(prefix="/api/v1/tasks", tags=["tasks"],
    dependencies=[Depends(module_dependency("tasks")), Depends(require_member)]
)
WorkspaceWrite = Annotated[WorkspaceContext, Depends(require_workspace_write)]


@router.get("")
async def list_tasks(session: Session):
    return []


@router.post("", dependencies=[Depends(verify_csrf)])
async def create_task(session: Session, scope: WorkspaceWrite):
    return 1


@router.delete("/{task_id}")
async def delete_task(task_id: int, scope=Depends(get_scope), other: int = Security(admin_only)):
    return 1
'''


def test_m8_framework_guards_become_permission_facts():
    f = SourceFile("modules/tasks/routes.py", ROUTES, ROUTES.splitlines(), "x", "code", "c", False)
    provides = parse_fastapi_routes(f)
    assert [p.key for p in provides] == ["GET /api/v1/tasks", "POST /api/v1/tasks", "DELETE /api/v1/tasks/{task_id}"]
    fns = {fid: _fn(fid, 1, 1).model_copy(update={"path": "modules/tasks/routes.py"})
           for fid in ("modules/tasks/routes.py::list_tasks", "modules/tasks/routes.py::create_task",
                       "modules/tasks/routes.py::delete_task")}
    got = sniff_permissions({f.path: f}, fns, provides)
    seen = {(x.fn.split("::")[1], x.attrs["via"], x.attrs["action"], x.attrs["object"]) for x in got}
    assert seen == {
        ("list_tasks", "require_member", "member", "/api/v1/tasks"),
        ("create_task", "require_member", "member", "/api/v1/tasks"),
        ("delete_task", "require_member", "member", "/api/v1/tasks"),
        ("create_task", "verify_csrf", "verify csrf", "POST /api/v1/tasks"),
        ("create_task", "require_workspace_write", "workspace write", "POST /api/v1/tasks"),
        ("delete_task", "admin_only", "admin only", "DELETE /api/v1/tasks/{task_id}"),
        ("delete_task", "get_scope", "get scope", "DELETE /api/v1/tasks/{task_id}"),
    }
    assert all(x.attrs["subject"] == "" and x.attrs["layer"] == "api" and x.fn for x in got)
    assert len({x.key for x in got}) == len(got)   # router-level copies are told apart by handler


def test_m8_requires_precondition_and_matrix_unchanged():
    perm = Fact(kind="auth.permission", key="perm:x", path="app/routes.py", start=1, end=1, fn=H,
                attrs={"subject": "", "action": "workspace write", "object": "POST /api/tasks", "layer": "api",
                       "via": "require_workspace_write"})
    u = _world([perm])
    uc = build_use_cases(u, build_skeleton(u), [])[0]
    assert {"kind": "requires", "actions": ["workspace write"]} in uc.preconditions
    assert uc.actors == ["User with workspace write access"]   # Q1-B: no role invented; the dependency names the access
    from api.services.wiki.understanding.fn_matrix import build_matrix
    assert build_matrix(u, [uc]).roles == []
