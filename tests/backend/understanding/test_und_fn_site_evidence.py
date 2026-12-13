"""Regression cases for site-specific rule evidence, AI wording and test matching."""
import json
import re

import pytest

from api.services.wiki.understanding.brief import build_skeleton
from api.services.wiki.understanding.fake import FakeLLM
from api.services.wiki.understanding.fn_matrix import PermissionMatrix, Scenario, mark_coverage
from api.services.wiki.understanding.fn_pages import PageBuilder
from api.services.wiki.understanding.fn_phrase import phrase_rules
from api.services.wiki.understanding.fn_rules import merge_rules
from api.services.wiki.understanding.fn_usecases import UseCase, build_use_cases
from api.services.wiki.understanding.llm import Run
from api.services.wiki.understanding.model import Brief, Capability, Fact, Understanding
from api.services.wiki.understanding.textutil import ai_unsupported
from test_und_fixwave_w import _world


@pytest.mark.asyncio
async def test_task_missing_is_split_by_row_lock_before_phrasing(tmp_path):
    svc, guards = [], {}
    for name, suffix in [("update", ".with_for_update()"), ("view", ""), ("delete", ".with_for_update()")]:
        svc += [f"async def {name}(session):", f"    task = await session.scalar(select(Task){suffix})",
                "    if task is None:", "        raise ValueError('Task not found')"]
        guards[name] = (name, len(svc) - 1, len(svc), "Task not found")
    u = _world(tmp_path, ["async def create(session):", "    await view(session)"], svc, [("view", 2)], guards)
    for fact in u.facts_of("rule.guard"):
        fact.attrs["condition_text"] = "no live task found"
    brief = build_skeleton(u)
    rules, _ = merge_rules(u, brief)
    assert len(rules) == 2
    view, locked = sorted(rules, key=lambda r: len(r.facts))
    assert view.facts == [next(f.id for f in u.facts_of("rule.guard") if f.key == "view")]
    assert len(locked.facts) == 2
    assert view.operands == {"task": ("db", False)}
    assert locked.operands == {"task": ("db", True)}
    uc = build_use_cases(u, brief, rules)[0]
    assert view.id in uc.rules and locked.id not in uc.rules

    def respond(prompt):
        return json.dumps({"items": [{"id": rid, "text": "no live task is found under a row lock"}
                                     for rid in re.findall(r'<rule id="([^"]*)"', prompt)]})

    await phrase_rules(Run.create(FakeLLM({"rule.phrase": respond})), rules, u, "en")
    assert "row lock" in locked.statement
    assert "row lock" not in view.statement and "Task not found" in view.statement


@pytest.mark.parametrize("claim", ["ai-proposed", "Ai-assisted", "PROPOSED BY ai", "AI", "LLM"])
def test_ai_evidence_is_a_word_or_identifier_component(claim):
    assert ai_unsupported(claim, "Ai biết ai dùng smallmenu?")
    for evidence in ["llm_client", "use_model_gateway", "anthropic", "OpenAI", "OpenAIClient", "AI", "ai-assisted"]:
        assert not ai_unsupported(claim, evidence)
    assert not ai_unsupported("Ai biết ai dùng smallmenu?", "")


@pytest.mark.asyncio
async def test_relevant_unmatched_tests_listed_without_claiming_coverage():
    uc = UseCase(id="UC-T-01", kind="command", cap="T", handler="save", reach=["validate"],
                 entries=[], actors=[], trigger={})
    cap = Capability(id="cap-t", code="T")
    brief = Brief(capabilities=[cap])
    cases = [("save_task", "save"), ("reject_save_task", "validate"), ("save_task_elsewhere", "other")]
    u = Understanding(root=".", facts=[
        Fact(kind="test.case", key=name, path="test.py", start=i, end=i, attrs={"name": name, "targets": [target]})
        for i, (name, target) in enumerate(cases, 1)])
    scenarios = {uc.id: [Scenario(id=k, kind=k, uc=uc.id, title=k, given="", expected="", words=words)
                         for k, words in [("main", ["save", "task"]), ("exception", ["quota"])]]}
    for _ in range(2):
        mark_coverage(u, [uc], scenarios)
    assert [s.covered_by for s in scenarios[uc.id]] == [["save_task"], []]
    builder = PageBuilder(Run.create(FakeLLM({})), u, brief, caps=[cap], rules=[], ucs=[uc], machines=[],
                          matrix=PermissionMatrix(), scenarios=scenarios, phrased={}, titles={}, goals={},
                          unknowns=[], standalone=set(), language="en")
    page = await builder.tests_page(cap)
    assert "likely covered by save_task [test.py:1-1]" in page
    assert "- reject_save_task [test.py:2-2]" in page
    assert "save_task_elsewhere" not in page
    assert "coverage is unknown" in page and "| — |" in page
