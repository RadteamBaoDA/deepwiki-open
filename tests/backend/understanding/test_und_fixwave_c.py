"""Fix wave C: defects of the first real-model run, reproduced with (shortened) real answers."""
import hashlib

import pytest

from api.services.wiki.understanding import brief_naming as bn
from api.services.wiki.understanding.brief import build_skeleton
from api.services.wiki.understanding.context import CAPS, Context
from api.services.wiki.understanding.fake import FakeLLM
from api.services.wiki.understanding.files import SourceFile
from api.services.wiki.understanding.extract import SummaryOnly
from api.services.wiki.understanding.frame import OutlineSection, Slot
from api.services.wiki.understanding.llm import Run, Settings
from api.services.wiki.understanding.model import (
    Brief, Capability, ComponentSummary, Edge, Entry, Fact, FileMeta, Function, Label, RepoSummary,
    Understanding, Unknown)
from api.services.wiki.understanding.planner import PassA, PassB
from api.services.wiki.understanding.validate import dedupe_sections, parse_citations, sections
from api.services.wiki.understanding.writer import clean_page, clean_section, write_page, write_section

pytestmark = pytest.mark.asyncio

# ---- general rule: first answers of the real run (shortened) validate without a repair call -------------

REAL_FIRST = {
    "summarize.reduce": (SummaryOnly,
        '{"purpose":"Auth route module (1277 lines) providing CSRF handling.","key_symbols":["_new_csrf",'
        '"_set_csrf_cookie","login"],"side_effects":["Reads and writes Redis","Sets CSRF cookie"],'
        '"notes":"Only the first part is visible."}'),
    # cut by the output limit inside key_files: the part before the cut is the answer
    "rollup.component": (ComponentSummary,
        '{\n  "purpose": "Provides owner-scoped task management.",\n  "responsibilities": [\n    "Expose routes."'
        ',\n    "Register tools."\n  ],\n  "key_files": [\n    {\n      "path": "modules/tasks/public.py",\n'
        '      "role": "Facade."\n    },\n    {\n      "path": "modules/tasks/__init'),
    "rollup.repo": (RepoSummary,
        '```json\n{"purpose": "Repository providing a web app.", "domain": "Accounts.", "architecture_style": '
        '"Modular", "main_flows": [{"name": "Edit account", "components": ["apps/web/modules/account"]}], '
        '"notes": ["The README is empty.", "Entry counts are endpoint=17."]}\n```'),
    "plan.A": (PassA,
        '{"slots": [{"key": "overview", "title": "Overview", "purpose": "p", "importance": "required"}, '
        '{"key": "configuration", "importance": "optional", "merge_into": null}, '
        '{"key": "architecture", "importance": "critical"}], "topics": []}'),
    "plan.B": (PassB,
        '{"pages": [{"page_key": "overview", "files": ["core/auth/routes.py"], "related": ["architecture"]}]}'),
}


@pytest.mark.parametrize("step", sorted(REAL_FIRST))
async def test_real_first_answer_needs_no_repair(step):
    schema, answer = REAL_FIRST[step]
    fake = FakeLLM({step: answer})
    run = Run.create(fake)
    out = await run.call_json("prompt", schema, step=step)
    assert out is not None
    assert [s for s, _, _ in fake.calls] == [step]            # no `.repair` call


async def test_tolerant_shapes():
    run = Run.create(FakeLLM({}))
    s = await run.parse_json('{"purpose": "p", "key_symbols": "solo", "side_effects": "one"}', SummaryOnly,
                             step="summarize.reduce", repair=False)
    assert [k.name for k in s.key_symbols] == ["solo"] and s.side_effects == ["one"]
    s = await run.parse_json('{"key_symbols": [%s]}' % ",".join('"s%d"' % i for i in range(12)), SummaryOnly,
                             step="summarize.reduce", repair=False)
    assert len(s.key_symbols) == 8                                  # cut to the limit
    c = await run.parse_json('{"purpose": "p", "key_files": [%s], "depends_on": "b"}' % ",".join(
        '{"path": "f%d.py", "role": "r"}' % i for i in range(12)), ComponentSummary,
        step="rollup.component", repair=False)
    assert c.key == "" and len(c.key_files) == 10 and c.depends_on == ["b"]
    a = await run.parse_json('{"slots": [{"key": "a", "importance": "core"}, {"key": "b", "importance": "weird"}, '
                             '{"key": "c", "importance": "low"}]}', PassA, step="plan.A", repair=False)
    assert [x.importance for x in a.slots] == ["high", "medium", "low"]
    # a field with no default missing: still a repair
    assert await run.parse_json('{"slots": [{"title": "x"}]}', PassA, step="plan.A", repair=False) is None


async def test_json_prompts_end_with_skeleton():
    fake = FakeLLM({"rollup.repo": '{"purpose": "r"}',
                    "rollup.component": '{"purpose": "r"}'})
    from api.services.wiki.understanding.rollup import summarize_components, summarize_repo
    from api.services.wiki.understanding.model import Component, FileSummary
    u = Understanding(root=".", files={"a/x.py": FileMeta(lines=5, sha256="x", kind="code", component="a", is_test=False)},
                      components={"a": Component(key="a", unit="a", files=["a/x.py"])},
                      file_summaries={"a/x.py": FileSummary(path="a/x.py", purpose="P")})
    run = Run.create(fake)
    await summarize_components(run, u)
    await summarize_repo(run, u, "")
    for step, prompt, _ in fake.calls:
        assert "Answer with exactly this JSON shape:" in prompt.splitlines()[-1], step


# ---- RR3 / RR4 ------------------------------------------------------------------------------------

def _entries_u() -> Understanding:
    fns = {
        "web/goal.tsx:accept": Function(id="web/goal.tsx:accept", name="accept", qualified="GoalForm.acceptPlan",
                                       path="web/goal.tsx", start=1, end=5),
        "web/goal.tsx:refresh": Function(id="web/goal.tsx:refresh", name="refresh", qualified="refreshCurrentGoal",
                                        path="web/goal.tsx", start=6, end=9),
        "api/r.py:create": Function(id="api/r.py:create", name="create", qualified="create_goal",
                                    path="api/r.py", start=1, end=9),
        "api/j.py:sweep": Function(id="api/j.py:sweep", name="sweep", qualified="sweep_due",
                                   path="api/j.py", start=1, end=9),
        "api/c.py:on": Function(id="api/c.py:on", name="on", qualified="on_goal_event",
                                path="api/c.py", start=1, end=9),
    }
    facts = [
        Fact(kind="ui.action", key="GoalForm#accept", path="web/goal.tsx", start=1, end=1,
             attrs={"handler": "accept", "label_key": "goal.accept_plan"}),
        Fact(kind="ui.action", key="GoalForm#refresh", path="web/goal.tsx", start=6, end=6,
             attrs={"handler": "refresh"}),
        Fact(kind="ui.text", key="k", path="i18n/en.json", start=1, end=1,
             attrs={"key": "goal.accept_plan", "text": "Accept the plan", "lang": "en"}),
        Fact(kind="contract.http.provides", key="POST /api/v1/goals", path="api/r.py", start=1, end=1,
             attrs={"method": "POST", "path": "/api/v1/goals", "handler": "create"}),
        Fact(kind="job.scheduled", key="sweep", path="api/j.py", start=1, end=1,
             attrs={"schedule": "0 3 * * *", "handler": "sweep"}),
        Fact(kind="messaging.consumer", key="goal.events", path="api/c.py", start=1, end=1,
             attrs={"topic": "goal.events"}),
    ]
    mk = lambda i, kind, fact, h, screen=None: Entry(id=i, kind=kind, fact=fact, handler=h, screen=screen)
    entries = [
        mk("ui_action:GoalForm#accept", "ui_action", "ui.action:GoalForm#accept", "web/goal.tsx:accept", "GoalForm"),
        mk("ui_action:GoalForm#refresh", "ui_action", "ui.action:GoalForm#refresh", "web/goal.tsx:refresh", "GoalForm"),
        mk("endpoint:POST /api/v1/goals", "endpoint", "contract.http.provides:POST /api/v1/goals", "api/r.py:create"),
        mk("job:sweep", "job", "job.scheduled:sweep", "api/j.py:sweep"),
        mk("consumer:goal.events", "consumer", "messaging.consumer:goal.events", "api/c.py:on"),
    ]
    return Understanding(root=".", facts=facts, functions=fns, entries=entries)


def test_capability_items_carry_what_the_code_knows():
    u = _entries_u()
    cap = Capability(id="c", code="GOA", entries=[e.id for e in u.entries])
    lines = [t for _, t, _ in bn.capability_items(u, None, cap)]
    assert lines[0] == "ui_action Accept the plan (handler: goal form accept plan; screen: GoalForm)"
    assert lines[1] == "ui_action (handler: refresh current goal; screen: GoalForm)"
    assert lines[2] == "endpoint POST /api/v1/goals (handler: create goal)"
    assert lines[3] == "job schedule 0 3 * * * (handler: sweep due)"
    assert lines[4] == "consumer topic goal.events (handler: on goal event)"
    assert len(set(lines)) == len(lines)


def test_capability_items_identical_lines_once():
    u = _entries_u()
    u.entries.append(u.entries[1].model_copy(update={"id": "ui_action:dup"}))
    cap = Capability(id="c", code="GOA", entries=[e.id for e in u.entries])
    lines = [t for _, t, _ in bn.capability_items(u, None, cap)]
    assert len(lines) == len(set(lines)) == 5


def _excerpt_u():
    caller = Function(id="ui/a.ts:go", name="go", qualified="go", path="ui/a.ts", start=3, end=70)
    target = Function(id="svc/b.py:run", name="run", qualified="run", path="svc/b.py", start=1, end=5)
    files = {"ui/a.ts": FileMeta(lines=70, sha256="x", kind="code", component="ui", is_test=False),
             "svc/b.py": FileMeta(lines=5, sha256="x", kind="code", component="svc", is_test=False)}
    u = Understanding(root=".", functions={caller.id: caller, target.id: target}, files=files,
                      edges=[Edge(src=caller.id, dst=target.id, line=10, kind="call", conf="exact")])
    lines = ["// header", ""] + [f"  step{i}();" for i in range(3, 71)]
    snap = {"ui/a.ts": SourceFile(path="ui/a.ts", text="\n".join(lines), lines=lines, sha256="x", kind="code",
                                  component="ui", is_test=False)}
    return u, snap, lines


async def test_unknown_excerpt_is_the_enclosing_function_cut_to_40_lines():
    u, snap, lines = _excerpt_u()
    ex = bn._component_excerpts(u, snap, "svc")
    assert list(ex) == ["ui/a.ts:3-42"]
    assert ex["ui/a.ts:3-42"].splitlines() == lines[2:42]
    # the model answers from line 30; the quote is checked against the excerpt
    b = Brief(unknowns=[Unknown(id="unk-1", kind="component_purpose", subject="component:svc", question="What does svc do?",
                                impact=1, status="open")])
    answer = '{"answer": "It steps.", "quote": "step30();", "label": "ui/a.ts:3-42"}'
    fake = FakeLLM({"brief.question": answer})
    await bn.resolve_unknowns(Run.create(fake), u, snap, b)
    assert "step30();" in fake.calls[0][1] and b.unknowns[0].status == "resolved"


async def test_unknown_excerpts_shrink_to_the_budget():
    u, snap, _ = _excerpt_u()
    b = Brief(unknowns=[Unknown(id="unk-1", kind="component_purpose", subject="component:svc", question="q",
                                impact=1, status="open")])
    fake = FakeLLM({"brief.question": '{"answer": "not in the excerpts"}'})
    run = Run.create(fake, Settings().with_budget("summarizer", 120))
    await bn.resolve_unknowns(run, u, snap, b)
    from api.services.wiki.understanding.llm import tok
    assert tok(fake.calls[0][1]) <= 120


# ---- RR5: section / page assembly on real answers ------------------------------------------------

TITLES = ["Purpose and Scope", "Components", "Dependencies", "Endpoints", "Data and Persistence",
          "Cross-cutting Concerns"]


def test_section_answer_with_several_sections_keeps_the_requested_one():
    raw = ("## Purpose and Scope\n\nThe system is split.\n\n## Components\n\nThe components are A and B.\n"
           "Sources: [a.py:1-2]()\n")
    assert clean_section(raw, "Components", "Architecture", TITLES) == (
        "## Components\n\nThe components are A and B.\nSources: [a.py:1-2]()")


def test_section_answer_with_page_title_and_h1_outline_titles():
    raw = ("# Architecture\n\n## Purpose and Scope\n\nx\n\n## Components\n\ny\n\n## Dependencies\n\n"
           "Dependencies text.\n\n### Detail\n\nmore\n")
    out = clean_section(raw, "Dependencies", "Architecture", TITLES)
    assert out == "## Dependencies\n\nDependencies text.\n\n### Detail\n\nmore"
    raw1 = "# Purpose and Scope\n\nText one.\n\n# Components\n\nText two.\n"
    assert clean_section(raw1, "Components", "Architecture", TITLES) == "## Components\n\nText two."


def test_section_answer_without_requested_heading_is_unusable():
    # real shapes: asked "Data and Persistence", answered Purpose + Components; asked "Responsibilities"
    # and answered the page title and Purpose
    assert clean_section("# Purpose and Scope\n\na\n\n# Components\n\nb\n", "Data and Persistence",
                         "Architecture", TITLES) is None
    assert clean_section("# Core Auth Package\n\n## Purpose and Scope\n\nx\n", "Responsibilities",
                         "Core Auth Package", [*TITLES, "Responsibilities"]) is None
    assert clean_section("## Purpose and Scope\n", "Entry Points", "Key Flows", ["Entry Points"]) is None


def test_section_answer_without_heading_is_the_body():
    assert clean_section("Plain text body.\nSources: [a.py:1-2]()", "Endpoints", "Architecture", TITLES) == (
        "## Endpoints\n\nPlain text body.\nSources: [a.py:1-2]()")
    assert clean_section("# Architecture\n", "Endpoints", "Architecture", TITLES) is None


def test_section_answer_with_one_reworded_heading_is_kept():
    out = clean_section("## Điểm cuối\n\nNội dung.\n", "Endpoints", "Architecture", TITLES)
    assert out == "## Điểm cuối\n\nNội dung."


OVERVIEW = ("# Overview\n\n# Purpose and Scope\n\nWhat it is.\n\n# Repository Layout\n\nTree.\n\n"
            "# Main Flows\n\n```mermaid\ngraph TD\n  A-->B\n```\n\n# Where to Start\n\nRead x.\n")
OV_TITLES = ["Purpose and Scope", "Repository Layout", "Main Flows", "Where to Start"]


def test_page_answer_h1_headings_become_h2():
    out = clean_page(OVERVIEW, "Overview", OV_TITLES)
    assert [t for t, _ in sections(out) if t] == OV_TITLES and "# Overview" not in out
    assert "graph TD" in out
    # a page that already has H2 headings keeps its H1 non-title headings as they are
    out2 = clean_page("# Overview\n\n## Purpose and Scope\n\nx\n\n# Purpose and Scope\n\ny\n", "Overview", OV_TITLES)
    assert out2.count("# Purpose and Scope") == 2 and out2.count("## Purpose and Scope") == 1


def test_dedupe_sections_keeps_first_non_empty():
    md = ("## Purpose and Scope\n\n\n## Components\n\nA\n\n## Purpose and Scope\n\nReal purpose.\n\n"
          "## components\n\nSecond.\n")
    out = dedupe_sections(md)
    assert [t for t, _ in sections(out)] == ["Purpose and Scope", "Components"]
    assert "Real purpose." in out and "A\n" in out and "Second." not in out
    assert dedupe_sections("intro\n\n## A\n\nx\n") == "intro\n\n## A\n\nx\n"


def _slot(title="Architecture", outline=None):
    outline = outline or [OutlineSection(t, "p") for t in TITLES[:3]]
    return Slot(key="architecture", doc_type="architecture", section="Architecture", title=title, required=True,
                scope=None, unit="", outline=outline, cand_files=[], cand_symbols=[], facts=[], generated=[])


def _ctx(complete: bool) -> Context:
    items = [(1, "repo", "Purpose"), (4, "X.y", '<source label="api/x.py:1-3">\nx\n</source>')]
    return Context(blocks={b: [] for b in CAPS}, allowed=set(), source_hash="h", budget=1000,
                   used={b: 0 for b in CAPS}, complete_1_3=complete, symbols_included=10 if complete else 0,
                   symbols_total=10, items=items)


class Scripted:
    """Answers by section title; records max_tokens per call."""
    model_id = "scripted"

    def __init__(self, by_title, default=""):
        self.by_title, self.default, self.calls = by_title, default, []

    async def __call__(self, prompt, *, step, temperature=None, max_tokens=None):
        import re
        m = re.search(r'<section title="([^"]*)"', prompt)
        key = m.group(1) if m else "page"
        self.calls.append((step, key, max_tokens))
        ans = self.by_title.get(key, self.default)
        if isinstance(ans, list):
            ans = ans[min(sum(1 for c in self.calls if c[1] == key) - 1, len(ans) - 1)]
        return ans


async def test_section_mode_page_has_each_heading_once():
    by = {"Components": "# Architecture\n\n## Purpose and Scope\n\nx.\n\n## Components\n\nComponents text.\n",
          "Dependencies": "## Dependencies\n\nDeps text.\n",
          "Purpose and Scope": "# Purpose and Scope\n\nPurpose text.\n"}
    run = Run.create(Scripted(by))
    r = await write_page(run, _slot(), _ctx(False), "digest", "concise", [])
    heads = [l for l in r.md.splitlines() if l.startswith("#")]
    assert heads == ["## Purpose and Scope", "## Components", "## Dependencies"], heads
    assert r.issues == []


async def test_page_mode_h1_answer():
    slot = _slot("Overview", [OutlineSection(t, "p") for t in OV_TITLES])
    run = Run.create(Scripted({"page": OVERVIEW}))
    r = await write_page(run, slot, _ctx(True), "digest", "concise", [])
    assert r.mode == "page" and r.md.count("## Purpose and Scope") == 1 and "\n# " not in "\n" + r.md


# ---- RR7: empty or unusable section answer: one retry with the limit doubled --------------------------

async def test_empty_section_retried_with_doubled_limit_then_left_out():
    by = {"Components": ["", "## Components\n\nNow there is text.\n"], "Dependencies": ["", ""],
          "Purpose and Scope": "## Purpose and Scope\n\nPurpose.\n"}
    llm = Scripted(by)
    r = await write_page(Run.create(llm), _slot(), _ctx(False), "digest", "concise", [])
    comp = [mt for s, k, mt in llm.calls if k == "Components"]
    assert comp == [2000, 4000]
    assert "Now there is text." in r.md and "## Dependencies" not in r.md
    assert "empty_output" in r.issues and r.issues.count("empty_output") == 1
    dep = [mt for s, k, mt in llm.calls if k == "Dependencies"]
    assert dep == [2000, 4000]                       # one retry only; never above the writer limit (8000)


async def test_unusable_section_is_handled_like_empty():
    by = {"Components": "## Purpose and Scope\n\nonly the purpose\n", "Dependencies": "## Dependencies\n\nok.\n",
          "Purpose and Scope": "## Purpose and Scope\n\nPurpose.\n"}
    llm = Scripted(by)
    r = await write_page(Run.create(llm), _slot(), _ctx(False), "digest", "concise", [])
    assert [mt for s, k, mt in llm.calls if k == "Components"] == [2000, 4000]
    assert "unusable_output" in r.issues and "## Components" not in r.md


async def test_write_section_for_repair_is_cleaned():
    by = {"Components": "## Purpose and Scope\n\nx\n\n## Components\n\nOnly this.\n"}
    out = await write_section(Run.create(Scripted(by)), _slot(), _ctx(False), "d", "concise",
                              OutlineSection("Components", "p"))
    assert out == "## Components\n\nOnly this."


# ---- RR6 ------------------------------------------------------------------------------------------

def test_citation_with_route_group_path():
    md = ("Text.\n\nSources: [apps/web/src/app/(workspace)/tasks/page.tsx:3-5]()\n\n"
          "See [apps/web/src/app/(workspace)/tasks/page.tsx:7-8]() and "
          "[Sources: apps/web/src/app/(workspace)/goals/page.tsx:1-2, a.py:3]().\n")
    cites = parse_citations(md)
    got = sorted((c.path, c.a, c.b) for c in cites)
    assert got == [("a.py", 3, 3), ("apps/web/src/app/(workspace)/goals/page.tsx", 1, 2),
                   ("apps/web/src/app/(workspace)/tasks/page.tsx", 3, 5),
                   ("apps/web/src/app/(workspace)/tasks/page.tsx", 7, 8)]


# ---- RR8 ------------------------------------------------------------------------------------------

async def test_import_error_of_understanding_package_fails_the_task(monkeypatch):
    import sys

    from api.schemas.repo import TaskStatus
    from api.services.wiki import tasks

    class Req:
        engine = "v2"
        wiki_type = None

    class T:
        request = Req()
        repo_key = "o/r"
        status = TaskStatus.PENDING
        error = None

    monkeypatch.setitem(sys.modules, "api.services.wiki.understanding.run", None)    # import raises ImportError
    t = T()
    await tasks.generate_repo_wiki(t)
    assert t.status == TaskStatus.FAILED and t.error
