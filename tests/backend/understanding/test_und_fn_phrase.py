import json

import pytest

from api.services.wiki.understanding.fake import FakeLLM
from api.services.wiki.understanding.fn_phrase import (
    TEMPLATES,
    allowed_tokens,
    build_phrase_prompt,
    phrase_rules,
    phrase_use_case,
    slot_check,
    slot_text,
    template_sentence,
)
from api.services.wiki.understanding.fn_rules import merge_rules
from api.services.wiki.understanding.fn_usecases import build_use_cases
from api.services.wiki.understanding.llm import Run, tok
from fixture_llm import fixture_understanding

pytestmark = pytest.mark.asyncio

KW = dict(all_states={"PENDING", "APPROVED"}, all_roles={"MANAGER", "SALES"})


async def _setup():
    u, _, _ = await fixture_understanding()
    rules, _ = merge_rules(u, u.brief)
    ucs = build_use_cases(u, u.brief, rules)
    return u, rules, {uc.id: uc for uc in ucs}


async def test_templates_complete_en_vi():
    required = {
        "actor_action", "validate_input", "check", "read", "calculate", "write", "transition", "notify",
        "publish", "call_external", "result", "exc_guard", "exc_validation", "exc_permission",
        "exc_error_handler", "rule_required", "rule_max_length", "rule_min_length", "rule_max", "rule_min",
        "rule_fallback", "ts_main", "ts_exception", "ts_boundary", "ts_role", "ts_state",
    }
    assert required <= set(TEMPLATES["en"])
    assert set(TEMPLATES["vi"]) == set(TEMPLATES["en"])


async def test_step_lock_added_step_rejected_then_templates():          # AC-75
    u, _, ucs = await _setup()
    uc = ucs["UC-ORD-02"]
    added = {"title": "Approve order", "goal": "g",
             "steps": [{"id": f"S{i}", "text": "x"} for i in range(1, 8)],  # S7 does not exist
             "exceptions": [{"id": f"E{i}", "text": "y"} for i in range(1, 5)]}
    run = Run.create(FakeLLM({"uc.phrase": [json.dumps(added), json.dumps(added)]}))
    out = await phrase_use_case(run, uc, u, u.brief, "en")
    assert not out["locked"] and out["retried"]
    assert list(out["steps"]) == [s.id for s in uc.steps]
    assert out["steps"]["S5"] == "The system sends a notification by email."
    assert sum(1 for s, _, _ in run.llm.calls if s == "uc.phrase") == 2
    assert out["templates_used"] == len(uc.steps) + len(uc.exceptions)


async def test_step_lock_reordered_rejected():
    u, _, ucs = await _setup()
    uc = ucs["UC-ORD-02"]
    reordered = {"title": "t", "goal": "g",
                 "steps": [{"id": s.id, "text": "Fine."} for s in reversed(uc.steps)],
                 "exceptions": [{"id": e.id, "text": "Fine."} for e in uc.exceptions]}
    run = Run.create(FakeLLM({"uc.phrase": [json.dumps(reordered), json.dumps(reordered)]}))
    out = await phrase_use_case(run, uc, u, u.brief, "en")
    assert not out["locked"]
    assert list(out["steps"]) == [s.id for s in uc.steps]


async def test_slot_check_replaces_sentence():                          # FA-UC-08
    u, _, ucs = await _setup()
    uc = ucs["UC-ORD-01"]
    good = {"title": "Create order", "goal": "g",
            "steps": [{"id": s.id, "text": "Fine."} for s in uc.steps],
            "exceptions": [{"id": e.id, "text": "Fine."} for e in uc.exceptions]}
    good["exceptions"][1]["text"] = 'If the quantity is above 101, show "Too many".'
    out = await phrase_use_case(Run.create(FakeLLM({"uc.phrase": json.dumps(good)})), uc, u, u.brief, "en")
    assert out["locked"] and out["templates_used"] == 1
    assert out["exceptions"]["E2"] == 'If Số lượng is invalid, the system shows "Quantity must be at most 100; Quantity must be at least 1".'


def test_slot_check_rules():
    a = {"numbers": {"100"}, "messages": {"Insufficient stock for this order"}, "states": {"PENDING"}, "roles": {"MANAGER"}}
    assert slot_check('Show "Insufficient stock for this order" when over 100.', a, **KW)
    assert not slot_check("Only SALES can do it.", a, **KW)
    assert not slot_check("It becomes APPROVED.", a, **KW)
    assert not slot_check('Show "Too many" when over 100.', a, **KW)
    assert not slot_check("Allowed up to 99.", a, **KW)


async def test_echo_phrase_locked_no_templates():
    u, _, ucs = await _setup()
    uc = ucs["UC-ORD-02"]
    out = await phrase_use_case(Run.create(FakeLLM(echo=True)), uc, u, u.brief, "en")
    assert out["locked"] and not out["retried"] and out["templates_used"] == 0
    assert out["title"] == "Use case" and out["goal"] == "Goal of the use case."


async def test_prompt_size_cap():                                        # H3
    u, _, ucs = await _setup()
    uc = ucs["UC-ORD-02"]
    prompt = build_phrase_prompt(uc, slot_text(uc, u), "", {"S2": "word " * 20000}, "en")
    assert tok(prompt) <= 4000 and "word word word word word word word word word word word word" not in prompt
    big = u.model_copy(update={"root": str(_big_root()),
                               "facts": [f.model_copy(update={"path": "big.py", "start": 1, "end": 300})
                                         for f in u.facts]})
    run = Run.create(FakeLLM(echo=True))
    await phrase_use_case(run, uc, big, u.brief, "en")
    assert run.meter.summary()["uc.phrase"]["max_in"] <= 4000


def _big_root():
    import pathlib
    import tempfile
    root = pathlib.Path(tempfile.mkdtemp())
    (root / "big.py").write_text("\n".join("x = '" + "y" * 400 + "'" for _ in range(320)), encoding="utf-8")
    return root


async def test_rule_statements():
    u, rules, _ = await _setup()
    await phrase_rules(Run.create(FakeLLM(echo=True)), rules, u, "en")
    assert next(r for r in rules if r.id == "BR-ORD-02").statement == "Customer name is required"   # L4: the fact's message
    assert next(r for r in rules if r.id == "BR-ORD-05").statement == 'Rejected with "Insufficient stock for this order" when The condition must hold'


async def test_rule_statement_guard_fallback():
    u, rules, _ = await _setup()
    bad = json.dumps({"items": [{"id": "BR-ORD-05", "text": "Stock below 999 is rejected."}]})
    await phrase_rules(Run.create(FakeLLM({"rule.phrase": bad})), rules, u, "en")
    r = next(r for r in rules if r.id == "BR-ORD-05")
    # M-1: the statement cell no longer carries code; the condition stays in condition_text (Traceability column)
    # M5: a guard with a message keeps the framed message; the condition clause failed the slot check
    assert r.statement == 'Rejected with "Insufficient stock for this order"' and not r.unworded and r.condition_text


async def test_rule_statement_vi_template():
    u, rules, _ = await _setup()
    await phrase_rules(Run.create(FakeLLM(echo=True)), rules, u, "vi")
    assert next(r for r in rules if r.id == "BR-ORD-02").statement == "Tên khách hàng là bắt buộc."


async def test_slot_text_maps_business_names():
    u, _, ucs = await _setup()
    slots = slot_text(ucs["UC-ORD-01"], u)
    exc = next(x for x in ucs["UC-ORD-01"].exceptions if x.kind == "validation" and x.field == "quantity")
    assert slots[exc.id]["field"] == "Số lượng"
    assert template_sentence(exc, slots[exc.id], "en").startswith("If Số lượng is invalid")


def test_i1_slot_check_case_insensitive_and_separators():                # review I-1
    a = {"numbers": set(), "messages": set(), "states": {"PENDING"}, "roles": {"MANAGER"}}
    kw = dict(all_states={"PENDING", "APPROVED", "IN_PROGRESS", "NO"}, all_roles={"MANAGER", "SALES"})
    assert not slot_check("The order changes from approved to cancelled.", a, **kw)
    assert not slot_check("A sales clerk opens it.", a, **kw)
    assert not slot_check("The order is in progress.", a, **kw)
    assert not slot_check("It is IN-PROGRESS.", a, **kw)
    assert slot_check("The pending order is shown to the manager.", a, **kw)
    assert slot_check("There is no problem.", a, **kw)                    # names under 3 letters are not matched
    assert slot_check("The disapproved list is empty.", a, **kw)          # word boundary


async def test_i1_lowercase_lies_use_templates():
    u, _, ucs = await _setup()
    uc = ucs["UC-ORD-02"]
    lies = {"title": "Approve order", "goal": "g",
            "steps": [{"id": s.id, "text": "The order changes from approved to cancelled." if s.id == "S3" else "Fine."}
                      for s in uc.steps],
            "exceptions": [{"id": e.id, "text": "A sales clerk may retry." if e.id == "E1" else "Fine."}
                           for e in uc.exceptions]}
    out = await phrase_use_case(Run.create(FakeLLM({"uc.phrase": json.dumps(lies)})), uc, u, u.brief, "en")
    assert out["locked"] and out["templates_used"] == 2
    assert "cancelled" not in out["steps"]["S3"] and "sales" not in out["exceptions"]["E1"].lower()


async def test_m1_transition_statement_template():
    u, rules, _ = await _setup()
    await phrase_rules(Run.create(FakeLLM(echo=True)), rules, u, "en")
    name = next(e.business_name or e.name for e in u.brief.entities if e.name == "Order")
    assert next(r for r in rules if r.id == "BR-ORD-07").statement == f"{name} can change from PENDING to APPROVED."
    await phrase_rules(Run.create(FakeLLM(echo=True)), rules, u, "vi")
    assert next(r for r in rules if r.id == "BR-ORD-07").statement == f"{name} có thể chuyển từ PENDING sang APPROVED."
    tr = next(r for r in rules if r.id == "BR-ORD-07").model_copy(update={"from_": []})
    from api.services.wiki.understanding.fn_phrase import _transition_statement
    assert _transition_statement(tr, u, "en").endswith("from any state to APPROVED.")


def test_i7_merged_steps_render_as_text():                               # review I-7
    from api.services.wiki.understanding.fn_usecases import Step
    step = Step(id="S3", type="write", slots={"entity": ["Order", "OrderItem"], "op": ["create", "update"]})
    sl = _step_slots_of(step)
    text = template_sentence(step, sl, "en")
    assert text == "The system creates/updates Order and OrderItem." and "[" not in text
    tr = Step(id="S4", type="transition", slots={"entity": ["A"], "from": ["X", "Y"], "to": ["Z", "W"]})
    assert template_sentence(tr, _step_slots_of(tr), "en") == "A changes from X, Y to Z, W."


def _step_slots_of(step):
    from api.services.wiki.understanding.fn_phrase import _step_slots
    from api.services.wiki.understanding.model import Understanding
    return _step_slots(Understanding(root="."), None, step)


def test_i6_non_ui_templates():
    from api.services.wiki.understanding.fn_usecases import Step
    for lang, want in (("en", "External client calls POST /api/reports."), ("vi", "External client gọi POST /api/reports.")):
        st = Step(id="S1", type="actor_action", slots={"actor": "External client", "label": "POST /api/reports",
                                                       "trigger_kind": "endpoint"})
        assert template_sentence(st, _step_slots_of(st), lang) == want
    job = Step(id="S1", type="actor_action", slots={"actor": "Timer", "label": "0 2 * * *", "trigger_kind": "job"})
    assert template_sentence(job, _step_slots_of(job), "en") == "The system runs the scheduled job (0 2 * * *)."
    con = Step(id="S1", type="actor_action", slots={"actor": "kafka", "label": "orders", "trigger_kind": "consumer"})
    assert template_sentence(con, _step_slots_of(con), "en") == "The system receives a message on orders."
