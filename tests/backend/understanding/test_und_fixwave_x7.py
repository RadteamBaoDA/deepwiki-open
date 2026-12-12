"""Fix wave X7: completeness restored without a wrong statement: remap keeps rules with no raised message, multi-rule rows
keep a condition, bare-local guards say what is not found, an enable expression is not cut at four operands."""
import pytest

from api.services.wiki.understanding.fn_usecases import UCException


# ---------- 1: the raw rule id leaves a use case only when the rule states another raised message ----------

def _remap(tmp_path, message):
    from test_und_fixwave_x6 import _remapped
    rule, uc, remap = _remapped(tmp_path, 'Rejected with "bad input" when the value is empty')
    rule.message = message
    remap(uc, {rule.id: rule}, "en")
    return rule, uc


def test_x7_1_a_rule_with_no_raised_message_stays_listed_and_linked(tmp_path):
    rule, uc = _remap(tmp_path, None)                       # TaskMissing / GoalMissing / code-only conflict
    assert rule.id in uc.rules
    assert all(rule.id in (x.rule or "") for x in uc.exceptions)


def test_x7_1_a_rule_whose_message_is_the_answer_stays(tmp_path):
    rule, uc = _remap(tmp_path, "Invalid filters")          # the row answers with the same text
    assert rule.id in uc.rules and all(x.rule == rule.id for x in uc.exceptions)


def test_x7_1_the_x6_fix_is_kept_row_cell_and_list_agree(tmp_path):
    rule, uc = _remap(tmp_path, "bad input")                # another raised message: login E6 shape
    assert rule.id not in uc.rules
    assert all(rule.id not in (x.rule or "") for x in uc.exceptions)   # one source: the Rule cell drops it too
    assert all(x.rule_ref == rule.id for x in uc.exceptions)           # the row still words itself from it


# ---------- 2: a multi-rule row without a model clause joins its rules' own clauses ----------

def _row(rule, outcome="title cannot be cleared"):
    return UCException(id="E3", kind="guard", rule=rule, outcome=outcome, facts=[], no_data_change=True)


def test_x7_2_clauses_of_the_rules_are_joined_with_or():
    from api.services.wiki.understanding.fn_phrase import joined_condition
    from types import SimpleNamespace
    uc = SimpleNamespace(rule_info={"A": {"clause": "the title is set to empty", "when_code": "`t == ''`"},
                                    "B": {"clause": "", "when_code": "`due_date and due_at`"}})   # B: no clause: the raise site's condition
    assert joined_condition(uc, _row("A, B"), "en") == ('If the title is set to empty or `due_date and due_at`, '
                                                        'the system shows "title cannot be cleared".')
    uc.rule_info["B"]["when_code"] = ""                       # nothing to say for B: the fixed sentence stays
    assert joined_condition(uc, _row("A, B"), "en") == ""
    uc.rule_info["B"].update(clause="the title is blank", when_code="")
    text = joined_condition(uc, _row("A, B"), "en")
    assert text.startswith("If the title is set to empty or the title is blank,") and "not met" not in text


def test_x7_2_one_rule_or_an_unknown_rule_keeps_the_fixed_sentence_path():
    from api.services.wiki.understanding.fn_phrase import joined_condition
    from types import SimpleNamespace
    uc = SimpleNamespace(rule_info={"A": {"clause": "c", "statement": "s"}})
    assert joined_condition(uc, _row("A"), "en") == 'If c, the system shows "title cannot be cleared".'   # X8/2: one rule gets its clause too
    assert joined_condition(uc, _row("A, B"), "en") == ""


def test_x7_2_a_dropped_rule_id_still_feeds_the_row():
    from api.services.wiki.understanding.fn_phrase import joined_condition
    from types import SimpleNamespace
    uc = SimpleNamespace(rule_info={"A": {"clause": "c1"}, "B": {"clause": "c2"}})
    x = _row(None).model_copy(update={"rule_ref": "A, B"})
    assert joined_condition(uc, x, "en") == 'If c1 or c2, the system shows "title cannot be cleared".'


# ---------- 3: a bare local read from the store says what is not found ----------

SVC = ["async def one(session, goal_id):",
       "    goal = await session.scalar(select(Goal).where(Goal.id == goal_id))",
       "    if goal is None:",
       "        raise GoalMissing('Goal not found')",
       "async def two(session, rid):",
       "    row = await load_thing(session, rid)",
       "    if not row:",
       "        raise ValueError('missing')",
       "async def three(rid):",
       "    row = compute(rid)",
       "    if row is None:",
       "        raise ValueError('nothing')",
       "async def four(settings):",
       "    tok = settings.setup_token.get_secret_value()",
       "    if not tok:",
       "        raise ValueError('x')",
       "async def five(session, owner):",
       "    ident = await _lock_identity_for_owner(session, owner.id)",
       "    if ident is None:",
       "        raise ValueError('x')",
       "async def six(session, gid):",
       "    goal = await session.scalar(select(Goal.id).where(Goal.id == gid))",
       "    if goal is None:",
       "        raise ValueError('x')"]


def _fact(tmp_path, fn, cond, a, b):
    from test_und_fixwave_w import _world
    u = _world(tmp_path, ["async def create(body, session):", "    await one(session, 1)"], SVC, [("one", 2)], {"g": (fn, a, b, "m")})
    f = next(f for f in u.facts_of("rule.guard"))
    f.attrs["condition_text"] = cond
    return u, f


@pytest.mark.parametrize("fn,cond,a,b,entity", [
    ("one", "goal is None", 3, 4, "goal"),            # select(Goal)
    ("two", "not row", 7, 8, "thing"),                # load_thing(...)
    ("three", "row is None", 11, 12, ""),             # assigned from a call that reads nothing: the code span stays
    ("one", "goal.id is None", 3, 4, ""),             # not a bare local
    ("four", "not tok", 15, 16, ""),                  # `get_secret_value()` is a name, not a read of the store
    ("five", "ident is None", 19, 20, "identity"),    # `_lock_identity_for_owner(session, ..)`
    ("six", "goal is None", 23, 24, "goal"),          # select(Goal.id)
])
def test_x7_3_missing_entity(tmp_path, fn, cond, a, b, entity):
    from api.services.wiki.understanding.origins import missing_entity
    from api.services.wiki.understanding.reach import Reach
    u, f = _fact(tmp_path, fn, cond, a, b)
    assert missing_entity(Reach(u, set(), u.edges), f) == entity


def test_x7_3_remapped_statement_words_the_bare_local():
    from api.services.wiki.understanding.fn_phrase import TEMPLATES, _raise_site_clause
    from api.services.wiki.understanding.fn_rules import Rule
    r = Rule(id="R", source="guard", merge_key="k", message="Goal not found", condition_text="goal is None", form="reject", missing="goal")
    st = _raise_site_clause(r, 'Rejected with "Goal gone" (HTTP 404)', "Goal gone", "goal is None", TEMPLATES["en"])
    assert st == 'Rejected with "Goal gone" (HTTP 404) when the goal is not found'
    r.missing = ""                                                            # not found by the code: the code span is kept
    assert "`goal is None`" in _raise_site_clause(r, 'Rejected with "Goal gone" (HTTP 404)', "Goal gone", "goal is None", TEMPLATES["en"])


def test_x7_3_restated_clause_becomes_the_not_found_words():
    from api.services.wiki.understanding.fn_phrase import _guard_statement
    from api.services.wiki.understanding.fn_rules import Rule
    r = Rule(id="R", source="guard", merge_key="k", message="Goal not found", condition_text="goal is None", form="reject", missing="goal")
    assert _guard_statement(r, "the goal is not found", "en") == 'Rejected with "Goal not found" when the goal is not found'
    assert r.clause == "the goal is not found"


def test_x7_3_operand_hints_carry_the_worded_form_not_the_raw_name():
    from api.services.wiki.understanding.fn_phrase import _operand_note
    note = _operand_note({"task.goal_id": ("db", True), "locator": ("db", False), "payload.x": ("payload", False), "k": ("other", False)})
    assert note == "task goal id = the database (row lock held); locator = the database; payload x = the request"
    assert "task.goal_id" not in note and "_" not in note


def test_x7_3_model_clause_that_echoes_the_local_is_refused_and_code_words_it():
    # the model wrote "row is None, meaning ..." for a bare-local guard: refused; the code-built clause stands
    import asyncio
    from api.services.wiki.understanding.fn_phrase import _phrase_batch
    from api.services.wiki.understanding.fn_rules import Rule
    from api.services.wiki.understanding.llm import Run, Settings
    from types import SimpleNamespace

    async def fake_ask(run, prompt, schema, norm, step="", **kw):
        return schema(items=[{"id": "R", "text": "row is None, meaning no goal matches"}])
    import api.services.wiki.understanding.fn_phrase as fp
    r = Rule(id="R", source="guard", merge_key="k", message="Goal not found", condition_text="row is None", form="reject", missing="goal")
    old, fp._ask = fp._ask, fake_ask
    try:
        run = SimpleNamespace(settings=Settings(), counters={"rule_repairs": 0, "rule_repairs_ok": 0})
        asyncio.run(_phrase_batch(run, [r], "en", set(), set(), {}, None))
    finally:
        fp._ask = old
    assert "is None" not in r.statement and r.statement.endswith("when the goal is not found")


# ---------- 4: an enable/disable expression is not cut at four operands ----------

FULL = "disabledConfirm || writesPending || !deleteIntent || deleteIntent.revision !== current?.revision"
LINES = ["<Button", "  disabled={", "    disabledConfirm ||", "    writesPending ||", "    !deleteIntent ||",
         "    deleteIntent.revision !== current?.revision", "  }", "  onClick={go}", ">"]


@pytest.mark.parametrize("cond", ["disabledConfirm || writesPending || !deleteIntent", "disabledConfirm || writesPending || …", FULL])
def test_x7_4_the_fact_that_kept_the_first_operands_shows_the_whole_source_expression(tmp_path, cond):
    from api.services.wiki.understanding.ui_errors import enable_info
    from test_und_fixwave_x5 import _enable_fact
    u, f = _enable_fact(tmp_path, LINES, cond, start=2)
    assert enable_info(u, f) == ("disabled", FULL)


def test_x7_4_unmatched_expression_is_kept_as_the_extractor_gave_it(tmp_path):
    from api.services.wiki.understanding.ui_errors import enable_info
    from test_und_fixwave_x5 import _enable_fact
    u, f = _enable_fact(tmp_path, ["<Button onClick={go}>"], "canSave && other", start=1)
    assert enable_info(u, f) == ("", "canSave && other")


def test_x7_4_cut_expression_whole_up_to_160_else_at_an_operand_boundary():
    from api.services.wiki.understanding.ui_errors import cut_expression
    assert cut_expression(FULL) == FULL
    long = " || ".join(f"operand{i}.value" for i in range(20))
    cut = cut_expression(long)
    assert cut.endswith(" …") and len(cut) <= 162 and cut[:-2].rstrip().endswith(tuple(f"operand{i}.value" for i in range(20)))
    assert long.startswith(cut[:-2].rstrip())


def test_x7_4_mock_cell_shows_the_whole_expression():
    from api.services.wiki.understanding.fn_mock import MockAction, MockScreen, mock_table
    m = MockScreen(key="S", label="S", route="")
    m.actions = [MockAction("Delete goal", False, FULL, [], "x", "disabled")]
    row = mock_table(m, str, lambda x: f"`{x}`", lambda x: x)[2]
    assert f"Disabled when `{FULL}`" in row and "…" not in row
