"""Fix wave X8: a lifecycle lists a rule by code text only, one-rule rows keep a condition, no-message guards say what is
not found or give the raise site, compound conditions word each part, a repaired clause loses its lead-in."""
import asyncio
from types import SimpleNamespace

import pytest

from api.services.wiki.understanding.fn_rules import Rule, StateMachine
from api.services.wiki.understanding.fn_usecases import UCException


# ---------- 1: NW1: state names are matched in code text, never in the model's statement ----------

def _u():
    return SimpleNamespace(facts=[], facts_of=lambda kind: [], fact=lambda fid: None)


def _sm():
    return StateMachine(entity="Goal", field="status", states=["active", "completed"], initial="active")


def test_x8_1_a_model_statement_that_quotes_a_state_does_not_list_the_rule():
    from api.services.wiki.understanding.fn_rules import state_dependent_rules
    calc = Rule(id="BR-GOA-101", source="calculation", merge_key="goal.progress", entity="Goal", target="goal.progress",
                condition_text=None, statement='Goal progress is the percentage of milestones marked "completed".')
    assert state_dependent_rules(_u(), [calc], _sm()) == []


def test_x8_1_the_field_or_a_quoted_state_in_the_condition_still_lists_the_rule():
    from api.services.wiki.understanding.fn_rules import state_dependent_rules
    a = Rule(id="A", source="guard", merge_key="a", entity="Goal", condition_text="goal.status == 'completed'", statement="x")
    b = Rule(id="B", source="guard", merge_key="b", entity="Goal", condition_text="goal.status in blocked", statement="x")
    c = Rule(id="C", source="guard", merge_key="c", entity="Goal", condition_text="other", statement='status is "completed"')
    assert [r.id for r in state_dependent_rules(_u(), [a, b, c], _sm())] == ["A", "B"]


def test_x8_1_a_calculation_is_read_through_its_facts_expression():
    from api.services.wiki.understanding.fn_rules import state_dependent_rules
    f = SimpleNamespace(attrs={"expression_text": "1 if goal.status == 'completed' else 0"})
    u = SimpleNamespace(facts=[], facts_of=lambda kind: [], fact=lambda fid: f)
    calc = Rule(id="K", source="calculation", merge_key="k", entity="Goal", facts=["f1"], statement="model words")
    assert [r.id for r in state_dependent_rules(u, [calc], _sm())] == ["K"]


# ---------- 2: one-rule rows get a condition ----------

def _row(rule, outcome="Goal not found"):
    return UCException(id="E1", kind="guard", rule=rule, outcome=outcome, facts=[], no_data_change=True)


def _uc(**infos):
    return SimpleNamespace(rule_info=infos)


def test_x8_2_a_one_rule_row_takes_the_rules_clause():
    from api.services.wiki.understanding.fn_phrase import joined_condition
    uc = _uc(A={"clause": "the goal has more than 100 references", "when_code": "`n > 100`"})
    assert joined_condition(uc, _row("A"), "en") == 'If the goal has more than 100 references, the system shows "Goal not found".'


def test_x8_2_the_raise_site_wins_when_the_clause_leaves_out_a_check():
    from api.services.wiki.understanding.fn_phrase import joined_condition
    code = "`len(ids) > 100 or len(set(ids)) != len(ids)`"
    uc = _uc(A={"clause": "more than 100 task IDs are requested", "when_code": code, "compound": True})
    assert joined_condition(uc, _row("A"), "en") == f'If {code}, the system shows "Goal not found".'
    uc.rule_info["A"]["clause"] = "more than 100 task IDs are requested or an ID is repeated"   # the clause covers both
    assert "repeated" in joined_condition(uc, _row("A"), "en")


def test_x8_2_without_a_clause_the_not_found_words_or_the_code_span_stand_and_nothing_gives_the_old_template():
    from api.services.wiki.understanding.fn_phrase import joined_condition
    uc = _uc(A={"clause": "", "when_code": "the goal is not found"}, B={"clause": "", "when_code": ""})
    assert joined_condition(uc, _row("A"), "en").startswith("If the goal is not found,")
    assert joined_condition(uc, _row("B"), "en") == ""            # only now "If the condition is not met" is used
    assert joined_condition(uc, _row("Z"), "en") == ""            # unknown rule
    assert joined_condition(uc, _row("A", outcome=""), "en") == ""


def test_x8_2_the_sentence_of_a_query_row_uses_it_and_a_row_with_nothing_keeps_the_template():
    from api.services.wiki.understanding.fn_phrase import exception_sentence
    x = _row("A")
    uc = _uc(A={"clause": "the goal is gone", "when_code": ""})
    assert exception_sentence(uc, x, {"outcome": "Goal not found"}, "en") == 'If the goal is gone, the system shows "Goal not found".'
    uc.rule_info["A"]["clause"] = ""
    assert exception_sentence(uc, x, {"outcome": "Goal not found"}, "en") == 'If the condition is not met, the system shows "Goal not found".'


# ---------- 3, 4: no-message guards and compound conditions ----------

SVC = ["async def one(session, gid):",
       "    task = await session.scalar(select(Task).where(Task.id == gid))",
       "    if task is None:",
       "        raise TaskMissing()",
       "async def two(session, sid, now):",
       "    row = await session.scalar(select(AccountSession).where(AccountSession.id == sid))",
       "    if row is None or row.expires_at <= now:",
       "        raise AuthError('Authentication required')",
       "async def three(session, a, b):",
       "    task = await session.scalar(select(Task).where(Task.id == a))",
       "    if task is None or b is None:",
       "        raise AuthError('x')"]


def _fact(tmp_path, fn, cond, a, b):
    from test_und_fixwave_w import _world
    u = _world(tmp_path, ["async def create(body, session):", "    await one(session, 1)"], SVC, [("one", 2)], {"g": (fn, a, b, "m")})
    f = next(f for f in u.facts_of("rule.guard"))
    f.attrs["condition_text"] = cond
    return u, f


def test_x8_4_missing_parts_names_each_bare_local_part(tmp_path):
    from api.services.wiki.understanding.origins import missing_parts
    from api.services.wiki.understanding.reach import Reach
    u, f = _fact(tmp_path, "two", "row is None or row.expires_at <= now", 7, 8)
    assert missing_parts(Reach(u, set(), u.edges), f) == ("or", [("row is None", "account session"), ("row.expires_at <= now", "")])
    u, f = _fact(tmp_path, "one", "task is None", 3, 4)
    assert missing_parts(Reach(u, set(), u.edges), f) == ("", [])        # a whole bare local is `missing_entity`'s
    u, f = _fact(tmp_path, "three", "task is None or b is None", 11, 12)
    assert missing_parts(Reach(u, set(), u.edges), f) == ("or", [("task is None", "task"), ("b is None", "")])


def _compound_rule():
    return Rule(id="R", source="guard", merge_key="k", message="Authentication required", condition_text="row is None or row.expires_at <= now",
                form="reject", missing="", missing_op="or", missing_parts=[("row is None", "account session"), ("row.expires_at <= now", "")])


def test_x8_4_a_compound_condition_words_each_part():
    from api.services.wiki.understanding.fn_phrase import TEMPLATES, _not_found
    r = _compound_rule()
    assert _not_found(r, r.condition_text, TEMPLATES["en"]) == "the account session is not found or `row.expires_at <= now`"
    assert _not_found(r, r.condition_text, TEMPLATES["vi"]) == "không tìm thấy account session hoặc `row.expires_at <= now`"
    assert _not_found(r, "other", TEMPLATES["en"]) == ""
    r.missing_parts = []
    assert _not_found(r, r.condition_text, TEMPLATES["en"]) == ""


def _batch(rule, text, language="en"):
    import api.services.wiki.understanding.fn_phrase as fp
    from api.services.wiki.understanding.llm import Settings

    async def fake_ask(run, prompt, schema, norm, step="", **kw):
        return schema(items=[{"id": rule.id, "text": text}])
    old, fp._ask = fp._ask, fake_ask
    try:
        run = SimpleNamespace(settings=Settings(), counters={"rule_repairs": 0, "rule_repairs_ok": 0})
        asyncio.run(fp._phrase_batch(run, [rule], language, set(), set(), {}, None))
    finally:
        fp._ask = old
    return rule


def test_x8_4_a_model_echo_in_a_compound_condition_is_refused_and_each_part_is_worded():
    r = _batch(_compound_rule(), "the row is None, or the row's expires_at is at or before now")
    assert "is None" not in r.statement
    assert r.statement == 'Rejected with "Authentication required" when the account session is not found or `row.expires_at <= now`'


def test_x8_4_a_compound_clause_without_an_echo_is_kept():
    r = _batch(_compound_rule(), "the session is missing or has expired")
    assert r.statement == 'Rejected with "Authentication required" when the session is missing or has expired'


def _nomsg(**kw):
    return Rule(id="R", source="guard", merge_key="k", message=None, form="reject", **kw)


def test_x8_3_no_message_guard_with_a_read_says_not_found():
    r = _batch(_nomsg(condition_text="task is None", missing="task"), "task is None, meaning nothing")
    assert r.statement == "Rejected when the task is not found" and not r.unworded


def test_x8_3_code_only_guard_gets_the_raise_site_as_code_span_and_its_code():
    r = _batch(_nomsg(condition_text="task.revision != expected_revision", code="stale_revision"), "")
    assert r.statement == "Rejected when `task.revision != expected_revision` (code stale_revision)" and not r.unworded


def test_x8_3_only_with_neither_the_old_sentence_stays():
    r = _batch(_nomsg(condition_text="x" * 170), "")
    assert r.unworded and "could not be worded" in r.statement
    r = _batch(Rule(id="R", source="guard", merge_key="k", form="hold", condition_text="a == b"), "")
    assert r.unworded


# ---------- 5: the repaired clause keeps no lead-in ----------

@pytest.mark.parametrize("clause", ["The request is rejected when the goal is gone", "the request is rejected when the goal is gone.",
                                    "Rejected when the goal is gone", "the goal is gone"])
def test_x8_5_the_lead_in_is_stripped(clause):
    from api.services.wiki.understanding.fn_phrase import _guard_statement
    r = Rule(id="R", source="guard", merge_key="k", message="Goal not found")
    assert _guard_statement(r, clause, "en") == 'Rejected with "Goal not found" when the goal is gone'
    assert r.clause == "the goal is gone"


def test_x8_5_vi_lead_in_and_a_clause_that_is_only_the_lead_in():
    from api.services.wiki.understanding.fn_phrase import _guard_statement
    r = Rule(id="R", source="guard", merge_key="k", message="m")
    assert _guard_statement(r, "Yêu cầu bị từ chối khi mục tiêu không còn", "vi") == 'Bị từ chối với "m" khi mục tiêu không còn'
    assert _guard_statement(r, "The request is rejected when", "en") == 'Rejected with "m"'
