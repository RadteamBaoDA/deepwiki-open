"""Fix wave Y11 (audit accuracy-audit-developer-slice10): precision of the older checks. One firing case and one
must-not-fire case per rule; the must-not-fire cases are the audit's false removals (#4, #5, #6, #17, #38, #60, #81).
No model is called. Fixtures are small: one snapshot per case, functions given by line range."""
import types

from api.services.wiki.understanding import page_checks as pc
from api.services.wiki.understanding import validate as va
from api.services.wiki.understanding.files import SourceFile
from api.services.wiki.understanding.model import Edge, Fact, FileMeta, Function, Understanding


def sf(path, text, is_test=False, component="c"):
    return SourceFile(path=path, text=text, lines=text.split("\n"), sha256="0", kind="code", component=component,
                      is_test=is_test)


def fx(files, fns=(), facts=(), edges=()):
    """files: {path: text}; fns: [(path, name, start, end)]; edges: [(src_name, dst_name)] (call edges)."""
    snap = {p: sf(p, t, is_test=p.startswith("tests/"), component="/".join(p.split("/")[:2])) for p, t in files.items()}
    functions, ids = {}, {}
    for p, name, a, b in fns:
        fid = f"{p}::{name}"
        ids[name] = fid
        functions[fid] = Function(id=fid, name=name, qualified=name, path=p, start=a, end=b)
    el = [Edge(src=ids[s], dst=ids[d], line=1, kind="call", conf="exact") for s, d in edges]
    fmeta = {p: FileMeta(lines=len(t.split("\n")), sha256="0", kind="code", component="/".join(p.split("/")[:2]),
                         is_test=p.startswith("tests/")) for p, t in files.items()}
    u = Understanding(root="/repo", files=fmeta, functions=functions, facts=list(facts), edges=el)
    return u, snap


def page(key="overview", files=()):
    return types.SimpleNamespace(key=key, files=list(files), facts=[], doc_type="core", scope=None)


def acc():
    return {"meta": 0, "identifiers": 0, "edges": 0}


# ---- Item 1a: Component.prop names and glob names are not unknown identifiers ------------------------------

TSX_P = "apps/web/src/modules/tasks/task-detail.tsx"
TSX = "\n".join([
    "export function TaskDeleteError(props) {",             # 1
    "  const { onRefresh, onUseRevision } = props",          # 2
    "  return null",                                          # 3
    "}",                                                      # 4
    "export function DeleteTaskDialog({ onConfirm }) {",      # 5
    "  return onConfirm",                                     # 6
    "}",                                                      # 7
])
LOGIN_P = "core/auth/routes.py"
LOGIN = "_LOGIN_FREE_FAILURES = 3\n_LOGIN_MAX_BACKOFF_SECONDS = 900\n_LOGIN_FAILURE_WINDOW_SECONDS = 3600\n"


def test_1a_component_prop_names_are_kept_as_written():   # audit #4, #5 must-not-fire
    u, snap = fx({TSX_P: TSX}, fns=[(TSX_P, "TaskDeleteError", 1, 4), (TSX_P, "DeleteTaskDialog", 5, 7)])
    md = ("When a delete conflicts, the UI offers `TaskDeleteError.onRefresh` and `onUseRevision`.\n"
          "`DeleteTaskDialog.onConfirm` confirms deletion.\n")
    out, n = pc.check_identifiers(md, u, snap)
    assert out == md and n == 0


def test_1a_glob_name_is_kept_as_written():   # audit #81 must-not-fire
    u, snap = fx({LOGIN_P: LOGIN})
    md = "The three `_LOGIN_*` values belong to the login failure handling.\n"
    out, n = pc.check_identifiers(md, u, snap)
    assert out == md and n == 0


def test_1a_invented_plain_name_is_still_removed():   # fire: the rule only skips the two shapes
    u, snap = fx({LOGIN_P: LOGIN})
    md = "The worker uses `NoSuchThingAnywhere` at night.\n"
    out, n = pc.check_identifiers(md, u, snap)
    assert n == 1 and out.strip() == ""


# ---- Item 1b (D-41): a module outside the indexed directories is unknown on a partial run -------------------

TASKS_P = "modules/tasks/public.py"
TASKS = "\n".join([
    "from modules.knowledge.entities.public import get_entity_refs",     # 1
    "",                                                                    # 2
    "def validate_entity_references_for_write(ids):",                      # 3
    "    return get_entity_refs(ids, for_write=True)",                     # 4
])
DELEGATION = ("Before a write, `validate_entity_references_for_write` delegates to "
              "`modules.knowledge.entities.public.get_entity_refs` with `for_write=True`.\n")


def _tasks_u():
    return fx({TASKS_P: TASKS}, fns=[(TASKS_P, "validate_entity_references_for_write", 3, 4)])


def test_1b_module_outside_the_partial_run_is_kept_as_unknown():   # audit #38 must-not-fire
    u, snap = _tasks_u()
    out, n = pc.check_identifiers(DELEGATION, u, snap, whole_repo=False)
    assert out == DELEGATION and n == 0


def test_1b_same_module_on_a_whole_repo_run_keeps_the_current_behaviour():
    u, snap = _tasks_u()
    out, n = pc.check_identifiers(DELEGATION, u, snap, whole_repo=True)
    assert n == 1 and "get_entity_refs" not in out


def test_1b_invented_module_with_no_import_is_removed_on_a_partial_run():
    u, snap = _tasks_u()
    md = "The worker calls `modules.nothing.here.run_job` nightly.\n"
    out, n = pc.check_identifiers(md, u, snap, whole_repo=False)
    assert n == 1 and out.strip() == ""


# ---- Item 2: call pairs need function-to-function claims, not HTTP routes or lists ----------------------------

DEL_P = "core/auth/deletion_routes.py"
DEL = "\n".join([
    "@router.post('/account/deletion')",                  # 1
    "def accept_account_deletion():",                     # 2
    "    return 1",                                       # 3
    "",                                                    # 4
    "@router.get('/account/deletion-status')",            # 5
    "def account_deletion_status():",                     # 6
    "    return 2",                                       # 7
])


def test_2_route_between_two_handlers_is_kept():   # audit #6 must-not-fire
    u, snap = fx({DEL_P: DEL}, fns=[(DEL_P, "accept_account_deletion", 2, 3), (DEL_P, "account_deletion_status", 6, 7)])
    md = ("Account deletion is staged. The client calls `accept_account_deletion` "
          "(POST `/api/v1/auth/account/deletion`), and follows progress through `account_deletion_status`.\n")
    out, n = pc.check_call_pairs(md, u, snap)
    assert out == md and n == 0


ROUTES_P = "core/auth/routes.py"
ROUTES = "\n".join([
    "def setup_status():", "    return 1",                  # 1-2
    "def create_owner():", "    return 2",                  # 3-4
    "def login():", "    return 3",                          # 5-6
])
ROUTES_FNS = [(ROUTES_P, "setup_status", 1, 2), (ROUTES_P, "create_owner", 3, 4), (ROUTES_P, "login", 5, 6)]


def test_2_module_subject_with_a_list_of_handlers_is_kept():   # audit #17 must-not-fire
    u, snap = fx({ROUTES_P: ROUTES}, fns=ROUTES_FNS)
    md = ("The auth routes in `core/auth/routes.py` handle owner bootstrap through `setup_status` and "
          "`create_owner`, password login through `login`.\n")
    out, n = pc.check_call_pairs(md, u, snap)
    assert out == md and n == 0


def test_2_function_subject_through_an_uncalled_function_is_still_removed():   # fire
    u, snap = fx({"app/a.py": "def alpha():\n    return 1\n\ndef beta():\n    return 2\n"},
                 fns=[("app/a.py", "alpha", 1, 2), ("app/a.py", "beta", 4, 5)])
    md = "`alpha` handles the request through `beta`.\n"
    out, n = pc.check_call_pairs(md, u, snap)
    assert n == 1 and out.strip() == ""


WEB_API_P = "apps/web/src/modules/tasks/api.ts"
WEB_API = "\n".join([
    "export function fetchTasks() { return 1 }",               # 1
    "export function getTask() { return 2 }",                   # 2
    "export function fetchTasksByIds() { return 3 }",           # 3
    "export function createTask() { return 4 }",                # 4
    "export function updateTask() { return 5 }",                # 5
    "export function deleteTask() { return 6 }",                # 6
])
WEB_FNS = [(WEB_API_P, n, i + 1, i + 1) for i, n in enumerate(
    ["fetchTasks", "getTask", "fetchTasksByIds", "createTask", "updateTask", "deleteTask"])]


def test_2_list_of_wrapped_functions_with_a_through_claim_is_kept():   # audit #60 must-not-fire
    u, snap = fx({WEB_API_P: WEB_API}, fns=WEB_FNS)
    md = ("- Wraps the task REST calls (`fetchTasks`, `getTask`, `fetchTasksByIds`, `createTask`, `updateTask`, "
          "`deleteTask`) for the web client, and resolves up to 100 IDs in batches through `fetchTasksByIds`.\n")
    out, n = pc.check_call_pairs(md, u, snap)
    assert out == md and n == 0


def test_2_pair_with_a_function_outside_the_snapshot_is_kept():
    u, snap = fx({"app/a.py": "def alpha():\n    return 1\n"}, fns=[("app/a.py", "alpha", 1, 2),
                                                                     ("app/gone.py", "beta", 1, 2)])
    md = "`alpha` handles the request through `beta`.\n"
    out, n = pc.check_call_pairs(md, u, snap)
    assert out == md and n == 0


# ---- Item 3: the opener and pronoun rule runs after identifier and call-pair removals too -----------------------

def test_3_pronoun_sentence_after_an_identifier_removal_goes_too():
    u, snap = fx({"app/a.py": "x = 1\n"})
    md = "The worker runs `NoSuchThingAnywhere` each night. It locks the referenced rows.\nNext paragraph is kept.\n"
    log = []
    out, n = pc.check_identifiers(md, u, snap, log)
    assert "It locks" not in out and "Next paragraph is kept." in out
    assert any(x["check"] == "dangling" for x in log)


def test_3_sentence_after_an_identifier_removal_that_does_not_depend_on_it_is_kept():
    u, snap = fx({"app/a.py": "x = 1\n"})
    md = "The worker runs `NoSuchThingAnywhere` each night. The rows are locked.\n"
    out, n = pc.check_identifiers(md, u, snap)
    assert "The rows are locked." in out and n == 1


# ---- Item 4c/4d/4b: raw context labels are deleted from prose and from Sources lines ----------------------------

def test_4c_raw_labels_are_deleted_from_prose():
    out, n = pc.strip_raw_labels("It also handles sign-in for signed-in users [C1][C2][C3].\n")
    assert out == "It also handles sign-in for signed-in users.\n"


def test_4c_raw_label_inside_a_code_span_is_kept():
    md = "Use `[C1]` as a literal.\n"
    out, _ = pc.strip_raw_labels(md)
    assert out == md


def test_4c_raw_labels_are_removed_before_the_citation_check_in_the_clean_step():
    md = "## Purpose and Scope\n\nThe app handles deletion for signed-in users [C1][C2][C3].\n\nSources: [C1]() [C2]()\n"
    out = va._clean(md, page(), fx({})[1], set(), set(), None, acc())
    assert "[C" not in out and "signed-in users." in out and "Sources:" not in out


def test_4d_raw_label_in_a_sources_line_is_removed_and_real_cite_kept():
    out, _ = pc.strip_raw_labels("Sources: [C3]() [E5]() [core/auth/routes.py:1-9]()\n")
    assert out == "Sources: [core/auth/routes.py:1-9]()\n"


def test_4b_sources_line_with_no_citation_after_the_label_is_removed():
    out, n = pc.strip_raw_labels("Sources:\n")
    assert out.strip() == ""


# ---- Item 4a: a line of resolved whole-file citations without the label gets the label, not removed -------------

def test_4a_whole_file_cite_line_without_label_gets_the_label():
    out, _ = pc.strip_sources_prose("[core/a.py]() [core/b.py]()\n")
    assert out == "Sources: [core/a.py]() [core/b.py]()\n"


def test_4a_cite_line_with_ranges_without_label_is_left_alone():
    md = "[core/a.py:1-3]()\n"
    out, _ = pc.strip_sources_prose(md)
    assert out == md


# ---- Item 5: meta patterns at clause level ----------------------------------------------------------------------

def test_5_supplied_context_sentence_is_removed():
    out, n = pc.strip_meta("The supplied context does not name any database.\n")
    assert n == 1 and out.strip() == ""


def test_5_described_in_the_component_text_sentence_is_removed():
    out, n = pc.strip_meta("The layering is described in the component text, not in build files.\n")
    assert n == 1 and out.strip() == ""


def test_5_this_section_opener_is_removed():
    out, n = pc.strip_meta("This section groups the same endpoints by resource.\n")
    assert n == 1 and out.strip() == ""


def test_5_not_described_further_here_is_removed():
    out, n = pc.strip_meta("Its role as a package entry point is not described further here.\n")
    assert n == 1 and out.strip() == ""


def test_5_this_section_about_a_flow_with_a_claim_is_kept():
    md = "This section of the login flow checks the password.\n"
    out, n = pc.strip_meta(md)
    assert out == md and n == 0


# ---- Item 6a: "silent" about a guard whose block calls something before its return -------------------------

GUARD_P = "modules/goals/state.ts"
GUARD_CALL = "\n".join([
    "export function save(latest) {",        # 1
    "  if (!latest) {",                      # 2
    "    setReloadError(true);",             # 3
    "    return;",                           # 4
    "  }",                                   # 5
    "  return 1;",                           # 6
    "}",                                     # 7
])
GUARD_BARE = "\n".join([
    "export function save(latest) {",        # 1
    "  if (!latest) {",                      # 2
    "    return;",                           # 3
    "  }",                                   # 4
    "  return 1;",                           # 5
    "}",                                     # 6
])


def _guard_fixture(text):
    fn = f"{GUARD_P}::save"
    facts = [Fact(kind="rule.guard", key="save:guard", attrs={"condition_text": "!latest"}, path=GUARD_P,
                  start=2, end=4, fn=fn)]
    return fx({GUARD_P: text}, fns=[(GUARD_P, "save", 1, 6)], facts=facts)


def test_6a_silent_exit_is_removed_when_the_guarded_block_calls_before_its_return():
    u, snap = _guard_fixture(GUARD_CALL)
    md = "`save` exits silently when the list is stale.\n"
    out, n = pc.check_guard_exits(md, u, snap)
    assert n == 1 and out.strip() == ""


def test_6a_without_error_claim_is_removed_when_the_block_calls_before_its_return():
    u, snap = _guard_fixture(GUARD_CALL)
    md = "`save` returns without an error when the list is stale.\n"
    out, n = pc.check_guard_exits(md, u, snap)
    assert n == 1 and out.strip() == ""


def test_6a_silent_exit_is_kept_when_the_guarded_block_makes_no_call():
    u, snap = _guard_fixture(GUARD_BARE)
    md = "`save` exits silently when the list is stale.\n"
    out, n = pc.check_guard_exits(md, u, snap)
    assert out == md and n == 0


# ---- Item 6b: "derived / computed, not entered by hand" against the model columns --------------------------------

GOAL_ENTITY = Fact(kind="data.entity", key="Goal", path="modules/goals/models.py", start=1, end=9,
                   attrs={"fields": [{"name": "id"}, {"name": "progress"}, {"name": "manual_progress"}]})


def _stored_u():
    return fx({"modules/goals/models.py": "class Goal:\n    progress = 0\n"}, facts=[GOAL_ENTITY])


def test_6b_derived_not_entered_by_hand_about_a_column_is_removed():
    u, _ = _stored_u()
    md = "Goal progress is derived, not entered by hand.\n"
    out, n = pc.check_stored_claims(md, u)
    assert n == 1 and out.strip() == ""


def test_6b_computed_not_set_by_hand_about_a_column_is_removed():
    u, _ = _stored_u()
    md = "Goal progress is computed from milestones, not set by hand.\n"
    out, n = pc.check_stored_claims(md, u)
    assert n == 1 and out.strip() == ""


def test_6b_derived_without_a_negated_entry_claim_is_kept():
    u, _ = _stored_u()
    md = "Goal progress is derived from milestones.\n"
    out, n = pc.check_stored_claims(md, u)
    assert out == md and n == 0


def test_6b_derived_not_entered_about_an_unknown_model_is_kept():
    u, _ = _stored_u()
    md = "Ticket progress is derived, not entered by hand.\n"
    out, n = pc.check_stored_claims(md, u)
    assert out == md and n == 0


def test_6a_silent_sentence_with_no_function_of_its_own_uses_its_paragraphs_guard():
    u, snap = _guard_fixture(GUARD_CALL)
    md = "`save` runs the reload.\nThis guard returns without an error, so nothing is surfaced to the user.\n"
    out, n = pc.check_guard_exits(md, u, snap)
    assert n == 1 and out == "`save` runs the reload.\n"


def test_6a_silent_sentence_with_no_function_is_kept_when_the_paragraph_guard_makes_no_call():
    u, snap = _guard_fixture(GUARD_BARE)
    md = "`save` runs the reload.\nThis guard returns without an error, so nothing is surfaced to the user.\n"
    out, n = pc.check_guard_exits(md, u, snap)
    assert out == md and n == 0


def test_1b_package_then_submodule_import_is_outside_the_partial_run():   # the real shape of the audit's #38
    text = "\n".join([
        "async def validate_entity_references_for_write(ids):",
        "    from modules.knowledge.entities import public as entities",
        "    return entities.get_entity_refs(ids, for_write=True)",
    ])
    u, snap = fx({TASKS_P: text}, fns=[(TASKS_P, "validate_entity_references_for_write", 1, 3)])
    md = "Before a write, `modules.knowledge.entities.public.get_entity_refs` is checked.\n"
    out, n = pc.check_identifiers(md, u, snap, whole_repo=False)
    assert out == md and n == 0
