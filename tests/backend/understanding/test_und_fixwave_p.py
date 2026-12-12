"""Fix wave P: guard direction from the source, no invented states, call-site values, internal checks."""
import asyncio
import json
import sys

from api.services.wiki.understanding.brief import build_skeleton
from api.services.wiki.understanding.branches import sent_values
from api.services.wiki.understanding.fake import FakeLLM
from api.services.wiki.understanding.fn_phrase import _literal_state, phrase_rules
from api.services.wiki.understanding.fn_rules import StateMachine, merge_rules
from api.services.wiki.understanding.fn_usecases import build_use_cases
from api.services.wiki.understanding.guards import guard_form
from api.services.wiki.understanding.llm import Run
from api.services.wiki.understanding.model import Entry

sys.path.insert(0, "tests/backend/understanding")
from test_und_fixwave_m import H, OTHER, SVC, _guard, _source, _world  # noqa: E402


def _src(tmp_path, text, name="a.py"):
    (tmp_path / name).write_text(text, encoding="utf-8")
    return str(tmp_path), name


# ---------- P2: direction from the source ----------

def test_p2_if_block_is_the_rejecting_condition_verbatim_and_multiline_is_joined(tmp_path):
    root, p = _src(tmp_path, "def f():\n"
                             "    if goal_id is None and not await session.scalar(\n"
                             "        select(Task.id).where(Task.id == task_id)\n"
                             "    ):\n"
                             "        raise TaskMissing\n")
    assert guard_form(root, p, 2, 5) == ("reject", "goal_id is None and not await session.scalar( "
                                                    "select(Task.id).where(Task.id == task_id) )")
    assert guard_form(root, p, 5, 5)[0] == "reject"   # the fact may start at the raise


def test_p2_not_in_the_header_is_kept_the_frame_does_not_flip_it(tmp_path):
    root, p = _src(tmp_path, "def f():\n    if not set(a).issubset(b):\n        raise ValueError('m')\n")
    assert guard_form(root, p, 2, 3) == ("reject", "not set(a).issubset(b)")


def test_p2_elif_one_liner_ts_and_assert_forms(tmp_path):
    root, p = _src(tmp_path, "def f():\n    if a:\n        return 1\n    elif b > 2:\n        raise E\n"
                             "    if c: raise F\n    assert ok, 'msg, with comma'\n")
    assert guard_form(root, p, 4, 5) == ("reject", "b > 2")
    assert guard_form(root, p, 6, 6) == ("reject", "c")
    assert guard_form(root, p, 7, 7) == ("hold", "ok")
    root, p = _src(tmp_path, "function g() {\n  if (!latest) {\n    throw new Error('x');\n  }\n"
                             "  require(token != null);\n}\n", "a.ts")
    assert guard_form(root, p, 2, 3) == ("reject", "!latest")
    assert guard_form(root, p, 5, 5) == ("hold", "token != null")


def test_p2_unrecognised_form_is_empty(tmp_path):
    root, p = _src(tmp_path, "def f():\n    x = 1\n    y = 2\n")
    assert guard_form(root, p, 2, 3) == ("", "")
    assert guard_form(root, "missing.py", 2, 3) == ("", "")


def test_p2_rule_takes_condition_and_direction_from_source_not_from_the_model(tmp_path):
    g = _guard("a", 27, SVC, "ValueError", "if not ok:", cond="ok", message="Not ok")
    g.attrs["negated"] = True   # the model's polarity is wrong for this source
    h = _guard("b", 31, SVC, "ValueError", "assert n", cond="n", message="N missing")
    u = _world([g, h])
    _source(u, tmp_path, {27: ["    if not ok:", "        raise ValueError('x')"], 31: ["    assert n"]})
    rules, _ = merge_rules(u, build_skeleton(u))
    ra = next(r for r in rules if g.id in r.facts)
    rb = next(r for r in rules if h.id in r.facts)
    assert (ra.form, ra.condition_text, ra.negated) == ("reject", "not ok", False)
    assert (rb.form, rb.condition_text, rb.negated) == ("hold", "n", True)
    run = Run.create(FakeLLM({"rule.phrase": json.dumps({"items": [{"id": ra.id, "text": "ok is missing"},
                                                                   {"id": rb.id, "text": "n is set"}]})}))
    asyncio.run(phrase_rules(run, rules, u, "en", build_use_cases(u, build_skeleton(u), rules)))
    prompt = run.llm.calls[0][1]
    assert "WHEN the following is TRUE: not ok" in prompt and "WHEN the following is FALSE: n" in prompt
    assert "source lines:" in prompt and "raise ValueError('x')" in prompt   # the guard's own lines go to the model


def test_p2_unrecognised_source_is_stated_neutrally_without_a_model_call(tmp_path):
    g = _guard("a", 27, SVC, "ValueError", "x", cond="the table has no owner", message="Table has no owner")
    u = _world([g])
    _source(u, tmp_path, {27: ["    x = 1"]})
    rules, _ = merge_rules(u, build_skeleton(u))
    run = Run.create(FakeLLM({"rule.phrase": "{}"}))
    asyncio.run(phrase_rules(run, rules, u, "en"))
    r = next(r for r in rules if g.id in r.facts)
    assert r.form == "unknown"
    assert r.statement == 'Rejected with "Table has no owner" (condition: the table has no owner)'
    assert " when " not in r.statement and run.llm.calls == []


# ---------- P1: no invented states ----------

def test_p1_state_counts_only_as_a_quoted_literal_not_inside_an_identifier():
    assert _literal_state('next_status != "done"', "done")
    assert not _literal_state('payload.completed_at is not None', "completed")
    assert not _literal_state("when the task is done", "done")


def test_p1_states_list_is_not_offered_and_an_echoed_list_is_rejected(tmp_path):
    g = _guard("a", 27, SVC, "ValueError", "if x:", cond='"completed_at" in f and s != "done"', message="Only done")
    u = _world([g])
    _source(u, tmp_path, {27: ['    if "completed_at" in f and s != "done":', "        raise ValueError('x')"]})
    rules, _ = merge_rules(u, build_skeleton(u))
    r = next(r for r in rules if g.id in r.facts)
    answer = json.dumps({"items": [{"id": r.id, "text": "a completion time is set; states: complete, completed, done"}]})
    run = Run.create(FakeLLM({"rule.phrase": answer}))
    asyncio.run(phrase_rules(run, rules, u, "en"))
    assert "states=" not in run.llm.calls[0][1]
    assert "complete, completed" not in r.statement and "states:" not in r.statement, r.statement


# ---------- P3: call-site values ----------

def test_p3_sent_values_reads_literals_and_two_value_choice_in_source_order(tmp_path):
    root, p = _src(tmp_path, "mutate(\n  updateTask(task.id, { status: done ? 'done' : 'todo', rev: 1 }),\n)\n"
                             "other(\n  updateTask(id, { ...payload, expected: 2 }),\n)\n"
                             "one(updateTask(id, { status: \"blocked\" }))\n"
                             "var(updateTask(id, { status: next }))\n", "a.tsx")
    states = ["todo", "done", "blocked"]
    assert sent_values(root, p, 1, "status", states) == ["done", "todo"]
    assert sent_values(root, p, 4, "status", states) == []     # a spread: nothing
    assert sent_values(root, p, 7, "status", states) == ["blocked"]
    assert sent_values(root, p, 8, "status", states) == []     # a variable: nothing
    assert sent_values(root, p, 1, "status", ["todo"]) == []   # a literal that is no state: nothing


def test_p3_lifecycle_sentence_is_fixed_and_names_the_use_cases():
    from test_und_fn_pages import _builder
    b, ucs = asyncio.run(_builder([]))
    b.uc_by_id["UC-ORD-02"] = ucs[1]
    sm = StateMachine(entity="Order", field="status", states=["PENDING", "APPROVED"], initial="PENDING",
                      free_in=["UC-ORD-02"], assign_fns=["f"])
    md = asyncio.run(b.lifecycle_page(sm))
    assert ("The server accepts any of the states above when the status is changed in: " in md
            and "A screen may offer fewer values." in md and "can be set to any" not in md)
    assert " sends: " not in md   # no client call site with literals in this fixture


def test_p_small_states_list_cites_once_on_the_last_bullet():
    from test_und_fn_pages import _builder
    b, _ = asyncio.run(_builder([]))
    sm = StateMachine(entity="Order", field="status", states=["A", "B", "C"], initial="A",
                      states_evidence=[b.u.facts[0].id])
    md = asyncio.run(b.lifecycle_page(sm))
    bullets = [x for x in md.splitlines() if x.startswith("- ")]
    assert [("[" in x) for x in bullets] == [False, False, True]


# ---------- P4: internal checks ----------

def _uc_with_deep_guards(entries_reaching, message_deep="Helper limit exceeded", message_field="goal_id must be active"):
    deep = _guard("deep", 20, OTHER, "ValueError", "if a:", cond="a", message=message_deep)
    field = _guard("field", 21, OTHER, "ValueError", "if b:", cond="b", message=message_field)
    near = _guard("near", 27, SVC, "ValueError", "if c:", cond="c", message="Near the handler")
    u = _world([deep, field, near])
    for i in range(entries_reaching - 1):
        u.entries.append(Entry(id=f"e{i}", kind="endpoint", fact=u.entries[0].fact, handler=H,
                               reach=[H, SVC, OTHER]))
    for e in u.entries:
        e.reach = [H, SVC, OTHER]
    rules, _ = merge_rules(u, build_skeleton(u))
    return build_use_cases(u, build_skeleton(u), rules)[0], rules


def test_p4_deep_guard_shared_by_three_entries_is_an_internal_check_not_an_exception():
    # Q1-A: depth and entry count no longer hide anything; a guard with a message stays an exception
    uc, rules = _uc_with_deep_guards(3)
    rid = {r.message: r.id for r in rules if r.source == "guard"}
    shown = {x.rule for x in uc.exceptions}
    assert uc.internal_checks == []
    assert {rid["Helper limit exceeded"], rid["Near the handler"], rid["goal_id must be active"]} <= shown


def test_p4_guard_reached_by_fewer_than_three_entries_stays_an_exception():
    uc, rules = _uc_with_deep_guards(2)
    assert uc.internal_checks == []
    assert any(x.rule and "Helper" in next(r.message for r in rules if r.id == x.rule) for x in uc.exceptions)


def test_p4_page_has_one_internal_checks_line_and_the_matrix_has_no_row_for_it():
    from test_und_fn_pages import _builder
    b, ucs = asyncio.run(_builder([]))
    rid = next(iter(b.rule_by_id))
    uc = ucs[1].model_copy(update={"internal_checks": [rid, "BR-X-99"]})
    md = asyncio.run(b.use_case_page(uc))
    lines = [x for x in md.splitlines() if x.startswith("- Internal checks: ")]
    assert len(lines) == 1 and f"{rid}, BR-X-99" in lines[0] and "[" in lines[0]
    assert "Internal checks" not in asyncio.run(b.use_case_page(ucs[1]))
    assert all(x.rule not in uc.internal_checks for x in uc.exceptions)   # test rows come from exceptions only


def test_p2_ts_one_line_if_without_braces(tmp_path):
    root, p = _src(tmp_path, "function g() {\n  if (!response.ok) throw new ApiError(1, 'x');\n"
                             "  if (!a || (b && !c)) return;\n}\n", "a.ts")
    assert guard_form(root, p, 2, 2) == ("reject", "!response.ok")
    assert guard_form(root, p, 3, 3) == ("reject", "!a || (b && !c)")


def test_access_rejection_is_never_an_internal_check():
    from api.services.wiki.understanding import fn_usecases as fu
    from api.services.wiki.understanding.fn_rules import Rule
    from api.services.wiki.understanding.model import Fact
    ev = Fact(kind="rule.guard", key="g", path="a.py", start=1, end=2,
              attrs={"outcome": "throw", "exception_type": "ValueError"})
    assert fu._internal_check(Rule(source="guard", merge_key="k", **{"class": "validation"}), ev)
    assert not fu._internal_check(Rule(source="guard", merge_key="k", **{"class": "authorization"}), ev)
