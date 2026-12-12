import pytest
from api.services.wiki.understanding.fake import FakeLLM
from api.services.wiki.understanding.llm import Run, Settings
from api.services.wiki.understanding.model import (
    Component,
    ComponentSummary,
    FileMeta,
    FileSummary,
    KeySymbol,
    Understanding,
)
from api.services.wiki.understanding.rollup import reduce, summarize_components, summarize_repo

pytestmark = pytest.mark.asyncio


def _u() -> Understanding:
    # component "a" (a/x.py, a/y.py) and "b" (b/z.py); every file has a summary
    paths = {"a/x.py": "a", "a/y.py": "a", "b/z.py": "b"}
    files = {p: FileMeta(lines=5, sha256="x", kind="code", component=c, is_test=False) for p, c in paths.items()}
    comps = {
        "a": Component(key="a", unit="a", files=["a/x.py", "a/y.py"]),
        "b": Component(key="b", unit="b", files=["b/z.py"]),
    }
    fs = {p: FileSummary(path=p, purpose=f"P {p}", key_symbols=[KeySymbol(name="f")], sources=[f"{p}:1-2"])
          for p in paths}
    return Understanding(root=".", files=files, components=comps, file_summaries=fs)


async def test_reduce_single_call_when_fits():
    run = Run.create(FakeLLM({"rollup.component": '{"key": "c", "purpose": "P"}'}))
    out = await reduce(run, "head", ["a", "b"], ComponentSummary, step="rollup.component")
    assert out.purpose == "P" and len(run.meter.records) == 1


async def test_reduce_splits_and_merges():
    s = Settings().with_budget("summarizer", 300)
    answers = iter([f'{{"key": "c", "purpose": "P{i}", "responsibilities": ["r{i}"]}}' for i in range(100)])
    run = Run.create(FakeLLM({"rollup.component": lambda p: next(answers)}), s)
    items = [("word " * 60).strip() for _ in range(10)]      # ~60 tokens each
    out = await reduce(run, "head", items, ComponentSummary, step="rollup.component")
    assert len(run.meter.records) > 1 and out.purpose.startswith("P")


async def test_reduce_stops_at_level_4():
    s = Settings().with_budget("summarizer", 300)
    run = Run.create(FakeLLM({"rollup.component": '{"key": "c", "purpose": "' + "x " * 200 + '", "responsibilities": ["r"]}'}), s)
    out = await reduce(run, "h", ["y " * 200] * 3, ComponentSummary, step="rollup.component")
    assert out is not None and out.responsibilities == ["r"]   # merged by code, no infinite recursion


async def test_component_summary_drops_unknown_entries():
    u = _u()
    answer = ('{"key": "a", "purpose": "P", "key_files": [{"path": "a/x.py", "role": "main"}, '
              '{"path": "zzz.py", "role": "x"}], "depends_on": ["b", "nope"]}')
    run = Run.create(FakeLLM({"rollup.component": answer}))
    out = await summarize_components(run, u)
    cs = out["a"]
    assert [k.path for k in cs.key_files] == ["a/x.py"] and cs.depends_on == ["b"] and len(cs.sources) <= 20


async def test_component_summary_degraded():
    run = Run.create(FakeLLM({"rollup.component": "bad", "rollup.component.repair": "bad"}))
    out = await summarize_components(run, _u())
    assert out["a"].degraded


async def test_repo_summary_readme_toggle():
    u = _u()
    fake = FakeLLM({"rollup.repo": '{"purpose": "R", "main_flows": [{"name": "f", "components": ["a", "zz"]}]}'})
    run = Run.create(fake)
    rs = await summarize_repo(run, u, "# Title\nREADME BODY")
    assert rs.main_flows[0].components == ["a"] and "README BODY" in fake.calls[-1][1]
    await summarize_repo(run, u, "")
    assert "README BODY" not in fake.calls[-1][1]
