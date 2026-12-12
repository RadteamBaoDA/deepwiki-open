import hashlib

import pytest

from api.services.wiki.understanding.context import CAPS, Context, assemble
from api.services.wiki.understanding.fake import ECHO, FakeLLM
from api.services.wiki.understanding.files import SourceFile
from api.services.wiki.understanding.frame import OUTLINES, Slot
from api.services.wiki.understanding.llm import Run, Settings, tok
from api.services.wiki.understanding.model import FileMeta, Function, Understanding
from api.services.wiki.understanding.writer import (
    SYSTEM_PAGE,
    assign_items,
    dedupe_mermaid,
    is_repetitive,
    is_unfinished,
    strip_fence,
    write_page,
    write_section,
)

pytestmark = pytest.mark.asyncio


def _page(depth: str = "concise", symbols=()) -> Slot:
    return Slot(key="architecture", doc_type="architecture", section="Architecture", title="Architecture",
                required=True, scope=None, unit="", outline=OUTLINES[("architecture", depth)],
                cand_files=[], cand_symbols=[], facts=[], generated=["component_diagram"],
                purpose="How the system is divided", symbols=list(symbols))


def _ctx(complete: bool) -> Context:
    items = [
        (1, "repo", "Purpose: test repository"),
        (2, "contract.http.provides:GET /x", "| contract.http.provides:GET /x | method=get | [api/x.py:1-3]() |"),
        (4, "OrderController.list", '<source label="api/x.py:1-3">\nlist orders\n</source>'),
    ]
    blocks = {b: [t for bb, _, t in items if bb == b] for b in CAPS}
    return Context(blocks=blocks, allowed=set(), source_hash="h", budget=1000,
                   used={b: 0 for b in CAPS}, complete_1_3=complete,
                   symbols_included=10 if complete else 0, symbols_total=10, items=items)


page = _page()
ctx_fits = _ctx(True)
ctx_not_fits = _ctx(False)


async def test_page_mode_one_call():
    run = Run.create(FakeLLM(echo=True))
    r = await write_page(run, page, ctx_fits, "digest", "concise", [])
    assert r.mode == "page" and [s for s, _, _ in run.llm.calls] == ["write.page"]
    assert r.md.startswith("## Purpose and Scope")


async def test_section_mode_calls_and_order():
    run = Run.create(FakeLLM(echo=True))
    r = await write_page(run, page, ctx_not_fits, "digest", "concise", [])
    steps = [s for s, _, _ in run.llm.calls]
    assert r.mode == "section" and steps.count("write.section") == len(page.outline) - 1 and steps[-1] == "write.purpose"
    assert [l for l in r.md.splitlines() if l.startswith("## ")] == ["## " + s.title for s in page.outline]


def test_assign_items():
    outline = OUTLINES[("architecture", "concise")]
    got = assign_items([(2, "contract.http.provides:GET /x", "| GET /x |"), (4, "OrderController.list", "list orders")],
                       outline)
    assert got["Endpoints"] == ["| GET /x |"] and got["Purpose and Scope"] == []


def test_repetition_ignores_citations():
    md = "\n\n".join(f"Paragraph {i} about a different thing number {i}.\nSources: [api/services/wiki/tasks.py:10-20]()"
                     for i in range(5))
    assert not is_repetitive(md)
    assert is_repetitive(("The same sentence repeats again and again in this output text. " * 4))


def test_repetition_nested_brackets_citation():
    md = "\n\n".join(f"Part {i} of the page covers routing number {i}.\n"
                     "Sources: [src/app/[owner]/[repo]/page.tsx:1-5]()" for i in range(5))
    assert not is_repetitive(md)


def test_unfinished():
    assert is_unfinished("## A\n\nThe text stops in the middle of", 3990, 4000)
    assert not is_unfinished("## A\n\nDone.", 3990, 4000) and not is_unfinished("## A\n\nno end", 100, 4000)


async def test_retry_on_repetition_then_ok():
    bad = "## Purpose and Scope\n\n" + "Loop loop loop loop loop loop loop loop loop loop loop. " * 5
    run = Run.create(FakeLLM({"write.page": [bad, "## Purpose and Scope\n\nFine.\n"]}))
    r = await write_page(run, page, ctx_fits, "d", "concise", [])
    assert r.md.endswith("Fine.\n") and "retried_repetition" in r.issues


async def test_retry_on_unfinished_then_ok():
    # concise limit is 4000 output tokens; a 4000-token answer that ends mid-line is unfinished.
    # Y4-1: it gets one continuation call (was: a whole retry, issue retried_unfinished).
    cut = "## Purpose and Scope\n\n" + " ".join(f"word{i}" for i in range(4000))
    run = Run.create(FakeLLM({"write.page": cut, "write.continue": " Done.\n"}))
    r = await write_page(run, page, ctx_fits, "d", "concise", [])
    assert r.md.endswith("Done.\n") and r.issues == ["continued"]


async def test_empty_output():
    r = await write_page(Run.create(FakeLLM({"write.page": ""})), page, ctx_fits, "d", "concise", [])
    assert r.md == "" and "empty_output" in r.issues


async def test_section_retry_on_repetition_is_recorded():
    bad = "## Components\n\n" + "Loop loop loop loop loop loop loop loop loop loop loop. " * 5
    seen = {"bad_sent": False}

    def components_once_bad(prompt: str) -> str:
        if '<section title="Components">' in prompt and not seen["bad_sent"]:
            seen["bad_sent"] = True
            return bad
        return ECHO["write.section"](prompt)

    run = Run.create(FakeLLM({"write.section": components_once_bad, "write.purpose": ECHO["write.purpose"]}))
    r = await write_page(run, page, ctx_not_fits, "d", "concise", [])
    assert r.mode == "section" and r.issues == ["retried_repetition"]
    assert "Loop loop" not in r.md and "## Components" in r.md


def test_strip_fence_and_dedupe():
    assert strip_fence("```markdown\n## A\n```") == "## A"
    m = "```mermaid\ngraph TD\n a-->b\n```"
    assert dedupe_mermaid(f"## A\n{m}\n## B\n{m}\n").count("graph TD") == 1


async def test_write_section_single_call():
    run = Run.create(FakeLLM(echo=True))
    sec = page.outline[1]
    md = await write_section(run, page, ctx_not_fits, "d", "concise", sec)
    assert [s for s, _, _ in run.llm.calls] == ["write.section"] and md.startswith("## " + sec.title)


def _big_world():
    lines: list[str] = []
    functions: dict[str, Function] = {}
    for k in range(12):
        start = len(lines) + 1
        lines.append(f"def f{k}(x):")
        lines += [f"    total_{k}_{i} = compute_value(x, {i})" for i in range(199)]
        fid = f"app/big.py::f{k}"
        functions[fid] = Function(id=fid, name=f"f{k}", qualified=f"f{k}", path="app/big.py",
                                  start=start, end=start + 199)
    text = "\n".join(lines)
    snap = {"app/big.py": SourceFile(path="app/big.py", text=text, lines=lines,
                                     sha256=hashlib.sha256(text.encode()).hexdigest(),
                                     kind="code", component="app", is_test=False)}
    u = Understanding(root="/repo", functions=functions,
                      files={"app/big.py": FileMeta(lines=len(lines), sha256="0" * 64, kind="code",
                                                    component="app", is_test=False)})
    return u, snap, list(functions)


async def test_g3_small_budget_prompt_cap():
    u, snap, syms = _big_world()
    big_page = _page("comprehensive", syms)
    big_page.files = ["app/big.py"]
    s = Settings().with_budget("writer", 10_000)
    run = Run.create(FakeLLM(echo=True), s)
    ctx = assemble(big_page, u, snap, s, fixed_tokens=tok(SYSTEM_PAGE))
    r = await write_page(run, big_page, ctx, "d", "comprehensive", [])
    assert r.mode == "section"
    assert max(rec.prompt_tokens for rec in run.meter.records) <= 10_000 + s.out("writer")   # B is input-only
