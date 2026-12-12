"""Fix wave X9: a rejecting guard on an error code keeps its condition (Q-FA-15); a not-found wording is used only for a value
read by primary key or from an entity lookup, never for a nullable column (Q-FA-14)."""
import pytest

from api.services.wiki.understanding.fn_rules import Rule

MSG = "Authentication state changed; retry the request"
SQLSTATE = 'getattr(cause, "sqlstate", None) == "55P03"'


def _guard(cond, message=MSG, form="reject"):
    return Rule(id="BR-GEN-50", source="guard", merge_key="k", message=message, condition_text=cond, form=form)


# ---------- 1: Q-FA-15: an error-code comparison is appended to the message frame ----------

def test_x9_1_error_code_guard_with_a_message_states_its_condition():
    from api.services.wiki.understanding.fn_phrase import _guard_statement
    r = _guard(SQLSTATE)
    assert _guard_statement(r, "", "en") == f'Rejected with "{MSG}" when `{SQLSTATE}`'
    assert r.clause == f"`{SQLSTATE}`"


@pytest.mark.parametrize("cond", ['exc.pgcode == "55P03"', 'exc.errno == 5', 'getattr(e, "code", None) == 409', '"40001" == err.sqlstate'])
def test_x9_1_other_error_code_shapes_are_stated(cond):
    from api.services.wiki.understanding.fn_phrase import _guard_statement
    assert _guard_statement(_guard(cond), "", "en") == f'Rejected with "{MSG}" when `{cond}`'


@pytest.mark.parametrize("cond", [
    "goal is None",                                   # not an error-code test: the message alone, as before
    'task.status == "active"',                        # attribute that is not an error code
    'getattr(cause, "name", None) == "x"',
    'sqlstate in ("55P03", "40001")',                 # not a single literal
    "sqlstate == code_var",                           # not a literal
    'sqlstate == "55P03" and ready',                  # not a single comparison
])
def test_x9_1_other_conditions_keep_the_message_alone(cond):
    from api.services.wiki.understanding.fn_phrase import _guard_statement
    assert _guard_statement(_guard(cond), "", "en") == f'Rejected with "{MSG}"'


def test_x9_1_a_clause_from_the_model_is_not_replaced():
    from api.services.wiki.understanding.fn_phrase import _guard_statement
    assert _guard_statement(_guard(SQLSTATE), "the database lock is busy", "en") == (
        f'Rejected with "{MSG}" when the database lock is busy')


def test_x9_1_remapped_row_has_one_condition():
    from api.services.wiki.understanding.fn_phrase import TEMPLATES, _guard_statement, _raise_site_clause
    r = _guard(SQLSTATE)
    stated = _guard_statement(r, "", "en")
    assert _raise_site_clause(r, stated, MSG, SQLSTATE, TEMPLATES["en"]) == stated   # the condition is not written twice
    assert stated.count(" when ") == 1


# ---------- 2: Q-FA-14: not-found words only for a lookup by primary key or an entity read ----------

SVC9 = ["async def goal_link(session, task_id):",                                                   # 1
        "    locator = await session.scalar(select(Task.goal_id).where(Task.id == task_id))",       # 2
        "    if locator is None:",                                                                    # 3
        "        raise TaskMissing",                                                                  # 4
        "async def pk_lookup(session, goal_id):",                                                    # 5
        "    goal = await session.scalar(select(Goal.id).where(Goal.id == goal_id))",                # 6
        "    if goal is None:",                                                                       # 7
        "        raise ValueError('x')",                                                              # 8
        "async def entity_lookup(session, goal_id):",                                                # 9
        "    goal = await session.scalar(select(Goal).where(Goal.id == goal_id))",                   # 10
        "    if goal is None:",                                                                       # 11
        "        raise GoalMissing('x')",                                                             # 12
        "async def goal_link_guard(session, task_id):",                                              # 13
        "    locator = await session.scalar(select(Task.goal_id).where(Task.id == task_id))",        # 14
        "    if locator is None and not await session.scalar(select(Task.id).where(Task.id == task_id)):",  # 15
        "        raise TaskMissing"]                                                                  # 16


def _fact9(tmp_path, fn, cond, a, b):
    from test_und_fixwave_w import _world
    u = _world(tmp_path, ["async def create(body, session):", "    await goal_link(session, 1)"], SVC9, [("goal_link", 2)],
               {"g": (fn, a, b, "m")})
    f = next(f for f in u.facts_of("rule.guard"))
    f.attrs["condition_text"] = cond
    return u, f


@pytest.mark.parametrize("fn,cond,a,b,entity", [
    ("goal_link", "locator is None", 3, 4, ""),        # select(Task.goal_id): a nullable column is a value, not a lookup
    ("pk_lookup", "goal is None", 7, 8, "goal"),       # select(Goal.id): the primary key, as BR-GOA-41/42
    ("entity_lookup", "goal is None", 11, 12, "goal"), # select(Goal): the entity itself
])
def test_x9_2_missing_entity_by_source_shape(tmp_path, fn, cond, a, b, entity):
    from api.services.wiki.understanding.origins import missing_entity
    from api.services.wiki.understanding.reach import Reach
    u, f = _fact9(tmp_path, fn, cond, a, b)
    assert missing_entity(Reach(u, set(), u.edges), f) == entity


def test_x9_2_br_goa_66_shape_gets_no_not_found_part(tmp_path):
    from api.services.wiki.understanding.origins import missing_entity, missing_parts
    from api.services.wiki.understanding.reach import Reach
    cond = "locator is None and not await session.scalar(select(Task.id).where(Task.id == task_id))"
    u, f = _fact9(tmp_path, "goal_link_guard", cond, 15, 16)
    reach = Reach(u, set(), u.edges)
    assert missing_entity(reach, f) == ""
    assert missing_parts(reach, f) == ("", [])


def test_x9_2_no_not_found_words_for_a_column_guard(tmp_path):
    from api.services.wiki.understanding.fn_phrase import TEMPLATES, _not_found
    from api.services.wiki.understanding.origins import missing_entity, missing_parts
    from api.services.wiki.understanding.reach import Reach
    u, f = _fact9(tmp_path, "goal_link", "locator is None", 3, 4)
    reach = Reach(u, set(), u.edges)
    r = _guard("locator is None", message=None)
    r.missing, r.missing_op, r.missing_parts = missing_entity(reach, f), *missing_parts(reach, f)
    assert _not_found(r, "locator is None", TEMPLATES["en"]) == ""
