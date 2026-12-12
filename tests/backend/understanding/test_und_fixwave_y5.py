"""Fix wave Y5: internal fact keys copied by the model. Source side: the writer shows only real names (a key that
occurs in the cited file, an attribute or the last segment of a key that occurs in the cited lines, else the owning
function). Check side: a code span that is a fact key the repository does not contain is rewritten, not removed.
Echo-free: model answers are scripted with FakeLLM; the Understanding and the snapshot are small fixtures."""
import pytest

from api.services.wiki.understanding.context import CAPS, Context
from api.services.wiki.understanding.fake import FakeLLM
from api.services.wiki.understanding.files import SourceFile
from api.services.wiki.understanding.frame import OUTLINES, Slot
from api.services.wiki.understanding.llm import Run
from api.services.wiki.understanding.model import Fact, Function, Understanding

pytestmark = pytest.mark.asyncio

P = "core/goals.py"
FN = f"{P}::lock_owned_goal_links"
TEXT = "\n".join([
    "class GoalStore:",                                                          # 1
    "    enabled: bool = True",                                                  # 2
    "",                                                                          # 3
    "def lock_owned_goal_links(goal_ids):",                                      # 4
    "    if len(goal_ids) > 2:",                                                 # 5
    "        raise ValueError('A task mutation may link at most two distinct goals')",  # 6
    "",
])
SNAP = {P: SourceFile(path=P, text=TEXT, lines=TEXT.split("\n"), sha256="0", kind="code",
                      component="core", is_test=False)}
U = Understanding(
    root="/repo",
    functions={FN: Function(id=FN, name="lock_owned_goal_links", qualified="lock_owned_goal_links", path=P,
                            start=4, end=6)},
    facts=[
        # the key is an internal name: it is not in the file, nor is its last segment
        Fact(kind="rule.guard", key="goal_ids_limit_guard", attrs={"condition_text": "len(goal_ids) > 2",
                                                                   "outcome": "throw"},
             path=P, start=5, end=6, fn=FN),
        # a config field: the key is not in the file, its last segment is the field name
        Fact(kind="config.value", key="goals.enabled", attrs={"name": "enabled", "value": "True"},
             path=P, start=2, end=2),
        # no real name anywhere and no owning function
        Fact(kind="config.value", key="orphan.setting", attrs={}, path=P, start=2, end=2),
    ],
)
ROW_GUARD = "| rule.guard:goal_ids_limit_guard | condition_text=len(goal_ids) > 2, outcome=throw | [core/goals.py:5-6]() |"
ROW_CFG = "| config.value:goals.enabled | name=enabled, value=True | [core/goals.py:2-2]() |"
ROW_ORPHAN = "| config.value:orphan.setting |  | [core/goals.py:2-2]() |"


def _page() -> Slot:
    return Slot(key="architecture", doc_type="architecture", section="Architecture", title="Architecture",
                required=True, scope=None, unit="", outline=OUTLINES[("architecture", "concise")],
                cand_files=[], cand_symbols=[], facts=[], generated=[], purpose="How the system is divided",
                symbols=[])


def _ctx(rows: list[tuple[int, str, str]]) -> Context:
    blocks = {b: [t for bb, _, t in rows if bb == b] for b in CAPS}
    return Context(blocks=blocks, allowed=set(), source_hash="h", budget=1000,
                   used={b: 0 for b in CAPS}, complete_1_3=True, symbols_included=10, symbols_total=10,
                   items=rows)


# ---- item 1: source side, the writer shows real names only ----

def test_fact_rows_show_the_real_name_or_the_owning_function():
    from api.services.wiki.understanding.writer import fact_shower

    show = fact_shower(U, SNAP)
    assert show(ROW_GUARD) == ("| rule.guard | lock_owned_goal_links | condition_text=len(goal_ids) > 2, "
                               "outcome=throw | [core/goals.py:5-6]() |")
    assert show(ROW_CFG) == "| config.value | enabled | name=enabled, value=True | [core/goals.py:2-2]() |"
    assert show(ROW_ORPHAN) == "| config.value | — |  | [core/goals.py:2-2]() |"


def test_text_that_is_not_a_fact_row_is_left_as_it_is():
    from api.services.wiki.understanding.writer import fact_shower

    show = fact_shower(U, SNAP)
    assert show("+3 more (generated table)") == "+3 more (generated table)"
    assert show("<summary of=\"core\">x</summary>") == "<summary of=\"core\">x</summary>"


async def test_no_synthesized_key_reaches_the_writer_prompt_and_real_names_do():
    from api.services.wiki.understanding.writer import fact_shower, write_page

    rows = [(2, "rule.guard:goal_ids_limit_guard", ROW_GUARD), (2, "config.value:goals.enabled", ROW_CFG),
            (2, "config.value:orphan.setting", ROW_ORPHAN)]
    fake = FakeLLM({"write.page": ["## Purpose and Scope\n\nText.\n"]})
    await write_page(Run.create(fake), _page(), _ctx(rows), "d", "concise", [], show=fact_shower(U, SNAP))
    prompt = next(p for s, p, _ in fake.calls if s == "write.page")
    for key in ("goal_ids_limit_guard", "goals.enabled", "orphan.setting"):
        assert key not in prompt
    assert "| rule.guard | lock_owned_goal_links | condition_text=len(goal_ids) > 2, outcome=throw |" in prompt
    assert "| config.value | enabled | name=enabled, value=True |" in prompt


# ---- item 2: check side, a span that is a fact key the repository does not contain is rewritten ----

def test_key_in_a_sentence_becomes_a_check_in_its_function():
    from api.services.wiki.understanding.page_checks import check_identifiers

    log: list = []
    rewrites: list = []
    out, n = check_identifiers("The request is refused by `goal_ids_limit_guard` at once.\n", U, SNAP, log, rewrites)
    assert out == "The request is refused by a check in `lock_owned_goal_links` at once.\n"
    assert n == 0 and log == []
    assert rewrites == [{"from": "`goal_ids_limit_guard`", "to": "a check in `lock_owned_goal_links`"}]


def test_rewritten_sentence_start_is_capitalised():
    from api.services.wiki.understanding.page_checks import check_identifiers

    out, _ = check_identifiers("`goal_ids_limit_guard` refuses a request.\n", U, SNAP)
    assert out == "A check in `lock_owned_goal_links` refuses a request.\n"


def test_key_in_parentheses_alone_is_dropped():
    # Y6 rule order: a rule fact with a known function is rule 3 ("a check in"), which comes before the
    # parenthesis rule 6. The parenthesis is dropped only when no earlier rule applies (see y6 test
    # test_span_alone_in_parentheses_is_dropped_with_the_parentheses).
    from api.services.wiki.understanding.page_checks import check_identifiers

    out, n = check_identifiers("Requests are capped (`goal_ids_limit_guard`) per user.\n", U, SNAP)
    assert out == "Requests are capped (a check in `lock_owned_goal_links`) per user.\n"
    assert n == 0


def test_key_that_is_a_table_cell_gets_the_config_field_name():
    from api.services.wiki.understanding.page_checks import check_identifiers

    md = "| Setting | Value |\n|---|---|\n| `goals.enabled` | True |\n"
    out, _ = check_identifiers(md, U, SNAP)
    assert out == "| Setting | Value |\n|---|---|\n| `enabled` | True |\n"


def test_table_cell_key_without_a_real_name_gets_a_dash():
    from api.services.wiki.understanding.page_checks import check_identifiers

    out, n = check_identifiers("| `orphan.setting` | x |\n", U, SNAP)
    assert out == "| — | x |\n"
    assert n == 0


def test_key_without_a_function_keeps_todays_removal():
    from api.services.wiki.understanding.page_checks import check_identifiers

    rewrites: list = []
    out, n = check_identifiers("The `orphan.setting` value is fixed.\n", U, SNAP, None, rewrites)
    assert "orphan.setting" not in out
    assert n == 1 and rewrites == []


def test_known_name_is_not_rewritten():
    from api.services.wiki.understanding.page_checks import check_identifiers

    md = "The `lock_owned_goal_links` function checks the limit.\n"
    assert check_identifiers(md, U, SNAP) == (md, 0)


def test_rewritten_units_report_is_capped_at_500():
    from api.services.wiki.understanding.engine_v2 import _Out, rewritten_units_report

    outs = [_Out(content="", issues=[], rewrites=[{"page": "p", "from": "a", "to": "b"}] * 400),
            _Out(content="", issues=[], rewrites=[{"page": "q", "from": "a", "to": "b"}] * 400)]
    units = rewritten_units_report(outs)
    assert len(units) == 500
    assert units[0] == {"page": "p", "from": "a", "to": "b"} and units[399]["page"] == "p"
    assert units[400]["page"] == "q"    # page order: the first page's 400 entries, then 100 of the second
