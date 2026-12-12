import json

import pytest

from api.services.wiki.understanding.fake import FakeLLM
from api.services.wiki.understanding.frame import build_frame
from api.services.wiki.understanding.llm import Run, Settings
from api.services.wiki.understanding.model import Component, Entry, FileMeta, Function, Understanding
from api.services.wiki.understanding.planner import pass_b, plan_wiki

pytestmark = pytest.mark.asyncio


def make_u(specs, *, entries=True):
    """specs: (key, n_files, loc, fan_in). One code file per n, one function per file."""
    files, comps, functions = {}, {}, {}
    for key, n, loc, fin in specs:
        paths = [f"{key}/f{i}.py" for i in range(n)]
        for p in paths:
            files[p] = FileMeta(lines=max(1, loc // n), sha256="0" * 64, kind="code", component=key, is_test=False)
            fn = Function(id=f"{p}::run", name="run", qualified="run", path=p, start=1, end=2)
            functions[fn.id] = fn
        comps[key] = Component(key=key, unit=key.split("/")[0], files=paths, loc=loc, fan_in=fin, fact_count=0)
    ents = [Entry(id="ui_action:x", kind="ui_action", fact="ui.action:x", handler="x")] if entries else []
    return Understanding(root="/repo", files=files, components=comps, functions=functions, entries=ents)


def worked_u():
    return make_u([("api", 2, 1200, 30), ("domain", 2, 2400, 40), ("infra", 1, 600, 5)])


def run_with(answer):
    return Run.create(FakeLLM({"plan.A": json.dumps(answer), "plan.B": "{}"}, echo=True))


async def test_pass_a_unknown_names_dropped():                       # AC-13
    u = worked_u()
    answer = {"slots": [{"key": "overview", "title": "Tổng quan hệ thống", "importance": "high"},
                        {"key": "invented", "title": "Made up"},
                        {"key": "component--api", "title": "API", "merge_into": "component--domain"},
                        {"key": "component--domain", "title": "Domain", "merge_into": "overview"}],
              "topics": [{"title": "Error handling", "components": ["api", "ghost"], "keywords": ["error"]},
                         {"title": "Ghost topic", "components": ["ghost"]}]}
    pages, issues = await plan_wiki(
        Run.create(FakeLLM({"plan.A": json.dumps(answer), "plan.B": "{}"}, echo=True)),
        u, build_frame(u, "comprehensive"), "comprehensive")
    keys = [p.key for p in pages]
    assert "invented" not in keys and "topic--Ghost-topic" not in keys and "topic--Error-handling" in keys
    assert "component--api" not in keys and "component--api" in next(p for p in pages if p.key == "component--domain").aliases
    assert next(p for p in pages if p.key == "overview").title == "Tổng quan hệ thống"
    assert next(p for p in pages if p.key == "component--domain").title == "Domain"   # merge into required overview refused


async def test_required_reinserted_and_numbered():
    u = worked_u()
    answer = {"slots": [{"key": "component--api", "title": "API", "importance": "high"}]}
    pages, _ = await plan_wiki(run_with(answer), u, build_frame(u, "concise"), "concise")
    assert {"overview", "architecture", "key_flows"} <= {p.key for p in pages}
    assert [p.number for p in pages] == list(range(1, len(pages) + 1))


async def test_pass_a_invalid_gives_fallback():
    u = worked_u()
    run = Run.create(FakeLLM({"plan.A": "not json", "plan.A.repair": "still not", "plan.B": "{}"}, echo=True))
    pages, issues = await plan_wiki(run, u, build_frame(u, "comprehensive"), "comprehensive")
    assert "planner_fallback" in issues
    comps = [p for p in pages if p.doc_type == "component"]
    assert [p.importance for p in comps] == ["high", "medium", "low"]


async def test_pass_b_files_filtered():
    u = make_u([("big", 30, 3000, 0)])
    pages = build_frame(u, "concise")
    big = next(p for p in pages if p.key == "component--big")
    assert len(big.cand_files) == 30
    real1, real2 = big.cand_files[0], big.cand_files[1]
    script = {"plan.B": json.dumps({"pages": [{"page_key": "component--big",
                                               "files": [real1, real2, "ghost.py"],
                                               "related": ["nope", "overview"]}]})}
    await pass_b(Run.create(FakeLLM(script)), pages, u, Settings())
    assert big.files == [real1, real2] and big.related == ["overview"]


async def test_concise_has_no_topics_and_no_index():
    u = worked_u()
    answer = {"slots": [], "topics": [{"title": "Error handling", "components": ["api"]}]}
    run = Run.create(FakeLLM({"plan.A": json.dumps(answer), "plan.B": "{}"}))
    pages, _ = await plan_wiki(run, u, build_frame(u, "concise"), "concise")
    assert not [p for p in pages if p.doc_type in ("topic", "index")]


async def test_comprehensive_index_pages():
    u = worked_u()
    pages, _ = await plan_wiki(Run.create(FakeLLM(echo=True)), u, build_frame(u, "comprehensive"), "comprehensive")
    idx = [p.key for p in pages if p.doc_type == "index"]
    assert idx == ["index--overview", "index--architecture", "index--components", "index--flows", "index--operations"]


async def test_max_pages():
    u8 = make_u([(f"c{i}", 1, 100, 0) for i in range(8)])
    pages, _ = await plan_wiki(Run.create(FakeLLM(echo=True), Settings(max_pages=5)), u8,
                               build_frame(u8, "comprehensive"), "comprehensive")
    non_index = [p for p in pages if p.doc_type != "index"]
    assert {"overview", "architecture", "key_flows", "configuration"} <= {p.key for p in non_index}
    assert len(non_index) == 5
