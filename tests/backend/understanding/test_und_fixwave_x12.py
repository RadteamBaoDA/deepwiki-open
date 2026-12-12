"""Fix wave X12: statement keeps every part of the stated condition, neutral goal actor, AI claims need AI evidence,
a true same-subject follow-up survives a chained dangling check."""
import pytest

from api.services.wiki.understanding.fn_rules import Rule

COND4 = 'owner is None or owner.a != "x" or owner.b is not None or owner.c != 1'


def test_x12_1_missing_parts_follow_the_stated_condition(tmp_path):
    from test_und_fixwave_w import _world
    from api.services.wiki.understanding.fn_phrase import TEMPLATES, _not_found, rule_missing
    svc = ["async def one(session):",
           "    owner = await session.get(Owner, 1)",
           "    if (owner is None or owner.a != \"x\"",
           "            or owner.b is not None",
           "            or owner.c != 1):",
           "        raise ValueError(\"m\")"]
    u = _world(tmp_path, ["async def create(body, session):", "    await one(session)"], svc, [("one", 2)], {"g": ("one", 3, 6, "m")})
    f = next(iter(u.facts_of("rule.guard")))
    f.attrs["condition_text"] = 'owner is None or owner.a != "x"'
    r = Rule(id="R", source="guard", merge_key="k", message="m", condition_text=COND4, form="reject")
    import api.services.wiki.understanding.fn_phrase as fp
    old, fp._fact_of = fp._fact_of, lambda u_, r_: f
    try:
        rule_missing(u, r)
    finally:
        fp._fact_of = old
    out = _not_found(r, r.condition_text, TEMPLATES["en"])
    assert "owner is not found" in out
    for part in ('owner.a != "x"', "owner.b is not None", "owner.c != 1"):
        assert part in out


# ---------- 2: a generic actor in the goal ----------

def _goal_out(goal, actor="Visitor", model=True):
    import asyncio

    import api.services.wiki.understanding.fn_phrase as fp
    from api.services.wiki.understanding.fn_usecases import Step, UseCase
    from api.services.wiki.understanding.model import Understanding
    uc = UseCase(id="UC-1", kind="command", cap="X", entries=[], title="Sign in", trigger={}, actors=[actor],
                 steps=[Step(id="S1", type="actor_action", slots={"actor": actor, "label": "Save"})])

    async def fake_ask(run, prompt, schema, norm, step="", **kw):
        if not model:
            raise RuntimeError("down")
        return fp.PhraseOut(title="Sign in", goal=goal, steps=[fp.IdText(id="S1", text="The user saves.")], exceptions=[])
    old, fp._ask = fp._ask, fake_ask
    try:
        return asyncio.run(fp.phrase_use_case(None, uc, Understanding(root="."), None, "en"))
    finally:
        fp._ask = old


def test_x12_2_generic_actor_in_goal_is_neutralised():
    for given, want in [("A user with workspace write access edits a goal's title and milestones.", "The user edits a goal's title and milestones."),
                        ("Visitor signs in with email and password.", "The user signs in with email and password."),
                        ("Issue a CSRF token to an external client.", "Issue a CSRF token to the client.")]:
        out = _goal_out(given)
        assert out["goal"] == want and out["goal_reason"] == ""


def test_x12_2_goal_checks_still_refuse():
    out = _goal_out("The user signs in within 99 seconds.")
    assert out["goal_reason"] == "slot_check" and out["goal_refused"] == "The user signs in within 99 seconds."


def test_x12_2_fallback_names_no_generic_actor():
    from api.services.wiki.understanding.actors import mentions_generic_actor
    out = _goal_out("", model=False)
    assert out["goal"] and not mentions_generic_actor(out["goal"])


# ---------- 3: an AI claim needs AI in the code ----------

def _cap_world(path):
    from api.services.wiki.understanding.model import Capability, Entry, Fact, Understanding
    f = Fact(kind="contract.http.provides", key=f"POST {path}", path="a.py", start=1, end=1,
             attrs={"method": "POST", "path": path, "handler": "h"})
    u = Understanding(root=".", facts=[f], entries=[Entry(id="en1", kind="endpoint", fact=f.id, handler="h")])
    return u, Capability(id="c", code="GOA", name="Goal plans", description="Plans goals.", entries=["en1"])


def test_x12_4_ai_origin_needs_ai_evidence():
    from api.services.wiki.understanding.brief_naming import verify_sentence
    s = "The system offers AI-proposed goal plans [C1]."
    u, cap = _cap_world("/api/v1/goals")
    assert not verify_sentence(s, {"C1": cap}, u=u, cap=None)
    u, cap = _cap_world("/api/v1/model_gateway/chat")
    assert verify_sentence(s, {"C1": cap}, u=u, cap=None)


@pytest.mark.asyncio
async def test_x12_4_llm_part_drops_an_unsupported_ai_claim():
    from api.services.wiki.understanding.fn_pages import llm_part

    class Run:
        async def call(self, prompt, step=""):
            return "Goals are tracked [E1]. Plans proposed by AI [E1]."
    text, removed = await llm_part(Run(), "x", "", [("Goal list", ["a.py:1-1"])], "en")
    assert removed == 1 and "AI" not in text
    text, removed = await llm_part(Run(), "x", "", [("OpenAI-compatible connector", ["a.py:1-1"])], "en")
    assert removed == 0 and "AI" in text


# ---------- 4: a chained dangling check keeps a true same-subject follow-up ----------

def _drop_unlockable(x):
    return None if "cannot be locked" in x else x


def test_x12_3_same_subject_follow_up_kept_when_the_check_keeps_it():
    from api.services.wiki.understanding.page_checks import _map_sentences
    log: list = []
    md = ("It returns `None` and rolls back the session when the row cannot be locked, so nothing is lost. "
          "It also returns `None` when the subject or the owner's identity is bound to a different issuer or subject.")
    out, _ = _map_sentences(md, _drop_unlockable, log)
    assert "different issuer" in out and "cannot be locked" not in out
    assert not any("dangling" in str(e) for e in log)


def test_x12_3_chain_still_fires_after_a_named_subject():
    from api.services.wiki.understanding.page_checks import _map_sentences
    out, _ = _map_sentences("`a.py` defines `x` and it cannot be locked. It then defines `y`.", _drop_unlockable)
    assert out == ""


def test_x12_3_chain_still_fires_on_does_so():
    from api.services.wiki.understanding.page_checks import _map_sentences
    out, _ = _map_sentences("It cannot be locked. It does so twice.", _drop_unlockable)
    assert out == ""
