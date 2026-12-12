import json

import pytest

from api.services.wiki.understanding.extract import (
    FACT_KINDS,
    extract_all,
    extract_file,
    ground,
    split_chunks,
)
from api.services.wiki.understanding.files import SourceFile, _kind, is_test_path
from api.services.wiki.understanding.fake import FakeLLM
from api.services.wiki.understanding.llm import Run, Settings

pytestmark = pytest.mark.asyncio

LINES = [f"line {i}" for i in range(1, 41)]
LINES[19] = "    if (order.getStatus() != OrderStatus.PENDING) {"


def sf(path, text, is_test=None):
    lines = text.splitlines()
    return SourceFile(path, text, lines, "0" * 64, _kind(path), "c",
                      is_test_path(path) if is_test is None else is_test)


def test_ground_window_and_tolerance():
    q = "if (order.getStatus() != OrderStatus.PENDING) {"
    assert ground(q, LINES, 20, 20) and ground(q, LINES, 23, 25)       # ±3
    assert not ground(q, LINES, 10, 12)                                # right text, wrong place
    assert ground("  if (order.getStatus()   !=\n OrderStatus.PENDING) {", LINES, 20, 20)
    assert ground("  20| if (order.getStatus() != OrderStatus.PENDING) {", LINES, 20, 20)


async def test_ground_short_quote_dropped():
    # 12-line file; quote "}" is too short; the second quote is long enough but not in the file.
    # ("line 3 x" has only 6 non-space characters, so it would count as short, not ungrounded.)
    text = "\n".join(f"line {i}" for i in range(1, 13)) + "\n"
    answer = json.dumps({"purpose": None, "functions": [], "facts": [
        {"kind": "rule.guard", "key": "short", "attrs": {}, "start": 3, "end": 3, "quote": "}"},
        {"kind": "rule.guard", "key": "absent", "attrs": {}, "start": 3, "end": 3,
         "quote": "line 3 is wrong here"},
    ]})
    run = Run.create(FakeLLM({"extract": answer}))
    ex = await extract_file(run, sf("a.py", text))
    assert ex.stats["facts_dropped_short_quote"] == 1 and ex.stats["facts_dropped_ungrounded"] == 1
    assert ex.facts == []


def test_split_chunks():
    lines = (["def a():"] + ["    x = 1"] * 30 + ["def b():"] + ["    y = 2"] * 30)
    words = lambda s: len(s.split())
    assert split_chunks(lines, 200, words) == [(1, 62)]
    assert split_chunks(lines, 100, words) == [(1, 31), (32, 62)]
    big = ["class C {"] + ["    z = 3;"] * 100 + ["}"]
    ch = split_chunks(big, 300, words)
    assert ch[0][0] == 1 and ch[1][0] == ch[0][1] - 19   # 20-line overlap
    assert all(words("\n".join(big[a-1:b])) <= 300 for a, b in ch)


async def test_small_and_test_files_make_no_call():
    run = Run.create(FakeLLM())                     # any call would raise KeyError
    ex = await extract_file(run, sf("a.py", "x = 1\n\n\nx = 2\n"))   # 2 non-blank lines
    assert ex.summary.purpose is None and ex.stats["code_summaries"] == 1
    assert await extract_all(run, {"tests/test_a.py": sf("tests/test_a.py", "x\n" * 20)}) == []


async def test_extract_keeps_valid_and_drops_invalid():
    # 12-line file: function ok (2-4); function out of range (start 30); function "ghost" whose name is not
    # on its lines; fact kind "foo.bar"; one grounded fact inside ok; call on line 9 for function 2-4.
    text = "\n".join([
        "class C:",
        "    def ok(self):",
        "        if order.getStatus() != OrderStatus.PENDING:",
        "            return 1",
        "",
        "    def other(self):",
        "        pass",
        "", "", "", "", "",
    ]) + "\n"
    answer = json.dumps({
        "purpose": "Checks orders.", "key_symbols": [{"name": "ok", "role": "check"}],
        "side_effects": [], "notes": "",
        "functions": [
            {"name": "ok", "qualified": "C.ok", "start": 2, "end": 4,
             "calls": [{"name": "helper", "line": 9}]},
            {"name": "far", "qualified": "far", "start": 30, "end": 31, "calls": []},
            {"name": "ghost", "qualified": "C.ghost", "start": 6, "end": 7, "calls": []},
        ],
        "facts": [
            {"kind": "foo.bar", "key": "k", "attrs": {}, "start": 3, "end": 3,
             "quote": "if order.getStatus() != OrderStatus.PENDING:"},
            {"kind": "rule.guard", "key": "pending", "attrs": {"outcome": "throw"}, "start": 3, "end": 3,
             "quote": "if order.getStatus() != OrderStatus.PENDING:"},
        ],
    })
    run = Run.create(FakeLLM({"extract": answer}))
    ex = await extract_file(run, sf("a.py", text))
    assert [f.qualified for f in ex.functions] == ["C.ok"]
    assert ex.functions[0].calls == []                       # call line outside the range dropped
    assert [f.kind for f in ex.facts] == ["rule.guard"] and ex.stats["facts_dropped_kind"] == 1
    assert ex.summary.sources == ["a.py:1-12", "a.py:2-4"]   # key symbol "ok" found


async def test_extract_degraded_on_bad_json():
    run = Run.create(FakeLLM({"extract": "sorry, no", "extract.repair": "still no"}))
    ex = await extract_file(run, sf("a.py", "x = 1\n" * 12))
    assert ex.summary.degraded and ex.functions == [] and ex.stats["extract_degraded"] == 1


async def test_chunked_file_reduce():
    # 300-line file with an extraction limit of 600 source tokens: several chunks, one reduce call.
    fake = FakeLLM(echo=True)
    run = Run.create(fake, Settings(extract_out=1200))      # positive limit: 600 source tokens
    ex = await extract_file(run, sf("a.py", "\n".join(f"x{i} = {i}" for i in range(300)) + "\n"))
    steps = [s for s, _, _ in fake.calls]
    assert steps.count("extract") >= 2 and steps.count("summarize.reduce") == 1 and ex.summary.chunks >= 2


async def test_max_chunks_partial():
    # 2000-line file with an extraction limit of 200 source tokens: more chunks than max_chunks (8).
    fake = FakeLLM(echo=True)
    run = Run.create(fake, Settings(extract_out=400))       # positive limit: 200 source tokens
    ex = await extract_file(run, sf("a.py", "\n".join(f"x{i} = {i}" for i in range(2000)) + "\n"))
    steps = [s for s, _, _ in fake.calls]
    assert steps.count("extract") == 8 and ex.summary.partial


def test_fact_kinds_cover_spec():
    assert "rule.guard" in FACT_KINDS and "contract.http.provides" in FACT_KINDS


# ---- fix wave A: C1 (output budget, split, salvage), M5, cache ----
import dataclasses

from api.services.wiki.understanding.extract import salvage_truncated

BIG = "\n".join(f"line {i} with some filler text" for i in range(1, 101)) + "\n"


def _fn(i):
    return {"name": f"f{i}", "qualified": f"f{i}", "start": i, "end": i, "calls": []}


def _ranges(calls):
    import re
    return [tuple(map(int, re.search(r'lines="(\d+)-(\d+)"', p).groups())) for st, p, _ in calls if st == "extract"]


async def test_cut_off_answer_splits_and_keeps_both_halves():
    def answer(prompt):
        import re
        a, b = map(int, re.search(r'lines="(\d+)-(\d+)"', prompt).groups())
        fns = [{"name": "line", "qualified": f"line{i}", "start": i, "end": i, "calls": []}
               for i in range(a, b + 1, 10)]
        if (a, b) == (1, 100):                          # answer larger than the cap: cut off mid-array
            return '{"purpose": null, "functions": [{"name": "line1", "qual'
        return json.dumps({"purpose": "p", "functions": fns, "facts": []})
    llm = FakeLLM({"extract": answer, "summarize.reduce": '{"purpose": "merged"}'})
    run = Run.create(llm, Settings(extract_out=6000))
    ex = await extract_file(run, sf("a.py", BIG))
    rs = _ranges(llm.calls)
    assert rs[0] == (1, 100) and len(rs) == 3 and rs[1][0] == 1 and rs[2][1] == 100 and rs[1][1] + 1 == rs[2][0]
    assert {fn.qualified for fn in ex.functions} == {f"line{i}" for i in range(1, 101, 10)}
    assert not ex.summary.degraded and ex.summary.purpose == "merged"
    assert [c for c in llm.calls if c[0] == "extract.repair"] == []     # no repair for a cut-off answer


async def test_cut_off_short_range_is_salvaged_partial():
    text = "\n".join(f"line {i} with some filler text" for i in range(1, 31)) + "\n"
    cut = ('{"purpose": "p", "functions": [' + json.dumps(_fn(2)) + "," + json.dumps(_fn(3)) + ', {"name": "f4", "st')
    llm = FakeLLM({"extract": cut})
    run = Run.create(llm, Settings())
    ex = await extract_file(run, sf("a.py", text))
    assert ex.summary.partial and not ex.summary.degraded and ex.stats["extract_truncated"] == 1
    assert ex.facts == []
    assert len(llm.calls) == 1                                           # no repair call


def test_salvage_truncated_keeps_complete_items():
    ex = salvage_truncated('```json\n{"functions": [{"name":"a","start":1,"end":2},{"name":"b","sta')
    assert [x.name for x in ex.functions] == ["a"]
    assert salvage_truncated("garbage") is None


async def test_chunking_uses_positive_limit():
    text = "\n".join(f"    value_{i} = compute(arg_{i})" for i in range(1, 801)) + "\n"
    llm = FakeLLM({"extract": '{"purpose": "p"}', "summarize.reduce": '{"purpose": "m"}'})
    run = Run.create(llm, Settings())                   # limit = 3000 tokens of source per call
    ex = await extract_file(run, sf("a.py", text))
    n = len(_ranges(llm.calls))
    assert 2 <= n <= 8 and ex.stats["chunked_files"] == 1


async def test_extraction_cache(tmp_path):
    text = "\n".join(["class C:", "    def ok(self):", "        return 1"] + [f"# line {i}" for i in range(9)]) + "\n"
    ans = json.dumps({"purpose": "p", "functions": [{"name": "ok", "qualified": "C.ok", "start": 2, "end": 3}],
                      "facts": []})
    st = Settings(cache_dir=str(tmp_path))
    llm = FakeLLM({"extract": ans})
    a = await extract_file(Run.create(llm, st), sf("a.py", text))
    assert len(llm.calls) == 1 and a.functions
    b = await extract_file(Run.create(llm, st), sf("a.py", text))
    assert len(llm.calls) == 1 and b.stats["extract_cache_hits"] == 1
    assert (a.summary, a.functions, a.facts) == (b.summary, b.functions, b.facts)
    changed = dataclasses.replace(sf("a.py", text + "# changed" + chr(10)), sha256="1" * 64)
    await extract_file(Run.create(llm, st), changed)                               # file text changed
    assert len(llm.calls) == 2
    other = FakeLLM({"extract": ans}); other.model_id = "other"
    await extract_file(Run.create(other, st), sf("a.py", text))                    # model id changed
    assert len(other.calls) == 1


async def test_extraction_cache_skips_degraded_and_survives_corrupt(tmp_path):
    text = "\n".join(f"line {i} with some filler text" for i in range(1, 13)) + "\n"
    st = Settings(cache_dir=str(tmp_path))
    bad = FakeLLM({"extract": "not json at all }"})
    ex = await extract_file(Run.create(bad, st), sf("a.py", text))
    assert ex.summary.degraded and not list(tmp_path.rglob("*.json"))
    good = FakeLLM({"extract": '{"purpose": "p"}'})
    await extract_file(Run.create(good, st), sf("a.py", text))
    files = list(tmp_path.rglob("*.json"))
    assert len(files) == 1
    files[0].write_text("{corrupt", encoding="utf-8")
    again = FakeLLM({"extract": '{"purpose": "q"}'})
    ex = await extract_file(Run.create(again, st), sf("a.py", text))
    assert len(again.calls) == 1 and ex.summary.purpose == "q"


async def test_failed_call_degrades_file_and_five_failures_abort():
    def boom(prompt):
        raise ConnectionError("down")
    text = "\n".join(f"line {i} with some filler text" for i in range(1, 13)) + "\n"
    run = Run.create(FakeLLM({"extract": boom}), Settings(retries=0))
    ex = await extract_file(run, sf("a.py", text))
    assert ex.summary.degraded and ex.stats["extract_failed"] == 1
    snap = {f"f{i}.py": sf(f"f{i}.py", text) for i in range(6)}
    with pytest.raises(RuntimeError):
        await extract_all(Run.create(FakeLLM({"extract": boom}), Settings(retries=0)), snap)
    mixed = {"ok.py": sf("ok.py", text), "bad.py": sf("bad.py", text)}
    llm = FakeLLM({"extract": lambda p: (_ for _ in ()).throw(ConnectionError()) if "bad.py" in p else '{"purpose": "p"}'})
    outs = await extract_all(Run.create(llm, Settings(retries=0)), mixed)
    assert {o.path: o.summary.degraded for o in outs} == {"ok.py": False, "bad.py": True}
