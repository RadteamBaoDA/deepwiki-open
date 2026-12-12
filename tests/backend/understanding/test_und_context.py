import hashlib

from api.services.wiki.understanding.context import (
    CAPS,
    assemble,
    cut_body,
    excerpt,
    render,
    trim_body,
)
from api.services.wiki.understanding.files import SourceFile
from api.services.wiki.understanding.frame import Slot
from api.services.wiki.understanding.llm import Settings
from api.services.wiki.understanding.model import (
    Brief,
    Edge,
    Fact,
    FileSummary,
    Function,
    GlossaryEntry,
    Interface,
    KeySymbol,
    MainFlow,
    RepoSummary,
    Understanding,
    ComponentSummary,
)


def _file(path: str, lines: list[str], component: str = "app") -> SourceFile:
    text = "\n".join(lines)
    return SourceFile(path=path, text=text, lines=lines, sha256=hashlib.sha256(text.encode()).hexdigest(),
                      kind="code", component=component, is_test=False)


def _world(n_facts: int = 0):
    """a/b.py: function `big` at 10-309 (300 lines). a/c.py: six functions of 150 lines each.
    a/d.py: `helper` calls a/c.py::f0 (one-hop caller). Page: component `app` with these files and symbols."""
    big_lines = ["# head"] * 9 + ["def big():"] + [f"    v_{i} = {i}" for i in range(299)]
    c_lines: list[str] = []
    functions: dict[str, Function] = {
        "a/b.py::big": Function(id="a/b.py::big", name="big", qualified="big", path="a/b.py", start=10, end=309),
    }
    for k in range(6):
        start = len(c_lines) + 1
        c_lines.append(f"def f{k}(x):")
        c_lines += [f"    total_{k}_{i} = compute_value(x, {i})" for i in range(149)]
        fid = f"a/c.py::f{k}"
        functions[fid] = Function(id=fid, name=f"f{k}", qualified=f"f{k}", path="a/c.py",
                                  start=start, end=start + 149)
    functions["a/d.py::helper"] = Function(id="a/d.py::helper", name="helper", qualified="helper",
                                           path="a/d.py", start=1, end=2)
    snap = {
        "a/b.py": _file("a/b.py", big_lines),
        "a/c.py": _file("a/c.py", c_lines),
        "a/d.py": _file("a/d.py", ["def helper(v):", "    return f0(v)"]),
    }
    facts = [Fact(kind="config.value", key="X", attrs={"name": "timeout", "value": "30"},
                  path="a/b.py", start=10, end=12)]
    facts += [Fact(kind="config.value", key=f"K{i:03d}", attrs={"name": f"n{i}", "value": f"v{i}"},
                   path="a/b.py", start=10, end=12) for i in range(n_facts)]
    symbols = ["a/b.py::big"] + [f"a/c.py::f{k}" for k in range(6)]
    page = Slot(key="component--app", doc_type="component", section="Components", title="app",
                required=False, scope="app", unit="app", outline=[], cand_files=[], cand_symbols=[],
                facts=[f.id for f in facts], generated=[], files=["a/b.py", "a/c.py"], symbols=symbols)
    u = Understanding(
        root=".",
        functions=functions,
        facts=facts,
        edges=[Edge(src="a/d.py::helper", dst="a/c.py::f0", line=2, kind="call", conf="exact")],
        repo_summary=RepoSummary(purpose="A demo shop", domain="retail", architecture_style="layered",
                                 main_flows=[MainFlow(name="checkout")]),
        file_summaries={
            "a/b.py": FileSummary(path="a/b.py", purpose="Big function", key_symbols=[KeySymbol(name="big")],
                                  sources=["a/b.py:1-9"]),
            "a/c.py": FileSummary(path="a/c.py", purpose="Six functions", key_symbols=[KeySymbol(name="f0")],
                                  sources=["a/c.py:1-150"]),
        },
        component_summaries={
            "app": ComponentSummary(key="app", purpose="Application code",
                                    interfaces=[Interface(name="big", kind="function", role="entry")],
                                    sources=["a/b.py:10-12"]),
        },
        brief=Brief(digest="Shop digest",
                    glossary=[GlossaryEntry(term="checkout", meaning="The buy flow", source="a/c.py:1-150",
                                            confidence="confirmed"),
                              GlossaryEntry(term="invoice", meaning="Not in this repo", source="x",
                                            confidence="unknown")]),
    )
    return page, u, snap


def test_caps_and_rollover():
    page, u, snap = _world()
    s = Settings().with_budget("writer", 10_000)
    ctx = assemble(page, u, snap, s, fixed_tokens=500)
    assert ctx.budget == 9_500
    for b in (1, 2, 3, 5, 6, 7):
        assert ctx.used[b] <= CAPS[b] * ctx.budget
    spare = sum(CAPS[b] * ctx.budget - ctx.used[b] for b in (1, 2, 3, 5, 6, 7))
    assert ctx.used[4] <= CAPS[4] * ctx.budget + spare
    assert ctx.used[4] > CAPS[4] * ctx.budget            # page with few facts → bodies use the spare


def test_overflow_row():
    page, u, snap = _world(n_facts=400)
    ctx = assemble(page, u, snap, Settings().with_budget("writer", 10_000), fixed_tokens=500)
    table = ctx.blocks[2]
    assert table[-1].startswith("+") and table[-1].endswith("more (generated table)")
    assert ctx.complete_1_3 is False
    assert ctx.used[2] <= CAPS[2] * ctx.budget


def test_body_cut_and_label():
    page, u, snap = _world()
    ctx = assemble(page, u, snap, Settings().with_budget("writer", 10_000), fixed_tokens=500)
    body = next(text for b, name, text in ctx.items if b == 4 and name == "a/b.py::big")
    assert "… 150 lines omitted …" in body and '<source label="a/b.py:10-309">' in body
    assert "a/b.py:10-309" in ctx.allowed


def test_determinism():
    page, u, snap = _world(n_facts=5)
    s = Settings().with_budget("writer", 10_000)
    a = assemble(page, u, snap, s, fixed_tokens=0)
    u2 = u.model_copy(update={"facts": list(reversed(u.facts)), "edges": list(reversed(u.edges))})
    b = assemble(page, u2, snap, s, fixed_tokens=0)
    assert a.blocks == b.blocks and a.allowed == b.allowed and a.source_hash == b.source_hash


def test_allowed_set():
    page, u, snap = _world()
    ctx = assemble(page, u, snap, Settings().with_budget("writer", 10_000), fixed_tokens=0)
    fact_label = "a/b.py:10-12"                 # evidence label of the page's config fact (block 2)
    summary_source = "a/c.py:1-150"            # source of the file summary of a/c.py (block 3)
    body_label = "a/c.py:1-150"                # real range of f0 (block 4); f0 is 1-150 in a/c.py
    assert fact_label in ctx.allowed and summary_source in ctx.allowed and body_label in ctx.allowed


def test_trim_body():
    assert trim_body(["// c", "import x;", "", "", "int a;", "", "", "int b;"]) == ["int a;", "", "int b;"]


def test_cut_body_keeps_line_text():
    lines = [f"line {i}" for i in range(200)]
    out = cut_body(lines, 1).split("\n")
    assert out[:120] == lines[:120] and out[-30:] == lines[-30:]
    assert out[120] == "… 50 lines omitted …"


def test_excerpt_format():
    assert excerpt("a/b.py:1-2", "x") == '<source label="a/b.py:1-2">\nx\n</source>'


def test_render_splits_shared_and_context():
    page, u, snap = _world()
    ctx = assemble(page, u, snap, Settings().with_budget("writer", 10_000), fixed_tokens=0)
    shared, context = render(ctx, digest="Shop digest")
    assert "A demo shop" in shared and "Shop digest" in shared and "The buy flow" in shared
    assert "| config.value:X |" in context and '<source label="a/c.py:' in context
