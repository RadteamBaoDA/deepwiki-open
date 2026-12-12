"""Fix wave X10b (leftovers of X10 seen on live slice23): two facts with one key in two files keep their own citation (BR-GEN-70);
a request operand is named by its stem as well as its worded form (BR-GOA-46)."""
from api.services.wiki.understanding.fn_phrase import _says_supplied
from api.services.wiki.understanding.fn_rules import _validation_rules
from api.services.wiki.understanding.model import Fact, Understanding
from api.services.wiki.understanding.understand import unique_fact_keys


# ---------- 1: same key, different files, different messages: each rule cites its own fact ----------

def _same_key(path, message):
    return Fact(kind="rule.validation", key="owner_kind_limit", path=path, start=173, end=174, fn=None,
                attrs={"target": "export_page.owner_kind_limit", "constraint": "custom", "layer": "api", "message": message})


GOAL_MSG = "Goal export owner, kind or page limit is invalid"
TASK_MSG = "Task export owner, kind or page limit is invalid"


def test_x10b_1_same_key_in_two_files_gives_two_rules_each_citing_its_own_file():
    facts = [_same_key("modules/goals/public.py", GOAL_MSG), _same_key("modules/tasks/public.py", TASK_MSG)]
    unique_fact_keys(facts)
    u = Understanding(root=".", facts=facts, functions={}, edges=[], entries=[])
    rules, _ = _validation_rules(u, facts)
    assert len(rules) == 2
    by_msg = {r.message: r for r in rules}
    for msg, path in ((GOAL_MSG, "modules/goals/public.py"), (TASK_MSG, "modules/tasks/public.py")):
        labels = [u.fact(fid).label for fid in by_msg[msg].facts]
        assert labels == [f"{path}:173-174"]


def test_x10b_1_keys_that_do_not_collide_are_unchanged():
    a = _same_key("modules/goals/public.py", GOAL_MSG)
    a.key = "goal"
    b = _same_key("modules/tasks/public.py", TASK_MSG)
    b.key = "task"
    unique_fact_keys([a, b])
    assert (a.key, b.key) == ("goal", "task")


# ---------- 2: a request operand is named by its stem too (FA-RUL-17) ----------

DB_GOAL_PAYLOAD_TASK = {"goal_id": ("db", False), "task_id": ("payload", False)}


def test_x10b_2_stem_of_a_database_operand_must_fire():
    assert _says_supplied("Rejected when no goal is given and the task is absent", DB_GOAL_PAYLOAD_TASK)
    assert _says_supplied("Rejected when no goal id is given and the task is absent", DB_GOAL_PAYLOAD_TASK)
    assert _says_supplied("Rejected when no goal is supplied", DB_GOAL_PAYLOAD_TASK)


def test_x10b_2_given_about_a_payload_operand_must_not_fire():
    assert not _says_supplied("Rejected when no task ID is given and the goal is absent", DB_GOAL_PAYLOAD_TASK)
    assert not _says_supplied("the goal is absent, and no task ID is given", DB_GOAL_PAYLOAD_TASK)
    assert not _says_supplied("Rejected when no task is given", DB_GOAL_PAYLOAD_TASK)
