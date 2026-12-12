"""Fix wave R: diagram edges backed by the code (R1), identifiers in code spans exist (R2), no meta-text and
no cut section ends (R3). Pure code; the validation runs without a model call."""
import hashlib

import pytest

from api.services.wiki.understanding.files import SourceFile
from api.services.wiki.understanding.frame import OutlineSection, Slot
from api.services.wiki.understanding.generated import component_diagram
from api.services.wiki.understanding.model import Component, Edge, Function, Understanding
from api.services.wiki.understanding.page_checks import (
    DIAGRAM_REMOVED_NOTE,
    check_diagrams,
    check_identifiers,
    strip_meta,
)


def _sf(path, text, component):
    lines = text.split("\n")
    return SourceFile(path=path, text=text, lines=lines, sha256=hashlib.sha256(text.encode()).hexdigest(),
                      kind="code", component=component, is_test=False)


GOALS_TYPES = "src/modules/goals/types.ts"
TASKS_INDEX = "src/modules/tasks/index.ts"
MENU = "src/modules/account/menu.ts"
DETAIL = "src/modules/goals/detail.ts"
ROUTES = "core/auth/routes.py"
DEPS = "core/auth/dependencies.py"


def _world():
    """Web goals imports web tasks (an import); web account reaches web goals only through an inferred
    name-guess call; core/auth routes import require_account but not require_owner."""
    snap = {
        GOALS_TYPES: _sf(GOALS_TYPES, "import { Task } from '@/modules/tasks';\nexport type G = Task;\n",
                         "web/goals"),
        TASKS_INDEX: _sf(TASKS_INDEX, "export type Task = {};\n", "web/tasks"),
        MENU: _sf(MENU, "export function openMenu() { reset(); }\n", "web/account"),
        DETAIL: _sf(DETAIL, "export function reset() { return true; }\n", "web/goals"),
        ROUTES: _sf(ROUTES, "from core.auth.dependencies import require_account\n"
                            "def list_things():\n    return require_account()\n", "core/auth"),
        DEPS: _sf(DEPS, "def require_account():\n    return 1\n\ndef require_owner():\n    return 2\n",
                  "core/auth"),
    }
    functions = {
        f"{ROUTES}::list_things": Function(id=f"{ROUTES}::list_things", name="list_things",
                                           qualified="list_things", path=ROUTES, start=2, end=3),
        f"{DEPS}::require_account": Function(id=f"{DEPS}::require_account", name="require_account",
                                             qualified="require_account", path=DEPS, start=1, end=2),
        f"{DEPS}::require_owner": Function(id=f"{DEPS}::require_owner", name="require_owner",
                                           qualified="require_owner", path=DEPS, start=4, end=5),
        f"{MENU}::openMenu": Function(id=f"{MENU}::openMenu", name="openMenu", qualified="openMenu",
                                      path=MENU, start=1, end=1),
        f"{DETAIL}::reset": Function(id=f"{DETAIL}::reset", name="reset", qualified="reset", path=DETAIL,
                                     start=1, end=1),
    }
    comps = {k: Component(key=k, unit=k.split("/")[0], files=[p for p in snap if snap[p].component == k])
             for k in ("web/goals", "web/tasks", "web/account", "core/auth")}
    edges = [
        Edge(src=f"{MENU}::openMenu", dst=f"{DETAIL}::reset", line=1, kind="call", conf="inferred"),
        Edge(src=f"{ROUTES}::list_things", dst=f"{DEPS}::require_account", line=3, kind="call", conf="exact"),
    ]
    return Understanding(root="r", functions=functions, edges=edges, components=comps), snap


U, SNAP = _world()
PAGE_FILES = list(SNAP)


def test_r1_import_backs_edge_and_unbacked_edges_are_removed():
    md = ("## Architecture\n\n```mermaid\ngraph TD\n"
          "  c0[web/goals] -->|1| c1[web/tasks]\n"
          "  c1[web/tasks] -->|2| c0[web/goals]\n"
          "  c2[web/account] -->|4| c0[web/goals]\n"
          "```\n\nText.\n")
    out, n = check_diagrams(md, PAGE_FILES, U, SNAP)
    assert n == 2
    assert "c0[web/goals] -->|1| c1[web/tasks]" in out          # real import, drawn direction
    assert "c1[web/tasks] -->|2| c0[web/goals]" not in out      # the reverse is not imported
    assert "c2[web/account] -->|4| c0[web/goals]" not in out    # only an inferred call


def test_r1_file_to_function_needs_call_or_import_of_that_name():
    md = ("```mermaid\ngraph TD\n"
          f"  R[{ROUTES}] --> D1[require_account]\n"
          "  R --> D2[require_owner]\n"
          "```\n")
    out, n = check_diagrams(md, PAGE_FILES, U, SNAP)
    assert n == 1
    assert "D1[require_account]" in out and "D2[require_owner]" not in out


def test_r1_block_without_any_backed_edge_is_replaced_by_note():
    md = f"```mermaid\ngraph TD\n  R[{ROUTES}] --> D2[require_owner]\n```\n"
    out, n = check_diagrams(md, PAGE_FILES, U, SNAP)
    assert n == 1 and DIAGRAM_REMOVED_NOTE in out and "```mermaid" not in out


def test_r1_unknown_nodes_are_left_alone_and_no_u_is_a_no_op():
    md = "```mermaid\ngraph TD\n  PUB[public.py facades] --> AUTH[core/auth public.py]\n```\n"
    assert check_diagrams(md, PAGE_FILES, U, SNAP) == (md, 0)
    md2 = f"```mermaid\ngraph TD\n  R[{ROUTES}] --> D2[require_owner]\n```\n"
    assert check_diagrams(md2, PAGE_FILES, None, SNAP) == (md2, 0)


def test_r1_generated_component_diagram_has_the_web_import_edge():
    lines = component_diagram(U, SNAP).split("\n")
    names = {ln.split("[")[0].strip(): ln.split('"')[1] for ln in lines if '["' in ln and "subgraph" not in ln}
    goals = next(k for k, v in names.items() if v == "src/modules/goals")
    tasks = next(k for k, v in names.items() if v == "src/modules/tasks")
    account = next((k for k, v in names.items() if v == "src/modules/account"), None)
    assert any(ln.strip().startswith(f"{goals} -->") and ln.strip().endswith(tasks) for ln in lines)
    assert account is None or not any(ln.strip().startswith(f"{account} -->") for ln in lines)  # inferred only


def test_r2_invented_identifier_sentence_removed_known_kept():
    md = ("## Flows\n\nThe session check raises `auth_session_invalid` on a stale token. "
          "The guard is `require_account`.\n\n"
          "| Name | Note |\n|---|---|\n| `read_by_id` | looks up a row |\n| `require_account` | guard |\n\n"
          "- `account_deletion.recover_sweep` runs every thirty seconds.\n- `require_account` is used.\n")
    out, n = check_identifiers(md, U, SNAP)
    assert n == 3
    assert "auth_session_invalid" not in out and "The guard is `require_account`." in out
    assert "read_by_id" not in out and "`require_account` | guard" in out
    assert "recover_sweep" not in out and "- `require_account` is used." in out


def test_r2_dotted_name_needs_last_segment_and_one_other():
    md = "Dotted `dependencies.require_owner` is fine. Bad `dependencies.missing_thing` is not.\n"
    out, n = check_identifiers(md, U, SNAP)
    assert n == 1 and "dependencies.require_owner" in out and "missing_thing" not in out


def test_r2_paths_routes_and_fenced_code():
    md = ("Path `core/auth/routes.py` exists. Path `core/auth/gone.py` does not.\n"
          "Route `GET /api/v1/unknown/path` is missing. The flag `true` is set and `HTTP 401` is returned.\n\n"
          "```python\nx = `nope_name`\n```\n")
    out, n = check_identifiers(md, U, SNAP)
    assert "core/auth/routes.py" in out and "gone.py" not in out
    assert "unknown/path" not in out and "`true`" in out
    assert "nope_name" in out        # fenced code is not checked
    assert n == 2


def test_r2_spans_with_spaces_and_short_tokens_are_not_checked():
    md = "Run `npm run build` and `ab` now.\n"
    assert check_identifiers(md, U, SNAP) == (md, 0)


def test_r3_meta_line_and_meta_sentence_removed():
    md = ("Here is the page you asked for.\n\n"
          "The provided context does not name any environments. The sessions table stores one row per login.\n\n"
          "The call graph appears in the `component_diagram` already on this page, so it is not repeated here.\n")
    out, n = strip_meta(md)
    assert "Here is" not in out and "provided context" not in out and "already on this page" not in out
    assert "The sessions table stores one row per login." in out
    assert n == 3


def test_r3_cut_section_end_and_table_row_removed():
    md = ("## A\n\nFirst sentence. Second part of the list, with `useTaskSaveMutation`,\n\n"
          "## B\n\n| a | b |\n|---|---|\n| 1 | 2 |\n| 3 |\n")
    out, n = strip_meta(md)
    assert "Second part" not in out and "First sentence." in out
    assert "| 3 |" not in out and "| 1 | 2 |" in out
    assert n == 2


def test_r3_complete_lines_and_code_are_untouched():
    md = "## A\n\nA complete sentence ends here.\n\n```\nHere is code, I'll keep it\n```\n\nSources: [a.py:1-2]()\n"
    assert strip_meta(md) == (md, 0)


@pytest.mark.asyncio
async def test_validate_page_counts_the_new_removals():
    from api.services.wiki.understanding.context import CAPS, Context
    from api.services.wiki.understanding.fake import FakeLLM
    from api.services.wiki.understanding.llm import Run
    from api.services.wiki.understanding.validate import validate_page

    page = Slot(key="p", doc_type="overview", section="Overview", title="P", required=True, scope=None, unit="",
                outline=[OutlineSection("Purpose and Scope", "What this covers.")], cand_files=[], cand_symbols=[],
                facts=[], generated=[], files=[ROUTES, DEPS])
    ctx = Context(blocks={b: [] for b in CAPS}, allowed={f"{ROUTES}:1-3"}, source_hash="h", budget=1000,
                  used={b: 0 for b in CAPS}, complete_1_3=True, symbols_included=0, symbols_total=0, items=[])
    md = ("## Purpose and Scope\n\nHere is the page.\n\n"
          "The guard is `auth_session_invalid` on a stale token.\n"
          f"Sources: [{ROUTES}:1-3]()\n\n"
          f"```mermaid\ngraph TD\n  R[{ROUTES}] --> D2[require_owner]\n```\n")

    async def never(section):
        raise AssertionError("no repair expected")

    v = await validate_page(Run.create(FakeLLM(echo=True)), md, page, ctx, SNAP, {"p"}, depth="concise",
                            write_missing=never, u=U)
    assert v.meta_lines_removed == 1
    assert v.unknown_identifiers_removed == 1
    assert v.diagram_edges_removed == 1
    assert "auth_session_invalid" not in v.md and "Here is" not in v.md


def test_r2_adjacent_bad_sentences_are_both_removed_and_counted_once_each():
    md = "First `bad_one_x` is here. Second `bad_two_y` is here. Kept `require_account` stays.\n"
    out, n = check_identifiers(md, U, SNAP)
    assert n == 2 and "bad_one_x" not in out and "bad_two_y" not in out
    assert out == "Kept `require_account` stays.\n"


def test_r1_same_file_inferred_call_and_indirect_reach_back_an_edge():
    snap = {"src/x.py": _sf("src/x.py", "def a():\n    b()\ndef b():\n    c()\ndef c():\n    pass\n", "x")}
    fns = {f"src/x.py::{n}": Function(id=f"src/x.py::{n}", name=n, qualified=n, path="src/x.py", start=1, end=2)
           for n in "abc"}
    edges = [Edge(src="src/x.py::a", dst="src/x.py::b", line=2, kind="call", conf="inferred"),
             Edge(src="src/x.py::b", dst="src/x.py::c", line=4, kind="call", conf="inferred")]
    small = Understanding(root="r", functions=fns, edges=edges,
                          components={"x": Component(key="x", unit="src", files=["src/x.py"])})
    md = "```mermaid\ngraph TD\n  A[a] --> C[c]\n  C --> A\n```\n"
    out, n = check_diagrams(md, ["src/x.py"], small, snap)
    assert n == 1 and "A[a] --> C[c]" in out and "C --> A" not in out   # a reaches c through b; c does not reach a
