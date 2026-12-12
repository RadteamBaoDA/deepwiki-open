"""Fix wave X11: (1) a reworded rule keeps the qualifier of an operand (`token_hash`), (2) the try/except guard form,
(3) a use-case step names the rule and its condition, not the bare message. 1 and 3 run through phrase_rules / phrase_use_case."""
import asyncio
import json
import re

from test_und_fixwave_w import _uc, _world

from api.services.wiki.understanding.brief import build_skeleton
from api.services.wiki.understanding.fake import FakeLLM
from api.services.wiki.understanding.fn_phrase import _drops_qualifier, phrase_rules, phrase_use_case
from api.services.wiki.understanding.fn_rules import merge_rules
from api.services.wiki.understanding.guards import guard_form
from api.services.wiki.understanding.llm import Run

AUT_ROUTES = ["async def create(session_id, auth_session):", "    await revoke(session_id, auth_session)"]
AUT_SVC = ["async def revoke(session_id, auth_session):",
           "    if auth_session.token_hash.startswith(session_id):",
           '        raise ValueError("Use logout to end the current session")']
AUT_MSG = "Use logout to end the current session"
LOST = "the supplied session identifier is the prefix of the caller's current session token"
KEPT = "the supplied session identifier is the prefix of the caller's current session token hash"


def _phrased(tmp_path, said):
    u = _world(tmp_path, AUT_ROUTES, AUT_SVC, [("revoke", 2)], {"revoke_block": ("revoke", 2, 3, AUT_MSG)})
    rules, _ = merge_rules(u, build_skeleton(u))
    llm = FakeLLM({"rule.phrase": lambda p: json.dumps({"items": [{"id": i, "text": said} for i in re.findall(r'<rule id="([^"]*)"', p)]})})
    asyncio.run(phrase_rules(Run.create(llm), rules, u, "en"))
    return u, rules[0]


# ---------- 1 ----------

def test_x11_1_lost_qualifier_is_refused_and_the_code_built_statement_is_used(tmp_path):
    _, r = _phrased(tmp_path, LOST)
    assert "session token" not in r.statement and "auth_session.token_hash.startswith(session_id)" in r.statement
    assert r.statement.startswith(f'Rejected with "{AUT_MSG}"')


def test_x11_1_a_sentence_naming_the_qualifier_is_kept(tmp_path):
    _, r = _phrased(tmp_path, KEPT)
    assert "session token hash" in r.statement


def test_x11_1_generic_last_segments_do_not_fire():
    for cond in ("row.user_id == x", "row.value > 3", "row.expires_at < now", "payload.data is None"):
        assert not _drops_qualifier("the user is not the one the request names", cond), cond
    assert _drops_qualifier("the session token is wrong", "a.token_hash == b") == "hash"
    assert not _drops_qualifier("the token hash is wrong", "a.token_hash == b")


# ---------- 2 ----------

GOA_SRC = ["def f(filter):", "    try:", "        zone = ZoneInfo(filter.timezone)",
           "    except (ZoneInfoNotFoundError, ValueError) as exc:",
           '        raise ValueError("timezone must be a valid IANA timezone") from exc', "    return zone"]


def _guard_form(tmp_path, lines, start, end):
    (tmp_path / "m.py").write_text("\n".join(lines), encoding="utf-8")
    return guard_form(str(tmp_path), "m.py", start, end)


def test_x11_2_try_except_form_is_reject_with_the_call_and_the_exceptions(tmp_path):
    assert _guard_form(tmp_path, GOA_SRC, 4, 5) == ("reject", "ZoneInfo(filter.timezone) raises ZoneInfoNotFoundError or ValueError")


def test_x11_2_a_reraise_of_the_caught_exception_is_not_a_guard(tmp_path):
    for raised in ("raise", "raise exc"):
        src = [*GOA_SRC[:4], f"        {raised}", "    return zone"]
        assert _guard_form(tmp_path, src, 4, 5) == ("", ""), raised


def test_x11_2_the_rule_row_states_the_condition_as_a_code_span(tmp_path):
    svc = ["async def listing(filter):", *GOA_SRC[1:5]]
    u = _world(tmp_path, ["async def create(filter):", "    await listing(filter)"], svc, [("listing", 2)],
               {"tz": ("listing", 4, 5, "timezone must be a valid IANA timezone")})
    rules, _ = merge_rules(u, build_skeleton(u))
    asyncio.run(phrase_rules(Run.create(FakeLLM()), rules, u, "en", [_uc(u)]))
    r = rules[0]
    assert r.form == "reject"
    assert "when `ZoneInfo(filter.timezone) raises ZoneInfoNotFoundError or ValueError`" in r.statement
    assert "could not be worded" not in r.statement


# ---------- 3 ----------

def test_x11_3_check_step_names_the_rule_and_its_condition(tmp_path):
    u = _world(tmp_path, AUT_ROUTES, AUT_SVC, [("revoke", 2)], {"revoke_block": ("revoke", 2, 3, AUT_MSG)})
    rules, _ = merge_rules(u, build_skeleton(u))
    uc = _uc(u)
    asyncio.run(phrase_rules(Run.create(FakeLLM()), rules, u, "en", [uc]))
    out = asyncio.run(phrase_use_case(Run.create(FakeLLM()), uc, u, build_skeleton(u), "en"))
    checks = [s for s in uc.steps if s.type == "check" and s.slots.get("kind") == "condition"]
    assert checks
    text = out["steps"][checks[0].id]
    assert text.startswith("The system checks that the request does not break this rule: BR-")
    assert f'Rejected with "{AUT_MSG}"' in text
