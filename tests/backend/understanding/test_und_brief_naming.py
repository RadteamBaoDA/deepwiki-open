import pytest

from api.services.wiki.understanding.brief import build_skeleton
from api.services.wiki.understanding.brief_naming import (
    PHRASINGS,
    build_brief,
    build_glossary,
    capability_items,
    make_digest,
    name_capabilities,
    name_entities,
    name_purpose,
    raise_unknowns,
    resolve_unknowns,
    verify_sentence,
)
from api.services.wiki.understanding.fake import FakeLLM
from api.services.wiki.understanding.files import SourceFile
from api.services.wiki.understanding.llm import Run, Settings, tok
from api.services.wiki.understanding.model import (
    Brief,
    Capability,
    Entry,
    Fact,
    FileMeta,
    Function,
    GlossaryEntry,
    Label,
    Understanding,
    Unknown,
)

pytestmark = pytest.mark.asyncio

FN = "api/svc/order_service.py:OrderService.approve"


def make_u(extra_facts=()) -> Understanding:
    """One capability: the Order entity reached from two UI actions (E1, E2 = entries, E3 = entity).

    Two entries keep the Order group out of the Other group (FA-BRF-03 rule 4 merges a lone entry)."""
    functions = {FN: Function(id=FN, name="approve", qualified="OrderService.approve",
                              path="api/svc/order_service.py", start=1, end=20)}
    facts = [
        Fact(kind="data.entity", key="Order", path="api/svc/order_service.py", start=1, end=1,
             attrs={"table": "orders", "fields": [{"name": "id", "type": "int"},
                                                  {"name": "status", "type": "OrderStatus"}]}),
        Fact(kind="data.enum", key="OrderStatus", path="api/svc/order_service.py", start=2, end=2,
             attrs={"values": ["NEW", "PAID"]}),
        Fact(kind="ui.action", key="e1", path="src/order/list.ts", start=3, end=3, attrs={}),
        Fact(kind="ui.action", key="e2", path="src/order/list.ts", start=4, end=4, attrs={}),
        *extra_facts,
    ]
    labels = {
        FN: [Label(text="Duyệt đơn", cls="operation", score=1.0, origin=1.0, lang="vi"),
             Label(text="approve", cls="operation", score=0.3, origin=0.3)],
        "data.entity:Order": [Label(text="Đơn hàng", cls="thing", score=1.0, origin=1.0, lang="vi"),
                              Label(text="order", cls="thing", score=0.3, origin=0.3)],
    }
    entries = [Entry(id=f"ui_action:{k}", kind="ui_action", fact=f"ui.action:{k}", handler=FN,
                     screen="OrderList", entities={"Order": 2}, write=True, reach=[FN])
               for k in ("e1", "e2")]
    files = {"api/svc/order_service.py": FileMeta(lines=20, sha256="x", kind="code",
                                                  component="api/svc", is_test=False)}
    return Understanding(root=".", facts=facts, functions=functions, labels=labels,
                         entries=entries, files=files)


def snap_of(path: str, lines: list[str]) -> dict[str, SourceFile]:
    return {path: SourceFile(path=path, text="\n".join(lines), lines=lines, sha256="x",
                             kind="config", component=".", is_test=False)}


def compose_lines() -> list[str]:
    # 9 lines; only line 5 mentions the payment URL, so every 7-line window containing it is 1-7, 2-8 or 3-9
    return ["services:", "  order:", "    image: order", "    environment:",
            "      PAYMENT_URL: http://payment:8080", "      LOG: info", "  payment:", "    image: payment",
            "    ports: [8080]"]


def consume_unlinked() -> Fact:
    return Fact(kind="contract.http.consumes", key="POST ${payment.url}/charge",
                path="api/svc/order_service.py", start=12, end=12, fn=None,
                attrs={"method": "POST", "path": "${payment.url}/charge"})


async def test_consensus_fallback_and_unknown():          # AC-72
    u = make_u()
    b = build_skeleton(u)
    run = Run.create(FakeLLM({"brief.capability": [
        '{"name": "Payroll", "description": "x [E1]."}', '{"name": "Weather", "description": "y [E1]."}',
        '{"name": "Chess", "description": "z [E1]."}']}))
    await name_capabilities(run, u, b)
    assert b.capabilities[0].name == "Đơn hàng"          # top thing label of Order
    assert [k.kind for k in b.unknowns] == ["capability_naming"]
    assert b.capabilities[0].confidence == "inferred"


async def test_consensus_two_matching_votes():
    u = make_u()
    b = build_skeleton(u)
    run = Run.create(FakeLLM({"brief.capability": [
        '{"name": "Order management", "description": "Manages orders [E1]."}',
        '{"name": "Chess", "description": "z [E1]."}',
        '{"name": "order Management", "description": "Handles orders [E1]."}']}))
    await name_capabilities(run, u, b)
    assert b.capabilities[0].name == "Order management" and b.unknowns == []
    # E1 is an exact entry and vote 1 and vote 2 both cite it, so the kept sentence is confirmed
    assert b.capabilities[0].confidence == "confirmed"


async def test_kafka_claim_removed():                       # AC-71
    u = make_u()
    b = build_skeleton(u)
    run = Run.create(FakeLLM({"brief.capability":
        '{"name": "Orders", "description": "Creates orders [E1]. It uses Kafka to publish events [E2]."}'}))
    await name_capabilities(run, u, b)                       # u has no messaging facts
    assert "Kafka" not in b.capabilities[0].description and b.stats["removed_sentences"] == 3   # one per vote


def test_verify_numbers_and_refs():
    u = make_u()
    cap = build_skeleton(u).capabilities[0]
    refs2 = {"E1": "Order alpha", "E2": "Order beta"}
    assert not verify_sentence("It has 3 entry points [E1][E2].", refs2, u=u, cap=cap)
    assert verify_sentence("It has 2 entry points [E1][E2].", refs2, u=u, cap=cap)
    assert not verify_sentence("No reference here.", refs2, u=u, cap=cap)
    assert not verify_sentence("Bad ref [E9].", refs2, u=u, cap=cap)


def test_verify_entity_and_component_scope():
    u = make_u()
    cap = build_skeleton(u).capabilities[0]
    refs = {"E1": "text"}
    # Order is in the capability, so mentioning it passes; an entity outside the capability does not
    assert verify_sentence("The order flow runs [E1].", refs, u=u, cap=cap)
    other = Fact(kind="data.entity", key="Invoice", path="api/svc/invoice.py", start=1, end=1, attrs={})
    u2 = make_u(extra_facts=[other])
    assert not verify_sentence("Invoice totals are computed [E1].", refs, u=u2, cap=cap)
    assert verify_sentence("Invoice totals are computed [E1].", refs, u=u2, cap=None)


def test_capability_items_order_and_exact():
    u = make_u()
    cap = build_skeleton(u).capabilities[0]
    items = capability_items(u, None, cap)
    assert [(ref, text) for ref, text, _ in items] == [
        ("E1", "ui_action Duyệt đơn (handler: order service approve; screen: OrderList)"),
        ("E2", "entity Order: Đơn hàng")]       # fix wave C: the two identical entry lines are listed once
    assert all(exact for _, _, exact in items)
    assert PHRASINGS[0] == "Name the business capability these items serve."


async def test_entity_business_name_votes():
    u = make_u()
    b = build_skeleton(u)
    run = Run.create(FakeLLM({"brief.entity": [
        '{"items": [{"id": "Order", "business_name": "Đơn hàng", "description": "d"}]}',
        '{"items": [{"id": "Order", "business_name": "đơn hàngs", "description": "d"}]}',
        '{"items": [{"id": "Order", "business_name": "Phiếu", "description": "d"}]}']}))
    await name_entities(run, u, b)
    assert b.entities[0].business_name == "Đơn hàng"


async def test_entity_business_name_fallback_to_label():
    u = make_u()
    b = build_skeleton(u)
    run = Run.create(FakeLLM({"brief.entity": [
        '{"items": [{"id": "Order", "business_name": "Phiếu", "description": "d"}]}',
        '{"items": [{"id": "Order", "business_name": "Vé", "description": "d"}]}',
        '{"items": [{"id": "Order", "business_name": "Lô", "description": "d"}]}']}))
    await name_entities(run, u, b)
    assert b.entities[0].business_name == "Đơn hàng"       # no two votes agree: top thing label


async def test_self_resolution_verified_quote():            # AC-73
    snap = snap_of("docker-compose.yml", compose_lines())
    u = make_u(extra_facts=[consume_unlinked()])
    b = build_skeleton(u)
    ok = '{"answer": "http://payment:8080", "quote": "PAYMENT_URL: http://payment:8080", "label": "docker-compose.yml:2-8"}'
    run = Run.create(FakeLLM({"brief.question": ok}))
    raise_unknowns(u, b)
    await resolve_unknowns(run, u, snap, b)
    k = [x for x in b.unknowns if x.kind == "unresolved_contract"][0]
    assert k.status == "resolved" and k.answer == "http://payment:8080"
    assert k.evidence == ["docker-compose.yml:2-8"]


async def test_self_resolution_bad_quote_stays_open():
    snap = snap_of("docker-compose.yml", compose_lines())
    u = make_u(extra_facts=[consume_unlinked()])
    b = build_skeleton(u)
    bad = '{"answer": "http://x", "quote": "PAYMENT_URL: http://x", "label": "docker-compose.yml:2-8"}'
    run = Run.create(FakeLLM({"brief.question": bad}))
    raise_unknowns(u, b)
    await resolve_unknowns(run, u, snap, b)
    k = [x for x in b.unknowns if x.kind == "unresolved_contract"][0]
    assert k.status == "open"


async def test_max_questions():
    u = make_u()
    b = build_skeleton(u)
    b.unknowns = [Unknown(id=f"unk-component_purpose-{i}", kind="component_purpose",
                          subject=f"component:c{i}", question="q", impact=i, status="open")
                  for i in range(25)]
    fake = FakeLLM({"brief.question": '{"answer": "not in the excerpts"}'})
    run = Run.create(fake, Settings(max_questions=20))
    await resolve_unknowns(run, u, {}, b)
    assert sum(1 for s, _, _ in fake.calls if s == "brief.question") == 20
    # highest impact first: the 20 asked are impacts 24..5
    assert all(k.status == "open" for k in b.unknowns)


def test_digest_cut():
    b = Brief(capabilities=[
        Capability(id=f"cap-{i}", code=f"C{i:03d}", name=f"Capability number {i} with a long business name",
                   description=f"Handles capability {i} for the users of this system [E1].",
                   entries=[f"e{j}" for j in range(i)])
        for i in range(1, 201)])
    d = make_digest(b)
    assert tok(d) <= 1500 and "Open questions: " in d
    kept = {line.split(" ")[1] for line in d.splitlines() if line.startswith("- ")}
    dropped = {c.code for c in b.capabilities} - kept
    assert kept and dropped
    kept_min = min(len(c.entries) for c in b.capabilities if c.code in kept)
    dropped_max = max(len(c.entries) for c in b.capabilities if c.code in dropped)
    assert kept_min >= dropped_max


async def test_purpose_consensus_and_fallback():
    u = make_u()
    u.repo_summary = None
    b = build_skeleton(u)
    b.capabilities = [Capability(id="cap-1", code="ORD", name="Orders", description="Creates orders [E1].")]
    same = '{"purpose": "Manages orders [C1].", "domain": "Commerce [C1]."}'
    run = Run.create(FakeLLM({"brief.purpose": same}))
    await name_purpose(run, u, b)
    assert b.purpose.text == "Manages orders [C1]." and b.purpose.confidence == "inferred"
    assert b.domain.text == "Commerce [C1]."

    from api.services.wiki.understanding.model import RepoSummary
    u.repo_summary = RepoSummary(purpose="Repo says so")
    diff = ['{"purpose": "Alpha [C1].", "domain": ""}', '{"purpose": "Zulu [C1].", "domain": ""}',
            '{"purpose": "Mike [C1].", "domain": ""}']
    b2 = build_skeleton(u)
    b2.capabilities = list(b.capabilities)
    await name_purpose(Run.create(FakeLLM({"brief.purpose": diff})), u, b2)
    assert b2.purpose.text == "Repo says so"


async def test_glossary_consensus_and_unknown():
    u = make_u()
    b = build_skeleton(u)
    b.glossary = [GlossaryEntry(term="DTO", meaning="", source="identifiers", confidence="unknown"),
                  GlossaryEntry(term="URL", meaning="", source="identifiers", confidence="unknown")]
    run = Run.create(FakeLLM({"brief.glossary": [
        '{"items": [{"term": "DTO", "meaning": "Data transfer object"}, {"term": "URL", "meaning": "Link"}]}',
        '{"items": [{"term": "DTO", "meaning": "data transfer objects"}, {"term": "URL", "meaning": "Address"}]}',
        '{"items": [{"term": "DTO", "meaning": "Document"}, {"term": "URL", "meaning": "Web link"}]}']}))
    await build_glossary(run, u, b)
    dto = b.glossary[0]
    assert dto.meaning == "Data transfer object" and dto.confidence == "inferred"
    assert b.glossary[1].meaning == "" and b.glossary[1].confidence == "unknown"
    assert [(k.kind, k.subject, k.status) for k in b.unknowns] == [("abbreviation", "URL", "open")]


def test_state_gap_only_without_default():
    enum_fact = Fact(kind="rule.state_transition", key="Order.status:PAID", path="api/svc/order_service.py",
                     start=5, end=5, attrs={"entity": "Order", "field": "status", "from": ["NEW"], "to": "PAID"})
    no_default = make_u(extra_facts=[enum_fact])
    b = build_skeleton(no_default)
    raise_unknowns(no_default, b)
    assert "Order.status:NEW" in [k.subject for k in b.unknowns if k.kind == "state_gap"]

    with_default_facts = [f for f in no_default.facts if f.kind != "data.entity"] + [
        Fact(kind="data.entity", key="Order", path="api/svc/order_service.py", start=1, end=1,
             attrs={"table": "orders", "fields": [{"name": "id", "type": "int"},
                                                  {"name": "status", "type": "OrderStatus", "default": "NEW"}]})]
    with_default = no_default.model_copy(update={"facts": with_default_facts})
    b2 = build_skeleton(with_default)
    raise_unknowns(with_default, b2)
    assert [k for k in b2.unknowns if k.kind == "state_gap"] == []


async def test_build_brief_echo_smoke():
    u = make_u()
    b = await build_brief(Run.create(FakeLLM(echo=True)), u, {})
    assert b.capabilities[0].description.startswith("Handles entity Order")
    assert b.purpose.text == "System purpose [C1]."
    assert "Open questions: " in b.digest and b.digest.startswith("Purpose: ")


async def test_loose_consensus_keeps_a_model_name():      # run 5: votes that share a word, below the 0.4 threshold
    u = make_u()
    b = build_skeleton(u)
    run = Run.create(FakeLLM({"brief.capability": [
        '{"name": "Customer order entry and tracking for staff", "description": "x [E1]."}',
        '{"name": "Order handling", "description": "y [E1]."}',
        '{"name": "Sales desk", "description": "z [E1]."}']}))
    await name_capabilities(run, u, b)
    assert b.capabilities[0].name in ("Customer order entry and tracking for staff", "Order handling")
    assert [k.kind for k in b.unknowns] == ["capability_naming"]      # still an open question
    assert b.capabilities[0].confidence == "inferred"
