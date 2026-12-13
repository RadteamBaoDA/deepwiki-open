"""AC-202: tables are computed before writing, inserted by template, and checked by section."""
import pytest

from api.services.wiki.understanding.context import assemble
from api.services.wiki.understanding.fake import FakeLLM
from api.services.wiki.understanding.files import SourceFile
from api.services.wiki.understanding.frame import OutlineSection, Slot
from api.services.wiki.understanding.generated import function_table, insert
from api.services.wiki.understanding.llm import Run
from api.services.wiki.understanding.model import Edge, Fact, FileMeta, Function, Understanding
from api.services.wiki.understanding.page_checks import check_table_counts
from api.services.wiki.understanding.writer import prepare_tables, write_page


def world():
    lines = [f"def f{i}(): pass" for i in range(5)]
    snap = {"a.py": SourceFile("a.py", "\n".join(lines), lines, "0" * 64, "code", "app", False)}
    u = Understanding(root=".", files={"a.py": FileMeta(lines=5, sha256="0" * 64, kind="code",
                                                         component="app", is_test=False)})
    for i in range(5):
        fn = Function(id=f"a.py::f{i}", path="a.py", name=f"f{i}", qualified=f"f{i}", start=i + 1, end=i + 1)
        u.functions[fn.id] = fn
    outline = [OutlineSection("Purpose and Scope", "Why"), OutlineSection("Details", "How")]
    page = Slot("app", "component", "Components", "App", True, "app", "", outline, [], [], [], [],
                files=["a.py"], symbols=list(u.functions))
    return page, u, snap


@pytest.mark.asyncio
@pytest.mark.parametrize("section", [False, True])
async def test_ac202(section):
    page, u, snap = world()
    run = Run.create(FakeLLM(echo=True))
    ctx = assemble(page, u, snap, run.settings, fixed_tokens=0)
    if section:
        ctx.complete_1_3 = False
    prepare_tables(page, ctx, u, snap)
    result = await write_page(run, page, ctx, "", "concise", [])
    prompt = run.llm.calls[0][1]
    assert "function_table" in prompt and "only one lead-in sentence" in prompt
    assert "<!-- gen:function_table:1 -->" in result.md
    md = insert(result.md, ctx.tables, ctx.table_sections)
    table = ctx.tables["function_table:1"]
    assert table in md.split("## Details")[1] and len(table.splitlines()) == 7
    assert all(f"[a.py:{i}-{i}]()" in table for i in range(1, 6))
    claims = f"## Details\nFour functions handle requests. Five functions exist.\n\n{table}\n## Next\nFour functions exist."
    fixed, n = check_table_counts(claims, u, tables=ctx.tables)
    assert n == 1 and "handle requests" not in fixed and "Five functions" in fixed
    assert table in fixed and "Four functions exist." in fixed
    assert check_table_counts(claims, u) == (claims, 0)


def test_empty_and_scoped_tables():
    page, u, snap = world()
    page.symbols = []
    settings = Run.create(FakeLLM()).settings
    ctx = assemble(page, u, snap, settings, fixed_tokens=0)
    prepare_tables(page, ctx, u, snap)
    assert not ctx.tables and not ctx.covered_sections
    page.outline[1].uses = ("contract.http.provides", "rule.guard")
    route = Fact(kind="contract.http.provides", key="GET /", path="a.py", start=1, end=1,
                 attrs={"method": "get", "path": "/", "handler": "f0"})
    guard = Fact(kind="rule.guard", key="blocked", fn="a.py::f0", path="a.py", start=2, end=2,
                 attrs={"condition_text": "a || b", "outcome": "throw", "message": "Bad\nvalue"})
    u.facts = [route, guard, route.model_copy(update={"path": "b.py"})]
    page.facts = [route.id, guard.id]
    ctx = assemble(page, u, snap, settings, fixed_tokens=0)
    prepare_tables(page, ctx, u, snap)
    endpoints, guards = ctx.tables["endpoint_table:1"], ctx.tables["guard_table:1"]
    assert "rule.guard:blocked" in endpoints and "[a.py:1-1]()" in endpoints and "b.py" not in endpoints
    assert r"`a \|\| b` | raise | Bad value | [a.py:2-2]()" in guards
    assert "| route |" in function_table(["a.py::f0"], u, snap)
    claim = "Two endpoints exist.\n\n" + endpoints
    assert check_table_counts(claim, u, tables=ctx.tables)[1] == 1


def test_caller_counts():
    page, u, snap = world()
    u.edges = [Edge(src="a.py::f1", dst="a.py::f0", line=i, kind="call", conf="exact") for i in (2, 3)]
    assert "| helper | 1 |" in function_table(page.symbols, u, snap)
    assert function_table(page.symbols, u, snap) == function_table(page.symbols[::-1], u, snap)

    test = Function(id="test_a.py::test", name="test", qualified="test", path="test_a.py", start=1, end=1)
    u.functions[test.id] = test
    snap[test.path] = SourceFile(test.path, "f0()", ["f0()"], "0" * 64, "code", "app", True)
    u.edges = [Edge(src=test.id, dst="a.py::f0", line=1, kind="call", conf="exact")]
    assert "used only by tests" in function_table(page.symbols, u, snap)
    assert "used only by tests" not in function_table(page.symbols, u, snap, whole_repo=False)
