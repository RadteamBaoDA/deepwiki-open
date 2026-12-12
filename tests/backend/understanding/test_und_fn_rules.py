import pytest

from api.services.wiki.understanding.fn_rules import (
    build_state_machines,
    label_transitions,
    merge_rules,
    render_state_diagram,
)
from api.services.wiki.understanding.model import Brief, Capability, Entry, Fact, Understanding
from fixture_llm import GOLDEN, fixture_understanding

pytestmark = pytest.mark.asyncio


def shuffled(u: Understanding) -> Understanding:
    return u.model_copy(update={"facts": list(reversed(u.facts)), "entries": list(reversed(u.entries))})


async def test_fixture_rules_golden():                                 # AC-76
    u, _, _ = await fixture_understanding()
    rules, unknowns = merge_rules(u, u.brief)
    got = [r.model_dump(by_alias=True, exclude_none=True) for r in rules]
    for want, have in zip(GOLDEN["rules"], got, strict=True):
        assert {k: have.get(k) for k in want} == want
    assert [[k.kind, k.subject] for k in unknowns] == GOLDEN["functional_unknowns"]


async def test_fixture_state_machine():                                 # AC-77
    u, _, _ = await fixture_understanding()
    rules, _ = merge_rules(u, u.brief)
    sm = build_state_machines(u, rules)
    want = GOLDEN["state_machines"][0]
    assert (sm[0].states, sm[0].initial, sm[0].final, sm[0].no_incoming) == (
        want["states"], want["initial"], want["final"], want["no_incoming"])
    assert [(t["from"], t["to"]) for t in sm[0].transitions] == [("PENDING", "APPROVED")]
    d = render_state_diagram(sm[0], {})
    assert "[*] --> PENDING" in d and "PENDING --> APPROVED" in d and d.count("-->") == 2


def test_ui_only_rule_and_gen_capability():
    # validation "ui:note.max_length" (ui only); guard reached from entries of two capabilities
    fn = "app/svc.py::Svc.run"
    u = Understanding(root=".", facts=[
        Fact(kind="rule.validation", key="ui:note.max_length", path="ui/note.ts", start=3, end=3,
             attrs={"target": "note", "constraint": "max_length", "value": 100, "layer": "ui"}),
        Fact(kind="rule.guard", key="Svc.run:ok", path="app/svc.py", start=10, end=12, fn=fn,
             attrs={"condition_text": "!ok", "message": "Not ok", "subjects": ["ok"]}),
    ], entries=[
        Entry(id="ui_action:a", kind="ui_action", fact="ui.action:a", handler="h", reach=[fn]),
        Entry(id="ui_action:b", kind="ui_action", fact="ui.action:b", handler="h", reach=[fn]),
    ])
    brief = Brief(capabilities=[
        Capability(id="cap-1", code="AAA", entries=["ui_action:a"]),
        Capability(id="cap-2", code="BBB", entries=["ui_action:b"]),
    ])
    rules, unknowns = merge_rules(u, brief)
    assert not any(k.subject == "note:max_length" for k in unknowns)   # O6c: one layer cannot contradict itself
    assert next(r for r in rules if r.source == "guard").id.startswith("BR-GEN-")


def test_transition_without_from():
    u = Understanding(root=".", facts=[
        Fact(kind="data.entity", key="Ticket", path="app/t.py", start=1, end=5,
             attrs={"table": "tickets", "fields": [{"name": "status", "type": "TicketStatus"}]}),
        Fact(kind="data.enum", key="TicketStatus", path="app/t.py", start=1, end=1,
             attrs={"values": ["OPEN", "CLOSED"]}),
        Fact(kind="rule.state_transition", key="Ticket.status:->CLOSED", path="app/t.py", start=3, end=3,
             attrs={"entity": "Ticket", "field": "status", "from": [], "to": "CLOSED"}),
    ])
    rules, _ = merge_rules(u, Brief())
    sm = build_state_machines(u, rules)[0]
    assert sm.transitions[0]["from"] is None
    assert "ANY" not in render_state_diagram(sm, {})   # X2 G: no proven origin, no edge


async def test_ids_deterministic():                                    # AC-83 part
    u, _, _ = await fixture_understanding()
    a, _ = merge_rules(u, u.brief)
    b, _ = merge_rules(shuffled(u), u.brief)
    assert [r.id for r in a] == [r.id for r in b]
    assert [r.model_dump() for r in a] == [r.model_dump() for r in b]


async def test_label_transitions_fills_use_cases():
    u, _, _ = await fixture_understanding()
    rules, _ = merge_rules(u, u.brief)
    machines = build_state_machines(u, rules)
    class UC:  # stand-in for a Task 20 use case: only id and rules are read
        id = "UC-ORD-02"
        rules = ["BR-ORD-07"]
    label_transitions(machines, [UC()])
    assert machines[0].transitions[0]["use_cases"] == ["UC-ORD-02"]
    assert "PENDING --> APPROVED : Approve order" in render_state_diagram(machines[0], {"UC-ORD-02": "Approve order"})


def _ent(name, table, fields):
    return Fact(kind="data.entity", key=name, path=f"{name}.java", start=1, end=5,
                attrs={"table": table, "fields": fields})


def test_i3_same_field_name_on_two_entities_gives_two_rules():          # review I-3
    facts = [_ent("Customer", "customers", [{"name": "name"}]), _ent("Product", "products", [{"name": "name"}])]
    for ent, value in (("Customer", 50), ("Product", 200)):
        facts.append(Fact(kind="rule.validation", key=f"api:{ent}.name.max", path=f"{ent}.java", start=2, end=2,
                          attrs={"target": f"{ent}.name", "constraint": "max_length", "value": value,
                                 "layer": "api", "message": f"{ent} name too long"}))
    facts.append(Fact(kind="rule.validation", key="ui:name.max", path="ui.ts", start=2, end=2,
                      attrs={"target": "name", "constraint": "max_length", "value": 50, "layer": "ui"}))
    rules, _ = merge_rules(Understanding(root=".", facts=facts), Brief())
    got = {r.entity: (r.values, r.message) for r in rules}
    assert got["Customer"][0] == {"api": 50} and got["Product"] == ({"api": 200}, "Product name too long")
    assert len(rules) == 3   # the unresolved UI field stays name-only (two entities share the name)


def test_i12_enum_field_without_transitions_is_no_lifecycle():          # review I-12
    u = Understanding(root=".", facts=[
        _ent("User", "users", [{"name": "role", "type": "Role"}, {"name": "status", "type": "str", "default": "open"}]),  # N3: a machine needs a state
        Fact(kind="data.enum", key="Role", path="User.java", start=1, end=1, attrs={"values": ["ADMIN", "USER"]}),
    ])
    assert [m.field for m in build_state_machines(u, [])] == ["status"]


def test_m6_status_names_are_whole_words():
    from api.services.wiki.understanding.fn_rules import STATUS_RE
    for yes in ("status", "order.status", "orderStatus", "ORDER_STATE", "lifecycle", "phase"):
        assert STATUS_RE.search(yes), yes
    for no in ("useState", "statement", "estate", "status_code", "statusCode", "http_status", "response.status_code"):
        assert not STATUS_RE.search(no), no


def test_m12_mermaid_state_names_are_escaped():
    from api.services.wiki.understanding.fn_rules import StateMachine
    sm = StateMachine(entity="E", field="status", states=["In Progress", "Done (ok)"], initial="In Progress",
                      transitions=[{"from": "In Progress", "to": "Done (ok)", "use_cases": [], "rule": "BR-1"}])
    d = render_state_diagram(sm, {})
    assert 'state "In Progress" as s1' in d and 'state "Done (ok)" as s2' in d
    assert "[*] --> s1" in d and "s1 --> s2 : BR-1" in d
