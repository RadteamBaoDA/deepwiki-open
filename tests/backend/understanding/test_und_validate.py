import hashlib

import pytest

from api.services.wiki.understanding.context import CAPS, Context
from api.services.wiki.understanding.fake import FakeLLM
from api.services.wiki.understanding.files import SourceFile
from api.services.wiki.understanding.frame import OutlineSection, Slot
from api.services.wiki.understanding.llm import Run
from api.services.wiki.understanding.validate import (
    fix_links,
    mermaid_ok,
    parse_citations,
    sections,
    strip_fact_markers,
    validate_page,
)

pytestmark = pytest.mark.asyncio


def _snap():
    lines = [f"line {i}" for i in range(1, 21)]  # a.py has 20 lines
    text = "\n".join(lines)
    sf = SourceFile(path="a.py", text=text, lines=lines, sha256=hashlib.sha256(text.encode()).hexdigest(),
                    kind="code", component="root", is_test=False)
    return {"a.py": sf}


page_two_sections = Slot(
    key="p", doc_type="overview", section="Overview", title="P", required=True, scope=None, unit="",
    outline=[OutlineSection("Purpose and Scope", "What this covers."), OutlineSection("Details", "How it works.")],
    cand_files=[], cand_symbols=[], facts=[], generated=[])

ctx_allowed = Context(blocks={b: [] for b in CAPS}, allowed={"a.py:1-5"}, source_hash="h", budget=1000,
                      used={b: 0 for b in CAPS}, complete_1_3=True, symbols_included=0, symbols_total=0,
                      items=[])


async def never(section):
    raise AssertionError("write_missing must not be called")


def test_citations_nested_brackets():
    md = "Text.\nSources: [src/app/[owner]/[repo]/page.tsx:1-5](), [api/x.py:3-4]()\nSee api/y.py:2-3 and [api/z.py]()."
    got = [(c.path, c.a, c.b, c.form) for c in parse_citations(md)]
    assert got == [("src/app/[owner]/[repo]/page.tsx", 1, 5, "sources_line"), ("api/x.py", 3, 4, "sources_line"),
                   ("api/y.py", 2, 3, "bare"), ("api/z.py", None, None, "whole_file")]


def test_code_spans_ignored():
    assert parse_citations("Call `a/b.py:1-2` here.\n```\nx/y.py:1-2\n```") == []


async def test_fabricated_and_out_of_range_removed():                       # AC-11
    md = ("## Purpose and Scope\n\nGood.\nSources: [a.py:1-3]()\n\n"
          "## Details\n\nBad.\nSources: [ghost.py:1-2](), [a.py:50-60](), [a.py:8-9]()\n")
    v = await validate_page(Run.create(FakeLLM(echo=True)), md, page_two_sections, ctx_allowed, _snap(), {"p"},
                            depth="concise", write_missing=never)
    assert v.counts_raw == {"total": 4, "valid": 2, "grounded": 1}
    assert "ghost.py" not in v.md and "a.py:50-60" not in v.md and "a.py:8-9" not in v.md   # 8-9 valid but not grounded
    assert v.counts_final["valid"] == v.counts_final["grounded"] == v.counts_final["total"]


async def test_repair_one_round_then_failed():
    run = Run.create(FakeLLM({"repair": "## Details\n\nStill nothing.\n"}))
    md = "## Purpose and Scope\n\nNo cites.\n\n## Details\n\nNo cites.\n"
    v = await validate_page(run, md, page_two_sections, ctx_allowed, _snap(), set(), depth="concise",
                            write_missing=never)
    assert v.failed and sum(1 for s, _, _ in run.llm.calls if s == "repair") == 2   # both sections, one round


async def test_missing_section_written_in_section_mode():
    calls = []

    async def write_missing(section):
        calls.append(section.title)
        return "## Details\n\nWritten here.\n\nSources: [a.py:1-3]()\n"

    md = "## Purpose and Scope\n\nGood.\nSources: [a.py:1-3]()\n"
    v = await validate_page(Run.create(FakeLLM(echo=True)), md, page_two_sections, ctx_allowed, _snap(), {"p"},
                            depth="concise", write_missing=write_missing)
    assert "## Details" in v.md and calls == ["Details"]


def test_links_and_mermaid():
    assert fix_links("[A](overview) [B](nope) [C](https://x) [D](#h)", {"overview"}) == "[A](overview) B [C](https://x) [D](#h)"
    assert mermaid_ok("graph TD\n a[x] --> b(y)") and not mermaid_ok("graph TD\n a[x --> b") and not mermaid_ok("hello")


async def test_bad_mermaid_becomes_text():
    md = ("## Purpose and Scope\n\nGood.\nSources: [a.py:1-3]()\n\n"
          "## Details\n\nFlow:\n```mermaid\ngraph TD\n a[x --> b\n```\nSources: [a.py:4-5]()\n")
    v = await validate_page(Run.create(FakeLLM(echo=True)), md, page_two_sections, ctx_allowed, _snap(), {"p"},
                            depth="concise", write_missing=never)
    assert "```text" in v.md and "Diagram could not be checked" in v.md


def test_strip_fact_markers_and_sections():
    page = Slot(key="p", doc_type="overview", section="Overview", title="P", required=True, scope=None, unit="",
                outline=[], cand_files=[], cand_symbols=[], facts=["ui.action:save"], generated=[])
    md = "## Purpose and Scope\nA [F:ui.action:save] B [F:ui.action:gone] C.\n"
    assert strip_fact_markers(md, page) == "## Purpose and Scope\nA [F:ui.action:save] B  C.\n"
    assert sections(md) == [("Purpose and Scope", "A [F:ui.action:save] B [F:ui.action:gone] C.\n")]
