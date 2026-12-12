import pytest

from api.services.wiki.understanding.fn_matrix import build_matrix, build_scenarios, mark_coverage
from api.services.wiki.understanding.fn_rules import merge_rules
from api.services.wiki.understanding.fn_usecases import build_use_cases
from api.services.wiki.understanding.model import Brief, Capability, Entry, Fact, Understanding
from fixture_llm import GOLDEN, fixture_understanding

pytestmark = pytest.mark.asyncio


async def fixture_model():
    u, _, _ = await fixture_understanding()
    rules, _ = merge_rules(u, u.brief)
    ucs = build_use_cases(u, u.brief, rules)
    return u, ucs, rules


async def test_fixture_matrix_and_scenarios():                          # AC-78, AC-79
    u, ucs, rules = await fixture_model()
    m = build_matrix(u, ucs)
    assert m.model_dump(include={"roles", "allowed", "ui_only"}) == GOLDEN["permission_matrix"]
    sc = build_scenarios(u, ucs, rules, m)
    mark_coverage(u, ucs, sc)
    assert {k: len(v) for k, v in sc.items()} == GOLDEN["scenario_counts"]
    b = [s for s in sc["UC-ORD-01"] if s.kind == "boundary"]
    assert {s.field: s.rows for s in b} == GOLDEN["boundaries"]["UC-ORD-01"]
    covered = [[s.id, t] for v in sc.values() for s in v for t in s.covered_by]
    assert covered == [[x[0], f"backend/src/test/java/com/acme/order/service/OrderServiceTest.java:{x[1]}"]
                       for x in GOLDEN["covered"]]


def test_ui_only_permission():                                          # AC-78
    # button permission MANAGER (layer ui) on the create screen's action; no endpoint handler carries a grant
    action = Fact(kind="ui.action", key="S#approve", path="s/s.component.html", start=1, end=1,
                  attrs={"handler": "approve"})
    grant = Fact(kind="auth.permission", key="ui:MANAGER:S#approve", path="s/s.component.html", start=2, end=2,
                 attrs={"subject": "MANAGER", "object": "S#approve", "layer": "ui", "source": "template"})
    entry = Entry(id="ui_action:S#approve", kind="ui_action", fact="ui.action:S#approve", handler="",
                  screen="S", write=True)
    u = Understanding(root=".", facts=[action, grant], entries=[entry])
    brief = Brief(capabilities=[Capability(id="cap-test", code="ORD", entries=["ui_action:S#approve"])])
    ucs = build_use_cases(u, brief, [])
    assert [uc.id for uc in ucs] == ["UC-ORD-01"]
    m = build_matrix(u, ucs)
    assert m.ui_only == [["MANAGER", "UC-ORD-01"]]


async def test_no_auth_statement():                                     # AC-78
    u, _, rules = await fixture_model()
    u_no_auth = u.model_copy(update={"facts": [f for f in u.facts if not f.kind.startswith("auth.")]})
    ucs = build_use_cases(u_no_auth, u.brief, rules)
    m = build_matrix(u_no_auth, ucs)
    assert m.statement == "No role restriction found in code"
    assert m.roles == [] and m.allowed == [] and m.ui_only == []


async def test_i4_no_state_scenarios_when_from_is_unknown():            # review I-4
    u, _, _ = await fixture_understanding()
    facts = [f.model_copy(update={"attrs": {**f.attrs, "from": []}}) if f.kind == "rule.state_transition" else f
             for f in u.facts]
    u2 = u.model_copy(update={"facts": facts})
    rules, _ = merge_rules(u2, u2.brief)
    ucs = build_use_cases(u2, u2.brief, rules)
    sc = build_scenarios(u2, ucs, rules, build_matrix(u2, ucs))["UC-ORD-02"]
    assert not [s for s in sc if s.kind == "state"]


async def test_m1_boundary_title_uses_field_label():
    u, ucs, rules = await fixture_model()
    sc = build_scenarios(u, ucs, rules, build_matrix(u, ucs))["UC-ORD-01"]
    titles = [s.title for s in sc if s.kind == "boundary"]
    assert "Boundary values of Số lượng" in titles and not any("customername" in t for t in titles)
