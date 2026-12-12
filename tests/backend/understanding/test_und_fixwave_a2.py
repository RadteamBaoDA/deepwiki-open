"""Fix wave A2: findings R1 .. R6 of the re-review of wave A."""
import json
import re

import pytest

from api.services.wiki.understanding.extract import _is_cut_off, extract_file
from api.services.wiki.understanding.fake import FakeLLM
from api.services.wiki.understanding.files import SourceFile, _kind, is_test_path
from api.services.wiki.understanding.llm import Run, Settings

pytestmark = pytest.mark.asyncio


def sf(path, text, is_test=None):
    lines = text.splitlines()
    return SourceFile(path, text, lines, "0" * 64, _kind(path), "c",
                      is_test_path(path) if is_test is None else is_test)


def _ranges(calls):
    return [tuple(map(int, re.search(r'lines="(\d+)-(\d+)"', p).groups())) for st, p, _ in calls if st == "extract"]


# ---- R1: a cut-off answer that ends in "}" is cut off (unbalanced brackets outside strings) ----

async def test_r1_cut_after_item_brace_is_split_not_repaired():
    text = "\n".join(f"line {i} with some filler text" for i in range(1, 61)) + "\n"

    def answer(prompt):
        m = re.search(r'lines="(\d+)-(\d+)"', prompt)
        if m is None:
            return "no JSON here"    # the repair call
        a, b = map(int, m.groups())
        if (a, b) == (1, 60):   # cut right after the first item's closing brace: ends in "}", outer array open
            return '{"purpose": "p", "functions": [{"name": "line", "qualified": "line1", "start": 1, "end": 1, "calls": []}'
        return json.dumps({"purpose": "p", "functions": [
            {"name": "line", "qualified": f"line{a}", "start": a, "end": a, "calls": []}], "facts": []})

    llm = FakeLLM({"extract": answer, "summarize.reduce": '{"purpose": "merged"}'})
    run = Run.create(llm, Settings(extract_out=6000))
    ex = await extract_file(run, sf("a.py", text))
    assert _ranges(llm.calls)[0] == (1, 60) and len(_ranges(llm.calls)) == 3
    assert [c for c in llm.calls if c[0] == "extract.repair"] == []
    assert not ex.summary.degraded and not ex.summary.partial     # the split recovered both halves
    assert {fn.qualified for fn in ex.functions} == {"line1", "line31"}


def test_r1_unbalanced_brackets_are_cut_off():
    assert _is_cut_off('{"functions": [{"name": "a"}', 10, 6000)            # open array after an item
    assert _is_cut_off('{"a": "x } still inside [', 10, 6000)                 # bracket in a string, object open
    assert not _is_cut_off('{"a": "} ]", "b": [1]}', 10, 6000)                # balanced, braces in string
    assert not _is_cut_off("{}", 10, 6000)


# ---- R2: a range with no result (transport error or invalid JSON) makes the file partial, never cached ----

async def test_r2_missing_chunks_make_file_partial_and_uncached(tmp_path):
    text = "\n".join(f"    value_{i} = compute(arg_{i})" for i in range(1, 801)) + "\n"

    def answer(prompt):
        m = re.search(r'lines="(\d+)-', prompt)
        if m is None:                                   # the repair call: still not JSON
            return "still not JSON}"
        a = int(m.group(1))
        if a == 1:
            return json.dumps({"purpose": "p", "functions": [], "facts": []})
        if a < 400:
            raise ConnectionError("down")
        return '{"purpose": "p" "functions": []}'       # balanced, invalid: missing comma
    llm = FakeLLM({"extract": answer})
    run = Run.create(llm, Settings(retries=0, cache_dir=str(tmp_path)))
    ex = await extract_file(run, sf("a.py", text))
    assert ex.summary.partial and not ex.summary.degraded
    assert ex.stats["chunked_files"] == 1 and ex.stats["extract_failed"] >= 1 and ex.stats["extract_empty"] >= 1
    assert list(tmp_path.rglob("*.json")) == []                     # the partial file is not cached


# ---- R3: a transport error on the repair call is handled like a failed extraction call ----

async def test_r3_repair_transport_error_does_not_fail_the_task():
    text = "\n".join(f"line {i} with some filler text" for i in range(1, 11)) + "\n"

    def answer(prompt):
        if 'lines="' not in prompt:                     # the repair call: the connection drops
            raise ConnectionError("down")
        return '{"purpose": "p" "functions": []}'       # balanced, invalid: missing comma
    llm = FakeLLM({"extract": answer})
    run = Run.create(llm, Settings(retries=0))
    ex = await extract_file(run, sf("a.py", text))      # must not raise
    assert ex.summary.degraded and ex.stats["extract_failed"] == 1


# ---- R4: 20 extraction calls in a row failing aborts the task, even after earlier successes ----

async def test_r4_outage_after_successes_aborts_the_task():
    from api.services.wiki.understanding.extract import extract_all
    snap = {f"m{i}.py": sf(f"m{i}.py", "\n".join(f"line {i} {j} filler" for j in range(1, 11)) + "\n")
            for i in range(40)}
    ok_answer = json.dumps({"purpose": "p", "functions": [], "facts": []})
    seen = {"n": 0}

    def answer(prompt):
        seen["n"] += 1
        if seen["n"] <= 3:                              # the model works for the first three calls, then drops
            return ok_answer
        raise ConnectionError("down")
    run = Run.create(FakeLLM({"extract": answer}), Settings(retries=0))
    with pytest.raises(RuntimeError, match="20 model calls in a row"):
        await extract_all(run, snap)


# ---- R5: translated headings: one extra H2 must not make every outline section missing ----

async def test_r5_extra_or_missing_translated_heading_is_not_a_full_miss():
    from api.services.wiki.understanding.frame import OutlineSection, Slot
    from api.services.wiki.understanding.validate import missing_sections
    pg = Slot(key="k", doc_type="other", section="s", title="t", required=False, scope=None, unit="",
              outline=[OutlineSection(t, "p") for t in ["Purpose and Scope", "Build, Run and Configuration", "Main Flows"]],
              cand_files=[], cand_symbols=[], facts=[], generated=[])
    extra = "## Mục đích\n\nx\n\n## Xây dựng và chạy\n\nx\n\n## Luồng chính\n\nx\n\n## Tóm tắt\n\nx\n"
    assert missing_sections(extra, pg, "vi") == []                    # one H2 too many: nothing is missing
    short = "## Mục đích\n\nx\n\n## Xây dựng và chạy\n\nx\n"
    assert missing_sections(short, pg, "vi") == ["Main Flows"]        # one H2 too few: only the last is missing


# ---- R6: single-segment component keys are distinctive-segment checks, not whole-word checks ----

async def test_r6_single_segment_component_keys_do_not_reject_plain_words():
    from fixture_llm import fixture_understanding
    from api.services.wiki.understanding.brief_naming import verify_sentence
    u, _, _ = await fixture_understanding()
    cap = u.brief.capabilities[0]
    comp = next(iter(u.components.values()))
    for key in ("api", "services", "components"):
        u.components[key] = comp.model_copy(update={"key": key})
    u.components["billing"] = comp.model_copy(update={"key": "billing"})
    refs = {"E1": "text"}
    for text in ("Orders are exposed through the API [E1].", "The services create orders [E1].",
                 "Screens are built from shared components [E1]."):
        assert verify_sentence(text, refs, u=u, cap=cap), text
    assert not verify_sentence("Billing runs here [E1].", refs, u=u, cap=cap)      # distinctive single segment
