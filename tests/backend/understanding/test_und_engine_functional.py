import re

import pytest
from fixture_llm import FIXTURE_ROOT, GOLDEN, fixture_fake

from api.schemas import WikiTaskRequest
from api.schemas.repo import TaskStatus
from api.services.wiki.content import RepoUrlContext
from api.services.wiki.tasks import WikiTask
from api.services.wiki.understanding.engine_functional import generate_functional
from api.services.wiki.understanding.llm import Run, Settings
from api.services.wiki.understanding.run import run_understanding_task

pytestmark = pytest.mark.asyncio
MOCK = '<div style="max-width:560px'
CITED = re.compile(r"\]\((?:https?://[^)\n]*|)\)")  # a link to a web URL, or the unresolved `[path:a-b]()` (local)


def _ctx():
    return RepoUrlContext(type="local", repo_url=FIXTURE_ROOT, default_branch="main")


def body_lines(md: str):
    """Lines that must carry evidence: outside fenced code, the Traceability section, tables, headings, notes."""
    text = re.sub(r"```.*?```", "", md, flags=re.S).split("## Traceability")[0]
    text = chr(10).join(ln for ln in text.splitlines() if not ln.startswith(MOCK))   # T1: a mock's evidence is the next line
    block: list[str] = []   # P: a list carries its shared citation run once, on its last item
    for line in [*text.splitlines(), ""]:
        s = line.strip()
        if s.startswith("- ") and block:
            block.append(s)
            continue
        if block:
            yield " ".join(block)
            block = []
        if s.startswith("- "):
            block = [s]
        elif s and not s.startswith(("#", "|", ">")):
            yield s


async def test_functional_on_fixture():                                  # FA App. A e2e (fake LLM)
    run = Run.create(fixture_fake(), Settings(language="vi", min_chars=100))
    res = await generate_functional(run, FIXTURE_ROOT, depth="comprehensive", repo_name="order_app", url_ctx=_ctx())
    cap = GOLDEN["capabilities"][0]["id"]
    assert {"fn-overview", f"fn-feature--{cap}", "fn-uc--UC-ORD-01", "fn-uc--UC-ORD-02", f"fn-rules--{cap}",
            "fn-lifecycle--Order", f"fn-tests--{cap}", "fn-open-questions"} == set(res.pages)
    assert not res.report["failed"]
    uc2 = res.pages["fn-uc--UC-ORD-02"].content
    assert "## Main Flow" in uc2 and "## Traceability" in uc2
    assert "OrderService.approve" not in uc2.split("## Traceability")[0]
    assert "Inconsistency" in res.pages[f"fn-rules--{cap}"].content
    assert "stateDiagram-v2" in res.pages["fn-lifecycle--Order"].content
    assert "lists the tests whose names match a scenario" in res.pages[f"fn-tests--{cap}"].content
    for p in res.pages.values():                                          # no page sentence without evidence
        for line in body_lines(p.content):
            assert CITED.search(line), (p.title, line)   # R-5: a citation, linked as in the developer wiki or `[path:a-b]()`
    assert res.report["meter"]["uc.phrase"]["max_in"] <= 4000 and res.report["meter"]["extract"]["max_in"] <= 8000
    assert res.functional_model["use_cases"][0]["id"] == "UC-ORD-01"
    assert [s.title for s in res.structure.sections] == ["System", "Features", "Use Cases", "Business Rules",
                                                         "Lifecycles", "Test Scenarios", "Open Questions"]


async def test_functional_concise_has_no_use_case_pages():
    run = Run.create(fixture_fake(), Settings(language="vi", min_chars=100))
    res = await generate_functional(run, FIXTURE_ROOT, depth="concise", repo_name="order_app", url_ctx=_ctx())
    cap = GOLDEN["capabilities"][0]["id"]
    assert not [k for k in res.pages if k.startswith("fn-uc--")]
    assert "### " in res.pages[f"fn-feature--{cap}"].content
    assert "### UC-ORD-02" in res.pages[f"fn-feature--{cap}"].content
    assert set(res.pages) == {p.id for p in res.structure.pages}


async def test_functional_failed_page_placeholder():                     # Review Focus 8
    def boom(prompt: str) -> str:
        raise RuntimeError("model down")

    run = Run.create(fixture_fake(**{"fn.page": boom}), Settings(language="vi", min_chars=100))
    res = await generate_functional(run, FIXTURE_ROOT, depth="concise", repo_name="order_app", url_ctx=_ctx())
    assert res.pages["fn-overview"].content == "Error generating content: model down"
    assert "fn-overview" in res.report["failed"]
    assert set(res.pages) == {p.id for p in res.structure.pages}         # the wiki still completes


async def test_run_task_functional(monkeypatch):
    saved = {}

    async def fake_save(**kw):
        saved.update(kw)
        return True

    monkeypatch.setattr("api.services.wiki.understanding.run.save_wiki_cache", fake_save)
    task = WikiTask.from_wiki_request(WikiTaskRequest(repo_url=FIXTURE_ROOT, type="local", owner="acme",
                                                      repo="order_app", wiki_type="functional", language="vi"))
    await run_understanding_task(task, llm=fixture_fake(), settings=Settings(language="vi", min_chars=100))
    assert task.status == TaskStatus.COMPLETED and task.pages_done == len(task.wiki_structure.pages)
    c = saved["wiki_cache"]
    assert c.wiki_type == "functional" and c.engine == "functional"
    assert c.functional_model["use_cases"][0]["id"] == "UC-ORD-01"
    assert c.run_report["engine"] == "functional" and c.brief["capabilities"]


async def test_i8_phrasing_transport_errors_give_templates():           # review I-8
    def boom(prompt: str) -> str:
        raise TimeoutError("slow")

    run = Run.create(fixture_fake(**{"uc.phrase": boom, "rule.phrase": boom}), Settings(language="en", min_chars=100))
    res = await generate_functional(run, FIXTURE_ROOT, depth="comprehensive", repo_name="order_app", url_ctx=_ctx())
    assert not res.report["failed"] and res.report["phrase_errors"] >= 3
    assert res.report["templates_used"] > 0
    assert "The system sends a notification by email." in res.pages["fn-uc--UC-ORD-02"].content


async def test_m4_m18_pages_on_fixture():
    run = Run.create(fixture_fake(), Settings(language="vi", min_chars=100))
    res = await generate_functional(run, FIXTURE_ROOT, depth="concise", repo_name="order_app", url_ctx=_ctx())
    rows = [ln for ln in res.pages["fn-overview"].content.splitlines() if "](fn-feature--" in ln and ln.startswith("| ")]
    assert rows and all(len(re.findall(r"(?<!\\)\|", ln)) - 1 == 4 for ln in rows)   # T3: Capability | What | Use cases | Page
    assert not [p.key for p in res.pages.values() if "<script" in p.content]
