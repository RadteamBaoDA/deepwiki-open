from api.services.wiki.understanding.brief import (
    build_skeleton,
    capability_code,
    capability_id,
    status_field,
)
from api.services.wiki.understanding.model import Entry, Fact, FileMeta, Function, Label, Understanding


def mk_u(entries=(), facts=(), functions=(), labels=None, files=None) -> Understanding:
    return Understanding(
        root=".", entries=list(entries), facts=list(facts),
        functions={f.id: f for f in functions}, labels=labels or {}, files=files or {})


def E(eid, kind="ui_action", fact=None, handler="", screen=None, entities=None, write=False, reach=()):
    return Entry(id=eid, kind=kind, fact=fact or f"ui.action:{eid}", handler=handler, screen=screen,
                 reach=list(reach), entities=entities or {}, write=write)


def F(kind, key, *, fn=None, start=1, end=1, file="app/x.py", **attrs) -> Fact:
    return Fact(kind=kind, key=key, attrs=attrs, path=file, start=start, end=end, fn=fn)


def rename_handler(u: Understanding, old: str, new: str) -> Understanding:
    """Rename an action handler: entry ids, entry fact ids and fact keys change, nothing else."""
    entries = [e.model_copy(update={"id": e.id.replace(old, new), "fact": e.fact.replace(old, new)})
               for e in u.entries]
    facts = [f.model_copy(update={"key": f.key.replace(old, new)}) for f in u.facts]
    return u.model_copy(update={"entries": entries, "facts": facts})


def test_actors_backend_only():
    u = mk_u(
        facts=[F("auth.role", "ADMIN", source="x"), F("job.scheduled", "nightly", schedule="0 2 * * *")],
        entries=[E("e1", kind="endpoint", fact="contract.http.provides:GET /api/x")])
    b = build_skeleton(u)
    assert [(a.name, a.kind) for a in b.actors] == [("ADMIN", "human"), ("External client", "system"), ("Timer", "timer")]


def test_actors_user_when_screens_and_no_roles():
    u = mk_u(facts=[F("ui.screen", "S1", template="s1.html")])
    b = build_skeleton(u)
    assert [a.name for a in b.actors] == ["User"]


def test_rule1_primary_entity_tie_uses_label_overlap():
    # Customer and Order both weigh 2; the entry's top label "approve order" shares a word with Order only
    labels = {
        "S.approve": [Label(text="approve order", cls="operation", score=1.0, origin=1.0)],
        "data.entity:Order": [Label(text="order header", cls="thing", score=1.0, origin=1.0)],
        "data.entity:Customer": [Label(text="customer record", cls="thing", score=1.0, origin=1.0)],
    }
    # e2 keeps the Order group from being a singleton (rule 4 would send a lone entry to Other)
    u = mk_u(entries=[E("e1", entities={"Customer": 2, "Order": 2}, handler="S.approve", write=True),
                      E("e2", entities={"Order": 1})],
             labels=labels)
    b = build_skeleton(u)
    assert [c.primary_entity for c in b.capabilities] == ["Order"]
    assert b.capabilities[0].name == "order header"


def test_capability_grouping():
    # e1 ui_action writes Order(2) reads Customer(1) on screen S1; e2 reads Order on S2; e3 no entity on S1;
    # e4 endpoint /api/reports/daily no entity; e5 writes OrderItem (Order declares composition OrderItem)
    facts = [
        F("data.entity", "Order", relations=[{"target": "OrderItem", "kind": "composition"}]),
        F("data.entity", "OrderItem"),
        F("data.entity", "Customer"),
        F("contract.http.provides", "GET /api/reports/daily", method="GET", path="/api/reports/daily",
          handler="R.daily"),
    ]
    entries = [
        E("e1", entities={"Order": 2, "Customer": 1}, screen="S1", write=True),
        E("e2", entities={"Order": 1}, screen="S2"),
        E("e3", screen="S1"),
        E("e4", kind="endpoint", fact="contract.http.provides:GET /api/reports/daily"),
        E("e5", entities={"OrderItem": 2}, screen="S1", write=True),
    ]
    b = build_skeleton(mk_u(entries=entries, facts=facts))
    groups = {c.code: sorted(c.entries) for c in b.capabilities}
    assert groups == {"ORD": ["e1", "e2", "e3", "e5"], "OTH": ["e4"]}


def test_rule4_merges_similar_singleton():
    # Customer group (e3) has one entry and touches the same two entities as the Order group: J=1, 0.5*1 >= 0.3
    entries = [
        E("e1", entities={"Order": 2, "Customer": 1}),
        E("e2", entities={"Order": 2, "Customer": 1}),
        E("e3", entities={"Customer": 2, "Order": 1}),
    ]
    b = build_skeleton(mk_u(entries=entries))
    assert {c.code: sorted(c.entries) for c in b.capabilities} == {"ORD": ["e1", "e2", "e3"]}


def test_split_and_merge_limits():
    # rule 5: 14 write entries on Order, 7 on screen A and 7 on screen B -> two capabilities
    entries = ([E(f"a{i}", entities={"Order": 2}, screen="A", write=True) for i in range(7)]
               + [E(f"b{i}", entities={"Order": 2}, screen="B", write=True) for i in range(7)])
    b = build_skeleton(mk_u(entries=entries))
    assert sorted(c.code for c in b.capabilities) == ["ORD", "ORDE"]


def test_rule6_caps_at_25_groups():
    # 26 entity groups of two entries each, no shared entities or labels: merge smallest until 25 remain
    names = [chr(65 + i) * 2 + "Z" for i in range(26)]
    entries = [E(f"e{i}{j}", entities={n: 2}) for i, n in enumerate(names) for j in range(2)]
    b = build_skeleton(mk_u(entries=entries))
    assert len(b.capabilities) == 25
    assert sum(len(c.entries) for c in b.capabilities) == 52


def test_codes_and_ids_stable():
    assert capability_code("Order", set()) == "ORD" and capability_code("Ordinal", {"ORD"}) == "ORDI"
    assert capability_code("Or", set()) == "ORX"
    entries = [
        E("ui_action:S1#approve", fact="ui.action:S1#approve", entities={"Order": 2}, screen="S1", write=True),
        E("ui_action:S2#list", fact="ui.action:S2#list", entities={"Order": 1}, screen="S2"),
        E("ui_action:S3#view", fact="ui.action:S3#view", entities={"Customer": 2}, screen="S3"),
        E("ui_action:S3#edit", fact="ui.action:S3#edit", entities={"Customer": 2}, screen="S3"),
    ]
    facts = [F("ui.action", "S1#approve"), F("ui.action", "S2#list"), F("ui.action", "S3#view"),
             F("ui.action", "S3#edit")]
    u = mk_u(entries=entries, facts=facts)
    b1 = build_skeleton(u)
    u2 = rename_handler(u, "S1#approve", "S1#approveOrder")
    assert any(e.id == "ui_action:S1#approveOrder" for e in u2.entries)
    b2 = build_skeleton(u2)
    assert len(b1.capabilities) == 2
    assert [c.id for c in b2.capabilities] == [c.id for c in b1.capabilities]   # AC-83


def test_entities_external_flows():
    facts = [
        F("data.entity", "Order", fields=[{"name": "status", "type": "OrderStatus"}], relations=[]),
        F("data.enum", "OrderStatus", values=["PENDING", "APPROVED", "CANCELLED"]),
        F("data.entity", "Customer", fields=[{"name": "name", "type": "string"}], relations=[]),
        F("contract.http.consumes", "POST ${payment.url}/charge", fn="ui/api.ts::Api.pay", start=3,
          method="POST", path="${payment.url}/charge"),
        F("notify.send", "email:welcome", channel="email"),
    ]
    entries = [E("e1", entities={"Order": 2, "Customer": 1}, write=True), E("e2", entities={"Order": 1})]
    b = build_skeleton(mk_u(entries=entries, facts=facts))
    assert [e.name for e in b.entities] == ["Order", "Customer"]
    assert b.entities[0].states == ["APPROVED", "CANCELLED", "PENDING"]
    assert sorted((x.name, x.kind) for x in b.external_systems) == [("email", "mail"), ("payment.url", "http")]
    assert len(b.capabilities[0].key_flows) <= 3


def test_status_field_by_type_or_name():
    enum_typed = F("data.entity", "Order", fields=[{"name": "kind", "type": "OrderStatus"}])
    by_name = F("data.entity", "Order", fields=[{"name": "total", "type": "int"}, {"name": "state"}])
    plain = F("data.entity", "Order", fields=[{"name": "total", "type": "int"}])
    assert status_field(enum_typed, {"OrderStatus"}) == "kind"
    assert status_field(by_name) == "state"
    assert status_field(plain) is None


def test_glossary_stack_and_units():
    # DTO: 5 identifiers in 2 files -> candidate; URL: 2 identifiers -> not
    fns = [Function(id=f"{p}::{n}", name=n, qualified=n, path=p, start=1, end=2) for p, n in [
        ("a/x.py", "loadDTO"), ("a/y.py", "saveDTO"), ("b/z.py", "toDTO"), ("b/w.py", "mapDTO"),
        ("a/v.py", "DTOMapper"), ("b/q.py", "parseURL"), ("a/r.py", "buildURL")]]
    files = {
        "a/x.py": FileMeta(lines=3, sha256="x", kind="code", component="a", is_test=False),
        "web/app.tsx": FileMeta(lines=3, sha256="x", kind="code", component="web", is_test=False),
        "svc/pom.xml": FileMeta(lines=3, sha256="x", kind="config", component="svc", is_test=False),
        "old.kt": FileMeta(lines=3, sha256="x", kind="code", component="old", is_test=False, skipped="binary"),
    }
    b = build_skeleton(mk_u(functions=fns, files=files))
    assert [g.term for g in b.glossary] == ["DTO"]
    assert b.stack == ["Python", "TypeScript"]
    assert b.deployment_units == ["svc"]


def test_empty_understanding():
    b = build_skeleton(mk_u())
    assert b.capabilities == [] and b.actors == [] and b.entities == [] and b.external_systems == []


def test_rule2_route_prefix_groups_endpoints():
    # no entity on either endpoint: both group under route:/api/reports (first two path segments)
    facts = [F("contract.http.provides", "GET /api/reports/daily", method="GET", path="/api/reports/daily"),
             F("contract.http.provides", "GET /api/reports/weekly", method="GET", path="/api/reports/weekly")]
    entries = [E("e1", kind="endpoint", fact="contract.http.provides:GET /api/reports/daily"),
               E("e2", kind="endpoint", fact="contract.http.provides:GET /api/reports/weekly")]
    b = build_skeleton(mk_u(entries=entries, facts=facts))
    assert [(c.route_prefix, sorted(c.entries)) for c in b.capabilities] == [("/api/reports", ["e1", "e2"])]
