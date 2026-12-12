"""Fix wave Z3 (audit accuracy-audit-developer-slice13, last residual): (1) a citation to the wrong file is re-pointed,
(2) silent-guard claims are decided by the guarded block, (3) a count taken from a generated table, (4) the export
claim about an entry file, (5) a scope hint line for a partial run. Each rule has must-fire and must-not-fire cases
from the audit text. No model is called."""
import pytest

from api.services.wiki.understanding import page_checks as pc
from api.services.wiki.understanding.files import SourceFile
from api.services.wiki.understanding.model import Fact, FileMeta, Function, Understanding


def sf(path, text, component="c"):
    return SourceFile(path=path, text=text, lines=text.split("\n"), sha256="0", kind="code", component=component,
                      is_test=False)


def world(files, fns=(), facts=()):
    """files: {path: text}; fns: (path, name, start, end)."""
    snap = {p: sf(p, t) for p, t in files.items()}
    functions = {f"{p}::{n}": Function(id=f"{p}::{n}", name=n, qualified=n, path=p, start=a, end=b)
                 for p, n, a, b in fns}
    fmeta = {p: FileMeta(lines=len(t.split("\n")), sha256="0", kind="code", component="c", is_test=False)
             for p, t in files.items()}
    return Understanding(root="/r", files=fmeta, functions=functions, facts=list(facts)), snap


# ---- Item 1: a citation to a file that neither defines nor mentions the named function --------------------------

GOOGLE = "core/auth/google.py"
ROUTES = "core/auth/routes.py"


def _auth(extra_routes=""):
    google = "\n".join(["# google"] * 10 + ["def google_client():", "    return 1"] + ["# pad"] * 13)
    routes = ["# r"] * 1017 + ["def _google_userinfo_valid(info):"] + ["    pass"] * 10
    routes = "\n".join(routes) + extra_routes
    return world({GOOGLE: google, ROUTES: routes},
                 [(GOOGLE, "google_client", 11, 12), (ROUTES, "_google_userinfo_valid", 1018, 1028)])


LINE = ("- Runs Google sign-in, validating the userinfo payload with `_google_userinfo_valid` before completing "
        "sign-in. Sources: [core/auth/google.py:11-25]() [core/auth/routes.py:335-417]() "
        "[core/auth/routes.py:1018-1028]()\n")


def test_1_wrong_file_is_dropped_when_the_defining_range_is_already_cited():   # audit slice13 component--core-auth
    u, snap = _auth()
    out, n = pc.repoint_citations(LINE, u, snap)
    assert n == 1
    assert "google.py" not in out
    assert out.count("[core/auth/routes.py:1018-1028]()") == 1 and "[core/auth/routes.py:335-417]()" in out


def test_1_wrong_file_is_replaced_by_the_defining_file_and_range():
    u, snap = _auth()
    md = "`_google_userinfo_valid` checks the payload.\n\nSources: [core/auth/google.py:11-25]()\n"
    out, n = pc.repoint_citations(md, u, snap)
    assert n == 1
    assert out == "`_google_userinfo_valid` checks the payload.\n\nSources: [core/auth/routes.py:1018-1028]()\n"


def test_1_cite_inside_a_caller_that_names_it_is_kept():
    u, snap = _auth()
    caller = "\n".join(["# g"] * 10 + ["def login():", "    return _google_userinfo_valid({})"] + ["# pad"] * 13)
    snap[GOOGLE] = sf(GOOGLE, caller)
    md = "`_google_userinfo_valid` checks the payload.\n\nSources: [core/auth/google.py:11-25]()\n"
    assert pc.repoint_citations(md, u, snap) == (md, 0)


def test_1_name_defined_in_two_files_is_not_repointed():
    u, snap = _auth()
    u.functions["core/other.py::_google_userinfo_valid"] = Function(
        id="core/other.py::_google_userinfo_valid", name="_google_userinfo_valid", qualified="_google_userinfo_valid",
        path="core/other.py", start=3, end=5)
    snap["core/other.py"] = sf("core/other.py", "# o\n# o\ndef _google_userinfo_valid(i):\n    pass\n    pass\n")
    md = "`_google_userinfo_valid` checks the payload.\n\nSources: [core/auth/google.py:11-25]()\n"
    assert pc.repoint_citations(md, u, snap) == (md, 0)


def test_1_name_not_in_the_snapshot_is_not_repointed():
    u, snap = _auth()
    md = "`_other_helper` checks the payload.\n\nSources: [core/auth/google.py:11-25]()\n"
    assert pc.repoint_citations(md, u, snap) == (md, 0)


def test_1_cite_that_matches_one_of_several_named_functions_is_kept():
    u, snap = _auth()
    md = "`google_client` builds the client and `_google_userinfo_valid` checks it.\n\nSources: [core/auth/google.py:11-25]()\n"
    assert pc.repoint_citations(md, u, snap) == (md, 0)


# ---- Item 2: silent-guard claims by the guarded block ------------------------------------------------------------

GP = "apps/web/src/modules/account/preferences-dialog.tsx"
CALL_BLOCK = "\n".join([
    "export function discardAndReload(latest) {",   # 1
    "  if (!latest) {",                             # 2
    "    setReloadError(true);",                    # 3
    "    return;",                                  # 4
    "  }",                                          # 5
    "  return 1;",                                  # 6
    "}",                                            # 7
])
BARE_BLOCK = CALL_BLOCK.replace("    setReloadError(true);\n", "")


def _guard_world(text):
    fn = f"{GP}::discardAndReload"
    facts = [Fact(kind="rule.guard", key="discard:guard", attrs={"condition_text": "!latest"}, path=GP,
                  start=2, end=4, fn=fn)]
    return world({GP: text}, [(GP, "discardAndReload", 1, 7)], facts)


def test_2_stops_without_throwing_or_showing_an_error_is_removed_when_the_block_calls():   # audit web account :92
    u, snap = _guard_world(CALL_BLOCK)
    md = ("`discardAndReload` returns early when `!latest` holds. The guard's exit is a plain `return`, so the action "
          "stops without throwing or showing an error.\n")
    out, n = pc.check_guard_exits(md, u, snap)
    assert n == 1 and "without throwing" not in out and "returns early" in out


def test_2_exit_quietly_sentence_without_a_function_is_removed_when_its_guards_call():   # audit web account :90
    u, snap = _guard_world(CALL_BLOCK)
    md = ("The account module rejects bad input through two reload guards. The reload guards exit quietly and do not "
          "raise an error.\n\n`discardAndReload` returns early when `!latest` holds.\n")
    out, n = pc.check_guard_exits(md, u, snap)
    assert n == 1 and "quietly" not in out and "two reload guards" in out


def test_2_skipped_and_does_not_raise_wordings_are_found_by_the_same_rule():
    u, snap = _guard_world(CALL_BLOCK)
    for claim in ("`discardAndReload` simply stops when stale.", "`discardAndReload` does not raise when stale.",
                  "When stale, `discardAndReload` is skipped without raising an error."):
        out, n = pc.check_guard_exits(claim + "\n", u, snap)
        assert n == 1 and out.strip() == "", claim


def test_2_quiet_claim_is_kept_when_the_block_is_a_bare_return():   # must not fire
    u, snap = _guard_world(BARE_BLOCK)
    md = ("`discardAndReload` returns early when `!latest` holds, so the action stops without throwing or showing "
          "an error.\n")
    assert pc.check_guard_exits(md, u, snap) == (md, 0)


def test_2_quiet_sentence_about_guards_with_no_shared_word_is_kept():
    u, snap = _guard_world(CALL_BLOCK)
    md = "The cache guards exit quietly.\n\n`discardAndReload` returns early when `!latest` holds.\n"
    assert pc.check_guard_exits(md, u, snap) == (md, 0)


def test_2_return_none_in_an_annotated_function_keeps_its_returns_none_claim():   # Y14 #82 shape
    p = "core/auth/public.py"
    text = "\n".join(["async def get_active_account(s, a) -> AccountRead | None:", "    if a != 1:",
                      "        return None", "    return s"])
    fn = f"{p}::get_active_account"
    facts = [Fact(kind="rule.guard", key="g", attrs={}, path=p, start=2, end=3, fn=fn)]
    u, snap = world({p: text}, [(p, "get_active_account", 1, 4)], facts)
    md = "`get_active_account` returns `None` for any account other than account 1.\n"
    assert pc.check_guard_exits(md, u, snap) == (md, 0)


# ---- Item 3: a count that equals the row count of a table on the page -------------------------------------------

def _effects(reads=3, writes=0, entity="Goal"):
    out = []
    for i in range(reads):
        out.append(Fact(kind="data.effect", key=f"r{i}", attrs={"entity": entity, "op": "read", "via": "x"},
                        path=f"a/r{i}.py", start=1, end=1))
    for i in range(writes):
        out.append(Fact(kind="data.effect", key=f"w{i}", attrs={"entity": entity, "op": "update", "via": "x"},
                        path=f"a/w{i}.py", start=1, end=1))
    return out


TABLE_PAGE = ("Goal data is read in three places. The proposal review screen reads a goal with `getGoal`.\n\n"
              "| Access point | Entity | Operation | Via |\n|---|---|---|---|\n"
              "| ProposalReview | Goal | read | `getGoal` |\n"
              "| ProposalReview.refreshCurrentGoal | Goal | read | `getGoal` |\n"
              "| list_deadlines_within | Goal | read | `list_deadlines_within` |\n")


def test_3_count_equal_to_the_table_rows_but_not_to_the_facts_is_removed():   # audit architecture :198
    u, _ = world({}, facts=_effects(reads=7))
    out, n = pc.check_table_counts(TABLE_PAGE, u)
    assert n == 1 and "three places" not in out and "The proposal review screen reads" in out


def test_3_count_equal_to_the_facts_is_kept():
    u, _ = world({}, facts=_effects(reads=3))
    assert pc.check_table_counts(TABLE_PAGE, u) == (TABLE_PAGE, 0)


def test_3_statement_about_the_table_is_kept():
    u, _ = world({}, facts=_effects(reads=7))
    md = TABLE_PAGE.replace("Goal data is read in three places.", "The table below lists three places where goals are read.")
    assert pc.check_table_counts(md, u) == (md, 0)


def test_3_count_that_differs_from_the_table_is_kept():
    u, _ = world({}, facts=_effects(reads=7))
    md = TABLE_PAGE.replace("three places", "five places")
    assert pc.check_table_counts(md, u) == (md, 0)


def test_3_unknown_entity_is_kept():
    u, _ = world({}, facts=_effects(reads=7, entity="Task"))
    assert pc.check_table_counts(TABLE_PAGE, u) == (TABLE_PAGE, 0)


def test_3_written_in_counts_write_facts():
    u, _ = world({}, facts=_effects(reads=1, writes=3))
    md = TABLE_PAGE.replace("is read in three places", "is written in three places")
    assert pc.check_table_counts(md, u) == (md, 0)


# ---- Item 4: "through the functions that <entry file> exposes" ----------------------------------------------------

API = "apps/web/src/modules/tasks/public-api.ts"
API_TEXT = ("// public surface\nexport { fetchTasks, getTask } from './api';\n"
            "export { type Task, type TaskPage, type TaskStatus } from './types';\n")
CLAIM = ("The module's public entry point, `apps/web/src/modules/tasks/public-api.ts`, holds no state. It re-exports "
         "the API client functions. Task data lives in the server record, and changes reach the server through the "
         "client API functions that this entry point exposes.\n")


def test_4_write_claim_about_an_entry_that_exports_only_reads_is_removed():   # audit web tasks :92
    u, snap = world({API: API_TEXT})
    out, n = pc.check_export_claims(CLAIM, u, snap)
    assert n == 1 and "changes reach the server" not in out and "re-exports" in out


def test_4_entry_that_exports_the_write_functions_is_kept():   # the index.ts cases marked C
    text = API_TEXT + "export { createTask, updateTask, deleteTask } from './api';\n"
    u, snap = world({API: text})
    assert pc.check_export_claims(CLAIM, u, snap) == (CLAIM, 0)


def test_4_named_function_missing_from_the_export_list_is_removed():
    u, snap = world({API: API_TEXT})
    md = "The entry `apps/web/src/modules/tasks/public-api.ts` exposes `fetchTasks`. Callers use `createTask` through the functions that `apps/web/src/modules/tasks/public-api.ts` exports.\n"
    out, n = pc.check_export_claims(md, u, snap)
    assert n == 1 and "createTask" not in out and "exposes `fetchTasks`" in out


def test_4_named_functions_that_are_exported_are_kept():
    u, snap = world({API: API_TEXT})
    md = "Callers use `fetchTasks` through the functions that `apps/web/src/modules/tasks/public-api.ts` exports.\n"
    assert pc.check_export_claims(md, u, snap) == (md, 0)


def test_4_star_reexport_makes_the_list_unknown_and_keeps_the_claim():
    u, snap = world({API: API_TEXT + "export * from './api';\n"})
    assert pc.check_export_claims(CLAIM, u, snap) == (CLAIM, 0)


def test_4_claim_with_no_resolvable_entry_file_is_kept():
    u, snap = world({API: API_TEXT})
    md = "Changes reach the server through the client API functions that this entry point exposes.\n"
    assert pc.check_export_claims(md, u, snap) == (md, 0)


# ---- Item 5: scope hint lines for a partial run -------------------------------------------------------------------

def _repo(tmp_path):
    for m in ("goals", "tasks", "export", "knowledge", "mcp"):
        d = tmp_path / "modules" / m
        d.mkdir(parents=True)
        (d / "public.py").write_text("def f():\n    return 1\n", encoding="utf-8")
    return str(tmp_path)


def test_5_partial_run_gets_one_line_per_partly_indexed_parent(tmp_path):
    from api.services.wiki.understanding.files import read_repo_files, scope_hints
    root = _repo(tmp_path)
    filters = {"included_dirs": ["goals", "tasks"]}
    snap = read_repo_files(root, **filters)
    lines = scope_hints(root, snap, filters)
    assert any(ln.startswith("`modules/`: 2 of 5 ") and "(goals, tasks)" in ln for ln in lines)
    assert all("do not state what every" in ln for ln in lines)


def test_5_whole_repo_run_has_no_line(tmp_path):
    from api.services.wiki.understanding.files import read_repo_files, scope_hints
    root = _repo(tmp_path)
    snap = read_repo_files(root)
    assert scope_hints(root, snap, {}) == []


def test_5_writer_digest_and_rollup_prompts_carry_the_line():
    from api.services.wiki.understanding.engine_v2 import scope_digest
    line = "`modules/`: 2 of 23 folders are in this run (goals, tasks); do not state what every folder has."
    u = Understanding(root="/r", scope_hints=[line])
    assert line in scope_digest("DIGEST", u) and scope_digest("DIGEST", u).startswith("DIGEST")
    assert scope_digest("DIGEST", Understanding(root="/r")) == "DIGEST"


class _Capture:
    def __init__(self):
        self.prompts = []

    async def __call__(self, prompt, *, step, temperature=None, max_tokens=None):
        self.prompts.append(prompt)
        return "{}"


@pytest.mark.asyncio
async def test_5_repo_rollup_prompt_has_the_line_only_on_a_partial_run():
    from api.services.wiki.understanding.llm import Run, Settings
    from api.services.wiki.understanding.rollup import summarize_repo
    line = "`modules/`: 2 of 23 folders are in this run (goals, tasks); do not state what every folder has."
    cap = _Capture()
    await summarize_repo(Run.create(cap, Settings()), Understanding(root="/r", scope_hints=[line]), readme_text="")
    assert line in "\n".join(cap.prompts)
    cap = _Capture()
    await summarize_repo(Run.create(cap, Settings()), Understanding(root="/r"), readme_text="")
    assert "do not state what every" not in "\n".join(cap.prompts)


def test_1_multi_sentence_paragraph_keeps_its_cites():   # slice13 architecture / key_flows false fires
    u, snap = _auth()
    md = ("`_google_userinfo_valid` checks the payload. The client is built elsewhere.\n\n"
          "Sources: [core/auth/google.py:11-25]()\n")
    assert pc.repoint_citations(md, u, snap) == (md, 0)


def test_1_cited_file_named_in_the_sentence_is_kept():   # slice13 modules-goals `erasure.py` false fire
    u, snap = _auth()
    md = "`_google_userinfo_valid` is wired in `core/auth/google.py`. Sources: [core/auth/google.py:11-25]()\n"
    assert pc.repoint_citations(md, u, snap) == (md, 0)


def test_1_cite_file_that_mentions_another_name_of_the_sentence_is_kept():   # slice13 modules-goals seeds + erasure
    u, snap = _auth()
    snap[GOOGLE] = sf(GOOGLE, "\n".join(["# g"] * 10 + ["def google_client():", "    return AccountOwner()"] + ["# p"] * 13))
    md = "- Uses `_google_userinfo_valid` and `AccountOwner`. Sources: [core/auth/google.py:11-25]()\n"
    assert pc.repoint_citations(md, u, snap) == (md, 0)
