import pytest
from fixture_llm import FIXTURE_ROOT, GOLDEN, fixture_fake

from api.services.wiki.content import RepoUrlContext
from api.services.wiki.understanding.engine_v2 import generate_v2
from api.services.wiki.understanding.llm import Run, Settings

pytestmark = pytest.mark.asyncio


def _ctx():
    return RepoUrlContext(type="local", repo_url=FIXTURE_ROOT, default_branch="main")


async def test_v2_on_fixture_concise_and_comprehensive():                 # G1, G4
    for depth, n_comp in (("concise", 4), ("comprehensive", 7)):   # 8 slots; the i18n-only component gets no page
        run = Run.create(fixture_fake(), Settings(language="vi", min_chars=100))
        res = await generate_v2(run, FIXTURE_ROOT, depth=depth, repo_name="order_app", url_ctx=_ctx())
        comp = [p for p in res.structure.pages if p.id.startswith("component--")]
        assert len(comp) == n_comp == GOLDEN["frame"][f"{depth}_component_pages"]
        assert (res.structure.sections is None) == (depth == "concise")
        arch = res.pages["architecture"].content
        assert "graph TD" in arch and "| POST | /api/orders/{id}/approve | OrderController.approve |" in arch
        assert not res.report["failed"] and res.report["citations_final"]["valid"] > 0
        assert set(res.pages) == {p.id for p in res.structure.pages}


async def test_v2_without_readme():                                       # G1
    run = Run.create(fixture_fake(), Settings(language="vi", min_chars=100))
    res = await generate_v2(run, FIXTURE_ROOT, depth="concise", repo_name="order_app", url_ctx=_ctx(),
                            readme=False)
    assert {"overview", "architecture"} <= set(res.pages)


async def test_failed_page_placeholder():                                 # Review Focus 8
    run = Run.create(fixture_fake(**{"write.page": "", "write.section": "", "write.purpose": ""}),
                     Settings(language="vi", min_chars=100))
    res = await generate_v2(run, FIXTURE_ROOT, depth="concise", repo_name="order_app", url_ctx=_ctx())
    assert res.pages["overview"].content.startswith("Error generating content:")
    assert "overview" in res.report["failed"]
    assert set(res.pages) == {p.id for p in res.structure.pages}          # the wiki still completes
