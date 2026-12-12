"""Fix wave Z2: (1) a rule row and its Traceability row cite their own fact when two validation facts share a key,
proven through merge_rules and PageBuilder.rules_page; (2) 'given' about a database operand is not a supplied-check."""
import pytest
from fixture_llm import fixture_understanding

from api.services.wiki.understanding.fake import FakeLLM
from api.services.wiki.understanding.fn_pages import PageBuilder
from api.services.wiki.understanding.fn_rules import merge_rules
from api.services.wiki.understanding.llm import Run
from api.services.wiki.understanding.model import Fact
from api.services.wiki.understanding.understand import unique_fact_keys

pytestmark = pytest.mark.asyncio


def _export(path, message, start):
    return Fact(kind="rule.validation", key="owner_kind_limit", path=path, start=start, end=start + 1, fn=None,
                attrs={"target": "export_page.owner_kind_limit", "constraint": "custom", "layer": "api",
                       "message": message})


async def test_z2_1_rules_page_cites_each_export_to_its_own_file():
    u, _, _ = await fixture_understanding()
    u.facts += [_export("modules/goals/public.py", "Goal export owner kind is invalid", 173),
                _export("modules/tasks/public.py", "Task export owner kind is invalid", 154)]
    unique_fact_keys(u.facts)
    rules, _ = merge_rules(u, u.brief)
    exports = [r for r in rules if any(f.startswith("rule.validation:owner_kind_limit") for f in r.facts)]
    assert len(exports) == 2
    for r in exports:
        r.cap = u.brief.capabilities[0].code
    b = PageBuilder(Run.create(FakeLLM(echo=True)), u, u.brief, caps=list(u.brief.capabilities), rules=rules,
                    ucs=[], machines=[], matrix=None, scenarios={}, phrased={}, titles={}, goals={}, unknowns=[],
                    standalone=set(), language="en")
    md = await b.rules_page(u.brief.capabilities[0])
    rows = {r.id: [ln for ln in md.splitlines() if ln.startswith(f"| {r.id} |")] for r in exports}
    for r in exports:
        want = "tasks" if "Task" in r.statement + (r.message or "") else "goals"
        other = "goals" if want == "tasks" else "tasks"
        assert len(rows[r.id]) == 2                       # statement row and Traceability row
        for ln in rows[r.id]:
            assert f"modules/{want}/public.py" in ln and f"modules/{other}/public.py" not in ln


def _guard(path, message, start):
    return Fact(kind="rule.guard", key="export_page.owner_kind_limit", path=path, start=start, end=start + 1, fn=None,
                attrs={"condition_text": 'owner_id != _actor(scope) or record_kind != "x"', "message": message,
                       "outcome": "throw"})


async def test_z2_1_guards_of_one_key_in_two_files_cite_their_own_file():
    # the live shape: the extraction gave both export checks as rule.guard with one key
    u, _, _ = await fixture_understanding()
    u.facts += [_guard("modules/goals/public.py", "Goal export owner, kind or page limit is invalid", 173),
                _guard("modules/tasks/public.py", "Task export owner, kind or page limit is invalid", 154)]
    unique_fact_keys(u.facts)
    rules, _ = merge_rules(u, u.brief)
    exports = [r for r in rules if any(f.startswith("rule.guard:export_page.owner_kind_limit") for f in r.facts)]
    assert len(exports) == 2
    cap = u.brief.capabilities[0]
    for r in exports:
        r.cap = cap.code
    b = PageBuilder(Run.create(FakeLLM(echo=True)), u, u.brief, caps=list(u.brief.capabilities), rules=rules,
                    ucs=[], machines=[], matrix=None, scenarios={}, phrased={}, titles={}, goals={}, unknowns=[],
                    standalone=set(), language="en")
    md = await b.rules_page(cap)
    for r in exports:
        want, other = ("tasks", "goals") if "Task" in r.statement else ("goals", "tasks")
        lines = [ln for ln in md.splitlines() if ln.startswith(f"| {r.id} |")]
        assert len(lines) == 2
        for ln in lines:
            assert f"modules/{want}/public.py" in ln and f"modules/{other}/public.py" not in ln


def test_z2_1_guards_with_one_message_stay_one_id():
    a = _guard("modules/goals/public.py", "same", 1)
    b = _guard("modules/tasks/public.py", "same", 5)
    unique_fact_keys([a, b])
    assert a.id == b.id


# ---------- 2: "given" on BR-GOA-46, with the operands the extraction gives for that guard ----------

GOA_46 = "Rejected when no goal is given and no task that is not deleted in the workspace matches the task identifier"
GOA_46_RECORDED = "goal_id is None and not await session.scalar(...) returns no live task"
GOA_46_COND = ("goal_id is None and not await session.scalar( select(Task.id).where( Task.id == task_id, "
               "Task.workspace_id == scope.workspace_id, Task.deleted_at.is_(None), ) )")
DEL_ROUTES = ["async def create(task_id, session, scope):", "    await delete_task(session, task_id, scope=scope)"]
DEL_SVC = ["async def delete_task(session, task_id, *, scope):",
           "    goal_id = await session.scalar(",
           "        select(Task.goal_id).where(Task.id == task_id, Task.workspace_id == scope.workspace_id)",
           "    )",
           "    if goal_id is None and not await session.scalar(",
           "        select(Task.id).where(Task.id == task_id, Task.workspace_id == scope.workspace_id, Task.deleted_at.is_(None))",
           "    ):",
           "        raise TaskMissing"]


def _goa_world(tmp_path):
    from test_und_fixwave_w import _world
    u = _world(tmp_path, DEL_ROUTES, DEL_SVC, [("delete_task", 2)], {"task_missing_by_goal": ("delete_task", 5, 8, "TaskMissing")})
    f = u.facts_of("rule.guard")[0]
    f.attrs["condition_text"] = GOA_46_RECORDED   # the extraction's own words, not Python (slice25 merge_key)
    return u, f


def test_z2_2_given_about_goal_is_refused_with_the_real_operands(tmp_path):
    from api.services.wiki.understanding.fn_phrase import _says_supplied, rule_operands
    from api.services.wiki.understanding.fn_rules import Rule
    u, f = _goa_world(tmp_path)
    r = Rule(id="BR-GOA-46", source="guard", merge_key="k", condition_text=GOA_46_COND, form="reject", facts=[f.id])
    ops = rule_operands(u, r)
    assert ops["goal_id"][0] == "db"
    assert _says_supplied(GOA_46, ops), ops
    assert not _says_supplied("Rejected when no task ID is given and the goal is absent", ops)   # about the route operand
