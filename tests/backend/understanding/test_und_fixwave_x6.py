"""Fix wave X6: Shown binding through props, remap keeps the raise condition, remapped rule ids, guard operand origin,
restated conditions, lost field limit / break arms."""
import pytest

from api.services.wiki.understanding.fn_rules import Rule
from api.services.wiki.understanding.model import Entry, Fact, FileMeta, Function, Understanding


# ---------- 1: the Shown text is bound through the mutation's error value (props, variables), not through the file ----------

API = ["export function deleteTask(id) { return call(id); }", "export function listTasks() { return call(); }"]
DETAIL = [
    "function useTaskDelete() {",                                                     # 1
    "  const remove = useMutation({ mutationFn: (i) => deleteTask(i.id) });",       # 2
    "  const conflict = remove.error instanceof ApiError && remove.error.status === 409;",   # 3
    "  return { remove, conflict };",                                                # 4
    "}",                                                                             # 5
    "function TaskDeleteError({ conflict, error }) {",                              # 6
    "  return <p>{conflict ? t('task.deleteConflict') : t('task.deleteFailed')}</p>;",   # 7
    "}",                                                                             # 8
    "function TaskDetail() {",                                                       # 9
    "  const { remove, conflict } = useTaskDelete();",                              # 10
    "  const other = useMutation({ mutationFn: () => listTasks() });",              # 11
    "  return (<>",                                                                  # 12
    "    {remove.error && <TaskDeleteError conflict={conflict} error={remove.error} />}",   # 13
    "    {other.error && <p>{t('task.otherFailed')}</p>}",                           # 14
    "  </>);",                                                                       # 15
    "}"]
LISTING = ["function TaskList() {", "  const m = useMutation({ mutationFn: (i) => deleteTask(i) });",
           "  return <>{m.error && <p>{t('task.listFailed')}</p>}</>;", "}"]
TEXTS = (("task.deleteConflict", "Revision is stale."), ("task.deleteFailed", "Delete failed."),
         ("task.otherFailed", "Other failed."), ("task.listFailed", "List failed."))


def _ui_world(tmp_path):
    (tmp_path / "ui").mkdir(exist_ok=True)
    files = {"api.ts": API, "detail.tsx": DETAIL, "list.tsx": LISTING}
    for n, v in files.items():
        (tmp_path / "ui" / n).write_text("\n".join(v), encoding="utf-8")
    facts = [Fact(kind="ui.text", key=f"k{i}", path="l/en.json", start=i, end=i, attrs={"key": k, "text": t, "lang": "en"})
             for i, (k, t) in enumerate(TEXTS, 1)]
    fns = {"ui/api.ts::deleteTask": Function(id="ui/api.ts::deleteTask", name="deleteTask", qualified="deleteTask", path="ui/api.ts", start=1, end=1),
           "ui/api.ts::listTasks": Function(id="ui/api.ts::listTasks", name="listTasks", qualified="listTasks", path="ui/api.ts", start=2, end=2),
           "ui/detail.tsx::TaskDetail": Function(id="ui/detail.tsx::TaskDetail", name="TaskDetail", qualified="TaskDetail", path="ui/detail.tsx", start=9, end=16),
           "ui/list.tsx::TaskList": Function(id="ui/list.tsx::TaskList", name="TaskList", qualified="TaskList", path="ui/list.tsx", start=1, end=4)}
    u = Understanding(root=str(tmp_path), facts=facts, functions=fns)
    u.files = {f"ui/{n}": FileMeta(lines=len(v), sha256="x", kind="code", component="ui", is_test=False) for n, v in files.items()}
    return u


def _shown(u, screen, status=409):
    from api.services.wiki.understanding.fn_usecases import UCException, _Ctx, _with_ui_texts
    e = Entry(id="E", kind="ui_action", fact="none", handler="ui/api.ts::deleteTask", screen=screen)
    x = UCException(id="E1", kind="guard", status=status, outcome="", no_data_change=True, facts=[])
    return _with_ui_texts(_Ctx(u, []), [e], {"ui/api.ts::deleteTask"}, [x])[0]


def test_x6_1_text_in_a_sibling_component_that_reads_the_mutation_error_is_bound(tmp_path):
    # the slice18 defect: no `ui.screen` fact for the screen, so the trigger set was empty and nothing was bound
    hit = _shown(_ui_world(tmp_path), "TaskDetail")
    assert hit.ui_text == "Revision is stale." and hit.ui_key == "task.deleteConflict"


def test_x6_1_text_that_reads_another_value_is_not_bound(tmp_path):
    # N11-N21 kept: another component's mutation of the same client function (list.tsx) and another mutation's text
    # of the same file (`other`) never become this use case's text; a screen whose component is unknown gets none
    u = _ui_world(tmp_path)
    assert _shown(u, "TaskDetail", status=422).ui_text == ""
    assert _shown(u, "NoSuchScreen").ui_text == ""
    assert _shown(u, "TaskList", status=422).ui_key == "task.listFailed"   # X4 1b kept: the list use case gets its own single text


HELPER = ["export function ownerFailureKey<M extends string, F extends string>(", "  error: unknown,", "  missingKey: M,", "  fallbackKey: F,",
          "): M | 'ownerAccessDenied' | F {", "  if (error instanceof ApiError && error.status === 404) return missingKey;",
          "  if (error instanceof ApiError && [401, 403].includes(error.status)) return 'ownerAccessDenied';", "  return fallbackKey;", "}"]
FORM = ["function TaskForm() {",
        "  const mutation = useMutation({ mutationFn: (i) => createTask(i) });",
        "  const saveError = t(ownerFailureKey(mutation.error, 'task.ownerMissing', 'task.writeFailed'));",
        "  return <p>{saveError}</p>;", "}"]


def _form_world(tmp_path):
    u = _ui_world(tmp_path)
    for n, v in {"form.tsx": FORM, "owner.ts": HELPER}.items():
        (tmp_path / "ui" / n).write_text("\n".join(v), encoding="utf-8")
        u.files[f"ui/{n}"] = FileMeta(lines=len(v), sha256="x", kind="code", component="ui", is_test=False)
    u.functions["ui/api.ts::createTask"] = Function(id="ui/api.ts::createTask", name="createTask", qualified="createTask", path="ui/api.ts", start=3, end=3)
    u.functions["ui/form.tsx::TaskForm"] = Function(id="ui/form.tsx::TaskForm", name="TaskForm", qualified="TaskForm", path="ui/form.tsx", start=1, end=5)
    u.facts.append(Fact(kind="ui.text", key="k9", path="l/en.json", start=9, end=9, attrs={"key": "task.writeFailed", "text": "Could not save.", "lang": "en"}))
    return u


def test_x6_1_text_assigned_from_the_mutation_error_through_a_helper_is_bound(tmp_path):
    # create task Shown (task.writeFailed): `const saveError = t(ownerFailureKey(mutation.error, 'a', 'b'))`
    from api.services.wiki.understanding.fn_usecases import UCException, _Ctx, _with_ui_texts
    u = _form_world(tmp_path)
    e = Entry(id="E", kind="ui_action", fact="none", handler="ui/api.ts::createTask", screen="TaskForm")
    ctx = _Ctx(u, [])
    mk = lambda status: UCException(id="E1", kind="guard", status=status, outcome="", no_data_change=True, facts=[])   # noqa: E731
    assert _with_ui_texts(ctx, [e], {"ui/api.ts::createTask"}, [mk(422)])[0].ui_text == "Could not save."
    assert _with_ui_texts(ctx, [e], {"ui/api.ts::createTask"}, [mk(404)])[0].ui_text == ""    # the helper answers 404 with its other key
    # another screen's mutation of another function: the text is not bound to a use case that does not call it
    e2 = Entry(id="E", kind="ui_action", fact="none", handler="ui/api.ts::deleteTask", screen="TaskForm")
    assert _with_ui_texts(ctx, [e2], {"ui/api.ts::deleteTask"}, [mk(422)])[0].ui_text == ""


def test_x6_6c_an_exception_row_without_a_client_text_shows_a_dash_not_an_empty_cell():
    from api.services.wiki.understanding.fn_pages import PageBuilder
    from types import SimpleNamespace

    from api.services.wiki.understanding.fn_usecases import UCException
    uc = SimpleNamespace(exceptions=[UCException(id="E1", kind="guard", status=422, outcome="bad", facts=[], no_data_change=True),
                                     UCException(id="E2", kind="guard", status=409, outcome="x", facts=[], no_data_change=True, ui_text="Retry.")])
    rows = PageBuilder.exception_rows(_Rows(), uc, {}, [])
    assert rows[2].split("|")[4].strip() == "—" and rows[3].split("|")[4].strip() == "Retry."


class _Rows:
    lang = "en"
    u = None

    def rule_links(self, _r):
        return ""

    validator_result = staticmethod(lambda x, r=None: str(x.status) + ": " + (r or ""))


# ---------- 2 + 3: remapped rows keep the raise-site condition; the raised rule id leaves the use case's rule list ----------

def _remapped(tmp_path, statement):
    from api.services.wiki.understanding.fn_phrase import remap_rule_info
    from test_und_fixwave_x1 import _remap_world
    u, rules, ucs = _remap_world(tmp_path)
    [rule] = [r for r in rules if r.source == "guard"]
    rule.statement, rule.form, rule.condition_text = statement, "reject", 'getattr(c, "sqlstate", None) == "55P03"'
    uc = ucs[0]
    for x in uc.exceptions:
        x.condition = rule.condition_text   # the raise site's own condition on this path
    uc.rule_info = {rule.id: {"statement": rule.statement, "form": "reject", "condition": rule.condition_text}}
    return rule, uc, remap_rule_info


def test_x6_2_remapped_statement_without_a_clause_takes_the_raise_site_condition(tmp_path):
    # slice18 defect: 'Rejected with "Invalid filters" (HTTP 422)' and nothing after it
    rule, uc, remap = _remapped(tmp_path, 'Rejected with "bad input"')
    remap(uc, {rule.id: rule}, "en")
    assert uc.rule_info[rule.id]["statement"] == 'Rejected with "Invalid filters" (HTTP 422) when `getattr(c, "sqlstate", None) == "55P03"`'
    assert rule.statement == 'Rejected with "bad input"'          # the catalogue keeps the raised text


def test_x6_2_x5_4_the_clause_the_statement_has_is_kept_and_not_doubled(tmp_path):
    rule, uc, remap = _remapped(tmp_path, 'Rejected with "bad input" when the value is empty')
    remap(uc, {rule.id: rule}, "en")
    assert uc.rule_info[rule.id]["statement"] == 'Rejected with "Invalid filters" (HTTP 422) when the value is empty'


def test_x6_3_the_raised_rule_is_not_listed_on_the_use_case_that_remaps_it(tmp_path):
    rule, uc, remap = _remapped(tmp_path, 'Rejected with "bad input" when the value is empty')
    assert rule.id in uc.rules
    remap(uc, {rule.id: rule}, "en")
    assert rule.id not in uc.rules                                 # login: no BR-GEN-42 with the 409 text
    assert rule.id in uc.rule_info                                 # the row still words itself from it


def test_x6_3_a_use_case_with_an_uncaught_row_of_the_rule_keeps_it(tmp_path):
    rule, uc, remap = _remapped(tmp_path, 'Rejected with "bad input" when the value is empty')
    uc.exceptions.append(uc.exceptions[0].model_copy(update={"id": "E9", "caught_by": [], "status": 0}))
    remap(uc, {rule.id: rule}, "en")
    assert rule.id in uc.rules


# ---------- 4: guard operand origin ----------

LOCK_ROUTES = ["async def create(body, session):", "    await upd(session, body)"]
LOCK_SVC = ["async def loc(session, i):", "    return await session.scalar(i)",
            "async def upd(session, payload):", "    locator = await loc(session, 1)",
            "    task = await session.scalar(select(T).with_for_update())", "    check(task, locator, payload.expected)",
            "def check(task, locator, expected):", "    if task.goal_id != locator:", "        raise ValueError('Task link changed')",
            "    if task.rev != expected:", "        raise ValueError('Stale')"]
LOCK_CALLS = [("upd", 2), ("upd", "loc", 4), ("upd", "check", 6)]
LOCK_GUARDS = {"link": ("check", 8, 9, "Task link changed"), "rev": ("check", 10, 11, "Stale")}


def _lock_world(tmp_path):
    from test_und_fixwave_w import _world
    u = _world(tmp_path, LOCK_ROUTES, LOCK_SVC, LOCK_CALLS, LOCK_GUARDS)
    for f in u.facts_of("rule.guard"):
        f.attrs["condition_text"] = {"link": "task.goal_id != locator", "rev": "task.rev != expected"}[f.key]
    return u


def _rule_of(u, key):
    f = next(f for f in u.facts_of("rule.guard") if f.key == key)
    return Rule(id=f"BR-{key}", source="guard", merge_key=key, message=f.attrs["message"], condition_text=f.attrs["condition_text"], form="reject", facts=[f.id])


def test_x6_4_each_operand_is_tagged_one_hop_from_the_caller(tmp_path):
    from api.services.wiki.understanding.origins import guard_operands
    from api.services.wiki.understanding.reach import Reach
    u = _lock_world(tmp_path)
    reach = Reach(u, set(), u.edges)
    link = guard_operands(reach, next(f for f in u.facts_of("rule.guard") if f.key == "link"))
    assert link == {"task.goal_id": ("db", True), "locator": ("db", False)}      # the slice18 case: neither is the request
    rev = guard_operands(reach, next(f for f in u.facts_of("rule.guard") if f.key == "rev"))
    assert rev == {"task.rev": ("db", True), "expected": ("payload", False)}   # round-8 case kept: a request value is the request's


def test_x6_4_supplied_wording_is_refused_only_for_values_not_from_the_request(tmp_path):
    from api.services.wiki.understanding.fn_phrase import _says_supplied, rule_operands
    u = _lock_world(tmp_path)
    text = "the task's goal link differs from the goal reference supplied with the request"
    assert _says_supplied(text, rule_operands(u, _rule_of(u, "link")))
    assert not _says_supplied("the task's goal link differs from the locked one", rule_operands(u, _rule_of(u, "link")))
    assert not _says_supplied("the revision given does not match", rule_operands(u, _rule_of(u, "rev")))   # one operand is the request's


def test_x6_4_two_reads_at_different_points_get_the_code_built_statement(tmp_path):
    import asyncio
    import json
    import re as _re
    from api.services.wiki.understanding.fake import FakeLLM
    from api.services.wiki.understanding.fn_phrase import phrase_rules
    from api.services.wiki.understanding.llm import Run
    u = _lock_world(tmp_path)
    link, rev = _rule_of(u, "link"), _rule_of(u, "rev")
    said = {"BR-link": "the task's goal link differs from the goal reference supplied with the request",
            "BR-rev": "the revision supplied does not match the stored one"}
    llm = FakeLLM({"rule.phrase": lambda p: json.dumps({"items": [{"id": i, "text": said[i]} for i in _re.findall(r'<rule id="([^"]*)"', p)]})})
    asyncio.run(phrase_rules(Run.create(llm), [link, rev], u, "en"))
    assert link.statement == 'Rejected with "Task link changed" when the goal id changed between the first read and the locked read'
    assert rev.statement == 'Rejected with "Stale" when the revision supplied does not match the stored one'   # kept: one operand is from the request


# ---------- 5: a "when" clause that restates the message ----------

def test_x6_5_clause_that_restates_the_message_is_dropped_or_replaced_by_the_raise_site_condition():
    from api.services.wiki.understanding.fn_phrase import _guard_statement
    plain = Rule(id="BR-1", source="guard", merge_key="k", message="Invalid CSRF token")
    assert _guard_statement(plain, "the CSRF token is invalid", "en") == 'Rejected with "Invalid CSRF token"'   # no raise-site condition: omitted
    coded = Rule(id="BR-2", source="guard", merge_key="k", message="Invalid CSRF token", form="reject", condition_text="not _valid_csrf(request, body)")
    assert _guard_statement(coded, "the CSRF token is invalid", "en") == 'Rejected with "Invalid CSRF token" when `not _valid_csrf(request, body)`'


def test_x6_5_a_clause_with_a_word_the_message_lacks_is_kept():
    # earlier fixes kept: N35 "when the CSRF check is enabled and the CSRF cookie is invalid ..." says more than the message
    from api.services.wiki.understanding.fn_phrase import _guard_statement
    r = Rule(id="BR-1", source="guard", merge_key="k", message="Invalid CSRF token", form="reject", condition_text="x")
    said = "the CSRF check is enabled and the CSRF cookie is invalid or the stored hash does not match"
    assert _guard_statement(r, said, "en") == f'Rejected with "Invalid CSRF token" when {said}'
    assert _guard_statement(r, "", "en") == 'Rejected with "Invalid CSRF token"'          # an empty clause is not replaced


# ---------- 6a: Field Limits "Task title at least 1 character" ----------

def test_x6_6a_equal_validation_statements_of_two_entities_stay_two_rules_and_one_entity_still_merges():
    from api.services.wiki.understanding.fn_rules import _merge_same_statement
    mk = lambda i, owner: Rule(id=str(i), source="validation", merge_key=str(i), target="title", constraint="min_length", owner=owner,   # noqa: E731
                               statement="Title must be at least 1 character.", facts=[f"f{i}"])
    goal, create, update = mk(1, "GoalCreate"), mk(2, "TaskCreate"), mk(3, "TaskUpdate")
    out = _merge_same_statement([goal, create, update])
    assert len(out) == 2 and out[0].facts == ["f1"]                 # the slice18 defect: Goal and Task title were one rule
    assert sorted(out[1].facts) == ["f2", "f3"]                     # X4 3 kept: the create and the update class of one entity merge


# ---------- 6b: break arms of a use case whose rows show one client text ----------

def test_x6_6b_rows_with_one_client_text_are_not_one_break_arm():
    from types import SimpleNamespace

    from api.services.wiki.understanding.fn_diagrams import MAX_BREAKS
    from api.services.wiki.understanding.fn_pages import PageBuilder
    from api.services.wiki.understanding.fn_usecases import UCException
    rule = SimpleNamespace(statement='Rejected with "title cannot be cleared"', unworded=False)
    me = SimpleNamespace(rule_by_id={"BR-1": rule})
    rows = [UCException(id=f"E{i}", kind="guard", rule="BR-1", outcome=m, status=422, facts=[], no_data_change=True, ui_text="Task update failed.")
            for i, m in enumerate(["title cannot be cleared", "status cannot be cleared"], 1)]
    pairs = {PageBuilder.exc_text(me, x) for x in rows}
    assert pairs == {("title cannot be cleared", "Task update failed."), ("status cannot be cleared", "Task update failed.")}   # two arms
    assert MAX_BREAKS >= 2
    # a statement that is a condition (not the "Rejected with" form) is still the arm label
    cond = SimpleNamespace(statement="a goal link is missing", unworded=False)
    assert PageBuilder.exc_text(SimpleNamespace(rule_by_id={"BR-1": cond}), rows[0])[0] == "a goal link is missing"
