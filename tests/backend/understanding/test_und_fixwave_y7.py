"""Fix wave Y7, items 1-4: the rewrite of an invented fact key (Y5/Y6) and the key test.

1 the last segment is used only when it is distinctive (length >= 4, not a stop word or common verb) and it
  occurs as an identifier in the cited lines (not inside a string literal or a comment);
2 a dotted key is real when it occurs as written in the file, as a contiguous chain in code (`a.b.c`,
  `a["b"]["c"]`), or as a translation key of a catalogue; scattered words do not count;
3 a ui.action without `label` resolves `label_key` through the catalogue; unresolved -> humanised last segment;
4 rule 6: a parenthesis is dropped only when the span is neither the subject at sentence start nor the object
  right after a verb.
Echo-free: fixture Understanding and snapshot are small, no model is called."""
from api.services.wiki.understanding.files import SourceFile
from api.services.wiki.understanding.model import Fact, Function, Understanding
from api.services.wiki.understanding.page_checks import check_call_pairs, check_identifiers

P = "core/goals.py"
FN = f"{P}::lock_owned_goal_links"
TEXT = "\n".join([
    "class GoalStore:",                                                          # 1
    "    enabled: bool = True",                                                  # 2
    "",                                                                          # 3
    "def lock_owned_goal_links(goal_ids):",                                      # 4
    "    if len(goal_ids) > 2:",                                                 # 5
    "        raise ValueError('A task mutation may link at most two distinct goals')",  # 6
    "    out = sign_out_now()  # retention kept",                                # 7
    "    message = 'retention is off for hours'",                                # 8
    "    settings = cfg['form']['submit']",                                      # 9
    "    chain = form.submit.label",                                             # 10
    "    validation = load()",                                                   # 11
    "    title = load()",                                                        # 12
    "    required = True",                                                       # 13
    "",
])
SNAP = {P: SourceFile(path=P, text=TEXT, lines=TEXT.split("\n"), sha256="0", kind="code",
                      component="core", is_test=False)}
U = Understanding(
    root="/repo",
    functions={FN: Function(id=FN, name="lock_owned_goal_links", qualified="lock_owned_goal_links", path=P,
                            start=4, end=13)},
    facts=[
        Fact(kind="rule.guard", key="goal_ids_limit_guard", attrs={"condition_text": "len(goal_ids) > 2"},
             path=P, start=5, end=6, fn=FN),
        Fact(kind="config.value", key="goals.enabled", attrs={"name": "enabled"}, path=P, start=2, end=2, fn=FN),
        Fact(kind="config.value", key="orphan.setting", attrs={}, path=P, start=2, end=2),
        Fact(kind="ui.action", key="shell.sign.out", attrs={"handler": "onSignOut"}, path=P, start=7, end=7),
        Fact(kind="ui.action", key="menus.open.profile", attrs={"label_key": "profile.open"},
             path=P, start=2, end=2),
        Fact(kind="ui.action", key="nav.sign.toggleMenu", attrs={"label_key": "nav.sign.toggleMenu"},
             path=P, start=2, end=2),
        Fact(kind="ui.text", key="profile.open", attrs={"key": "profile.open", "text": "Open profile",
                                                        "lang": "en"}, path="locales/en-us/nav.json",
             start=1, end=1),
        Fact(kind="config.value", key="validation.title.required", attrs={}, path=P, start=11, end=13),
        Fact(kind="config.value", key="form.submit.label", attrs={}, path=P, start=10, end=10),
        Fact(kind="config.value", key="cfg.form.submit", attrs={}, path=P, start=9, end=9),
        Fact(kind="config.value", key="retention.hours", attrs={}, path=P, start=8, end=8),
        Fact(kind="ui.text", key="form.title.required", attrs={"key": "form.title.required",
                                                              "text": "Title is required", "lang": "en"},
             path="locales/en-us/form.json", start=1, end=1),
    ],
)


def _check(md: str) -> tuple[str, int, list]:
    rewrites: list = []
    out, n = check_identifiers(md, U, SNAP, None, rewrites)
    return out, n, rewrites


# ---- item 1: the last segment must be distinctive and an identifier in code ----

def test_stop_word_last_segment_is_not_used_as_the_name():
    # `out` is the last segment of `shell.sign.out` and occurs in the cited line, but it is a stop word and short
    out, _, rewrites = _check("Signing out runs `shell.sign.out` now.\n")
    assert all(r["to"] != "`out`" for r in rewrites)
    assert "`out`" not in out


def test_last_segment_inside_a_string_literal_does_not_count():
    # `hours` occurs only inside a string literal (line 8): it is not an identifier in the code
    out, n, rewrites = _check("The count is kept in `retention.hours` only.\n")
    assert rewrites == []
    assert "`retention.hours`" not in out


# ---- item 2: dotted keys are real only as written, as a chain in code, or as a catalogue key ----

def test_dotted_key_written_as_a_chain_in_code_is_kept():
    out, n, rewrites = _check("The label is `form.submit.label` in code.\n")
    assert rewrites == []
    assert "`form.submit.label`" in out and n == 0


def test_dotted_key_written_as_a_bracket_chain_in_code_is_kept():
    out, n, rewrites = _check("The value is `cfg.form.submit` in settings.\n")
    assert rewrites == []
    assert "`cfg.form.submit`" in out and n == 0


def test_key_whose_words_are_scattered_in_the_cited_lines_is_not_real():
    # `validation`, `title` and `required` each occur, on separate lines: no chain, so the key is not known
    out, n, rewrites = _check("Titles are checked with `validation.title.required` first.\n")
    assert "`validation.title.required`" not in out
    assert rewrites == [{"from": "`validation.title.required`", "to": "`required`"}]


def test_key_that_is_a_catalogue_key_is_kept():
    out, n, rewrites = _check("The message is `form.title.required` on save.\n")
    assert rewrites == []
    assert "`form.title.required`" in out and n == 0


# ---- item 3: a ui.action with label_key and no label ----

def test_ui_action_label_key_is_resolved_through_the_catalogue():
    out, _, rewrites = _check("Users press `menus.open.profile` to start.\n")
    assert out == 'Users press the "Open profile" action in `goals.py` to start.\n'
    assert rewrites == [{"from": "`menus.open.profile`", "to": 'the "Open profile" action in `goals.py`'}]


def test_unresolved_label_key_gives_the_humanised_last_segment():
    out, _, rewrites = _check("Users press `nav.sign.toggleMenu` to start.\n")
    assert out == 'Users press the "toggle menu" action in `goals.py` to start.\n'


# ---- item 4: rule 6, a parenthesis is not dropped when the span is the object right after a verb ----

def test_span_in_parentheses_after_a_verb_is_not_dropped_with_the_parentheses():
    out, n, rewrites = _check("The page reads (`orphan.setting`) rows.\n")
    assert rewrites == []
    assert n == 1 and "orphan.setting" not in out


def test_span_in_parentheses_after_a_noun_is_still_dropped():
    out, n, rewrites = _check("Requests are capped (`orphan.setting`) per user.\n")
    assert out == "Requests are capped per user.\n"


# ---- item 6: tasks:128 of the developer audit (a call verb a word before the callee, with a code span between) ----

TP = "modules/tasks/public.py"
TASK_TEXT = "\n".join([
    "def list_tasks(q):",                       # 1
    "    rows = _apply_filters(q)",             # 2
    "    return rows",                          # 3
    "def _apply_filters(q):",                   # 4
    "    return q",                             # 5
    "def _task_goal_locator(t):",               # 6
    "    return t",                             # 7
    "def create_task_in_uow(t):",               # 8
    "    validate_refs(t)",                     # 9
    "    return t",                             # 10
    "def validate_refs(t):",                    # 11
    "    return t",                             # 12
    "def reconcile_task_milestone(g):",         # 13
    "    return g",                             # 14
    "def create_task(t):",                      # 15
    "    return create_task_in_uow(t)",         # 16
    "def export_page(q):",                      # 17
    "    return admit(q)",                      # 18
    "def validate_export_fences(q):",           # 19
    "    return q",                             # 20
    "def admit(q):",                            # 21
    "    return q",                             # 22
    "",
])
TASK_SNAP = {TP: SourceFile(path=TP, text=TASK_TEXT, lines=TASK_TEXT.split("\n"), sha256="0", kind="code",
                            component="tasks", is_test=False)}


def _fn(name: str, s: int, e: int) -> tuple[str, Function]:
    fid = f"{TP}::{name}"
    return fid, Function(id=fid, name=name, qualified=name, path=TP, start=s, end=e)


TU = Understanding(root="/repo", functions=dict([
    _fn("list_tasks", 1, 3), _fn("_apply_filters", 4, 5), _fn("_task_goal_locator", 6, 7),
    _fn("create_task_in_uow", 8, 10), _fn("validate_refs", 11, 12), _fn("reconcile_task_milestone", 13, 14),
    _fn("create_task", 15, 16), _fn("export_page", 17, 18), _fn("validate_export_fences", 19, 20),
    _fn("admit", 21, 22),
]))


def _calls(md: str) -> tuple[str, int]:
    return check_call_pairs(md, TU, TASK_SNAP)


def test_tasks_128_list_tasks_reads_goal_id_through_the_locator_is_removed():
    md = ("Kept start. The `list_tasks` function also reads with cursor paging, and it reads `goal_id` "
          "through `_task_goal_locator` without locking. Kept end.\n")
    out, n = _calls(md)
    assert n == 1 and "_task_goal_locator" not in out and out.startswith("Kept start.")


# ---- item 5: writer hints from facts (the block shown to the writer) ----

from api.services.wiki.understanding.context import _hints, _row  # noqa: E402
from api.services.wiki.understanding.model import Edge  # noqa: E402

SV = "modules/goals/public.py"
SV_TEXT = "\n".join([
    "class GoalService:",                       # 1
    "    async def create_goal(self, data):",   # 2
    "        return await create_goal(data)",   # 3
    "async def create_goal(data):",             # 4
    "    return data",                          # 5
    "",
])
TEST_F = "tests/goals/test_public.py"
ROUTE_F = "modules/goals/routes.py"
HINT_TEXT = "\n".join([
    "from modules.goals.public import GoalService",    # 1
    "def test_service():",                              # 2
    "    GoalService().create_goal({})",                # 3
    "",
])
ROUTE_TEXT = "from modules.goals.public import create_goal\n\nasync def route(d):\n    return await create_goal(d)\n"
SAVE_FN = f"{SV}::GoalService.create_goal"
HUNT = {
    SV: SourceFile(path=SV, text=SV_TEXT, lines=SV_TEXT.split("\n"), sha256="0", kind="code", component="goals",
                   is_test=False),
    TEST_F: SourceFile(path=TEST_F, text=HINT_TEXT, lines=HINT_TEXT.split("\n"), sha256="0", kind="code",
                       component="tests", is_test=True),
    ROUTE_F: SourceFile(path=ROUTE_F, text=ROUTE_TEXT, lines=ROUTE_TEXT.split("\n"), sha256="0", kind="code",
                        component="goals", is_test=False),
}


def _hint_u(route: bool) -> Understanding:
    fns = {SAVE_FN: Function(id=SAVE_FN, name="GoalService.create_goal", qualified="GoalService.create_goal",
                             path=SV, start=2, end=3)}
    edges = [Edge(src=f"{ROUTE_F}::route", dst=SAVE_FN, line=4, kind="call", conf="exact")] if route else []
    return Understanding(root="/repo", functions=fns, edges=edges)


def _write_fact(start: int, end: int, path: str = SV, fn: str | None = SAVE_FN, op: str = "create") -> Fact:
    return Fact(kind="data.effect", key=f"Goal:{op}:x", attrs={"entity": "Goal", "op": op}, path=path,
                start=start, end=end, fn=fn)


def test_function_whose_only_callers_are_tests_is_marked_used_only_by_tests():
    hints = _hints(_write_fact(3, 3), _hint_u(route=False), HUNT, {})
    assert "used only by tests" in hints


def test_function_with_a_non_test_caller_is_not_marked():
    hints = _hints(_write_fact(3, 3), _hint_u(route=True), HUNT, {})
    assert "used only by tests" not in hints


COND_TEXT = "\n".join([
    "def touch(row, now, seen, settings):",                                     # 1
    "    idle = getattr(settings, 'idle', None)",                               # 2
    "    if isinstance(idle, int):",                                            # 3
    "        if now - seen > timedelta(seconds=_LAST_SEEN_TOUCH_SECONDS):",     # 4
    "            row.last_seen_at = now",                                       # 5
    "    row.other = 1",                                                        # 6
    "",
])
COND_SNAP = {"core/auth/deps.py": SourceFile(path="core/auth/deps.py", text=COND_TEXT,
                                             lines=COND_TEXT.split("\n"), sha256="0", kind="code",
                                             component="core", is_test=False)}
COND_U = Understanding(root="/repo", functions={"core/auth/deps.py::touch": Function(
    id="core/auth/deps.py::touch", name="touch", qualified="touch", path="core/auth/deps.py", start=1, end=6)})


def test_write_inside_an_if_gives_its_condition_in_words():
    hints = _hints(_write_fact(5, 5, path="core/auth/deps.py", fn="core/auth/deps.py::touch", op="update"),
                   COND_U, COND_SNAP, {})
    assert "only when now - seen > timedelta(seconds=_LAST_SEEN_TOUCH_SECONDS)" in hints


def test_write_outside_any_if_gets_no_condition():
    hints = _hints(_write_fact(6, 6, path="core/auth/deps.py", fn="core/auth/deps.py::touch", op="update"),
                   COND_U, COND_SNAP, {})
    assert not any(h.startswith("only when") for h in hints)


def test_long_condition_is_cut_at_80_characters():
    long_if = "if " + " and ".join(f"flag_{i}" for i in range(20)) + ":"
    text = "def f():\n    " + long_if + "\n        x.save = 1\n"
    snap = {"a.py": SourceFile(path="a.py", text=text, lines=text.split("\n"), sha256="0", kind="code",
                               component="a", is_test=False)}
    u = Understanding(root="/repo", functions={"a.py::f": Function(id="a.py::f", name="f", qualified="f",
                                                                    path="a.py", start=1, end=3)})
    hints = _hints(_write_fact(3, 3, path="a.py", fn="a.py::f", op="update"), u, snap, {})
    only = next(h for h in hints if h.startswith("only when "))
    assert len(only) - len("only when ") <= 80


UI_TEXT = "\n".join([
    "export function Row({ isAdminViewer, toggleMutation, task }) {",           # 1
    "  return (",                                                              # 2
    "    <Checkbox",                                                           # 3
    "      disabled={isAdminViewer || toggleMutation.isPending}",              # 4
    "      onCheckedChange={() => toggle(task)}",                              # 5
    "    />",                                                                  # 6
    "  );",                                                                    # 7
    "}",                                                                       # 8
    "",
])
UI_SNAP = {"apps/web/task-list.tsx": SourceFile(path="apps/web/task-list.tsx", text=UI_TEXT,
                                               lines=UI_TEXT.split("\n"), sha256="0", kind="code",
                                               component="web", is_test=False)}


def test_disabled_prop_gives_disabled_when_with_the_expression_literally():
    f = Fact(kind="ui.enable_condition", key="toggle", attrs={"action": "toggle"},
             path="apps/web/task-list.tsx", start=4, end=4)
    hints = _hints(f, Understanding(root="/repo"), UI_SNAP, {})
    assert "disabled when isAdminViewer || toggleMutation.isPending" in hints


def test_declared_only_event_keeps_its_row_note():
    f = Fact(kind="messaging.producer", key="task.created", attrs={"topic": "task.created"},
             path="modules/tasks/descriptor.py", start=25, end=25)
    u = Understanding(root="/repo", facts=[f])
    row = _row(f, u.declared_only(f), _hints(f, u, {}, {}))
    assert "declared only; no emit call found" in row
