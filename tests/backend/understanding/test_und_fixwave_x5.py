"""Fix wave X5: Shown binding by trigger component, rule merge, polarity, remap per use case, dedupe statement, dead guards, placeholders."""
import pytest

from api.services.wiki.understanding.fn_rules import Rule
from api.services.wiki.understanding.model import Fact


def _world(tmp_path, files, texts=(("task.updateFailed", "Task update failed."), ("task.writeFailed", "Could not save the task changes."),
                                  ("goal.conflictDraftRetained", "Draft kept."))):
    from api.services.wiki.understanding.model import FileMeta, Understanding
    (tmp_path / "ui").mkdir(parents=True, exist_ok=True)
    for name, lines in files.items():
        (tmp_path / "ui" / name).write_text("\n".join(lines), encoding="utf-8")
    facts = [Fact(kind="ui.text", key=f"k{i}", path="l/en.json", start=i, end=i, attrs={"key": k, "text": t, "lang": "en"})
             for i, (k, t) in enumerate(texts, 1)]
    u = Understanding(root=str(tmp_path), facts=facts)
    u.files = {f"ui/{n}": FileMeta(lines=len(v), sha256="x", kind="code", component="ui", is_test=False) for n, v in files.items()}
    return u


LIST = ["function List(vm) {", "  const { toggle } = vm;", "  return (<>", "    {toggle.error && (", "      <p>{t('task.updateFailed')}</p>", "    )}", "  </>);", "}",
        "function useVm() {", "  const toggle = useMutation({ mutationFn: (v) => updateTask(v) });", "  return { toggle };", "}"]
FORM = ["function Form() {", "  const mutation = useMutation({ mutationFn: (v) => updateTask(v) });",
        "  const note = mutation.error instanceof ApiError && mutation.error.status === 409 ? t('goal.conflictDraftRetained') : null;",
        "  return (<>", "    {mutation.error && (", "      <p>{t('task.writeFailed')}</p>", "    )}", "    {note}", "  </>);", "}"]


# ---------- 1: Shown text binds to the component of the use case's own trigger ----------

def test_x5_1_one_text_of_another_screen_is_never_borrowed(tmp_path):
    from api.services.wiki.understanding.ui_errors import one_error_text
    u = _world(tmp_path, {"list.tsx": LIST, "form.tsx": FORM})
    both = ["ui/list.tsx", "ui/form.tsx"]
    # the slice17 defect: the task-form use case showed the task list's single onError text
    hit = one_error_text(u, "en", both, {"updateTask"}, {"updateTask"}, {"ui/form.tsx"})
    assert hit and hit[1] == "task.writeFailed"            # its own component's text
    assert one_error_text(u, "en", both, {"updateTask"}, {"updateTask"}, set()) is None   # no trigger component found: nothing
    # round-7/X4-1b fix kept: the list use case gets the list text
    hit = one_error_text(u, "en", both, {"updateTask"}, {"updateTask"}, {"ui/list.tsx"})
    assert hit and hit[1] == "task.updateFailed"
    assert one_error_text(u, "en", ["ui/list.tsx"], {"updateTask"}, {"updateTask"})[1] == "task.updateFailed"   # no trigger given: as before


def test_x5_1_status_text_bound_to_the_call_needs_the_trigger_component(tmp_path):
    from api.services.wiki.understanding.ui_errors import find_ui_text
    u = _world(tmp_path, {"list.tsx": LIST, "form.tsx": FORM})
    args = (u, "en", ["ui/list.tsx", "ui/form.tsx"], [], "x", None, lambda p, n: False, [409], {"updateTask"}, {"updateTask"}, set())
    assert find_ui_text(*args, {"ui/form.tsx"})[0] == "Draft kept."     # X4 1c kept: the component is the trigger's
    assert find_ui_text(*args, {"ui/list.tsx"}) is None                  # a component the trigger does not reach: never borrowed
    assert find_ui_text(*args, set()) is None                            # trigger component not found: no text
    assert find_ui_text(*args)[0] == "Draft kept."                       # callers that give no trigger: unchanged


# ---------- 3: Enabled / Disabled follows the prop the code wrote ----------

def _enable_fact(tmp_path, lines, cond, start=1):
    from api.services.wiki.understanding.model import FileMeta, Understanding
    (tmp_path / "ui").mkdir(parents=True, exist_ok=True)
    (tmp_path / "ui" / "f.tsx").write_text("\n".join(lines), encoding="utf-8")
    u = Understanding(root=str(tmp_path), facts=[])
    u.files = {"ui/f.tsx": FileMeta(lines=len(lines), sha256="x", kind="code", component="ui", is_test=False)}
    return u, Fact(kind="ui.enable_condition", key="e", path="ui/f.tsx", start=start, end=start, attrs={"action": "S#go", "condition_text": cond, "kind": "enabled"})


@pytest.mark.parametrize("line,cond,prop", [
    ("<Button disabled={refreshing} onClick={load}>Load current task</Button>", "refreshing", "disabled"),
    ("<Button disabled={!ready || change.isPending} type=\"submit\">", "!ready || change.isPending", "disabled"),
    ("<Button disabled={disabled} onClick={edit}>", "disabled", "disabled"),
    ("<Button enabled={canSave}>", "canSave", "enabled"),
    ("<Button onClick={go}>", "canSave", ""),
    ("<Button disabled={save.isPending} onClick={dismiss}>", "!save.isPending", "enabled"),                  # the extractor gave the enabling form
    ("<Button disabled={reloadPending || retrying}>", "not (reloadPending || retrying)", "enabled"),
    ("<Button disabled={pending || !confirmationReady(a, b)}>", "!pending && confirmationReady(a, b)", ""),   # De Morgan: unknown, the extractor's word stays
    ("<Button disabled={!ready || deletion.isPending}>", "ready", ""),                                          # a different expression
    ("<Button enabled={canSave}>", "!canSave", "disabled"),
])
def test_x5_3_enable_prop_is_read_from_the_source(tmp_path, line, cond, prop):
    from api.services.wiki.understanding.ui_errors import enable_prop
    u, f = _enable_fact(tmp_path, [line], cond)
    assert enable_prop(u, f) == prop


def test_x5_3_a_multi_line_disabled_expression_and_a_cut_expression(tmp_path):
    from api.services.wiki.understanding.ui_errors import enable_prop
    lines = ["<Button", "  type=\"button\"", "  disabled={", "    disabledConfirm ||", "    writesPending ||", "    !deleteIntent ||",
             "    deleteIntent.revision !== current?.revision", "  }", "  onClick={go}", ">"]
    full = "disabledConfirm || writesPending || !deleteIntent || deleteIntent.revision !== current?.revision"
    u, f = _enable_fact(tmp_path, lines, full, start=3)
    assert enable_prop(u, f) == "disabled"
    f.attrs["condition_text"] = "disabledConfirm || writesPending || !deleteIntent"   # the extractor kept the first operands
    assert enable_prop(u, f) == "disabled"


@pytest.mark.parametrize("expr,prop,cell", [
    ("refreshing", "disabled", "Disabled when refreshing is set"),
    ("!ready || change.isPending", "disabled", "Disabled when not ready or change is in progress"),
    ("disabledConfirm || writesPending || x.y(1)", "disabled", "Disabled when `disabledConfirm || writesPending || x.y(1)`"),
    ("disabled", "disabled", "Disabled when `disabled`"),
    ("!ready || change.isPending", "", "Enabled when not ready or change is in progress"),   # prop unknown: the X4 text is kept
    ("canSave", "enabled", "Enabled when can save is set"),
])
def test_x5_3_mock_cell_word_follows_the_prop(expr, prop, cell):
    from api.services.wiki.understanding.fn_mock import MockAction, MockScreen, mock_table
    m = MockScreen(key="S", label="S", route="")
    m.actions = [MockAction("Go", False, expr, [], "x", prop)]
    row = mock_table(m, str, lambda x: f"`{x}`", lambda x: x)[2]
    assert cell in row
    assert ("Enabled when" in row) is cell.startswith("Enabled")


def test_x5_3_precondition_of_a_disabled_prop_is_not_worded_as_enabled():
    from api.services.wiki.understanding.fn_pages import PageBuilder
    off = PageBuilder._pre_text(None, {"kind": "enable", "condition": "refreshing", "prop": "disabled"})   # type: ignore[arg-type]
    on = PageBuilder._pre_text(None, {"kind": "enable", "condition": "ready", "prop": ""})   # type: ignore[arg-type]
    assert off == "The action is disabled when: refreshing." and on == "The action is enabled only when: ready."


# ---------- 7: placeholders ----------

def test_x5_7_a_route_path_keeps_its_param_in_a_code_span():
    from api.services.wiki.understanding.fn_pages import polish
    out = polish("| UC-AUT-08 | DELETE /api/v1/auth/sessions/{session_id} | open |\nMark {title} {state}")
    assert "`DELETE /api/v1/auth/sessions/{session_id}`" in out
    assert "(session id)" not in out
    assert "Mark (title) (state)" in out      # X4 2b kept: a UI placeholder is still one style
    assert polish("`DELETE /a/{id}` and GET /b/{x_id}") == "`DELETE /a/{id}` and `GET /b/{x_id}`"   # once: no nested spans


def test_x5_7_placeholder_already_in_parentheses_is_not_doubled():
    from api.services.wiki.understanding.textutil import placeholders_in_words as p
    assert p("Proposed milestones ({count})") == "Proposed milestones (count)"
    assert p("Proposed tasks ( {task_count} )") == "Proposed tasks (task count)"
    assert p("Expected revision {expected_revision} but task is at {task.revision}") == "Expected revision (expected revision) but task is at (revision)"
    assert p("DELETE /a/{session_id} and `x {y}`") == "DELETE /a/{session_id} and `x {y}`"   # route path and code are left alone


def test_x5_7_mock_label_with_a_count_placeholder():
    from api.services.wiki.understanding.fn_mock import esc
    assert esc("Proposed milestones ({count})") == "Proposed milestones (count)"


# ---------- 6: a raise that an earlier exit on the same variable already covers cannot fire ----------

def _dead_guards(tmp_path, svc, guards):
    from test_und_fixwave_w import _dead, _world
    return _dead(_world(tmp_path, ["async def create(body):", "    await make(body)"], svc, [("make", 2)], guards))


COVERED = ["async def make(token):", "    operation = (await load(token)) if token else None", "    if operation is None:",
           "        raise HTTPException(404, 'gone')", "    if token is None:", "        raise RuntimeError('invariant')"]


def test_x5_6_uc_acc_02_shape_the_404_exit_covers_the_missing_token_raise(tmp_path):
    guards = {"g404": ("make", 3, 4, "gone"), "grt": ("make", 5, 6, "invariant")}
    assert _dead_guards(tmp_path, COVERED, guards) == {"grt"}      # the 404 exit stays


@pytest.mark.parametrize("svc,expect", [
    (["def make(x):", "    if not x:", "        raise A('a')", "    if x is None:", "        raise B('b')"], {"b"}),
    (["def make(x):", "    if x:", "        raise A('a')", "    if x:", "        raise B('b')"], {"b"}),   # same truthiness, same name
    (["def make(a, b):", "    if a or b:", "        raise A('a')", "    if not b:", "        raise B('b')"], set()),   # after the exit b is falsy, so `not b` fires: not dead
    (["def make(x, y):", "    if not x:", "        raise A('a')", "    if y is None:", "        raise B('b')"], set()),   # another name
    (["def make(x):", "    if x:", "        raise A('a')", "    if x is None:", "        raise B('b')"], set()),   # opposite: falsy x may still be None
])
def test_x5_6_same_name_truthiness_only(tmp_path, svc, expect):
    guards = {"a": ("make", 2, 3, "a"), "b": ("make", 4, 5, "b")}
    got = _dead_guards(tmp_path, svc, guards)
    assert got == expect


def test_x5_6_other_invariants_are_not_proved_dead(tmp_path):
    # UC-AUT-01 E4 / UC-OWN-01 E7: a raise below a derived flag stays (no sound rule)
    svc = ["def make(cookie):", "    token = cookie.split('.')[0] if cookie else None", "    ok = bool(token and valid(token))",
           "    if ok:", "        if token is None:", "            raise RuntimeError('x')"]
    assert _dead_guards(tmp_path, svc, {"g": ("make", 5, 6, "x")}) == set()


# ---------- 2: two raise sites are one rule / one row only when message, status and condition are all equal ----------

THROTTLE_ROUTES = ["async def create(body):", "    await per_address(body.a)", "    await lock_ttl(body.b)", "    await same_again(body.c)", "    await other_status(body.d)"]
THROTTLE_SVC = ["def per_address(n):", "    if n > 5:", "        raise HTTPException(status_code=429, detail='Too many authentication attempts')",
                "def lock_ttl(ttl):", "    if ttl > 0:", "        raise HTTPException(status_code=429, detail='Too many authentication attempts')",
                "def same_again(count):", "    if self.n > 5:", "        raise HTTPException(status_code=429, detail='Too many authentication attempts')",
                "def other_status(n):", "    if n > 5:", "        raise HTTPException(status_code=503, detail='Too many authentication attempts')"]
THROTTLE_GUARDS = {"a": ("per_address", 2, 3, "Too many authentication attempts"), "b": ("lock_ttl", 5, 6, "Too many authentication attempts"),
                   "c": ("same_again", 8, 9, "Too many authentication attempts"), "d": ("other_status", 11, 12, "Too many authentication attempts")}


def _throttle_world(tmp_path):
    from test_und_fixwave_w import _world
    u = _world(tmp_path, THROTTLE_ROUTES, THROTTLE_SVC, [("per_address", 2), ("lock_ttl", 3), ("same_again", 4), ("other_status", 5)], THROTTLE_GUARDS)
    for f in u.facts_of("rule.guard"):
        f.attrs["condition_text"] = {"a": "n > 5", "b": "ttl > 0", "c": "self.n > 5", "d": "n > 5"}[f.key]
    return u


def test_x5_2a_same_message_different_condition_or_status_are_separate_rules(tmp_path):
    from api.services.wiki.understanding.brief import build_skeleton
    from api.services.wiki.understanding.fn_rules import merge_rules
    u = _throttle_world(tmp_path)
    rules, _ = merge_rules(u, build_skeleton(u))
    by_fact = {fid: r for r in rules for fid in r.facts}
    ids = {k: by_fact[next(f.id for f in u.facts if f.key == k)].id for k in "abcd"}
    assert ids["a"] == ids["c"]                       # message, status and condition (receiver dropped) are equal: one rule
    assert len({ids["a"], ids["b"], ids["d"]}) == 3   # another condition (the lock TTL) and another status: their own rules


def test_x5_2a_each_raise_site_on_the_path_keeps_its_own_row(tmp_path):
    from test_und_fixwave_w import _uc
    uc = _uc(_throttle_world(tmp_path))
    rows = [x for x in uc.exceptions if x.outcome == "Too many authentication attempts"]
    assert {r.facts[0] for r in rows} and len(rows) >= 3
    assert any("ttl > 0" in (x.condition or "") for x in rows) and any("n > 5" in (x.condition or "") for x in rows)


def test_x5_2a_x4_merge_of_equal_statements_is_kept():
    from api.services.wiki.understanding.fn_rules import Rule, _merge_same_statement
    mk = lambda i, c: Rule(id=str(i), source="validation", merge_key=str(i), target="title", constraint="max_length", statement="Title must be at most 5 characters.")   # noqa: E731
    assert len(_merge_same_statement([mk(1, 0), mk(2, 0)])) == 1


def test_x5_2c_a_response_validator_is_never_the_twin_of_a_request_guard(tmp_path):
    """Edit goal E12 / Accept E14: the request guard and the response projection's validator carry one message; both rules stay."""
    from api.services.wiki.understanding.brief import build_skeleton
    from api.services.wiki.understanding.fn_rules import merge_rules
    from test_und_fixwave_w import _world
    msg = "A goal may contain at most 100 references"
    svc = ["def request_guard(items):", "    if len(items) > 100:", f"        raise HTTPException(status_code=422, detail='{msg}')",
           "class GoalRead:", "    def check(self):", "        if len(self.items) > 100 or self.extra:", f"            raise ValueError('{msg}')"]
    u = _world(["async def create(body):", "    await request_guard(body)"] and tmp_path, ["async def create(body):", "    await request_guard(body)"], svc,
               [("request_guard", 2)], {"req": ("request_guard", 2, 3, msg), "resp": ("check", 6, 7, msg)})
    for f in u.facts_of("rule.guard"):
        f.attrs["condition_text"] = {"req": "len(items) > 100", "resp": "len(self.items) > 100 or self.extra"}[f.key]
    rules, _ = merge_rules(u, build_skeleton(u))
    assert len([r for r in rules if r.message == msg]) == 2


# ---------- 4: the use case on a catch-and-reraise path lists the remapped answer; the catalogue keeps the raised text ----------

def test_x5_4_use_case_lists_the_remapped_statement_the_catalogue_keeps_the_raised_text(tmp_path):
    from api.services.wiki.understanding.fn_phrase import _apply_remaps, remap_rule_info
    from test_und_fixwave_x1 import _remap_world
    u, rules, ucs = _remap_world(tmp_path)
    [rule] = [r for r in rules if r.source == "guard"]
    rule.statement = 'Rejected with "bad input" when the value is empty'
    login = ucs[0]                                                  # its path remaps the guard to 422 "Invalid filters"
    other = login.model_copy(deep=True, update={"id": "UC-GEN-99", "exceptions": []})   # another use case: raised text, no remap
    _apply_remaps(rules, [login, other], "en")
    assert rule.statement.startswith('Rejected with "bad input"')   # catalogue: the use cases differ, raised text kept
    for uc in (login, other):
        uc.rule_info = {rule.id: {"statement": rule.statement, "form": "reject", "condition": ""}}
    remap_rule_info(login, {rule.id: rule}, "en")
    remap_rule_info(other, {rule.id: rule}, "en")
    assert login.rule_info[rule.id]["statement"] == 'Rejected with "Invalid filters" (HTTP 422) when the value is empty'
    assert other.rule_info[rule.id]["statement"].startswith('Rejected with "bad input"')
    assert rule.statement.startswith('Rejected with "bad input"') and not rule.user_message


# ---------- 5: the dedupe proof holds: the statement loses its "repeat / duplicate" clause ----------

@pytest.mark.parametrize("clause,expect", [
    ("the list has more than 100 entries or repeats a task ID", "the list has more than 100 entries"),
    ("more than 100 entries, or any task ID appears more than once", "more than 100 entries"),
    ("it holds duplicate goal IDs or more than two distinct goals", ""),   # every clause names repeats/distinct: nothing left
    ("the list has more than 100 entries", "the list has more than 100 entries"),
    ("the value is \"unique\" or empty", "the value is \"unique\" or empty"),   # quoted text is never read
])
def test_x5_5_strip_dedupe_clause(clause, expect):
    from api.services.wiki.understanding.fn_phrase import strip_dedupe_clause
    assert strip_dedupe_clause(clause) == expect


def test_x5_5_statement_after_the_model_drops_the_clause_when_the_proof_holds_and_keeps_it_otherwise():
    from api.services.wiki.understanding.fn_phrase import _guard_statement, strip_dedupe_clause
    r = Rule(id="BR-X-01", source="guard", merge_key="k", message="A goal may link at most 100 unique milestone tasks", dead_clauses=["len(set(ids)) != len(ids)"])
    text = "the list has more than 100 entries or repeats a task ID"
    assert _guard_statement(r, strip_dedupe_clause(text), "en") == 'Rejected with "A goal may link at most 100 unique milestone tasks" when the list has more than 100 entries'
    assert _guard_statement(r, strip_dedupe_clause("any task ID repeats"), "en") == 'Rejected with "A goal may link at most 100 unique milestone tasks"'   # code-built fallback
    unproven = Rule(id="BR-X-02", source="guard", merge_key="k", message="m")
    assert not unproven.dead_clauses   # the clause is only stripped when `dead_clauses` is set (no proof: the model text stays)


def test_x5_5_phrase_rules_strips_the_clause_only_where_the_proof_holds():
    import asyncio
    import json
    import re as _re
    from api.services.wiki.understanding.fake import FakeLLM
    from api.services.wiki.understanding.fn_phrase import phrase_rules
    from api.services.wiki.understanding.llm import Run
    from api.services.wiki.understanding.model import Understanding
    mk = lambda i, dead: Rule(id=i, source="guard", merge_key=i, message=f"limit {i}", condition_text="len(ids) > 100 or len(set(ids)) != len(ids)",   # noqa: E731
                              form="reject", facts=[], dead_clauses=dead)
    proven, unproven = mk("BR-X-01", ["len(set(ids)) != len(ids)"]), mk("BR-X-02", [])
    said = "more than 100 entries are given or a task ID repeats"
    llm = FakeLLM({"rule.phrase": lambda p: json.dumps({"items": [{"id": i, "text": said} for i in _re.findall(r'<rule id="([^"]*)"', p)]})})
    asyncio.run(phrase_rules(Run.create(llm), [proven, unproven], Understanding(root="."), "en"))
    assert proven.statement == 'Rejected with "limit BR-X-01" when more than 100 entries are given'
    assert unproven.statement == f'Rejected with "limit BR-X-02" when {said}'


def _orphan_world(tmp_path, second_caller):
    from test_und_fixwave_w import _world
    svc = ["def handled(x):", "    return x",
           "def other(xs):", "    orphan(list(dict.fromkeys(xs)))",
           "def orphan(ids):", "    if len(ids) > 100 or len(set(ids)) != len(ids):", "        raise ValueError('A goal may link at most 100 unique tasks')",
           *second_caller]
    calls = [("handled", 2), ("other", "orphan", 4)] + ([("again", "orphan", 9)] if second_caller else [])
    return _world(tmp_path, ["async def create(body):", "    await handled(body)"], svc, calls,
                  {"g": ("orphan", 6, 7, "A goal may link at most 100 unique tasks")})


def test_x5_5_a_guard_no_walk_reaches_is_judged_on_every_caller_of_its_function(tmp_path):
    from api.services.wiki.understanding.brief import build_skeleton
    from api.services.wiki.understanding.fn_rules import merge_rules
    from api.services.wiki.understanding.fn_usecases import build_use_cases
    for second, dropped in (([], True), (["def again(ys):", "    orphan(ys)"], False)):
        u = _orphan_world(tmp_path / str(dropped), second) if (tmp_path / str(dropped)).mkdir() is None else None
        rules, _ = merge_rules(u, build_skeleton(u))
        build_use_cases(u, build_skeleton(u), rules)
        [r] = [x for x in rules if x.source == "guard"]
        assert bool(r.dead_clauses) is dropped, r.condition_text
        assert ("set(" in (r.condition_text or "")) is not dropped


# ---------- 8: a stage chain handed on by helper functions is drawn in order ----------

CHAIN = '''
async def run(phase):
    if phase == "queued":
        phase = "auxiliary"
    if phase == "auxiliary":
        return await _stage(erase_aux, "remote")
    if phase == "shared":
        return await _erase_shared()
    if phase == "database":
        return await _erase_database()
    if phase == "references":
        return await _erase_references()
    if phase == "verify":
        return await _verify()
    raise ValueError("unknown")

async def _erase_shared():
    return Progress("database") if done else Progress("shared", cursor)

async def _erase_database():
    return Progress("references") if done else Progress("database", {"table": 1})

async def _erase_references():
    return Progress("verify")

async def _verify():
    return Progress("verify", complete=True)

async def worker(operation):
    await run(operation.phase)
    if progress.complete:
        operation.phase = "complete"
'''


def test_x5_8_stage_chain_is_drawn_through_the_helpers_each_branch_calls():
    from api.services.wiki.understanding.lifecycle import scan_field
    scan = scan_field({"core/cleanup.py": CHAIN}, "AccountDeletionOperation", "phase")
    edges = {(a, b) for a, b, _ in scan.edges}
    assert {("shared", "database"), ("database", "references"), ("references", "verify"), ("verify", "complete")} <= edges
    assert ("queued", "auxiliary") in edges            # X3 8a/8b kept: a direct assignment in a guarded branch
    assert not any(a == b for a, b in edges)           # a stage that stays (`Progress("shared", cursor)`) is no edge
    # a helper called by two guarded branches gives each its own edge; a literal that is no state elsewhere is no edge
    assert ("auxiliary", "remote") not in edges        # "remote" is never compared or assigned: not a state (X3 rule kept)


def test_x5_8_two_helpers_of_one_name_are_not_followed():
    from api.services.wiki.understanding.lifecycle import scan_field
    twice = CHAIN + "\nasync def _erase_shared():\n    return Progress(\"verify\")\n"
    edges = {(a, b) for a, b, _ in scan_field({"a.py": twice}, "AccountDeletionOperation", "phase").edges}
    assert ("shared", "database") not in edges
