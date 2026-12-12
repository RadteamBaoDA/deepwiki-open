"""Fix wave J: a client-call use case's trigger agrees with the call's verb (J1-J2), its title names the call (J3),
and actor bullets carry no citation (J4)."""
import pytest
from test_und_fixwave_d import F, fn

from api.services.wiki.understanding.fn_usecases import _Ctx, _title, build_use_cases
from api.services.wiki.understanding.graph import find_entries, link_http, resolve_calls
from api.services.wiki.understanding.model import Brief, BriefEntity, Understanding
from test_und_fixwave_f import _builder

TD, API, EP = "web/task-detail.tsx", "web/api.ts", "api/routes.py"


def _world(method, path, client, actions, provider_path=None, entity_brief=None):
    """A screen (TaskDetail) with the given labelled ui.action facts (no handler, so they are not entries), calling
    the client function `client` that consumes `method path`, linked to an endpoint handler."""
    ep_path = provider_path or path.replace("${id}", "{task_id}")
    fns = {f.id: f for f in [
        fn(TD, "TaskDetail", 1, 60, [(client, 5)]),
        fn(API, client, 1, 10),
        fn(EP, "handler", 1, 9)]}
    facts = [F("ui.screen", "TaskDetail", TD, 1, 60, f"{TD}::TaskDetail")]
    for i, label in enumerate(actions):
        facts.append(F("ui.action", f"act.{i}", TD, 30 + i, 30 + i, f"{TD}::TaskDetail", label=label))
    facts += [
        F("contract.http.consumes", f"{method} {path}", API, 3, 3, f"{API}::{client}", method=method, path=path),
        F("contract.http.provides", f"{method} {ep_path}", EP, 2, 2, method=method, path=ep_path, handler="handler"),
    ]
    edges, _ = resolve_calls(fns)
    u = Understanding(root=".", functions=fns, facts=facts, edges=edges + link_http(facts, fns),
                      brief=entity_brief or Brief())
    u.entries = find_entries(facts, fns, u.edges)
    return u


def _call_uc(u, entry_id):
    uc = next(x for x in build_use_cases(u, u.brief, [], language="en") if x.entries[0] == entry_id)
    return uc, "trigger not found in code" in uc.notes


def test_j2_unrelated_actions_do_not_match_a_post():
    u = _world("POST", "/api/v1/tasks", "createTask", ["Load current task", "Retry"])
    uc, not_found = _call_uc(u, "ui_action:call:POST /api/v1/tasks")
    assert not_found and uc.trigger["label"] == "create task"


def test_j2_a_save_action_matches_a_post():
    u = _world("POST", "/api/v1/tasks", "createTask", ["Load current task", "Retry", "Save"])
    uc, not_found = _call_uc(u, "ui_action:call:POST /api/v1/tasks")
    assert not not_found and uc.trigger["label"] == "Save"


def test_j2_patch_with_mark_action_matches():
    u = _world("PATCH", "/api/v1/tasks/${id}", "updateTask", ["Mark {title} {state}"])
    uc, not_found = _call_uc(u, "ui_action:call:PATCH /api/v1/tasks/{}")
    assert not not_found and uc.trigger["label"] == "Mark {title} {state}"


def test_j2_path_segment_after_a_parameter_supplies_the_verb():
    u = _world("POST", "/api/v1/goals/${id}/accept-plan", "acceptPlan", ["Accept plan"],
               provider_path="/api/v1/goals/{goal_id}/accept-plan")
    uc, not_found = _call_uc(u, "ui_action:call:POST /api/v1/goals/{}/accept-plan")
    assert not not_found and uc.trigger["label"] == "Accept plan"


def test_j2_delete_takes_the_delete_action_not_the_load_one():
    u = _world("DELETE", "/api/v1/tasks/${id}", "deleteTask", ["Delete task", "Load current task"])
    uc, not_found = _call_uc(u, "ui_action:call:DELETE /api/v1/tasks/{}")
    assert not not_found and uc.trigger["label"] == "Delete task"


def test_j3_client_call_title_is_named_after_the_call_not_the_trigger():
    u = _world("POST", "/api/v1/tasks", "createTask", ["Save"],
               entity_brief=Brief(entities=[BriefEntity(id="ENT-1", name="Task", business_name="Task")]))
    first = next(e for e in u.entries if e.id == "ui_action:call:POST /api/v1/tasks")
    assert _title(_Ctx(u, []), first, "Save", "Task", "UC-GEN-01", False) == "create task"


def test_j3_title_never_empty_for_a_client_call():
    u = _world("POST", "/api/v1/tasks", "createTask", ["Save"])
    first = next(e for e in u.entries if e.id == "ui_action:call:POST /api/v1/tasks")
    assert _title(_Ctx(u, []), first, "", None, "UC-GEN-01", False)


@pytest.mark.asyncio
async def test_j4_actor_bullets_carry_no_citation():
    b, _ = await _builder(caps_update={"actors": ["actor-manager"]})
    md = await b.feature(b.caps[0])
    section = md.split("## Who Uses It", 1)[1].split("## Use Cases", 1)[0]
    bullets = [ln for ln in section.splitlines() if ln.startswith("- ")]
    assert bullets and all("]()" not in ln for ln in bullets)
