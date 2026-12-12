"""Fix wave X10 (closing fixes from audit round 13): the request wording is checked per operand (FA-RUL-17); a part-by-part
condition does not replace a fuller recorded one (BR-GEN-65); a code span is not HTML-escaped inside (BR-GEN-41 rows);
two validation facts with different messages are two rules (BR-GEN-70)."""
import re

from api.services.wiki.understanding.fn_rules import Rule


# ---------- 3 (written first, security): escaping outside spans stays, inside a span is literal ----------

def test_x10_3_text_outside_a_span_is_still_escaped():
    from api.services.wiki.understanding.fn_pages import cell
    assert cell("<script>alert(1)</script>") == "&lt;script&gt;alert(1)&lt;/script&gt;"


def test_x10_3_span_content_is_literal_and_no_raw_markup_sits_outside_spans():
    from api.services.wiki.understanding.fn_pages import cell, codespan
    text = cell(f"Rejected when {codespan('<script>alert(1)</script>')} and <img src=x onerror=1>")
    assert "`<script>alert(1)</script>`" in text
    assert "&lt;img src=x onerror=1&gt;" in text
    outside = re.sub(r"`[^`]*`", "", text)
    assert "<" not in outside and ">" not in outside


def test_x10_3_a_span_keeps_its_comparison_operators():
    from api.services.wiki.understanding.fn_pages import cell
    cond = "auth_session.expires_at <= datetime.now(UTC)"
    assert cell(f"when `{cond}`") == f"when `{cond}`"                           # BR-GEN-41: `&lt;=` was shown literally
    assert cell(f"when `{cond}` or <b>") == f"when `{cond}` or &lt;b&gt;"


def test_x10_3_pipe_inside_a_span_stays_escaped_for_the_table():
    from api.services.wiki.understanding.fn_pages import cell
    assert cell("when `a | b`") == "when `a \\| b`"
    assert cell("when `a \\| b`") == "when `a \\| b`"                            # already escaped: not doubled


# ---------- 1: FA-RUL-17, the wording is refused per operand ----------

BR_GOA_46 = "no goal ID is given and no non-deleted task matches the task ID within the workspace"


def test_x10_1_given_about_a_database_operand_is_refused_even_with_a_route_operand():
    from api.services.wiki.understanding.fn_phrase import _says_supplied
    ops = {"goal_id": ("db", False), "task_id": ("payload", False)}
    assert _says_supplied(BR_GOA_46, ops)


def test_x10_1_dotted_operand_is_named_by_its_last_part():
    from api.services.wiki.understanding.fn_phrase import _says_supplied
    ops = {"task.goal_id": ("db", True), "task_id": ("payload", False)}
    assert _says_supplied(BR_GOA_46, ops)


def test_x10_1_given_about_a_route_operand_is_accepted():
    from api.services.wiki.understanding.fn_phrase import _says_supplied
    ops = {"goal_id": ("db", False), "task_id": ("payload", False)}
    assert not _says_supplied("no task ID is given and no non-deleted task matches it", ops)
    assert not _says_supplied("the task ID given matches no live task in the workspace", ops)


def test_x10_1_no_request_operand_at_all_is_still_refused():
    from api.services.wiki.understanding.fn_phrase import _says_supplied
    assert _says_supplied("the goal link supplied with the request", {"goal_id": ("db", False), "locator": ("db", False)})


# ---------- 2: a part-by-part form does not replace a fuller recorded condition ----------

EIGHT = ('owner is None or owner.account_state != "disabled" or owner.password_hash != "" or owner.email is not None '
         'or owner.default_workspace_id is not None or owner.email_verified_at is not None '
         'or owner.email_verification_source is not None or owner.created_at != datetime(1970, 1, 1, tzinfo=UTC)')
FOUR = ('owner is None or owner.account_state != "disabled" or owner.password_hash != "" or owner.email is not None')


def test_x10_2_part_form_with_fewer_comparisons_keeps_all_eight():
    from api.services.wiki.understanding.fn_rules import _stated_condition
    assert _stated_condition(EIGHT, [FOUR]) == EIGHT


def test_x10_2_part_form_that_covers_the_guard_is_used_unchanged():
    from api.services.wiki.understanding.fn_rules import _stated_condition
    assert _stated_condition(FOUR, [FOUR]) == FOUR
    assert _stated_condition(FOUR, [EIGHT]) == EIGHT                             # a fuller source form is used, as before


def test_x10_2_no_source_form_keeps_the_recorded_condition():
    from api.services.wiki.understanding.fn_rules import _stated_condition
    assert _stated_condition(EIGHT, []) == EIGHT
    assert _stated_condition(None, [FOUR]) == FOUR


def test_x10_2_guard_rule_keeps_all_eight_parts(tmp_path):
    from api.services.wiki.understanding.fn_rules import _guard_rules
    from api.services.wiki.understanding.model import Fact, Understanding
    (tmp_path / "recovery.py").write_text("\n".join([
        "async def recover(owner):",
        "    if (",
        "        owner is None",
        '        or owner.account_state != "disabled"',
        '        or owner.password_hash != ""',
        "        or owner.email is not None",
        "    ):",
        '        raise ValueError("Recovery requires the tombstone")',
    ]), encoding="utf-8")
    fact = Fact(kind="rule.guard", key="g", path="recovery.py", start=2, end=7, fn=None,
                attrs={"condition_text": EIGHT, "outcome": "throw", "message": "Recovery requires the tombstone", "subjects": []})
    u = Understanding(root=str(tmp_path), facts=[fact], functions={}, edges=[], entries=[])
    (rule,) = _guard_rules(u, [fact])
    assert rule.condition_text == EIGHT


# ---------- 4: two guards that compare to different messages are two rules, each with its own citation ----------

def _export_fact(key, path, message):
    from api.services.wiki.understanding.model import Fact
    return Fact(kind="rule.validation", key=key, path=path, start=173, end=174, fn=None,
                attrs={"target": "export_page.owner_kind_limit", "constraint": "custom", "layer": "api", "message": message})


def test_x10_4_export_guards_with_different_messages_are_two_rules():
    from api.services.wiki.understanding.fn_rules import _validation_rules
    from api.services.wiki.understanding.model import Understanding
    goal = _export_fact("goal", "modules/goals/public.py", "Goal export owner, kind or page limit is invalid")
    task = _export_fact("task", "modules/tasks/public.py", "Task export owner, kind or page limit is invalid")
    u = Understanding(root=".", facts=[goal, task], functions={}, edges=[], entries=[])
    rules, _ = _validation_rules(u, [goal, task])
    assert len(rules) == 2
    by_msg = {r.message: r for r in rules}
    assert by_msg["Goal export owner, kind or page limit is invalid"].facts == [goal.id]
    assert by_msg["Task export owner, kind or page limit is invalid"].facts == [task.id]


def test_x10_4_identical_guards_in_two_files_still_merge():
    from api.services.wiki.understanding.fn_rules import _validation_rules
    from api.services.wiki.understanding.model import Understanding
    msg = "Goal export owner, kind or page limit is invalid"
    a = _export_fact("a", "modules/goals/public.py", msg)
    b = _export_fact("b", "modules/goals/other.py", msg)
    u = Understanding(root=".", facts=[a, b], functions={}, edges=[], entries=[])
    rules, _ = _validation_rules(u, [a, b])
    assert len(rules) == 1 and sorted(rules[0].facts) == sorted([a.id, b.id])
