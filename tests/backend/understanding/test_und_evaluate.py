import json

import pytest
from fixture_llm import fixture_fake

import api.services.research as research_mod
import api.services.wiki.tasks as wt
from api.services.wiki.understanding.evaluate import main

pytestmark = pytest.mark.asyncio


async def test_eval_model_not_reachable(capsys, tmp_path):              # Review Focus 9
    class Down:
        async def __call__(self, prompt, *, step, temperature=None, max_tokens=None):
            raise ConnectionError("refused")
    code = await main(["--targets", "fixture", "--engines", "v2", "--out", str(tmp_path)], llm_factory=Down)
    assert code == 2 and "model not reachable" in capsys.readouterr().err


async def test_eval_fixture_with_fake(tmp_path):
    code = await main(["--targets", "fixture", "--engines", "v2,functional", "--language", "vi", "--out", str(tmp_path)],
                      llm_factory=fixture_fake)
    rep = json.loads((tmp_path / "report.json").read_text(encoding="utf-8"))
    fx = rep["fixture"]
    assert code == 0 and set(fx) >= {"v2_concise", "v2_comprehensive", "v2_g3", "v2_no_readme", "functional"}
    assert fx["functional"]["H1"]["recall"] == fx["functional"]["H1"]["precision"] == 1.0
    assert fx["functional"]["H2"]["step_accuracy"] == 1.0 and fx["functional"]["H2"]["exception_accuracy"] == 1.0
    assert fx["v2_comprehensive"]["G1"]["components_covered"] == 1.0
    assert fx["v2_g3"]["G3"]["pages_completed"] == fx["v2_g3"]["G3"]["pages_planned"]
    assert (tmp_path / "report.md").exists() and (tmp_path / "fixture_functional.json").exists()


async def test_eval_context_too_small(capsys, tmp_path):
    assert await main(["--context-window", "8192", "--out", str(tmp_path)], llm_factory=fixture_fake) == 2


async def test_eval_v1_failure_is_reported_and_patches_restored(tmp_path, monkeypatch):
    async def failing(task):                              # v1 path without a model or embedder
        task.status = wt.TaskStatus.FAILED
        task.error = "no index"
    monkeypatch.setattr(wt, "generate_repo_wiki", failing)
    saved = (wt._save, research_mod.prompt_builder, wt.research_chat)
    code = await main(["--targets", "fixture", "--engines", "v1", "--out", str(tmp_path)], llm_factory=fixture_fake)
    rep = json.loads((tmp_path / "report.json").read_text(encoding="utf-8"))
    assert code == 0 and "error" in rep["fixture"]["v1"]
    assert (wt._save, research_mod.prompt_builder, wt.research_chat) == saved


async def _functional():
    from fixture_llm import FIXTURE_ROOT

    from api.services.wiki.content import RepoUrlContext
    from api.services.wiki.understanding.engine_functional import generate_functional
    from api.services.wiki.understanding.llm import Run, Settings
    run = Run.create(fixture_fake(), Settings(language="vi", min_chars=100))
    url = RepoUrlContext(type="local", repo_url=FIXTURE_ROOT, default_branch="main")
    return run, await generate_functional(run, FIXTURE_ROOT, depth="comprehensive", repo_name="order_app", url_ctx=url)


async def test_i15_h2_does_not_depend_on_ids():                         # review I-15
    from fixture_llm import GOLDEN

    from api.services.wiki.understanding.evaluate import _h2
    _, res = await _functional()
    shifted = json.loads(json.dumps(res.functional_model).replace("BR-ORD-", "BR-ZZZ-").replace("UC-ORD-", "UC-ZZZ-"))
    h2 = _h2(shifted["use_cases"], GOLDEN, res.report, shifted["rules"])
    assert h2["step_accuracy"] == 1.0 and h2["exception_accuracy"] == 1.0
    # a changed guard message is a real miss
    broken = json.loads(json.dumps(shifted).replace("Insufficient stock for this order", "Out of stock"))
    assert _h2(broken["use_cases"], GOLDEN, res.report, broken["rules"])["exception_accuracy"] < 1.0


async def test_i14_h1_reports_brief_verification_counter():             # review I-14
    from fixture_llm import GOLDEN

    from api.services.wiki.understanding.evaluate import measure_functional
    run, res = await _functional()
    res.understanding.brief.stats["removed_sentences"] = 7
    h1 = measure_functional(res, "comprehensive", run.meter, GOLDEN)["H1"]
    assert h1["removed_sentences"] == 7 and h1["page_sentences_removed"] == res.report["removed_sentences"]


async def test_i13_g1_ignores_placeholder_pages():                      # review I-13
    from fixture_llm import FIXTURE_ROOT

    from api.services.wiki.content import RepoUrlContext
    from api.services.wiki.understanding.engine_v2 import PLACEHOLDER, generate_v2
    from api.services.wiki.understanding.evaluate import measure_v2
    from api.services.wiki.understanding.llm import Run, Settings
    run = Run.create(fixture_fake(), Settings(language="vi", min_chars=100))
    url = RepoUrlContext(type="local", repo_url=FIXTURE_ROOT, default_branch="main")
    res = await generate_v2(run, FIXTURE_ROOT, depth="comprehensive", repo_name="order_app", url_ctx=url)
    assert measure_v2(res, "comprehensive", run.meter)["G1"]["components_covered"] == 1.0
    res.pages = {k: p.model_copy(update={"content": PLACEHOLDER.format("boom")}) for k, p in res.pages.items()}
    assert measure_v2(res, "comprehensive", run.meter)["G1"]["components_covered"] == 0.0
