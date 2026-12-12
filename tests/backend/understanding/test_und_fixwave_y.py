"""Fix wave Y: prompt cap (Y1-Y4), dotted identifiers (Y5), declared-only events (Y6), duplicate sentences (Y7),
meta patterns (Y8). Pure code; the model is a stub."""
import asyncio
import hashlib
import json

from api.services.wiki.understanding.brief import build_skeleton
from api.services.wiki.understanding.context import CAPS, Context
from api.services.wiki.understanding.context import _row
from api.services.wiki.understanding.extract import build_extract_prompt
from api.services.wiki.understanding.fake import FakeLLM
from api.services.wiki.understanding.files import SourceFile
from api.services.wiki.understanding.frame import OUTLINES, Slot, build_frame
from api.services.wiki.understanding.llm import Run, Settings, tok
from api.services.wiki.understanding.model import Component, Fact, FileMeta, FileSummary, Function, Understanding
from api.services.wiki.understanding.page_checks import check_identifiers, drop_duplicate_sentences, strip_meta
from api.services.wiki.understanding.planner import pass_b
from api.services.wiki.understanding.writer import write_page


def _sf(path, text):
    return SourceFile(path=path, text=text, lines=text.split("\n"), sha256=hashlib.sha256(text.encode()).hexdigest(),
                      kind="code", component="c", is_test=False)


# ---- Y1-Y4 ----

def test_y1_b_is_capped_room_is_not_and_extract_limit_is_unchanged():
    s = Settings()
    assert s.B("writer") == s.B("planner") == s.B("summarizer") == 8000
    assert s.room("writer") == 21491 and Settings(prompt_max=100000).B("writer") == 21491
    f = _sf("a.py", "x = 1\n")
    for st in (s, Settings(prompt_max=100000)):    # the extraction chunk limit (and so the cache key) does not move
        assert min(st.B("summarizer") - tok(build_extract_prompt(f, 1, 0)), st.extract_max_out() // 2) == 3000


def _big_ctx() -> Context:
    body = " ".join(f"w{i}" for i in range(1500))     # ~3000 tokens a symbol body
    items = [(1, "repo", "Purpose: test repository")]
    items += [(4, f"Sym{i}", f'<source label="a/x{i}.py:1-9">\n{body}\n</source>') for i in range(6)]
    blocks = {b: [t for bb, _, t in items if bb == b] for b in CAPS}
    return Context(blocks=blocks, allowed=set(), source_hash="h", budget=100000, used={b: 0 for b in CAPS},
                   complete_1_3=True, symbols_included=6, symbols_total=6, items=items)


def test_y2_y3_every_write_prompt_is_within_b():
    page = Slot(key="architecture", doc_type="architecture", section="Architecture", title="Architecture",
                required=True, scope=None, unit="", outline=OUTLINES[("architecture", "concise")], cand_files=[],
                cand_symbols=[], facts=[], generated=["component_diagram"], purpose="How the system is divided",
                symbols=[])
    run = Run.create(FakeLLM(echo=True))
    r = asyncio.run(write_page(run, page, _big_ctx(), "digest", "concise", []))
    assert r.mode == "section"                         # the full prompt is over B: no page mode
    steps = {s for s, _, _ in run.llm.calls}
    assert {"write.section", "write.purpose"} <= steps and "write.page" not in steps
    assert all(tok(p) <= 8000 for _, p, _ in run.llm.calls)


def test_y4_plan_b_prompts_are_within_b():
    files, comps, fns, sums = {}, {}, {}, {}
    for k in range(6):
        key = f"c{k}"
        paths = [f"{key}/f{i}.py" for i in range(30)]
        for p in paths:
            files[p] = FileMeta(lines=10, sha256="0" * 64, kind="code", component=key, is_test=False)
            fn = Function(id=f"{p}::run", name="run", qualified="run", path=p, start=1, end=2)
            fns[fn.id] = fn
            sums[p] = FileSummary(path=p, purpose=" ".join(["handles"] * 60))
        comps[key] = Component(key=key, unit=key, files=paths, loc=300, fan_in=1, fact_count=0)
    u = Understanding(root="/r", files=files, components=comps, functions=fns, file_summaries=sums)
    pages = build_frame(u, "concise")
    run = Run.create(FakeLLM({"plan.B": "{}"}, echo=True))
    asyncio.run(pass_b(run, pages, u, run.settings))
    calls = [p for s, p, _ in run.llm.calls if s == "plan.B"]
    assert len(calls) >= 2 and all(tok(p) <= 8000 for p in calls)


# ---- Y5 dotted identifiers ----

U5 = Understanding(root="r")
SNAP5 = {
    "core/workspaces/admission.py": _sf("core/workspaces/admission.py", "def admit_scope():\n    pass\n"),
    "app/main.py": _sf("app/main.py", "x = request.app.state\ny = state.settings\nz = tasks.emit\nw = emit.task\n"
                                      "task_created = created\n"),
}


def test_y5_dotted_three_segments():
    md = ("Bad `tasks.emit.task.created` goes. Real `core.workspaces.admission.admit_scope` stays. "
          "Chain `request.app.state.settings` stays. File `admission.py` stays.\n")
    out, n = check_identifiers(md, U5, SNAP5)
    assert n == 1 and "tasks.emit.task.created" not in out
    assert "core.workspaces.admission.admit_scope" in out and "request.app.state.settings" in out
    assert "`admission.py`" in out


# ---- Y6 declared-only events ----

def _f(kind, key, fn=None, **attrs):
    return Fact(kind=kind, key=key, attrs=attrs, path="m/descriptor.py", start=3, end=3, fn=fn)


def test_y6_declared_only_producers():
    decl = _f("messaging.producer", "tasks.emit.task.created", topic="task.created")
    real = _f("messaging.producer", "tasks.emit.task.done", fn="m/x.py::go", topic="task.done")
    u = Understanding(root="r", facts=[decl, real])
    assert u.declared_only(decl) and not u.declared_only(real)
    assert "declared only; no emit call found" in _row(decl, True)
    assert "declared only" not in _row(real, False)
    names = [e.name for e in build_skeleton(u).external_systems]
    assert names == ["task.done"]


# ---- Y7 duplicate sentences ----

DUP = "The module keeps every task inside one workspace and never shares it."


def test_y7_duplicate_sentence_purpose_copy_goes():
    md = (f"## Purpose and Scope\n\nIntro line here. {DUP}\n\n## Components\n\n{DUP} More text follows.\n")
    out, n = drop_duplicate_sentences(md)
    assert n == 1 and out.count(DUP) == 1 and "Intro line here." in out
    assert out.index(DUP) > out.index("## Components")


def test_y7_body_duplicates_keep_first_and_short_sentences_stay():
    md = f"## A\n\n{DUP}\n\n## B\n\n{DUP}\n\nShort one here. Short one here.\n"
    out, n = drop_duplicate_sentences(md)
    assert n == 1 and out.count(DUP) == 1 and out.count("Short one here.") == 2


# ---- Y8 meta patterns ----

def test_y8_escaped_meta_removed_and_code_span_sentences_kept():
    meta = [
        "The root has no description in the provided material.",
        "The module emits no events in the provided text.",
        "The provided source does not show this module emitting anything.",
        "The text provided for the root has no description.",
        "This page does not describe the rest.",
        "It is covered in their own sections.",
        "The file declares no key symbols.",
        "No consumers are named in the context.",
    ]
    for s in meta:
        out, n = strip_meta(f"Real fact here.\n\n{s}\n")
        assert n >= 1 and s not in out and "Real fact here." in out, s
    keep = ["Two entries have no default in the context: `ERASURE_OWNER` and `X_KEY`.",
            "The only explicit switch in the context is `goals.enabled`.",
            "A user-provided text is stored as is.",
            "It runs in the context of a request."]
    for s in keep:
        assert strip_meta(f"{s}\n") == (f"{s}\n", 0), s
