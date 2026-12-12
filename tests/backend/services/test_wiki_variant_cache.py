import os

import pytest
from fastapi.testclient import TestClient

import api.services.wiki.io as io
from api.schemas import WikiCacheData, WikiPage, WikiSection, WikiStructureModel, WikiTaskRequest
from api.services.wiki.io import (
    FN_ROOT,
    WIKI_PREFIX,
    WIKI_V2_PREFIX,
    cache_variant,
    get_wiki_cache_path,
    has_functional,
    merge_functional,
    read_wiki_cache,
    save_wiki_cache,
    strip_functional,
)
from api.services.wiki.tasks import TaskRegistry, WikiTask

pytestmark = pytest.mark.asyncio

BASE_URL = "/api/wiki_cache?owner=o&repo=r&repo_type=github&language=en"


@pytest.fixture
def cache_dir(tmp_path, monkeypatch):
    monkeypatch.setattr(io, "WIKI_CACHE_DIR", str(tmp_path))
    return tmp_path


def _page(pid: str, title: str = "P") -> WikiPage:
    return WikiPage(
        id=pid, title=title, content=f"content {pid}", filePaths=[], importance="high", relatedPages=[]
    )


def _cache(title: str) -> WikiCacheData:
    page = _page("page-1")
    structure = WikiStructureModel(id="wiki", title=title, description="D", pages=[page])
    return WikiCacheData(wiki_structure=structure, generated_pages={"page-1": page})


def _base() -> WikiCacheData:
    pages = [_page("page-1", "Code 1"), _page("page-2", "Code 2")]
    structure = WikiStructureModel(
        id="wiki",
        title="Code",
        description="D",
        pages=pages,
        sections=[
            WikiSection(id="section-a", title="A", pages=["page-1"]),
            WikiSection(id="section-b", title="B", pages=["page-2"]),
        ],
        rootSections=["section-a", "section-b"],
    )
    return WikiCacheData(
        wiki_structure=structure,
        generated_pages={p.id: p for p in pages},
        brief={"capabilities": ["x"]},
        run_report={"totals": {"calls": 3}},
    )


def _fn() -> WikiCacheData:
    pages = [_page("fn-overview", "Overview"), _page("fn-uc--1", "UC 1")]
    structure = WikiStructureModel(
        id="wiki",
        title="Repo",
        description="F",
        pages=pages,
        sections=[
            WikiSection(id="section-1", title="System", pages=["fn-overview"]),
            WikiSection(id="section-2", title="Use Cases", pages=["fn-uc--1"]),
        ],
        rootSections=["section-1", "section-2"],
    )
    return WikiCacheData(
        wiki_structure=structure,
        generated_pages={p.id: p for p in pages},
        functional_model={"use_cases": []},
        run_report={"calls": 7},
    )


def _req(**kw) -> WikiTask:
    d = dict(owner="o", repo="r", type="github", repo_url="https://github.com/o/r")
    d.update(kw)
    return WikiTask.from_wiki_request(WikiTaskRequest(**d))


async def _noop(task) -> bool:
    return True


async def test_cache_variant_mapping():
    assert cache_variant("functional", "v2") == ""
    assert cache_variant("functional", None) == ""
    assert cache_variant(None, "v2") == "v2"
    assert cache_variant(None, None) == ""


async def test_merge_adds_functional_tree_after_base():
    base = _base()
    merged = merge_functional(base, _fn())
    s = merged.wiki_structure

    assert [p.id for p in s.pages] == ["page-1", "page-2", "fn-overview", "fn-uc--1"]
    assert [sec.model_dump() for sec in s.sections[:2]] == [
        sec.model_dump() for sec in base.wiki_structure.sections
    ]
    assert [sec.id for sec in s.sections] == [
        "section-a", "section-b", "fn-section-1", "fn-section-2", FN_ROOT
    ]
    assert s.rootSections == ["section-a", "section-b", FN_ROOT]
    root = next(sec for sec in s.sections if sec.id == FN_ROOT)
    assert root.title == "Functional Specification"
    assert root.pages == []
    assert root.subsections == ["fn-section-1", "fn-section-2"]
    assert set(merged.generated_pages) == {"page-1", "page-2", "fn-overview", "fn-uc--1"}
    assert merged.functional_model == {"use_cases": []}
    assert merged.run_report == {"totals": {"calls": 3}, "functional": {"calls": 7}}
    assert merged.brief == {"capabilities": ["x"]}
    assert has_functional(merged) and not has_functional(base)


async def test_merge_twice_replaces_functional_part():
    once = merge_functional(_base(), _fn())
    twice = merge_functional(once, _fn())
    assert twice.model_dump() == once.model_dump()


async def test_strip_restores_base():
    base = _base()
    stripped = strip_functional(merge_functional(base, _fn()))

    assert stripped.wiki_structure.model_dump() == base.wiki_structure.model_dump()
    assert {k: v.model_dump() for k, v in stripped.generated_pages.items()} == {
        k: v.model_dump() for k, v in base.generated_pages.items()
    }
    assert stripped.run_report == base.run_report
    assert stripped.functional_model is None
    assert not has_functional(stripped)


async def test_merge_without_base_is_functional_only():
    merged = merge_functional(None, _fn())
    s = merged.wiki_structure

    assert s.rootSections == [FN_ROOT]
    assert [p.id for p in s.pages] == ["fn-overview", "fn-uc--1"]
    assert {sec.id for sec in s.sections} == {"fn-section-1", "fn-section-2", FN_ROOT}
    assert set(merged.generated_pages) == {"fn-overview", "fn-uc--1"}
    assert merged.functional_model == {"use_cases": []}
    assert strip_functional(merged).wiki_structure.pages == []


async def test_uncovered_base_pages_get_code_wiki_section():
    base = _base()
    base.wiki_structure.sections = [WikiSection(id="section-a", title="A", pages=["page-1"])]
    base.wiki_structure.rootSections = ["section-a"]

    merged = merge_functional(base, _fn())
    s = merged.wiki_structure
    code = next(sec for sec in s.sections if sec.id == "code-wiki")
    assert code.pages == ["page-2"]
    assert s.rootSections == ["section-a", "code-wiki", FN_ROOT]
    assert strip_functional(merged).wiki_structure.model_dump() == base.wiki_structure.model_dump()


async def test_saving_v2_keeps_default_file(cache_dir):
    assert await save_wiki_cache("o", "r", "github", "en", _cache("Developer"))
    assert await save_wiki_cache("o", "r", "github", "en", _cache("Engine v2"), variant="v2")

    default = await read_wiki_cache("o", "r", "github", "en")
    v2 = await read_wiki_cache("o", "r", "github", "en", variant="v2")
    assert default.wiki_structure.title == "Developer"
    assert v2.wiki_structure.title == "Engine v2"


async def test_v2_file_independent_of_functional(cache_dir):
    assert await save_wiki_cache("o", "r", "github", "en", _base())
    assert await save_wiki_cache("o", "r", "github", "en", _cache("Engine v2"), variant="v2")

    merged = merge_functional(await read_wiki_cache("o", "r", "github", "en"), _fn())
    assert await save_wiki_cache("o", "r", "github", "en", merged)

    v2 = await read_wiki_cache("o", "r", "github", "en", variant="v2")
    assert v2.wiki_structure.title == "Engine v2"
    assert not has_functional(v2)
    assert has_functional(await read_wiki_cache("o", "r", "github", "en"))


async def test_path_of_default_and_v2(cache_dir):
    assert get_wiki_cache_path("o", "r", "github", "en").endswith(WIKI_PREFIX + "github_o_r_en.json")
    assert get_wiki_cache_path("o", "r", "github", "en", variant="v2").endswith(
        WIKI_V2_PREFIX + "github_o_r_en.json"
    )


async def test_router_functional_null_until_merged(cache_dir):
    from api.main import app

    client = TestClient(app)
    assert await save_wiki_cache("o", "r", "github", "en", _base())
    functional_url = BASE_URL + "&wiki_type=functional"

    assert client.get(functional_url).json() is None
    assert client.get(BASE_URL).json()["wiki_structure"]["title"] == "Code"

    merged = merge_functional(await read_wiki_cache("o", "r", "github", "en"), _fn())
    assert await save_wiki_cache("o", "r", "github", "en", merged)

    got = client.get(functional_url).json()
    assert got["wiki_structure"]["rootSections"] == ["section-a", "section-b", FN_ROOT]
    assert "page-1" in client.get(BASE_URL).json()["generated_pages"]


async def test_router_delete_functional_keeps_code_pages(cache_dir):
    from api.main import app

    client = TestClient(app)
    merged = merge_functional(_base(), _fn())
    assert await save_wiki_cache("o", "r", "github", "en", merged)

    resp = client.delete(BASE_URL + "&wiki_type=functional")
    assert resp.status_code == 200
    assert os.path.exists(get_wiki_cache_path("o", "r", "github", "en"))
    kept = await read_wiki_cache("o", "r", "github", "en")
    assert set(kept.generated_pages) == {"page-1", "page-2"}
    assert not has_functional(kept)
    assert client.get(BASE_URL + "&wiki_type=functional").json() is None


async def test_router_delete_functional_404_without_cache(cache_dir):
    from api.main import app

    client = TestClient(app)
    assert client.delete(BASE_URL + "&wiki_type=functional").status_code == 404


async def test_submit_functional_from_cache_only_after_merge(cache_dir):
    assert await save_wiki_cache("o", "r", "github", "en", _base())
    result = await TaskRegistry().submit(_req(wiki_type="functional", language="en"), _noop)
    assert result.from_cache is False

    merged = merge_functional(await read_wiki_cache("o", "r", "github", "en"), _fn())
    assert await save_wiki_cache("o", "r", "github", "en", merged)
    result = await TaskRegistry().submit(_req(wiki_type="functional", language="en"), _noop)
    assert result.from_cache is True


async def test_submit_v1_with_cache_is_from_cache(cache_dir):
    assert await save_wiki_cache("o", "r", "github", "en", _cache("Developer"))
    result = await TaskRegistry().submit(_req(language="en"), _noop)
    assert result.from_cache is True


async def test_submit_v1_ignores_v2_cache(cache_dir):
    assert await save_wiki_cache("o", "r", "github", "en", _cache("Engine v2"), variant="v2")

    result = await TaskRegistry().submit(_req(language="en"), _noop)
    assert result.from_cache is False


async def test_submit_v2_ignores_default_cache(cache_dir):
    assert await save_wiki_cache("o", "r", "github", "en", _cache("Developer"))

    result = await TaskRegistry().submit(_req(engine="v2", language="en"), _noop)
    assert result.from_cache is False


async def test_router_reads_v2_file(cache_dir):
    from api.main import app

    client = TestClient(app)
    await save_wiki_cache("o", "r", "github", "en", _cache("Developer"))
    await save_wiki_cache("o", "r", "github", "en", _cache("Engine v2"), variant="v2")

    assert client.get(BASE_URL).json()["wiki_structure"]["title"] == "Developer"
    assert client.get(BASE_URL + "&engine=v2").json()["wiki_structure"]["title"] == "Engine v2"
