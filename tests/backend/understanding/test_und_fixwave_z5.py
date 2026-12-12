"""Fix wave Z5 (audit accuracy-audit-developer-slice18, must-fix list): (1) chained removals #41/#62, (2) empty
parentheses after a label strip, (3) "each feature has a web module and a backend module", (4) silent wording,
(5) soft delete "row is removed", (6) Sources line under the wrong paragraph, (7) tail-cut stub. Real audit sentences
as must-fire and must-not-fire cases. No model is called."""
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


# ---- Item 1: chained removals (#41, #62) ---------------------------------------------------------------------------

def test_1_it_also_after_a_named_subject_removal_is_kept():   # audit core-auth #41
    a = "`_google_link_branch` returns `None` after a rollback when the owner cannot be locked."
    b = "It also returns `None` when the subject or identity ownership check fails."
    md = f"Intro stays. {a} {b} Tail stays.\n"
    s = md.index(a)
    out = pc._remove_units(md, [(s, s + len(a))], "guard", None)
    assert "`_google_link_branch` also returns `None` when the subject" in out and a not in out


def test_1_it_also_after_a_removal_is_not_chained_but_do_so_is():
    a = "`f` returns `None` when the owner cannot be locked."
    md = f"{a} It does so for the identity too.\n"
    out = pc._remove_units(md, [(0, len(a))], "guard", None)
    assert out.strip() == ""


def test_1_dangling_this_after_a_removal_still_chains():   # slice17 overview :30 shape
    a = "This page covers four of the folders: `x`, `y`."
    md = f"{a} Within those, this run includes `z`. The page ends here.\n"
    out = pc._remove_units(md, [(0, len(a))], "identifier", None)
    assert out.strip() == "The page ends here."


def test_1_these_after_removed_meta_keeps_when_an_earlier_sentence_is_kept():   # audit configuration #62
    md = ("Several values are read from a `Settings` object rather than defined as constants. The context does not "
          "include the `Settings` class, so their defaults are unknown. These are `public_origin`, which the origin "
          "check compares; and `secure_cookies`, which sets the flag.\n")
    out, n = pc.strip_meta(md)
    assert "Several values are read" in out and "These are `public_origin`" in out
    assert "does not include" not in out


def test_1_these_after_removed_first_sentence_still_goes():
    md = "This section does not state them. These are `public_origin` and `secure_cookies`.\n"
    out, n = pc.strip_meta(md)
    assert out.strip() == ""


# ---- Item 2: empty parentheses after a label strip -----------------------------------------------------------------

def test_2_label_alone_in_parentheses_takes_the_parentheses():   # audit architecture :105
    md = ("This repository exposes its HTTP endpoints through the handler table on this page (`table:http_endpoints`), "
          "which lists each method, path, and handler.\n")
    out, n = pc.strip_internal_labels(md)
    assert "()" not in out and "( )" not in out
    assert "on this page, which lists each method" in out


def test_2_parenthesis_with_other_text_is_kept():
    md = "The table (see `table:http_endpoints` and the routes) lists them.\n"
    out, n = pc.strip_internal_labels(md)
    assert "(and the routes)" in out or "routes)" in out


# ---- Item 4: silent wording ----------------------------------------------------------------------------------------

GP = "apps/web/src/modules/account/preferences-dialog.tsx"
CALL_BLOCK = "\n".join(["export function discardAndReload(latest) {", "  if (!latest) {", "    setReloadError(true);",
                        "    return;", "  }", "  return 1;", "}"])


def _guard_world(text):
    fn = f"{GP}::discardAndReload"
    facts = [Fact(kind="rule.guard", key="discard:guard", attrs={"condition_text": "!latest"}, path=GP,
                  start=2, end=4, fn=fn)]
    return world({GP: text}, [(GP, "discardAndReload", 1, 7)], facts)


def test_4_without_reporting_an_error_goes_when_the_block_calls():   # audit web account :122
    u, snap = _guard_world(CALL_BLOCK)
    md = ("`discardAndReload` returns early when `!latest` holds.\n\n"
          "The guards exit without reporting an error, so the reload is simply skipped.\n")
    out, n = pc.check_guard_exits(md, u, snap)
    assert "without reporting" not in out and "returns early" in out


def test_4_no_failure_signal_goes_when_the_block_calls():
    u, snap = _guard_world(CALL_BLOCK)
    out, n = pc.check_guard_exits("`discardAndReload` receives no failure signal when stale.\n", u, snap)
    assert out.strip() == ""


def test_4_without_reporting_an_error_is_kept_for_a_bare_return():   # must not fire
    u, snap = _guard_world(CALL_BLOCK.replace("    setReloadError(true);\n", ""))
    md = "`discardAndReload` exits without reporting an error when stale.\n"
    assert pc.check_guard_exits(md, u, snap) == (md, 0)


# ---- Item 5: soft delete ------------------------------------------------------------------------------------------

TASKS = "modules/tasks/public.py"
ROUTES = "modules/tasks/routes.py"
ACC = "core/auth/service.py"
SOFT = "\n".join(["def delete_task(session, task):", "    task.deleted_at = now()", "    task.revision += 1",
                  "    session.flush()"])
ROUTE = "\n".join(["def delete_task(task_id):", "    return service.delete_task(task_id)"])
HARD = "\n".join(["def erase_owner(session, owner):", "    session.delete(owner)"])


def _soft_world():
    return world({TASKS: SOFT, ROUTES: ROUTE, ACC: HARD},
                 [(TASKS, "delete_task", 1, 4), (ROUTES, "delete_task", 1, 2), (ACC, "erase_owner", 1, 2)])


def test_5_row_is_removed_for_a_function_that_only_sets_deleted_at():   # audit key_flows :111
    u, snap = _soft_world()
    md = "`delete_task` loads the task, then updates its attributes before the row is removed.\n"
    out, n = pc.check_soft_delete(md, u, snap)
    assert n == 1 and out.strip() == ""


def test_5_the_true_part_of_a_longer_sentence_stays():
    u, snap = _soft_world()
    md = "`delete_task` bumps the revision; the row is then deleted.\n"
    out, n = pc.check_soft_delete(md, u, snap)
    assert "bumps the revision" in out and "deleted" not in out


def test_5_real_hard_delete_is_kept():   # must not fire: key_flows :164
    u, snap = _soft_world()
    md = "`erase_owner` runs and the `Owner` row is deleted with `session.delete(owner)`.\n"
    assert pc.check_soft_delete(md, u, snap) == (md, 0)


def test_5_sentence_that_says_soft_is_kept():
    u, snap = _soft_world()
    md = "`delete_task` marks the task and the row is soft-deleted through `deleted_at`.\n"
    assert pc.check_soft_delete(md, u, snap) == (md, 0)


def test_5_no_function_named_keeps_the_sentence():
    u, snap = _soft_world()
    md = "The row is removed when the user confirms.\n"
    assert pc.check_soft_delete(md, u, snap) == (md, 0)


# ---- Item 3: "each feature has a web UI module and a backend module" -------------------------------------------------

def _tree(*paths):
    return world({p: "x = 1\n" for p in paths})


VIEW = ("apps/web/src/modules/account/a.ts", "apps/web/src/modules/goals/api.ts", "apps/web/src/modules/tasks/api.ts",
        "modules/goals/routes.py", "modules/tasks/routes.py", "core/auth/routes.py")


def test_3_web_tasks_sentence_goes_when_a_web_module_has_no_backend_module():   # audit web tasks :24
    u, snap = _tree(*VIEW)
    md = ("The module lives in `apps/web/src/modules/tasks/`. The repository follows a modular layout in which each "
          "feature has a web UI module and a backend module. This page covers only the web side.\n")
    out, n = pc.check_generalisations(md, snap)
    assert n == 1 and "each feature" not in out and "This page covers only the web side." in out
    assert "The module lives in" in out


def test_3_web_goals_sentence_goes():   # audit web goals :31
    u, snap = _tree(*VIEW)
    md = ("This page follows the shared architecture, in which each feature has a web UI module with a client API "
          "wrapper and barrel exports, paired with a separate backend module. The backend goals module is documented "
          "elsewhere.\n")
    out, n = pc.check_generalisations(md, snap)
    assert out.strip() == "The backend goals module is documented elsewhere."


def test_3_index_item_keeps_the_part_before_the_claim():   # audit index--architecture
    u, snap = _tree(*VIEW)
    md = ("- [Architecture](architecture): Describes the modular style: each feature has a web UI module with a "
          "client API wrapper and barrel exports, and a backend module with a facade or service layer. Shared "
          "authentication sits in a separate core package.\n")
    out, n = pc.check_generalisations(md, snap)
    assert out.startswith("- [Architecture](architecture): Describes the modular style.")
    assert "each feature" not in out and "Shared authentication sits" in out


def test_3_claim_stays_when_every_web_module_has_a_backend_module():
    u, snap = _tree("apps/web/src/modules/goals/api.ts", "modules/goals/routes.py")
    md = "Each feature has a web UI module and a backend module.\n"
    assert pc.check_generalisations(md, snap) == (md, 0)


def test_3_claim_stays_without_a_second_side_in_the_snapshot():
    u, snap = _tree("apps/web/src/modules/goals/api.ts")
    md = "Each feature has a web UI module and a backend module.\n"
    assert pc.check_generalisations(md, snap) == (md, 0)


def test_3_overview_sentence_about_web_modules_only_is_kept():   # audit overview :105, must not fire
    u, snap = _tree(*VIEW)
    md = "Each web module has a client API wrapper and public barrel exports.\n"
    assert pc.check_generalisations(md, snap) == (md, 0)


# ---- Item 6: a Sources line whose cites sit in the next paragraph -------------------------------------------------

def test_6_sources_lines_before_their_paragraphs_move_down_even_when_the_last_has_no_home():   # audit overview Main Flows
    text = "\n".join(["def login(x):", "    return x", "", "def google_status(x):", "    return x", "",
                      "def list_goals(x):", "    return x"])
    u, _ = world({"app/r.py": text}, fns=[("app/r.py", "login", 1, 2), ("app/r.py", "google_status", 4, 5),
                                          ("app/r.py", "list_goals", 7, 8)])
    md = ("The flows fall into groups.\n\nSources: [app/r.py:1-2]()\n\n"
          "Sign-in starts with `login` on POST.\n\nSources: [app/r.py:4-5]()\n\n"
          "Google status uses `google_status` on GET.\n\nSources: [app/r.py:7-8]()\n\n"
          "Goal flows run through `/api/v1/goals`.\n")
    out, n = pc.realign_sources(md, u)
    assert out.index("Sign-in starts") < out.index("[app/r.py:1-2]") < out.index("Google status uses")
    assert out.index("Google status uses") < out.index("[app/r.py:4-5]")
    assert n >= 2


def test_6_line_under_its_own_paragraph_stays():   # must not fire
    text = "def login(x):\n    return x\n"
    u, _ = world({"app/r.py": text}, fns=[("app/r.py", "login", 1, 2)])
    md = "Sign-in starts with `login` on POST.\n\nSources: [app/r.py:1-2]()\n"
    assert pc.realign_sources(md, u) == (md, 0)


def test_1_kept_it_also_takes_the_code_subject_of_the_removed_sentence():   # audit core-auth #41
    a = "`_google_link_branch` returns `None` after a rollback when the owner cannot be locked."
    b = "It also returns `None` when the subject or identity ownership check fails."
    md = f"{a} {b} Tail stays.\n"
    out = pc._remove_units(md, [(0, len(a))], "guard", None)
    assert out == "`_google_link_branch` also returns `None` when the subject or identity ownership check fails. Tail stays.\n"


def test_5_route_decorator_named_delete_is_not_a_delete_call():
    route = "\n".join(['@router.delete("/{task_id}")', "def delete_task(task_id):", "    return service.delete_task(task_id)"])
    u, snap = world({TASKS: SOFT, ROUTES: route}, [(TASKS, "delete_task", 1, 4), (ROUTES, "delete_task", 1, 3)])
    out, n = pc.check_soft_delete("`delete_task` loads the task before the row is removed.\n", u, snap)
    assert n == 1 and out.strip() == ""
