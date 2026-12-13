"""D-42 and slice19 regressions, using local sources and scripted model replies."""
import json

import pytest

from api.services.wiki.understanding import page_checks as pc
from api.services.wiki.understanding.fake import FakeLLM
from api.services.wiki.understanding.llm import Run, Settings, tok
from api.services.wiki.understanding.validate import _verify_page, validate_page
from api.services.wiki.understanding.verify import verify_batch
from fixture_llm import FIXTURE_ROOT, fixture_fake
from api.services.wiki.content import RepoUrlContext
from api.services.wiki.understanding.engine_v2 import generate_v2
from api.services.wiki.understanding.writer import finish_answer
from api.services.wiki.understanding.textutil import ai_unsupported
from test_und_fixwave_z4 import world
from test_und_validate import _snap, ctx_allowed, never, page_two_sections


@pytest.mark.asyncio
async def test_verify_off_then_on():
    text = ("## Purpose and Scope\n\nThe service deletes tasks.\nSources: [a.py:1-3]()\n\n"
            "| Name | Evidence |\n|---|---|\n| protected | [a.py:1-3]() |\n\n"
            "## Details\n\nThe service reads tasks.\nSources: [a.py:1-3]()\n")

    def reply(prompt):
        assert "protected" not in prompt and "Sources:" not in prompt
        row, = json.loads(prompt.splitlines()[-1])
        verdict = "contradicted" if "deletes" in row["sentence"] else "not_decidable"
        return json.dumps({"verdicts": [{"id": row["id"], "verdict": verdict, "quote": "line 1\nline 2"}]})

    for enabled in (False, True):
        run = Run.create(FakeLLM({"verify": reply}), Settings(verify_pass=enabled))
        v = await validate_page(run, text, page_two_sections, ctx_allowed, _snap(), {"p"},
                                depth="concise", write_missing=never)
        assert ("deletes" not in v.md) == enabled
        assert "reads tasks" in v.md and "| protected | [a.py:1-3]() |" in v.md
        assert len(run.llm.calls) == (2 if enabled else 0)
        assert run.counters["verify.contradicted"] == int(enabled)


@pytest.mark.asyncio
async def test_verify_uncertain_or_out_of_budget_never_drops():
    rows = [{"id": i, "sentence": "A claim.", "sources": {"a:1-2": "return other_value " * 55}} for i in range(3)]
    run = Run.create(FakeLLM({"verify": "invalid"}), Settings(prompt_max=400))
    assert not await verify_batch(run, rows)
    assert len(run.llm.calls) == 3 and all(tok(p) <= 400 for _, p, _ in run.llm.calls)
    assert run.counters["verify.not_decidable"] == 3
    vote = {"id": 0, "verdict": "contradicted", "quote": "return other_value"}
    for votes in ([vote, vote], [{**vote, "quote": "not found"}], [{**vote, "id": 1}]):
        run = Run.create(FakeLLM({"verify": json.dumps({"verdicts": votes})}))
        assert not await verify_batch(run, rows[:1])
    run = Run.create(FakeLLM(), Settings(prompt_max=32))
    assert not await verify_batch(run, rows) and not run.llm.calls


@pytest.mark.asyncio
async def test_definition_range_and_failed_provider():
    u, snap = world({"a.py": "def query_task():\n    return current"}, [("a.py", "query_task", 1, 2)])
    md = "## Flow\n\n`query_task` writes a task.\n"
    run = Run.create(FakeLLM({"verify": "{}"}))
    assert await _verify_page(run, md, snap, u, set(), []) == md
    assert "return current" in run.llm.calls[0][1]
    run = Run.create(FakeLLM(), Settings(retries=0))
    assert await _verify_page(run, md, snap, u, set(), []) == md
    assert run.failures["verify"] == 1


def test_slice19_false_removals():
    original = "The service handles tasks. Sources: [C1]() [C2]()"
    assert pc.strip_raw_labels(original)[0] == "The service handles tasks."
    u, snap = world({"a.py": '# goals tasks\nid: str = "tasks"\nversion: str = "1.0.0"\nenabled: bool = True\nerasure_order: int = 60', "b.py": "def register(): pass"},
                    [("b.py", "register", 1, 1)])
    md = "- The `goals` descriptor has `enabled=True` and `erasure_order=60`. The `tasks` descriptor has `id=tasks` and `version=1.0.0`."
    assert pc.check_identifiers(md, u, snap)[0] == md
    assert pc.check_identifiers("Unknown `id=missing`.", u, snap)[1] == 1
    md = "`a.py` provides tasks, and it lazily re-exports `register`."
    assert pc.check_file_attribution(md, u, snap)[0] == md
    assert pc.check_file_attribution("`a.py` defines `register`.", u, snap)[1] == 1


@pytest.mark.asyncio
@pytest.mark.parametrize("code_first", [False, True])
@pytest.mark.parametrize("verify", [False, True])
async def test_experiment_matrix(code_first, verify):
    fake = fixture_fake()

    def undecided(prompt):
        rows = json.loads(prompt.splitlines()[-1])
        return json.dumps({"verdicts": [{"id": r["id"], "verdict": "not_decidable"} for r in rows]})

    fake.script["verify"] = undecided
    run = Run.create(fake, Settings(language="vi", min_chars=100, code_first=code_first, verify_pass=verify))
    ctx = RepoUrlContext(type="local", repo_url=FIXTURE_ROOT, default_branch="main")
    res = await generate_v2(run, FIXTURE_ROOT, depth="comprehensive", repo_name="orders", url_ctx=ctx)
    assert res.report["code_first"] == code_first
    assert not res.report["failed"] and not res.report["failures"]
    assert bool(res.report["verify"]["not_decidable"]) == verify
    assert ("verify" in res.report["meter"]) == verify
    if verify:
        assert res.report["meter"]["verify"]["max_in"] <= 8000
    text = "\n".join(p.content for p in res.pages.values())
    assert ("| Name | Kind | Callers | Source |" in text) == code_first
    assert "generated-table-" not in text and "<!-- gen:" not in text


@pytest.mark.asyncio
async def test_cut_and_plain_ranges_still_require_validation():
    run = Run.create(FakeLLM())
    draft = "Done.\nSources: [a.py:1-3]("
    fixed, issues = await finish_answer(run, "", draft, draft, 1000)
    assert fixed == draft + ")" and issues == ["source_link_closed"]
    draft = "## Purpose and Scope\n\nGood.\nSources: a.py:1-2 a.py:90-99\n\n## Details\n\nMore.\nSources: [a.py:1-2]()"
    v = await validate_page(run, draft, page_two_sections, ctx_allowed, _snap(), {"p"},
                            depth="concise", write_missing=never)
    assert v.md.count("[a.py:1-2]()") == 2 and "90-99" not in v.md


def test_quoted_identifier_does_not_imply_ai():
    assert not ai_unsupported('The label is "AI" or `LLM`.', "")
    assert ai_unsupported('The label is "AI" and the plan is ai-proposed.', "")
