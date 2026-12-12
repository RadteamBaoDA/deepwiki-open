"""Fix wave Z4 (audit accuracy-audit-developer-slice17, must-fix list): (1) the caller check keeps an ambiguous first
span, (2) an expression span is not an unknown identifier, (3) "<file> defines X, Y" against where X, Y are defined,
(4) a returns-None claim over a condition a raising helper decides, (5) dangling openers, (6) blank-line runs,
(7) "Not named in source" cells. Each rule has must-fire and must-not-fire cases from the audit text. No model is
called."""
from api.services.wiki.understanding import page_checks as pc
from api.services.wiki.understanding.files import SourceFile
from api.services.wiki.understanding.model import Fact, FileMeta, Function, Understanding


def sf(path, text):
    return SourceFile(path=path, text=text, lines=text.split("\n"), sha256="0", kind="code", component="c",
                      is_test=False)


def world(files, fns=(), facts=()):
    """files: {path: text}; fns: (path, name, start, end)."""
    snap = {p: sf(p, t) for p, t in files.items()}
    functions = {f"{p}::{n}": Function(id=f"{p}::{n}", name=n, qualified=n, path=p, start=a, end=b)
                 for p, n, a, b in fns}
    fmeta = {p: FileMeta(lines=len(t.split("\n")), sha256="0", kind="code", component="c", is_test=False)
             for p, t in files.items()}
    return Understanding(root="/r", files=fmeta, functions=functions, facts=list(facts)), snap


# ---- Item 1: caller check, ambiguous first span (#17) ------------------------------------------------------------

TASKS = "modules/tasks/public.py"
ROUTES = "modules/tasks/routes.py"
GOALS = "modules/goals/public.py"


def _callers():
    return world({TASKS: "def delete_task():\n    pass\ndef _locked_goal_ids():\n    pass\n",
                  ROUTES: "def delete_task():\n    pass\n",
                  GOALS: "def reconcile_task_milestone():\n    pass\n"},
                 [(TASKS, "delete_task", 1, 2), (TASKS, "_locked_goal_ids", 3, 4), (ROUTES, "delete_task", 1, 2),
                  (GOALS, "reconcile_task_milestone", 1, 2)])


def test_1_ambiguous_first_span_keeps_the_sentence():   # audit slice17 #17
    u, snap = _callers()
    md = ("`delete_task` reads the linked goal ID, locks related goals with `_locked_goal_ids`, and then calls "
          "`reconcile_task_milestone` on the goals facade.\n")
    assert pc.check_caller_claims(md, u, snap) == (md, 0)


def test_1_unambiguous_first_span_is_still_judged():
    u, snap = _callers()
    md = "`_locked_goal_ids` calls `reconcile_task_milestone` on the goals facade.\n"
    out, n = pc.check_caller_claims(md, u, snap)
    assert n == 1 and "reconcile_task_milestone" not in out


# ---- Item 2: an expression is not an identifier (#53, #54) ---------------------------------------------------------

def test_2_expression_span_is_kept_and_so_is_its_follow_up():
    u, snap = world({TASKS: "def _task_goal_locator():\n    pass\n"}, [(TASKS, "_task_goal_locator", 1, 2)])
    md = ("Reads for the goal link use `session.scalar(select(Task.goal_id)...)` and a fallback existence check. "
          "This lets goal locks be taken before the task row is locked.\n")
    assert pc.check_identifiers(md, u, snap) == (md, 0)


def test_2_ellipsis_and_spaced_spans_are_kept():
    u, snap = world({TASKS: "def f():\n    pass\n"}, [(TASKS, "f", 1, 2)])
    md = "It uses `select(...)` and `a … b` here.\n"
    assert pc.check_identifiers(md, u, snap) == (md, 0)


def test_2_unknown_plain_name_is_still_removed():
    u, snap = world({TASKS: "def f():\n    pass\n"}, [(TASKS, "f", 1, 2)])
    out, n = pc.check_identifiers("It calls `invented_helper` first.\n", u, snap)
    assert n == 1 and "invented_helper" not in out


# ---- Item 3: file-attribution list ---------------------------------------------------------------------------------

AUTH = "core/auth/routes.py"
DEPS = "core/auth/dependencies.py"
SVC = "core/auth/service.py"


def _auth():
    return world({AUTH: "def login():\n    pass\ndef setup_status():\n    pass\n",
                  DEPS: "def require_account():\n    pass\n",
                  SVC: "def hash_password():\n    pass\nclass AccountSessionRef:\n    pass\n"},
                 [(AUTH, "login", 1, 2), (AUTH, "setup_status", 3, 4), (DEPS, "require_account", 1, 2),
                  (SVC, "hash_password", 1, 2)])


def test_3_names_defined_elsewhere_remove_the_sentence():   # audit core-auth :69 sentence 1
    u, snap = _auth()
    md = ("`core/auth/routes.py` is the largest file. It defines `login`, `setup_status`, and `require_account`, "
          "along with `hash_password`.\n")
    out, n = pc.check_file_attribution(md, u, snap)
    assert n == 1 and out == "`core/auth/routes.py` is the largest file.\n"


def test_3_continuation_sentence_and_class_name():   # "It also contains ..." (sentences 2-4)
    u, snap = _auth()
    md = ("`core/auth/routes.py` holds the entry points. It also contains the session type `AccountSessionRef`. "
          "It also does so for `login`.\n")
    out, n = pc.check_file_attribution(md, u, snap)
    assert "AccountSessionRef" not in out and "`login`" not in out   # the second goes with the first (dangling)


def test_3_for_clause_before_it_defines():
    u, snap = _auth()
    md = "`core/auth/routes.py` holds the entry points. For erasure, it defines `hash_password`.\n"
    out, n = pc.check_file_attribution(md, u, snap)
    assert n == 1 and "hash_password" not in out


def test_3_all_names_defined_in_the_file_is_kept():
    u, snap = _auth()
    md = "`core/auth/routes.py` defines `login` and `setup_status`.\n"
    assert pc.check_file_attribution(md, u, snap) == (md, 0)


def test_3_name_defined_nowhere_is_kept():
    u, snap = _auth()
    md = "`core/auth/routes.py` defines `login` and `ghost_helper`.\n"
    assert pc.check_file_attribution(md, u, snap) == (md, 0)


def test_3_uses_calls_imports_verbs_are_kept():
    u, snap = _auth()
    for verb in ("uses", "calls", "imports"):
        md = f"`core/auth/routes.py` {verb} `require_account` and `hash_password`.\n"
        assert pc.check_file_attribution(md, u, snap) == (md, 0)


def test_3_name_in_a_relative_clause_is_not_a_listed_name():   # slice13 core-auth public.py, true sentence
    u, snap = _auth()
    md = "`core/auth/routes.py` contains `login`, which returns the actor set by `require_account`.\n"
    assert pc.check_file_attribution(md, u, snap) == (md, 0)


def test_3_unknown_file_is_kept():
    u, snap = _auth()
    md = "`core/other/unknown.py` defines `hash_password`.\n"
    assert pc.check_file_attribution(md, u, snap) == (md, 0)


# ---- Item 4: returns None over a condition a raising helper decides ---------------------------------------------------

GP = "core/auth/routes.py"
LINK = "\n".join([
    "async def _lock_owner(session, owner_id):",                 # 1
    "    try:",                                                  # 2
    "        return await session.scalar(owner_id)",             # 3
    "    except Exception as exc:",                              # 4
    "        raise HTTPException(status_code=409)",              # 5
    "async def _link(session, owner_id):",                       # 6
    "    if not isinstance(owner_id, int):",                     # 7
    "        return None",                                       # 8
    "    owner = await _lock_owner(session, owner_id)",          # 9
    "    if owner is None:",                                     # 10
    "        return None",                                       # 11
    "    return owner",                                          # 12
])


def _link_world(text=LINK):
    guards = [Fact(kind="rule.guard", key="g1", attrs={}, path=GP, start=7, end=8, fn=f"{GP}::_link"),
              Fact(kind="rule.guard", key="g2", attrs={}, path=GP, start=10, end=11, fn=f"{GP}::_link")]
    return world({GP: text}, [(GP, "_lock_owner", 1, 5), (GP, "_link", 6, 12)], guards)


def test_4_condition_decided_by_a_raising_helper_goes():   # audit core-auth :208
    u, snap = _link_world()
    md = ("`_link` links an identity. It returns `None` when the owner id is not an integer, or when the owner "
          "cannot be locked.\n")
    out, n = pc.check_guard_exits(md, u, snap)
    assert "cannot be locked" not in out and "links an identity" in out


def test_4_helper_that_does_not_raise_keeps_the_claim():
    u, snap = _link_world(LINK.replace("raise HTTPException(status_code=409)", "return None"))
    md = ("`_link` links an identity. It returns `None` when the owner id is not an integer, or when the owner "
          "cannot be locked.\n")
    assert pc.check_guard_exits(md, u, snap) == (md, 0)


def test_4_condition_unrelated_to_the_raising_helper_keeps_the_claim():   # audit #82 shape
    u, snap = _link_world()
    md = "`_link` links an identity. It returns `None` when the owner id is not an integer.\n"
    assert pc.check_guard_exits(md, u, snap) == (md, 0)


def test_4_word_of_the_functions_own_name_does_not_pick_a_helper():   # slice13 key_flows get_active_account
    text = LINK.replace("_link", "get_active_account").replace("_lock_owner", "normalize_account_email")
    text = text.replace("get_active_account(session, owner_id):", "get_active_account(session, owner_id) -> Account | None:")
    guards = [Fact(kind="rule.guard", key="g1", attrs={}, path=GP, start=7, end=8, fn=f"{GP}::get_active_account")]
    u, snap = world({GP: text}, [(GP, "normalize_account_email", 1, 5), (GP, "get_active_account", 6, 12)], guards)
    md = "`get_active_account` itself returns `None` for disabled or incomplete accounts.\n"
    assert pc.check_guard_exits(md, u, snap) == (md, 0)


# ---- Item 5: dangling openers ---------------------------------------------------------------------------------------

def test_5_within_those_goes_after_a_whole_sentence_identifier_removal():   # audit overview :30
    u, snap = world({TASKS: "def f():\n    pass\n"}, [(TASKS, "f", 1, 2)])
    md = ("This page covers four of the folders: `nowhere_a`, `nowhere_b`. Within those, this run includes the `f` "
          "module. The page ends here.\n")
    out, n = pc.check_identifiers(md, u, snap)
    assert out.strip() == "The page ends here."


def test_5_of_and_among_those_go_after_a_removed_sentence():
    for opener in ("Of those", "Among these"):
        md = f"This page does not state them. {opener}, three are public.\n"
        out, n = pc.strip_meta(md)
        assert "three are public" not in out


def test_5_within_those_without_a_removal_is_kept():
    md = "The repo has four folders. Within those, three are public.\n"
    assert pc.strip_meta(md) == (md, 0)


def test_5_this_noun_goes_when_its_antecedent_duplicate_is_removed():   # audit web goals :31
    a = "The goals client in `api.ts` makes the HTTP calls to the routes."
    md = (f"{a} Other text stays here for sure.\n\nPurpose text.\n\n{a} The goals module keeps no local store, so "
          "this client is its link. Closing text is kept.\n")
    out, n = pc.drop_duplicate_sentences(md)
    assert out.count(a) == 1 and "this client" not in out and "Closing text is kept." in out


def test_5_this_noun_goes_when_a_meta_sentence_naming_it_is_removed():
    md = "This section does not describe the goals client. The module keeps no store, so this client is its link.\n"
    out, n = pc.strip_meta(md)
    assert out.strip() == ""


def test_5_this_noun_without_the_noun_in_the_removed_sentence_is_kept():
    md = "The page does not state them. The module keeps no store, so this client is its link.\n"
    out, n = pc.strip_meta(md)
    assert "this client is its link" in out


def test_5_this_page_subject_noun_is_never_a_referent():
    assert not pc._chain_led("The flow is described on this page.", "The page does not state them.")
    assert pc._chain_led("The store is local, so this client is its link.", "The goals client makes the calls.")


# ---- Item 6: blank-line runs ----------------------------------------------------------------------------------------

def test_6_three_blank_lines_become_one():   # audit architecture :186-189
    assert pc.collapse_blank_runs("a\n\n\n\nb\n") == "a\n\nb\n"


def test_6_two_blank_lines_are_left_alone():
    assert pc.collapse_blank_runs("a\n\n\nb\n") == "a\n\n\nb\n"


def test_6_runs_inside_a_code_fence_are_left_alone():
    md = "a\n```\nx\n\n\n\n\ny\n```\nb\n"
    assert pc.collapse_blank_runs(md) == md


# ---- Item 7: "Not named in source" cells ------------------------------------------------------------------------------

def test_7_label_cell_becomes_an_em_dash():   # audit web goals :96-97
    md = "| Name | Entity |\n|---|---|\n| Not named in source | Goal |\n| `x` | Goal |\n"
    out, n = pc.strip_internal_labels(md)
    assert "| — | Goal |" in out and "Not named" not in out and n == 1


def test_7_cell_with_other_text_is_kept():
    md = "| Name | Note |\n|---|---|\n| `x` | Not named in source, see below |\n"
    assert pc.strip_internal_labels(md) == (md, 0)
