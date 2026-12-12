"""Fix wave Y4: truncated writer output (item 1: one continuation, cut back to the last complete unit, retry output
checked), leaked fact-kind prefixes (item 2), fact rows shown as columns (item 3), and the extraction prompt and
cache path pinned (must not change). Echo-free: every model answer is scripted with FakeLLM."""
import hashlib

import pytest

from api.services.wiki.understanding.context import CAPS, Context
from api.services.wiki.understanding.extract import build_extract_prompt
from api.services.wiki.understanding.fake import FakeLLM
from api.services.wiki.understanding.files import SourceFile, Snapshot
from api.services.wiki.understanding.frame import OUTLINES, OutlineSection, Slot
from api.services.wiki.understanding.llm import Run, Settings, role_of, tok
from api.services.wiki.understanding.model import Understanding
from api.services.wiki.understanding.page_checks import check_identifiers
from api.services.wiki.understanding.writer import SYSTEM_PAGE, write_page
from api.services.wiki.prompts import language_name

pytestmark = pytest.mark.asyncio

CONTINUE = "Continue exactly where this text stops. Do not repeat anything. Finish the section."


def _page() -> Slot:
    return Slot(key="architecture", doc_type="architecture", section="Architecture", title="Architecture",
                required=True, scope=None, unit="", outline=OUTLINES[("architecture", "concise")],
                cand_files=[], cand_symbols=[], facts=[], generated=[], purpose="How the system is divided",
                symbols=[])


def _ctx(complete: bool = True, rows: list[tuple[int, str, str]] | None = None) -> Context:
    items = rows or []
    blocks = {b: [t for bb, _, t in items if bb == b] for b in CAPS}
    return Context(blocks=blocks, allowed=set(), source_hash="h", budget=1000,
                   used={b: 0 for b in CAPS}, complete_1_3=complete,
                   symbols_included=10 if complete else 0, symbols_total=10, items=items)


PAGE = _page()
CTX = _ctx()
# a concise page answer of 4000 output tokens that stops in the middle of a word (see test_und_writer)
LIMIT_TEXT = "## Purpose and Scope\n\n" + " ".join(f"word{i}" for i in range(4000))


def _steps(fake: FakeLLM) -> list[str]:
    return [s for s, _, _ in fake.calls]


# ---- item 1: truncated output ----

async def test_output_limit_gets_one_continuation_call():
    fake = FakeLLM({"write.page": [LIMIT_TEXT], "write.continue": " and the page ends here.\n"})
    run = Run.create(fake)
    r = await write_page(run, PAGE, CTX, "d", "concise", [])
    assert _steps(fake).count("write.continue") == 1
    assert r.md == LIMIT_TEXT + " and the page ends here.\n"
    assert run.meter.summary()["write.continue"]["calls"] == 1


async def test_continuation_prompt_has_system_text_the_tail_and_the_cap():
    fake = FakeLLM({"write.page": [LIMIT_TEXT], "write.continue": " end.\n"})
    run = Run.create(fake)
    await write_page(run, PAGE, CTX, "d", "concise", [])
    prompt = next(p for s, p, _ in fake.calls if s == "write.continue")
    system = SYSTEM_PAGE.format(language=language_name("en"), h2=4, diagrams=2)
    assert prompt.startswith(system)
    assert CONTINUE in prompt
    assert LIMIT_TEXT[-1500:] in prompt and LIMIT_TEXT[-1600:-1500] not in prompt
    assert tok(prompt) <= run.settings.prompt_max


async def test_continuation_does_not_repeat_an_overlapping_prefix():
    overlap = LIMIT_TEXT[-30:]
    fake = FakeLLM({"write.page": [LIMIT_TEXT], "write.continue": overlap + " more.\n"})
    r = await write_page(Run.create(fake), PAGE, CTX, "d", "concise", [])
    assert r.md == LIMIT_TEXT + " more.\n"


async def test_at_most_one_continuation_and_the_rest_is_cut():
    more = " ".join(f"more{i}" for i in range(4000))          # still stops at the limit, no sentence end
    fake = FakeLLM({"write.page": [LIMIT_TEXT], "write.continue": more})
    run = Run.create(fake)
    r = await write_page(run, PAGE, CTX, "d", "concise", [])
    assert _steps(fake).count("write.continue") == 1
    assert r.md == "## Purpose and Scope"                   # the unfinished paragraph line is removed whole
    assert run.counters["truncated_tails"] == 1


async def test_unfinished_tail_is_cut_back_to_the_last_sentence():
    text = "## Purpose and Scope\n\nFirst full sentence. Second sentence the writer cut off"
    run = Run.create(FakeLLM({"write.page": text}))
    r = await write_page(run, PAGE, CTX, "d", "concise", [])
    assert r.md == "## Purpose and Scope\n\nFirst full sentence."
    assert run.counters["truncated_tails"] == 1


async def test_unfinished_table_row_is_removed():
    text = "## Purpose and Scope\n\n| a | b |\n|---|---|\n| c | d |\n| e | f"
    run = Run.create(FakeLLM({"write.page": text}))
    r = await write_page(run, PAGE, CTX, "d", "concise", [])
    assert r.md == "## Purpose and Scope\n\n| a | b |\n|---|---|\n| c | d |"


async def test_open_code_fence_is_removed_whole():
    text = "## Purpose and Scope\n\nIntro sentence.\n\n```mermaid\ngraph TD\nA-->B"
    run = Run.create(FakeLLM({"write.page": text}))
    r = await write_page(run, PAGE, CTX, "d", "concise", [])
    assert r.md == "## Purpose and Scope\n\nIntro sentence."


async def test_unfinished_list_item_is_removed_and_complete_one_kept():
    text = "## Purpose and Scope\n\n- First item is done.\n- Second item is cut"
    run = Run.create(FakeLLM({"write.page": text}))
    r = await write_page(run, PAGE, CTX, "d", "concise", [])
    assert r.md == "## Purpose and Scope\n\n- First item is done."


async def test_complete_answer_is_not_cut_and_not_counted():
    text = "## Purpose and Scope\n\nDone here.\n\nSources: [api/x.py:1-3]()\n"
    run = Run.create(FakeLLM({"write.page": text}))
    r = await write_page(run, PAGE, CTX, "d", "concise", [])
    assert r.md == text and "truncated_tails" not in run.counters


async def test_retry_output_that_is_still_unfinished_is_cut():
    bad = "## Purpose and Scope\n\n" + "Loop loop loop loop loop loop loop loop loop loop loop. " * 5
    run = Run.create(FakeLLM({"write.page": [bad, "## Purpose and Scope\n\nFine. Then cut"]}))
    r = await write_page(run, PAGE, CTX, "d", "concise", [])
    assert "retried_repetition" in r.issues
    assert r.md == "## Purpose and Scope\n\nFine."
    assert run.counters["truncated_tails"] == 1


async def test_continuation_step_is_metered_as_a_writer_step():
    assert role_of("write.continue") == "writer"


async def test_repair_answer_that_stops_mid_sentence_is_cut():
    from api.services.wiki.understanding.validate import _repair_round

    page = Slot(key="p", doc_type="overview", section="Overview", title="P", required=True, scope=None, unit="",
                outline=[OutlineSection("Purpose and Scope", "What this covers.")], cand_files=[], cand_symbols=[],
                facts=[], generated=[])
    run = Run.create(FakeLLM({"repair": "## Purpose and Scope\n\nFixed sentence. Cut off here"}))
    text = "## Purpose and Scope\n\nA sentence with a bad cite [x.py:1-2]().\n"

    async def never(section):
        raise AssertionError("no section is missing")

    out = await _repair_round(run, text, page, {"x.py:1-2"}, {0: [("cite", "bad citation")]}, [], never)
    assert "Fixed sentence." in out and "Cut off here" not in out


# ---- item 2: leaked fact-kind prefixes in code spans ----

SRC = "apps/web/src/goal-detail.tsx"



def _sf(path: str, text: str) -> SourceFile:
    return SourceFile(path=path, text=text, lines=text.split("\n"),
                      sha256=hashlib.sha256(text.encode()).hexdigest(), kind="code", component="c", is_test=False)


SNAP = {SRC: _sf(SRC, "const onConfirm = () => deleteGoal();\n"),
        "apps/web/src/change-password-dialog.tsx": _sf("apps/web/src/change-password-dialog.tsx",
                                                       "<button onClick={submit}>Save</button>\n")}
U = Understanding(root="r")


def test_kind_prefix_is_removed_and_the_name_is_checked_and_kept():
    md = "Kept. The `ui.action:onConfirm` in `goal-detail.tsx` calls goal deletion. End.\n"
    out, n = check_identifiers(md, U, SNAP)
    assert n == 0
    assert out == "Kept. The `onConfirm` in `goal-detail.tsx` calls goal deletion. End.\n"


def test_repeated_kind_prefix_is_stripped_down_to_the_name():
    md = "Kept. Save runs `ui.action:action:submit` in `change-password-dialog.tsx`. End.\n"
    out, n = check_identifiers(md, U, SNAP)
    assert n == 0 and "`submit`" in out and "action:" not in out


def test_kind_prefix_with_an_internal_id_only_keeps_todays_behaviour():
    md = "Kept one. The `table:http_endpoints` lists routes. Kept two.\n"
    out, n = check_identifiers(md, U, SNAP)
    assert n == 1 and out == "Kept one. Kept two.\n"


def test_prefix_that_is_not_a_fact_kind_is_not_rewritten():
    md = "Kept one. The `foo.bar:onConfirm` is named here. Kept two.\n"
    out, n = check_identifiers(md, U, SNAP)
    assert n == 1 and "onConfirm" not in out


# ---- item 3: fact rows as kind | name columns in the writer prompt ----

def test_fact_rows_show_kind_and_name_in_separate_columns():
    rows = [(2, "contract.http.provides:GET /x",
             "| contract.http.provides:GET /x | method=get | [api/x.py:1-3]() |")]
    from api.services.wiki.understanding.writer import build_page_prompt

    prompt = build_page_prompt(PAGE, _ctx(rows=rows), "", "concise", "en", [])
    assert "| contract.http.provides | GET /x | method=get | [api/x.py:1-3]() |" in prompt
    assert "contract.http.provides:GET /x" not in prompt


def test_more_row_is_left_as_it_is():
    rows = [(2, "", "+3 more (generated table)")]
    from api.services.wiki.understanding.writer import build_page_prompt

    assert "+3 more (generated table)" in build_page_prompt(PAGE, _ctx(rows=rows), "", "concise", "en", [])


# ---- extraction prompt and cache path: pinned, must not change in this wave ----

def test_extraction_prompt_is_unchanged():
    from api.services.wiki.understanding.extract import _cache_path

    text = "def f():\n    return 1\n"
    f = _sf("a/b.py", text)
    prompt = build_extract_prompt(f, 1, 2)
    assert hashlib.sha256(prompt.encode()).hexdigest() == "142bb6a9c5784699e058d417fd83a9e2df629de6f55ba8eef22f0415b1cb5e5c"
    run = Run.create(FakeLLM({}), Settings(cache_dir="C:/cache"))
    assert _cache_path(run, f, 10).endswith(".json")


async def test_run_report_has_truncated_tails_count():
    from fixture_llm import FIXTURE_ROOT, fixture_fake

    from api.services.wiki.content import RepoUrlContext
    from api.services.wiki.understanding.engine_v2 import generate_v2

    run = Run.create(fixture_fake(), Settings(language="vi", min_chars=100))
    url = RepoUrlContext(type="local", repo_url=FIXTURE_ROOT, default_branch="main")
    res = await generate_v2(run, FIXTURE_ROOT, depth="concise", repo_name="order_app", url_ctx=url)
    assert res.report["truncated_tails"] == [] and run.counters["truncated_tails"] == 0  # Y8-7f: a list now
