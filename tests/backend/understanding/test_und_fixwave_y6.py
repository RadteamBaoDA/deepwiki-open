"""Fix wave Y6: the rewrite of a fact-key code span (Y5 item 2), first match wins:
1 last segment of the key in the cited lines (a key whose every segment is in the cited file is kept);
2 a ui.action with a label -> the "<label>" action in `<component or file>`;
3 a rule fact with a known function -> a check in `<fn>`;
4 another fact with a known function -> `<fn>`, or "the handler in `<fn>`" after a call verb;
5 a table cell that is only the span -> rules 1-2, else an em dash; a cell with other text -> rules 1-4;
6 nothing applies -> a parenthesis that holds only the span is dropped (not when the span is the subject);
  otherwise the unit is removed as before.
Echo-free: fixture Understanding and snapshot are small, no model is called."""
import pytest

from api.services.wiki.understanding.files import SourceFile
from api.services.wiki.understanding.model import Fact, Function, Understanding
from api.services.wiki.understanding.page_checks import check_identifiers

P = "core/goals.py"
FN = f"{P}::lock_owned_goal_links"
TEXT = "\n".join([
    "class GoalStore:",                                                          # 1
    "    enabled: bool = True",                                                  # 2
    "",                                                                          # 3
    "def lock_owned_goal_links(goal_ids):",                                      # 4
    "    if len(goal_ids) > 2:",                                                 # 5
    "        raise ValueError('A task mutation may link at most two distinct goals')",  # 6
    "",
])
SNAP = {P: SourceFile(path=P, text=TEXT, lines=TEXT.split("\n"), sha256="0", kind="code",
                      component="core", is_test=False)}
U = Understanding(
    root="/repo",
    functions={FN: Function(id=FN, name="lock_owned_goal_links", qualified="lock_owned_goal_links", path=P,
                            start=4, end=6)},
    facts=[
        # rule fact, the key is internal: no segment of it is in the code
        Fact(kind="rule.guard", key="goal_ids_limit_guard", attrs={"condition_text": "len(goal_ids) > 2"},
             path=P, start=5, end=6, fn=FN),
        # config field: last segment `enabled` is in the cited line; the owner is also known
        Fact(kind="config.value", key="goals.enabled", attrs={"name": "enabled"}, path=P, start=2, end=2, fn=FN),
        # every segment is in the cited file: the key is real, it is kept
        Fact(kind="config.value", key="GoalStore.enabled", attrs={}, path=P, start=2, end=2, fn=FN),
        # no real name, no owner
        Fact(kind="config.value", key="orphan.setting", attrs={}, path=P, start=2, end=2),
        # UI action with a label, no owner: the file name is used
        Fact(kind="ui.action", key="shell.sign.out", attrs={"label": "Sign out", "handler": "onSignOut"},
             path=P, start=2, end=2),
        Fact(kind="ui.action", key="shell.say.bye", attrs={"label": 'Say "bye"'}, path=P, start=2, end=2),
        # another fact with a known function (a route handler)
        Fact(kind="contract.http.provides", key="goal_links.create", attrs={"method": "POST"},
             path=P, start=5, end=6, fn=FN),
    ],
)


def _check(md: str) -> tuple[str, int, list]:
    rewrites: list = []
    out, n = check_identifiers(md, U, SNAP, None, rewrites)
    return out, n, rewrites


# ---- rule 1 comes first: the last segment of the key, also when the owner is known ----

def test_last_segment_in_the_cited_line_wins_over_the_owning_function():
    out, n, rewrites = _check("The flag is read from `goals.enabled` at start.\n")
    assert out == "The flag is read from `enabled` at start.\n"
    assert n == 0
    assert rewrites == [{"from": "`goals.enabled`", "to": "`enabled`"}]


def test_key_whose_every_segment_is_in_the_cited_file_but_not_as_a_chain_is_not_real():
    # Y7-2: scattered words do not make a key real; `GoalStore.enabled` is not written as a chain in the file
    out, n, rewrites = _check("The flag is read from `GoalStore.enabled` at start.\n")
    assert rewrites == [{"from": "`GoalStore.enabled`", "to": "`enabled`"}]
    assert out == "The flag is read from `enabled` at start.\n"


# ---- rule 2: a UI action with a label ----

def test_ui_action_with_a_label_names_the_action_and_its_file():
    out, n, rewrites = _check("Users press `shell.sign.out` to leave.\n")
    assert out == 'Users press the "Sign out" action in `goals.py` to leave.\n'
    assert rewrites == [{"from": "`shell.sign.out`", "to": 'the "Sign out" action in `goals.py`'}]


def test_label_quotes_are_escaped():
    out, _, _ = _check("Users also press `shell.say.bye` now.\n")
    assert out == 'Users also press the "Say \\"bye\\"" action in `goals.py` now.\n'


# ---- rule 4: another fact with a known function ----

def test_other_fact_after_a_call_verb_becomes_the_handler_in_its_function():
    out, n, rewrites = _check("The client runs `goal_links.create` on save.\n")
    assert out == "The client runs the handler in `lock_owned_goal_links` on save.\n"
    assert rewrites == [{"from": "`goal_links.create`", "to": "the handler in `lock_owned_goal_links`"}]


@pytest.mark.parametrize("verb", ["calls", "invokes", "triggers", "through", "via"])
def test_every_call_verb_gives_the_handler_wording(verb):
    out, _, _ = _check(f"The API is reached {verb} `goal_links.create` only.\n")
    assert out == f"The API is reached {verb} the handler in `lock_owned_goal_links` only.\n"


def test_other_fact_without_a_call_verb_becomes_the_function_span():
    out, _, rewrites = _check("Goal links are checked by `goal_links.create` on save.\n")
    assert out == "Goal links are checked by `lock_owned_goal_links` on save.\n"
    assert rewrites == [{"from": "`goal_links.create`", "to": "`lock_owned_goal_links`"}]


# ---- rule 5: table cells ----

def test_table_cell_that_is_only_the_span_with_no_name_gets_a_dash_even_with_an_owner():
    out, n, rewrites = _check("| `goal_links.create` | x |\n")
    assert out == "| — | x |\n"
    assert rewrites == [{"from": "`goal_links.create`", "to": "—"}]


def test_table_cell_that_is_only_a_ui_action_span_gets_the_label_phrase():
    out, _, _ = _check("| `shell.sign.out` | x |\n")
    assert out == '| the "Sign out" action in `goals.py` | x |\n'


def test_table_cell_with_other_text_keeps_the_text_and_applies_rule_4():
    out, _, _ = _check("| Trigger | runs `goal_links.create` |\n")
    assert out == "| Trigger | runs the handler in `lock_owned_goal_links` |\n"


# ---- rule 6: a parenthesis that holds only the span; a subject is not dropped ----

def test_span_alone_in_parentheses_is_dropped_with_the_parentheses():
    out, n, rewrites = _check("Requests are capped (`orphan.setting`) per user.\n")
    assert out == "Requests are capped per user.\n"
    assert rewrites == [{"from": "(`orphan.setting`)", "to": ""}]


def test_span_that_is_the_subject_in_parentheses_is_not_dropped():
    out, n, rewrites = _check("(`orphan.setting`) is fixed.\n")
    assert rewrites == []
    assert "orphan.setting" not in out and n == 1


def test_span_without_a_name_outside_parentheses_removes_the_sentence_as_before():
    out, n, rewrites = _check("Config is read from `orphan.setting` at start.\n")
    assert out == ""
    assert n == 1 and rewrites == []
