"""Fix wave Y2: tidy after removal (Y2-1), dotted names need a real owner (Y2-2), call pairs by body text
(Y2-3), meta phrasings (Y2-4), removal log (Y2-5). Pure code; no model call."""
import hashlib

from api.services.wiki.understanding.files import SourceFile
from api.services.wiki.understanding.model import Function, Understanding
from api.services.wiki.understanding.page_checks import (
    check_call_pairs,
    check_identifiers,
    strip_meta,
    tidy_after_removal,
)


def _sf(path, text, component="c"):
    lines = text.split("\n")
    return SourceFile(path=path, text=text, lines=lines, sha256=hashlib.sha256(text.encode()).hexdigest(),
                      kind="code", component=component, is_test=False)


# ---- Y2-1: tidy after removal ----

def test_tidy_citation_lines_under_a_heading_are_removed_and_logged():
    # a citation group with no prose above it (under a heading) has no owner; a group after prose stays
    md = ("## Data\n\nSources: [src/a.py:1-2]()\n\nSources: [src/a.py:4-5]()\n\n"
          "Seeding inserts only missing rows.\nSources: [src/a.py:7-7]()\n\n## Errors\n\nRaises on bad input.\n")
    log = []
    out = tidy_after_removal(md, log)
    assert out == ("## Data\n\nSeeding inserts only missing rows.\nSources: [src/a.py:7-7]()\n\n"
                   "## Errors\n\nRaises on bad input.\n")
    assert [e["text"] for e in log] == ["Sources: [src/a.py:1-2]()", "Sources: [src/a.py:4-5]()"]
    assert all(e["check"] == "tidy" for e in log)


def test_removed_prose_line_takes_the_citation_lines_that_followed_it():
    # the sentence on its own line was the only prose the Sources lines below it were attached to
    md = ("Kept sentence here.\nBad `tasks.emit.task.created` goes.\n\n"
          "Sources: [src/a.py:1-2]()\n\nSources: [src/a.py:3-3]()\n\nAnother kept sentence.\n")
    out, n = check_identifiers(md, Understanding(root="r"), {"src/a.py": _sf("src/a.py", "x\n" * 4)})
    assert n == 1 and "Sources" not in out and "tasks.emit" not in out
    assert out.startswith("Kept sentence here.\n") and out.endswith("Another kept sentence.\n")


def test_tidy_leading_citation_fragment_of_a_list_item_and_empty_item():
    md = "- `a` is first.\n- Sources: [src/a.py:1-2]()\n-\n- `b` is kept.\n"
    assert tidy_after_removal(md) == "- `a` is first.\n- `b` is kept.\n"


def test_tidy_table_rows_with_empty_first_or_all_cells_and_table_without_rows():
    md = ("Lead:\n\n| Name | Note |\n|---|---|\n| | empty first |\n| `a` | |\n| | |\n| `b` | kept |\n\n"
          "Other lead:\n\n| A | B |\n|---|---|\n| | |\n\nNext sentence stays.\n")
    out = tidy_after_removal(md)
    assert "| | empty first |" not in out and "| | |" not in out
    assert "| `a` | |" in out and "| `b` | kept |" in out
    assert "Other lead:" not in out and "| A | B |" not in out and "Next sentence stays." in out


def test_tidy_heading_without_content_goes_but_h1_and_parents_stay():
    md = "# Title\n\n## Empty\n\n## Parent\n\n### Child\n\nText here.\n"
    out = tidy_after_removal(md)
    assert "## Empty" not in out
    assert out.startswith("# Title\n\n") and "## Parent" in out and "### Child" in out and "Text here." in out


def test_tidy_leaves_untouched_text_unchanged():
    # a citation under its prose, and a citation that captions a diagram or a table, are not orphans
    md = ("## A\n\nA complete sentence ends here.\nSources: [a.py:1-2]()\n\n```\n## not a heading\n```\n\n"
          "Sources: [a.py:1-2]()\n\n| A | B |\n|---|---|\n| 1 | 2 |\n\nSources: [a.py:3-3]()\n")
    log = []
    assert tidy_after_removal(md, log) == md and log == []


def test_cut_sentence_never_leaves_a_fragment_after_an_abbreviation():
    # audit-shaped: "e.g." used to end a sentence, so the removal left "The helper runs e.g."
    U = Understanding(root="r")
    snap = {"src/a.py": _sf("src/a.py", "x = 1\n")}
    md = "Kept line. The helper runs e.g. `tasks.emit.task.created` on save. Next sentence.\n"
    out, n = check_identifiers(md, U, snap)
    assert n == 1 and out == "Kept line. Next sentence.\n"


def test_cut_section_end_does_not_leave_a_fragment_after_an_abbreviation():
    md = "## A\n\nFirst sentence. Dropped e.g. `x` and\n"
    out, n = strip_meta(md)
    assert out == "## A\n\nFirst sentence.\n" and n == 1


# ---- Y2-2: two-segment dotted names ----

BILL_INVOICE = "src/billing/invoice.py"
BILL_RUN = "src/billing/run.py"
BILL_CONF = "src/billing/config.py"
U2 = Understanding(root="r", functions={
    f"{BILL_INVOICE}::Invoice.total": Function(id=f"{BILL_INVOICE}::Invoice.total", name="Invoice.total",
                                               qualified="Invoice.total", path=BILL_INVOICE, start=2, end=3),
})
SNAP2 = {
    BILL_INVOICE: _sf(BILL_INVOICE, "class Invoice:\n    def total(self):\n        return 1\n"),
    BILL_RUN: _sf(BILL_RUN, "inv = Invoice()\nresult = inv.total()\n"),
    BILL_CONF: _sf(BILL_CONF, "goals = {'enabled': True}\nmode = 'x'\n"),
}


def test_dotted_invented_name_is_removed_even_when_both_words_exist():
    md = "Invented `goals.enabled` controls it. Real `invoice.total` runs too.\n"
    out, n = check_identifiers(md, U2, SNAP2)
    assert n == 1 and "goals.enabled" not in out and "`invoice.total`" in out


def test_dotted_real_obj_attr_module_func_and_file_ext_are_kept():
    md = ("Object `inv.total` works. Module `invoice.total` works. Class `Invoice.total` works. "
          "File `config.py` works. Missing `inv.refund` does not.\n")
    out, n = check_identifiers(md, U2, SNAP2)
    assert n == 1
    assert "`inv.total`" in out and "`invoice.total`" in out and "`Invoice.total`" in out
    assert "`config.py`" in out and "inv.refund" not in out


# ---- Y2-3: call pairs by body text ----

SVC = "src/svc.py"
SVC_TEXT = ("def create_goal(x):\n    validate(x)\n    return save(x)\n"
            "def validate(x):\n    return x\n"
            "def save(x):\n    store(x)\n"
            "def store(x):\n    return x\n"
            "def lonely():\n    return 0\n")
U3 = Understanding(root="r", functions={
    f"{SVC}::{n}": Function(id=f"{SVC}::{n}", name=n, qualified=n, path=SVC, start=s, end=e)
    for n, s, e in [("create_goal", 1, 3), ("validate", 4, 5), ("save", 6, 7), ("store", 8, 9), ("lonely", 10, 11)]
})
SNAP3 = {SVC: _sf(SVC, SVC_TEXT)}


def test_call_pair_direct_call_in_body_is_kept():
    md = "`create_goal` calls `validate` before it saves.\n"
    assert check_call_pairs(md, U3, SNAP3) == (md, 0)


def test_call_pair_reached_through_one_more_level_is_kept():
    # store is not in create_goal's body, but save (called by create_goal) calls store
    md = "`create_goal` calls `store` directly.\n"
    assert check_call_pairs(md, U3, SNAP3) == (md, 0)


def test_call_pair_not_reached_in_two_levels_is_removed_and_logged():
    md = "Kept start. `create_goal` calls `lonely` to finish. Kept end.\n"
    log = []
    out, n = check_call_pairs(md, U3, SNAP3, log)
    assert n == 1 and out == "Kept start. Kept end.\n"
    assert log[0]["check"] == "call_pair" and log[0]["text"] == "`create_goal` calls `lonely` to finish."


def test_call_pair_reverse_direction_is_checked_too():
    md = "`lonely` uses `create_goal`.\n"
    out, n = check_call_pairs(md, U3, SNAP3)
    assert n == 1 and out == ""


def test_call_pair_unknown_range_keeps_the_sentence():
    u = Understanding(root="r", functions={
        f"{SVC}::create_goal": Function(id=f"{SVC}::create_goal", name="create_goal", qualified="create_goal",
                                        path=SVC, start=1, end=3),
        f"{SVC}::lonely": Function(id=f"{SVC}::lonely", name="lonely", qualified="lonely", path=SVC, start=0,
                                   end=0),
    })
    md = "`create_goal` calls `lonely` to finish.\n"
    assert check_call_pairs(md, u, SNAP3) == (md, 0)


def test_call_pair_without_a_call_verb_is_kept():
    md = "`create_goal` and `lonely` are listed in this file.\n"
    assert check_call_pairs(md, U3, SNAP3) == (md, 0)


def test_call_pair_noun_calls_in_a_list_is_kept():
    # "calls" here is a noun between two unrelated functions, not the verb joining f to g
    md = "`lonely` is used for state-changing calls, such as `create_goal`.\n"
    assert check_call_pairs(md, U3, SNAP3) == (md, 0)


# ---- Y2-4: meta phrasings ----

META_ESCAPED = [
    "The context reports 317 more generated rows.",
    "The context also does not list events emitted by this component.",
    "The text does not name a formal architectural pattern.",
    "The text does not state the purpose of apps/web directly.",
    "It does not describe any events. Those interfaces are not documented here.",
    "This page describes how the parts call each other.",
    "The component diagram on this page shows how these parts call each other.",
    "The component diagram that shows these calls is already on the page, so it is not repeated here.",
    "This page covers the repository layout.",
]


def test_meta_escaped_phrasings_are_removed():
    for s in META_ESCAPED:
        out, n = strip_meta(f"Real fact here.\n\n{s}\n")
        assert out == "Real fact here.\n\n" and n == 1, s


def test_meta_phrasing_with_a_code_span_is_kept():
    for s in ["It does not describe `goals.enabled` for tasks.", "The text does not name `TaskFilter` fields."]:
        assert strip_meta(f"{s}\n") == (f"{s}\n", 0), s


# ---- Y2-5: removal log ----

def test_validate_page_reports_each_removed_unit_with_page_and_check():
    import asyncio

    from api.services.wiki.understanding.context import CAPS, Context
    from api.services.wiki.understanding.fake import FakeLLM
    from api.services.wiki.understanding.frame import OutlineSection, Slot
    from api.services.wiki.understanding.llm import Run
    from api.services.wiki.understanding.validate import validate_page

    page = Slot(key="pg", doc_type="overview", section="Overview", title="P", required=True, scope=None, unit="",
                outline=[OutlineSection("Purpose and Scope", "What this covers.")], cand_files=[], cand_symbols=[],
                facts=[], generated=[], files=[])
    snap = {"src/a.py": _sf("src/a.py", "x = 1\n" * 4)}
    ctx = Context(blocks={b: [] for b in CAPS}, allowed={"src/a.py:1-2"}, source_hash="h", budget=1000,
                  used={b: 0 for b in CAPS}, complete_1_3=True, symbols_included=0, symbols_total=0, items=[])
    md = ("## Purpose and Scope\n\nKept fact here.\nHere is the page.\nThe guard is `auth_session_invalid` on a stale token.\n"
          "Sources: [src/a.py:1-2]()\n")

    async def never(section):
        raise AssertionError("no repair expected")

    v = asyncio.run(validate_page(Run.create(FakeLLM(echo=True)), md, page, ctx, snap, {"pg"}, depth="concise",
                                  write_missing=never, u=Understanding(root="r")))
    got = [(u["page"], u["check"], u["text"]) for u in v.removed_units]
    assert ("pg", "meta", "Here is the page.") in got
    assert ("pg", "identifier", "The guard is `auth_session_invalid` on a stale token.") in got


def test_removed_units_report_is_capped_and_keeps_the_total():
    from api.services.wiki.understanding.engine_v2 import REMOVED_UNITS_CAP, _Out, removed_units_report

    outs = [_Out(content="", issues=[], units=[{"page": f"p{i}", "check": "meta", "text": "t"} for i in range(400)])
            for _ in range(2)]
    kept, total = removed_units_report(outs)
    assert REMOVED_UNITS_CAP == 500 and len(kept) == 500 and total == 800
    assert kept[0]["page"] == "p0" and removed_units_report([_Out(content="", issues=[])]) == ([], 0)


def test_check_functions_log_every_removed_unit_with_its_check_name():
    md = "Kept start. `create_goal` calls `lonely` to finish. This page covers the layout.\n"
    log = []
    out, _ = strip_meta(md, log)
    out2, _ = check_call_pairs(out, U3, SNAP3, log)
    assert [e["check"] for e in log] == ["meta", "call_pair"]
    assert log[0]["text"] == "This page covers the layout."
    assert out2 == "Kept start.\n"
