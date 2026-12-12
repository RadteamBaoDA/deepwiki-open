"""Fix wave Y3: sub-paths in code spans (item 1), clause-level meta removal (item 2), cut-off tails logged exactly
(item 3), text before the removing checks kept for the audit (item 4), dotted config keys owned by the file
cited in the same row (item 5). Pure code except item 4, which runs validate_page with the echo fake."""
import hashlib

import pytest

from api.services.wiki.understanding.context import CAPS, Context
from api.services.wiki.understanding.fake import FakeLLM
from api.services.wiki.understanding.files import SourceFile
from api.services.wiki.understanding.frame import OutlineSection, Slot
from api.services.wiki.understanding.llm import Run
from api.services.wiki.understanding.model import Understanding
from api.services.wiki.understanding.page_checks import check_identifiers, strip_meta
from api.services.wiki.understanding.validate import validate_page


def _sf(path, text, component="c"):
    lines = text.split("\n")
    return SourceFile(path=path, text=text, lines=lines, sha256=hashlib.sha256(text.encode()).hexdigest(),
                      kind="code", component=component, is_test=False)


U = Understanding(root="r")


# ---- item 1: a code span that is a sub-path of a repository path ----

WEB = "apps/web/src/modules/account/a.tsx"


def test_path_span_that_is_a_middle_subpath_is_kept():
    # `src/modules/` is not at the start of any path, but its segments are contiguous inside apps/web/src/modules/
    snap = {WEB: _sf(WEB, "export function fetchTasks() {}\n")}
    md = "Lead line.\n- `apps/web/` holds the frontend. Its `src/modules/` folder contains `fetchTasks`.\n"
    out, n = check_identifiers(md, U, snap)
    assert n == 0 and out == md


def test_path_span_that_is_not_a_subpath_is_removed():
    snap = {WEB: _sf(WEB, "export function fetchTasks() {}\n")}
    md = "Kept one. The folder `apps/web/modules/tasks` holds tasks. Kept two.\n"
    out, n = check_identifiers(md, U, snap)
    assert n == 1 and out == "Kept one. Kept two.\n"


def test_path_span_matches_whole_segments_only():
    # `src/mod` is a part of the segment `modules`, not a sub-path made of whole segments
    snap = {WEB: _sf(WEB, "export function fetchTasks() {}\n")}
    md = "Kept one. The folder `src/mod` holds tasks. Kept two.\n"
    out, n = check_identifiers(md, U, snap)
    assert n == 1 and "src/mod" not in out


# ---- item 2: clause-level meta removal ----

def test_meta_clause_is_removed_and_the_other_clause_is_kept():
    md = "The title is required at the UI layer only; the context does not show a server-side check.\n"
    log = []
    out, n = strip_meta(md, log)
    assert out == "The title is required at the UI layer only.\n" and n == 1
    assert [e["text"] for e in log] == ["the context does not show a server-side check."]


def test_meta_clause_after_a_comma_but_is_removed_and_kept_clause_keeps_its_citation_text():
    md = ("The `multi_workspace_enabled` flag is referenced in `modules/goals/tools.py`, but its value and "
          "default are not in the context.\n")
    out, _ = strip_meta(md)
    assert out == "The `multi_workspace_enabled` flag is referenced in `modules/goals/tools.py`.\n"


def test_kept_clause_after_removed_meta_clause_is_capitalised():
    out, _ = strip_meta("The context does not list retries, but the code retries three times.\n")
    assert out == "The code retries three times.\n"


def test_bold_label_stays_with_the_kept_text():
    md = "**Configuration.** The context does not list values, but key settings include `CSRF_MAX_AGE_SECONDS` (600).\n"
    out, _ = strip_meta(md)
    assert out == "**Configuration.** Key settings include `CSRF_MAX_AGE_SECONDS` (600).\n"


def test_clause_split_never_happens_inside_a_code_span_or_parentheses():
    md = "Reads `x, but y` only; the context does not show it.\nTakes (a, so b) input, but the context does not say more.\n"
    out, _ = strip_meta(md)
    assert out == "Reads `x, but y` only.\nTakes (a, so b) input.\n"


def test_sentence_whose_clauses_are_all_meta_is_removed_whole():
    md = "Kept line here.\n\nThe context does not show retries; the provided context lists nothing.\n\nTail sentence.\n"
    out, _ = strip_meta(md)
    assert "retries" not in out and "Kept line here." in out and "Tail sentence." in out


# ---- item 3: cut-off tails are removed whole and the log shows exactly that ----

def test_cut_off_tail_with_code_span_is_removed_and_logged_exactly():
    md = ("## Flows\n\nFirst kept sentence. Before reconciliation, the goals are locked by reading them with "
          "`session.scal")
    log = []
    out, _ = strip_meta(md, log)
    assert out == "## Flows\n\nFirst kept sentence."
    assert [e["text"] for e in log] == [
        "Before reconciliation, the goals are locked by reading them with `session.scal"]


def test_cut_off_bold_label_line_is_removed_and_logged_exactly():
    md = "## Flows\n\nPrior kept. **UI actions.** The account delet"
    log = []
    out, _ = strip_meta(md, log)
    assert out == "## Flows\n\nPrior kept."
    assert [e["text"] for e in log] == ["**UI actions.** The account delet"]


# ---- item 4: text before the removing checks ----

@pytest.mark.asyncio
async def never(section):
    raise AssertionError("write_missing must not be called")


@pytest.mark.asyncio
async def test_validation_keeps_the_text_before_the_removing_checks():
    lines = [f"line {i}" for i in range(1, 21)]
    text = "\n".join(lines)
    snap = {"a.py": _sf("a.py", text)}
    page = Slot(key="p", doc_type="overview", section="Overview", title="P", required=True, scope=None, unit="",
                outline=[OutlineSection("Purpose and Scope", "What this covers.")], cand_files=[], cand_symbols=[],
                facts=[], generated=[])
    ctx = Context(blocks={b: [] for b in CAPS}, allowed={"a.py:1-5"}, source_hash="h", budget=1000,
                  used={b: 0 for b in CAPS}, complete_1_3=True, symbols_included=0, symbols_total=0, items=[])
    md = "## Purpose and Scope\n\nGood sentence.\nSources: [a.py:1-3]()\n\nThe context does not list more.\n"
    v = await validate_page(Run.create(FakeLLM(echo=True)), md, page, ctx, snap, {"p"}, depth="concise",
                            write_missing=never)
    assert v.pre_check_md == md
    assert "The context does not list more." not in v.md


# ---- item 5: dotted config keys owned by the file cited in the same row ----

DESC = "modules/goals/descriptor.py"
DESC_TASKS = "modules/tasks/descriptor.py"
SNAP5 = {
    DESC: _sf(DESC, '@dataclass\nclass GoalsDescriptor:\n    id: str = "goals"\n    enabled: bool = True\n'
                    '    erasure_order: int = 60\n'),
    DESC_TASKS: _sf(DESC_TASKS, 'class TasksDescriptor:\n    version: str = "1.0.0"\n'),
}


def test_config_key_declared_in_the_file_cited_in_its_row_is_kept():
    md = ("| Key | Value | Source |\n|---|---|---|\n"
          "| `goals.enabled` | `True` | `modules/goals/descriptor.py` |\n"
          "| `goals.erasure_order` | `60` | `modules/goals/descriptor.py` |\n"
          "| `tasks.version` | `1.0.0` | `modules/tasks/descriptor.py` |\n")
    out, n = check_identifiers(md, U, SNAP5)
    assert n == 0 and out == md


def test_config_key_without_a_cited_file_or_missing_field_is_removed():
    md = ("| Key | Value | Source |\n|---|---|---|\n"
          "| `goals.accepted_proposals` | max | 1000 |\n"
          "| `goals.erasure_order` | `60` | `modules/tasks/descriptor.py` |\n"
          "| `goals.tiers` | `2` | `modules/goals/descriptor.py` |\n")
    out, n = check_identifiers(md, U, SNAP5)
    assert n == 3 and "accepted_proposals" not in out and "erasure_order" not in out and "tiers" not in out


def test_elliptical_but_not_after_a_meta_clause_is_meta():
    # replayed slice5 entry: the kept fragment "not any local store or cache." would be a broken sentence
    out, _ = strip_meta("The provided context shows the calls but not any local store or cache.\n")
    assert "store" not in out


def test_listing_in_the_outline_is_meta_and_the_sentence_goes_whole():
    md = ("Build and deployment, and environments, are listed in the outline but the provided context does not "
          "describe them.\n")
    out, _ = strip_meta(md)
    assert "outline" not in out and "describe" not in out


def test_pre_check_report_keeps_the_text_before_removal_per_page():
    from api.services.wiki.understanding.engine_v2 import _Out, pre_check_report
    results = [("a", _Out(content="after", issues=[], pre="before")), ("b", _Out(content="index", issues=[]))]
    assert pre_check_report(results) == {"a": "before", "b": "index"}
