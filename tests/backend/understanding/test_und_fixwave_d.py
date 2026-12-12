"""Fix wave D: HTTP paths and links (D1), UI entries for hook-based code (D2), phrasing answers (D3)."""
from api.services.wiki.understanding.files import SourceFile
from api.services.wiki.understanding.graph import complete_provider_paths, link_http
from api.services.wiki.understanding.model import Call, Fact, Function


def fn(path, q, start, end, calls=()):
    return Function(id=f"{path}::{q}", name=q.split(".")[-1], qualified=q, path=path, start=start, end=end,
                    calls=[Call(name=n, line=l) for n, l in calls])


def F(kind, key, file, start=1, end=1, fn=None, **attrs):
    return Fact(kind=kind, key=key, attrs=attrs, path=file, start=start, end=end, fn=fn)


def sf(path, text=""):
    lines = text.splitlines() or ["x"]
    return SourceFile(path, text, lines, "0" * 64, "code", path, False, None)


GOALS, TASKS = "modules/goals/routes.py", "modules/tasks/routes.py"


def _providers():
    return [
        F("contract.http.provides", "GET /api/v1/goals", GOALS, 62, 62, method="GET", path="/api/v1/goals",
          handler="list_goals"),
        F("contract.http.provides", "GET /{goal_id}", GOALS, 106, 106, method="GET", path="/{goal_id}",
          handler="get_goal"),
        F("contract.http.provides", "DELETE /{goal_id}", GOALS, 144, 144, method="DELETE", path="/{goal_id}",
          handler="delete_goal"),
        F("contract.http.provides", "GET /{task_id}", TASKS, 138, 138, method="GET", path="/{task_id}",
          handler="get_task"),
    ]


SNAP = {GOALS: sf(GOALS, 'router = APIRouter(\n    prefix="/api/v1/goals", tags=["goals"])\n'),
        TASKS: sf(TASKS, 'router = APIRouter(\n    prefix="/api/v1/tasks", tags=["tasks"])\n')}
FNS = {f.id: f for f in [fn(GOALS, "list_goals", 60, 80), fn(GOALS, "get_goal", 105, 120),
                         fn(GOALS, "delete_goal", 143, 160), fn(TASKS, "get_task", 137, 150),
                         fn("ui/api.ts", "getGoal", 1, 4), fn("ui/api.ts", "getTask", 5, 8),
                         fn("ui/api.ts", "deleteGoal", 9, 12)]}


def test_d1_router_prefix_completes_and_keeps_raw():
    facts = _providers()
    complete_provider_paths(facts, SNAP)
    assert [f.attrs["path"] for f in facts] == [
        "/api/v1/goals", "/api/v1/goals/{goal_id}", "/api/v1/goals/{goal_id}", "/api/v1/tasks/{task_id}"]
    assert facts[1].attrs["path_raw"] == "/{goal_id}" and "path_raw" not in facts[0].attrs
    assert facts[1].key == "GET /api/v1/goals/{goal_id}"


def test_d1_prefix_from_absolute_paths_when_no_prefix_text():
    p = "routes.py"
    facts = [F("contract.http.provides", "x", p, method="GET", path="/api/v1/jobs", handler="a"),
             F("contract.http.provides", "y", p, method="GET", path="/api/v1/jobs/export", handler="b"),
             F("contract.http.provides", "z", p, method="GET", path="/{job_id}", handler="c"),
             F("contract.http.provides", "w", p, method="GET", path="/other/{x}", handler="d")]
    complete_provider_paths(facts, {p: sf(p, "no router prefix here")})
    assert [f.attrs["path"] for f in facts] == ["/api/v1/jobs", "/api/v1/jobs/export", "/api/v1/jobs/{job_id}",
                                                "/api/v1/jobs/other/{x}"]
    # no prefix and nothing to infer: untouched
    solo = [F("contract.http.provides", "k", p, method="GET", path="/{a}", handler="c")]
    complete_provider_paths(solo, {p: sf(p)})
    assert solo[0].attrs["path"] == "/{a}"


def test_d1_each_consumer_links_to_its_own_handler_only():
    facts = _providers()
    complete_provider_paths(facts, SNAP)
    facts += [F("contract.http.consumes", "GET /api/v1/goals/{id}", "ui/api.ts", 2, 2, "ui/api.ts::getGoal",
                method="GET", path="/api/v1/goals/{id}"),
              F("contract.http.consumes", "GET /api/v1/tasks/{id}", "ui/api.ts", 6, 6, "ui/api.ts::getTask",
                method="GET", path="/api/v1/tasks/{id}"),
              F("contract.http.consumes", "DELETE /api/v1/goals/{id}", "ui/api.ts", 10, 10, "ui/api.ts::deleteGoal",
                method="DELETE", path="/api/v1/goals/{id}")]
    got = sorted((e.src.split("::")[1], e.dst.split("::")[1], e.conf) for e in link_http(facts, FNS))
    assert got == [("deleteGoal", "delete_goal", "exact"), ("getGoal", "get_goal", "exact"),
                   ("getTask", "get_task", "exact")]


def test_d1_parameter_only_provider_never_links_and_suffix_needs_one_match():
    facts = [F("contract.http.provides", "GET /{a}", GOALS, 106, 106, method="GET", path="/{a}", handler="get_goal"),
             F("contract.http.consumes", "GET /{id}", "ui/api.ts", 2, 2, "ui/api.ts::getGoal", method="GET", path="/{id}")]
    assert link_http(facts, FNS) == []
    facts = [F("contract.http.provides", "GET /a/b", GOALS, 62, 62, method="GET", path="/a/b", handler="list_goals"),
             F("contract.http.provides", "GET /x/a/b", TASKS, 138, 138, method="GET", path="/x/a/b", handler="get_task"),
             F("contract.http.consumes", "GET /z/x/a/b", "ui/api.ts", 2, 2, "ui/api.ts::getGoal", method="GET", path="/z/x/a/b")]
    assert link_http(facts, FNS) == []   # two suffix matches: ambiguous, no link


# ---- D2 -------------------------------------------------------------------------------------------------------
from api.services.wiki.understanding.graph import (  # noqa: E402
    back_walk, call_screen, find_entries, is_call_entry, resolve_action_handler, resolve_calls)

TD, API, EP = "web/task-detail.tsx", "web/api.ts", "api/routes.py"


def _hook_world():
    fns = {f.id: f for f in [
        fn(TD, "TaskDetail", 1, 60, [("useTaskDeleteMutation", 5)]),
        fn(TD, "useTaskDeleteMutation", 62, 80, [("deleteTask", 70)]),
        fn(TD, "DeleteTaskDialog", 82, 100),
        fn(API, "deleteTask", 1, 5), fn(API, "createTask", 6, 10), fn(API, "refresh", 11, 14),
        fn(EP, "delete_task", 1, 9), fn(EP, "create_task", 10, 19)]}
    facts = [
        F("ui.screen", "TaskDetail", TD, 1, 60, f"{TD}::TaskDetail"),
        F("ui.action", "DeleteTaskDialog.confirm", TD, 90, 90, f"{TD}::DeleteTaskDialog",
          handler="onConfirm", label_key="delete.task"),
        F("ui.action", "TaskActions.edit", TD, 30, 30, f"{TD}::TaskDetail", handler="onEdit"),
        F("ui.action", "retry", TD, 31, 31, f"{TD}::TaskDetail", handler="query.refetch"),
        F("contract.http.consumes", "DELETE /api/v1/tasks/${id}", API, 3, 3, f"{API}::deleteTask",
          method="DELETE", path="/api/v1/tasks/${id}"),
        F("contract.http.consumes", "POST /api/v1/tasks", API, 8, 8, f"{API}::createTask",
          method="POST", path="/api/v1/tasks"),
        F("contract.http.consumes", "GET /api/v1/tasks/refresh", API, 12, 12, f"{API}::refresh",
          method="GET", path="/api/v1/tasks/refresh"),
        F("contract.http.provides", "DELETE /api/v1/tasks/{task_id}", EP, 2, 2, method="DELETE",
          path="/api/v1/tasks/{task_id}", handler="delete_task"),
        F("contract.http.provides", "POST /api/v1/tasks", EP, 11, 11, method="POST", path="/api/v1/tasks",
          handler="create_task"),
    ]
    edges, _ = resolve_calls(fns)
    return fns, facts, edges + link_http(facts, fns)


def test_d2_handler_same_file_only_and_dotted_tail():
    fns = {f.id: f for f in [fn(TD, "useX.submit", 1, 5), fn(TD, "dismiss", 6, 8), fn("web/other.ts", "onEdit", 1, 3)]}
    act = lambda h: F("ui.action", "k", TD, handler=h)  # noqa: E731
    assert resolve_action_handler(act("dismiss"), fns) == f"{TD}::dismiss"
    assert resolve_action_handler(act("a.submit"), fns) == f"{TD}::useX.submit"   # one qualified name ends with .submit
    assert resolve_action_handler(act("query.refetch"), fns) is None
    assert resolve_action_handler(act("onEdit"), fns) is None   # unique in another file: no longer accepted
    html = F("ui.action", "k", "web/x.html", handler="onEdit")   # template: the fixture rule still reaches its .ts
    fns2 = {f.id: f for f in [fn("web/x.ts", "onEdit", 1, 3)]}
    assert resolve_action_handler(html, fns2) == "web/x.ts::onEdit"


def test_d2_unresolved_or_effectless_action_is_not_an_entry():
    fns, facts, edges = _hook_world()
    ids = [e.id for e in find_entries(facts, fns, edges)]
    assert not any(i.startswith("ui_action:TaskActions") or i == "ui_action:retry" for i in ids)
    # a handler that resolves and reaches a linked client call is an entry
    fns[f"{TD}::onConfirm"] = fn(TD, "onConfirm", 100, 110, [("deleteTask", 105)])
    edges2, _ = resolve_calls(fns)
    ids = [e.id for e in find_entries(facts, fns, edges2 + [e for e in edges if e.kind == "link"])]
    assert "ui_action:DeleteTaskDialog.confirm" in ids


def test_d2_client_call_entries():
    fns, facts, edges = _hook_world()
    entries = {e.id: e for e in find_entries(facts, fns, edges)}
    d = entries["ui_action:call:DELETE /api/v1/tasks/{}"]
    assert is_call_entry(d) and d.kind == "ui_action" and d.handler == f"{API}::deleteTask"
    assert f"{EP}::delete_task" in d.reach          # crosses the link to the endpoint handler
    assert d.write                                   # linked non-GET call counts as a command, no extracted effect
    assert d.screen == "TaskDetail"                  # nearest caller in a file with a ui.screen fact
    assert entries["ui_action:call:POST /api/v1/tasks"].screen is None   # no caller, no screen
    assert not entries["ui_action:call:GET /api/v1/tasks/refresh"].write  # GET only: a query
    # endpoints a client call links to are not entries of their own
    assert not any(i.startswith("endpoint:") for i in entries)


def test_d2_client_call_covered_by_a_kept_action_makes_no_entry():
    fns, facts, edges = _hook_world()
    fns[f"{TD}::onConfirm"] = fn(TD, "onConfirm", 100, 110, [("deleteTask", 105)])
    e2, _ = resolve_calls(fns)
    entries = find_entries(facts, fns, e2 + [e for e in edges if e.kind == "link"])
    assert "ui_action:call:DELETE /api/v1/tasks/{}" not in {e.id for e in entries}


def test_d2_back_walk_and_screen_fallback():
    fns, facts, edges = _hook_world()
    walk = back_walk(f"{API}::deleteTask", edges)
    assert walk[f"{TD}::TaskDetail"][0] == 2 and walk[f"{API}::deleteTask"] == (0, True)
    plain = [f for f in facts if f.kind != "ui.screen"]
    assert call_screen(f"{API}::deleteTask", plain, fns, edges) == "TaskDetail"   # top caller, qualified name


# ---- D2 use cases ----------------------------------------------------------------------------------------------
from api.services.wiki.understanding.fn_usecases import build_use_cases  # noqa: E402
from api.services.wiki.understanding.model import Brief, Understanding  # noqa: E402


def _uc_world(with_tail_action=True):
    fns, facts, edges = _hook_world()
    facts = [*facts,
             Fact(kind="ui.text", key="en:delete.task", path="web/en.json", start=1, end=1,
                  attrs={"key": "delete.task", "text": "Delete task", "lang": "en"})]
    u = Understanding(root=".", functions=fns, facts=facts, edges=edges, brief=Brief())
    u.entries = find_entries(facts, fns, edges)
    return u


def test_d2_use_cases_of_client_calls():
    u = _uc_world()
    ucs = {uc.entries[0]: uc for uc in build_use_cases(u, u.brief, [], language="en")}
    d = ucs["ui_action:call:DELETE /api/v1/tasks/{}"]
    assert d.kind == "command" and d.confidence == "inferred"
    # trigger: the ui.action whose words (key, label key, label text) share most with "delete task" + path segments
    assert d.trigger == {"screen": "TaskDetail", "label": "Delete task"} and d.title == "delete task"  # J3
    assert d.steps[0].slots["label"] == "Delete task"
    c = ucs["ui_action:call:POST /api/v1/tasks"]       # no action shares a word with "create task": name as words
    assert c.title == "create task" and "trigger not found in code" in c.notes and c.screen is None
    g = ucs["ui_action:call:GET /api/v1/tasks/refresh"]
    assert g.kind == "query"
    assert all(uc.title for uc in ucs.values())


def test_d2_no_empty_title_for_any_entry_kind():
    u = _uc_world()
    u.facts.append(F("contract.http.provides", "GET /ping", EP, 30, 30, method="GET", path="/ping", handler="ping"))
    u.functions[f"{EP}::ping"] = fn(EP, "ping", 29, 33)
    u.entries = find_entries(u.facts, u.functions, u.edges)
    ucs = build_use_cases(u, u.brief, [], language="en")
    assert any(uc.title == "GET /ping" for uc in ucs) and all(uc.title for uc in ucs)


# ---- D3 phrasing answers ---------------------------------------------------------------------------------------
import json  # noqa: E402

import pytest  # noqa: E402

from api.services.wiki.understanding.fake import FakeLLM  # noqa: E402
from api.services.wiki.understanding.fn_phrase import phrase_rules, phrase_use_case  # noqa: E402
from api.services.wiki.understanding.fn_rules import merge_rules  # noqa: E402
from api.services.wiki.understanding.llm import Run  # noqa: E402
from fixture_llm import fixture_understanding  # noqa: E402


async def _fixture_uc(uc_id="UC-ORD-02"):
    u, _, _ = await fixture_understanding()
    rules, _ = merge_rules(u, u.brief)
    ucs = {x.id: x for x in build_use_cases(u, u.brief, rules)}
    return u, rules, ucs[uc_id]


def _steps(uc, fmt):
    return [fmt(s.id, f"Sentence {s.id}.") for s in uc.steps], [fmt(x.id, f"Sentence {x.id}.") for x in uc.exceptions]


@pytest.mark.asyncio
@pytest.mark.parametrize("shape", ["objects", "strings", "keyed", "wrapped"])
async def test_d3_uc_near_shapes_pass_without_repair(shape):
    u, _, uc = await _fixture_uc()
    if shape == "objects":
        st, ex = _steps(uc, lambda i, t: {"id": i, "text": t})
        ans = {"title": "T", "goal": "G.", "steps": st, "exceptions": ex}
    elif shape == "strings":                                  # list of strings in id order
        st, ex = _steps(uc, lambda i, t: t)
        ans = {"title": "T", "goal": "G.", "steps": st, "exceptions": ex}
    elif shape == "keyed":                                    # object keyed by id
        ans = {"title": "T", "goal": "G.", "steps": {s.id: f"Sentence {s.id}." for s in uc.steps},
               "exceptions": {x.id: {"text": f"Sentence {x.id}."} for x in uc.exceptions}}
    else:                                                     # wrapping key
        st, ex = _steps(uc, lambda i, t: {"id": i, "text": t})
        ans = {"use_case": {"title": "T", "goal": "G.", "steps": st, "exceptions": ex}}
    run = Run.create(FakeLLM({"uc.phrase": json.dumps(ans)}))
    out = await phrase_use_case(run, uc, u, u.brief, "en")
    assert out["locked"] and not out["retried"] and out["title"] == "T"
    assert [s for s, _, _ in run.llm.calls] == ["uc.phrase"]       # no repair call
    assert out["steps"][uc.steps[0].id] == f"Sentence {uc.steps[0].id}." or out["templates_used"] > 0


@pytest.mark.asyncio
async def test_d3_uc_prompt_ends_with_literal_skeleton_and_empty_answer_repairs():
    u, _, uc = await _fixture_uc()
    run = Run.create(FakeLLM({"uc.phrase": ""}))
    await phrase_use_case(run, uc, u, u.brief, "en")
    prompt = run.llm.calls[0][1]
    tail = prompt.rstrip().splitlines()[-1]
    sk = json.loads(tail)
    assert list(sk) == ["title", "goal", "steps", "exceptions"]
    assert [x["id"] for x in sk["steps"]] == [s.id for s in uc.steps]
    assert [x["id"] for x in sk["exceptions"]] == [x.id for x in uc.exceptions]
    assert [s for s, _, _ in run.llm.calls][:2] == ["uc.phrase", "uc.phrase.repair"]   # nothing usable: repair


@pytest.mark.asyncio
async def test_d3_rule_truncated_and_near_shapes():
    u, rules, _ = await _fixture_uc()
    pending = [r for r in rules if r.source in ("guard", "calculation")]
    assert len(pending) >= 2
    a, b = pending[0], pending[1]
    cut = '{"items": [{"id": "%s", "text": "Fine one."}, {"id": "%s", "text": "The action is rejected when no lat' % (a.id, b.id)
    for answer in (cut,                                                           # cut inside the second sentence
                   json.dumps({"rules": [{"id": a.id, "text": "Fine one."}]}),      # wrapping key
                   json.dumps(["Fine one."] + ["Fine."] * (len(pending) - 1)),      # strings in id order
                   json.dumps({a.id: "Fine one."})):                                # keyed by id
        run = Run.create(FakeLLM({"rule.phrase": answer}))
        r2 = [x.model_copy(deep=True) for x in rules]
        await phrase_rules(run, r2, u, "en")
        assert [s for s, _, _ in run.llm.calls] == ["rule.phrase"], answer
        got = next(x for x in r2 if x.id == a.id).statement
        assert got == "Fine one." or got.endswith(" when Fine one")   # M5: a guard's clause is framed by code


@pytest.mark.asyncio
async def test_d3_rule_prompt_ends_with_skeleton_and_garbage_repairs():
    u, rules, _ = await _fixture_uc()
    run = Run.create(FakeLLM({"rule.phrase": "I cannot do that."}))
    await phrase_rules(run, [x.model_copy(deep=True) for x in rules], u, "en")
    steps = [s for s, _, _ in run.llm.calls]
    assert steps[:2] == ["rule.phrase", "rule.phrase.repair"]
    tail = json.loads(run.llm.calls[0][1].rstrip().splitlines()[-1])
    assert list(tail) == ["items"] and set(tail["items"][0]) == {"id", "text"}
