import pytest
from fixture_llm import FIXTURE_ROOT, fixture_fake

import api.services.wiki.tasks as wt
from api.schemas import WikiCacheData, WikiTaskRequest
from api.schemas.repo import TaskStatus
from api.services.wiki.tasks import WikiTask, generate_repo_wiki
from api.services.wiki.understanding.llm import Settings
from api.services.wiki.understanding.run import run_understanding_task

pytestmark = pytest.mark.asyncio


def test_request_defaults_unchanged():
    r = WikiTaskRequest(repo_url="x", type="local", owner="o", repo="r")
    assert (r.engine, r.wiki_type, r.depth, r.repo_key) == ("v1", None, "comprehensive", "local_o_r")
    assert WikiTaskRequest(repo_url="x", type="local", owner="o", repo="r", comprehensive=True,
                           wiki_type="concise").depth == "concise"
    assert TaskStatus("understanding") is TaskStatus.UNDERSTANDING and not TaskStatus.UNDERSTANDING.is_terminal()


def test_cache_backward_compatible():
    old = {"wiki_structure": {"id": "w", "title": "t", "description": "d", "pages": []}, "generated_pages": {}}
    c = WikiCacheData.model_validate(old)
    assert c.engine is None and c.brief is None


async def test_dispatch_v1_untouched(monkeypatch):
    called = {}

    async def marker(task, **kw):
        called["x"] = 1

    monkeypatch.setattr("api.services.wiki.understanding.run.run_understanding_task", marker)
    monkeypatch.setattr(wt, "repo_index_exist", lambda repo: True)

    async def boom(task):
        raise RuntimeError("v1 reached")

    monkeypatch.setattr(wt, "_determine_structure", boom)
    task = WikiTask.from_wiki_request(WikiTaskRequest(repo_url="https://github.com/o/r", type="github",
                                                      owner="o", repo="r"))
    await generate_repo_wiki(task)
    assert "x" not in called
    assert task.status == TaskStatus.FAILED and task.error == "v1 reached"


async def test_run_task_saves_cache(monkeypatch):
    saved = {}

    async def fake_save(**kw):
        saved.update(kw)
        return True

    monkeypatch.setattr("api.services.wiki.understanding.run.save_wiki_cache", fake_save)
    task = WikiTask.from_wiki_request(WikiTaskRequest(repo_url=FIXTURE_ROOT, type="local", owner="acme",
                                                      repo="order_app", engine="v2", comprehensive=False,
                                                      language="vi"))
    await run_understanding_task(task, llm=fixture_fake(), settings=Settings(language="vi", min_chars=100))
    assert task.status == TaskStatus.COMPLETED and task.pages_done == len(task.wiki_structure.pages)
    c = saved["wiki_cache"]
    assert c.engine == "v2" and c.wiki_type == "concise" and c.repo.token is None and c.brief["capabilities"]
    assert c.run_report["totals"]["calls"] > 0


async def test_dispatch_v2_goes_to_understanding(monkeypatch):
    called = {}

    async def marker(task, **kw):
        called["x"] = 1

    monkeypatch.setattr("api.services.wiki.understanding.run.run_understanding_task", marker)
    task = WikiTask.from_wiki_request(WikiTaskRequest(repo_url="https://github.com/o/r", type="github",
                                                      owner="o", repo="r", engine="v2"))
    await generate_repo_wiki(task)
    assert called == {"x": 1}
