"""Fix wave A: findings I2 .. I10 of the final review A (C1, I1 and M5 are in test_und_extract / test_und_llm)."""
import pytest
from fixture_llm import FIXTURE_ROOT, extract_responder, fixture_fake

from api.services.wiki.understanding.fake import FakeLLM
from api.services.wiki.understanding.llm import Run, Settings
from api.services.wiki.understanding.understand import understand

pytestmark = pytest.mark.asyncio


def _boom(prompt):
    raise ConnectionError("down")


async def test_unit_failures_do_not_fail_stage1():
    fake = fixture_fake(**{"rollup.component": _boom, "rollup.repo": _boom, "brief.capability": _boom,
                           "brief.entity": _boom, "brief.purpose": _boom, "brief.glossary": _boom,
                           "brief.question": _boom})
    run = Run.create(fake, Settings(language="vi", retries=0))
    u, _ = await understand(FIXTURE_ROOT, run)
    assert u.component_summaries and all(c.degraded for c in u.component_summaries.values())
    assert u.brief is not None and u.stats["failed_rollup.component"] == len(u.components)
    assert u.stats["failed_brief.capability"] >= 1


async def test_one_failed_extraction_degrades_one_file():
    def one_bad(prompt):
        if 'path="README.md"' in prompt or "OrderService.java" in prompt:
            raise ConnectionError("down")
        return extract_responder(prompt)
    run = Run.create(fixture_fake(extract=one_bad), Settings(language="vi", retries=0))
    u, _ = await understand(FIXTURE_ROOT, run)
    bad = [p for p, s in u.file_summaries.items() if s.degraded]
    assert any(p.endswith("OrderService.java") for p in bad) and u.stats["extract_failed"] >= 1


def _prov(path, key, file="C.java", handler="C.get"):
    from api.services.wiki.understanding.model import Fact
    return Fact(kind="contract.http.provides", key=key, attrs={"method": "GET", "path": path, "handler": handler},
                path=file, start=1, end=1, quote="x" * 10, conf="exact")


async def test_i10_endpoint_dedup():
    from api.services.wiki.understanding.understand import _same_endpoint
    parsed = [_prov("/api/orders/{id}", "GET /api/orders/{id}")]
    assert _same_endpoint(_prov("/api/orders/{orderId}", "GET /api/orders/{orderId}"), parsed)
    assert _same_endpoint(_prov("/orders/{id}", "GET /orders/{id}"), parsed)            # lacks the class prefix
    assert not _same_endpoint(_prov("/api/orders/{id}", "k", handler="C.other"), parsed)  # other handler
    assert not _same_endpoint(_prov("/api/users", "k"), parsed)


async def test_i3_generated_parts_are_trusted_and_not_counted(monkeypatch):
    from api.services.wiki.content import RepoUrlContext
    from api.services.wiki.understanding import engine_v2
    real = engine_v2.assemble

    def strict(*a, **kw):
        ctx = real(*a, **kw)
        ctx.allowed.clear()                       # block 2 / 3 labels all missing
        return ctx
    monkeypatch.setattr(engine_v2, "assemble", strict)
    run = Run.create(fixture_fake(), Settings(language="vi", min_chars=100))
    res = await engine_v2.generate_v2(run, FIXTURE_ROOT, depth="concise", repo_name="o",
                                      url_ctx=RepoUrlContext(type="local", repo_url=FIXTURE_ROOT, default_branch="main"))
    arch = res.pages["architecture"].content
    assert arch.count("OrderController.java:") >= 3 and "OrderController.approve" in arch   # table kept its citations
    assert res.report["citations_final"]["grounded"] == 0                                   # not counted in G2


async def test_i4_bare_host_port_is_not_a_citation():
    from api.services.wiki.understanding.files import read_repo_files
    from api.services.wiki.understanding.validate import parse_citations
    snap = read_repo_files(FIXTURE_ROOT)
    real = next(p for p, f in snap.items() if f.kind == "code" and len(f.lines) >= 3)
    md = f"The API listens on 0.0.0.0:8001 and version 1.2:3 is used; see {real}:1-2."
    got = [c.path for c in parse_citations(md, snap)]
    assert got == [real]
    from api.services.wiki.understanding.validate import _clean
    from api.services.wiki.understanding.frame import Slot
    page = Slot(key="k", doc_type="other", section="s", title="t", required=False, scope=None, unit="",
                outline=[], cand_files=[], cand_symbols=[], facts=[], generated=[])
    out = _clean(md, page, snap, {f"{real}:1-2"}, set())
    assert "0.0.0.0:8001" in out and "1.2:3" in out


def _page(titles):
    from api.services.wiki.understanding.frame import OutlineSection, Slot
    return Slot(key="k", doc_type="other", section="s", title="t", required=False, scope=None, unit="",
                outline=[OutlineSection(t, "p") for t in titles], cand_files=[], cand_symbols=[], facts=[],
                generated=[])


async def test_i5_section_matching():
    from api.services.wiki.understanding.validate import missing_sections
    pg = _page(["Purpose and Scope", "Build, Run and Configuration", "Main Flows"])
    assert missing_sections("## purpose  and scope\n\nx\n\n## Build, Run, and Configuration\n\nx\n\n## Main flows\n", pg, "en") == []
    assert missing_sections("## Mục đích\n\nx\n\n## Xây dựng và chạy\n\nx\n\n## Luồng chính\n", pg, "vi") == []   # by position
    assert missing_sections("## Purpose and Scope\n\nx\n\n## Main Flows\n", pg, "en") == ["Build, Run and Configuration"]
    assert missing_sections("## Phạm vi\n\nx\n\n## Luồng chính\n", pg, "vi") != []


async def test_i6_scope_check_ignores_common_words():
    from fixture_llm import fixture_understanding
    from api.services.wiki.understanding.brief_naming import verify_sentence
    u, _, _ = await fixture_understanding()
    cap = u.brief.capabilities[0]
    comp = next(iter(u.components.values()))
    u.components["x/app"] = comp.model_copy(update={"key": "x/app"})
    u.components["x/services"] = comp.model_copy(update={"key": "x/services"})
    u.components["x/billing"] = comp.model_copy(update={"key": "x/billing"})
    refs = {"E1": "text"}
    for text in ("Users manage orders in the app [E1].", "The services create orders [E1].",
                 "Orders are exposed through the API [E1]."):
        assert verify_sentence(text, refs, u=u, cap=cap), text
    assert not verify_sentence("Billing runs here [E1].", refs, u=u, cap=cap)           # distinctive name
    assert not verify_sentence("See x/app for it [E1].", refs, u=u, cap=cap)            # full key


async def test_i7_no_components_gives_core_pages():
    from fixture_llm import fixture_understanding
    from api.services.wiki.understanding.frame import build_frame
    u, _, _ = await fixture_understanding()
    u.components = {}
    for depth in ("concise", "comprehensive"):
        slots = build_frame(u, depth)
        assert slots and all(s.doc_type in ("overview", "architecture", "key_flows", "configuration", "glossary")
                             for s in slots)


async def test_i8_fallback_name_and_resolved_answer_applied():
    from fixture_llm import fixture_understanding
    from api.services.wiki.understanding.brief_naming import _apply_answer, _fallback_name
    from api.services.wiki.understanding.model import Unknown
    u, _, _ = await fixture_understanding()
    assert u.brief.capabilities and all(c.name for c in u.brief.capabilities)
    cap = u.brief.capabilities[0].model_copy(update={"name": "", "primary_entity": None, "route_prefix": "/api/order-items"})
    assert _fallback_name(u, cap) == "Order items"
    cap2 = cap.model_copy(update={"route_prefix": None})
    assert _fallback_name(u, cap2)                                    # component key of the handlers, never ""
    # no consensus: every capability vote fails -> the names are not empty, confidence unknown where a fallback was used
    fake = fixture_fake(**{"brief.capability": '{"name": "A", "description": "x [E1]."}'})
    fake.script["brief.capability"] = ['{"name": "A", "description": "x [E1]."}', '{"name": "Zeta quark", "description": "y [E1]."}',
                                       '{"name": "Mu", "description": "z [E1]."}']
    run = Run.create(fake, Settings(language="vi"))
    u2, _ = await understand(FIXTURE_ROOT, run)
    assert all(c.name for c in u2.brief.capabilities)
    # a resolved answer reaches the capability and the component summary
    b = u2.brief
    k = Unknown(id="unk-1", kind="capability_naming", subject=b.capabilities[0].id, status="resolved", answer="Order handling")
    _apply_answer(u2, b, k)
    assert b.capabilities[0].name == "Order handling" and b.capabilities[0].confidence == "inferred"
    key = next(iter(u2.components))
    u2.component_summaries[key].degraded = True
    _apply_answer(u2, b, Unknown(id="unk-2", kind="component_purpose", subject=f"component:{key}",
                                 status="resolved", answer="Does the work"))
    assert u2.component_summaries[key].purpose == "Does the work"


async def test_i9_glossary_prompt_carries_evidence():
    from fixture_llm import fixture_understanding
    from api.services.wiki.understanding.brief_naming import _term_block
    u, _, _ = await fixture_understanding()
    fn = next(f for f in u.functions.values() if "Order" in f.qualified)
    term = "Order"
    block = _term_block(u, term)
    assert block.startswith("<term>Order</term>") and block.count("<identifier") == 3
    assert f'at="{fn.path}:' in block or "<identifier" in block
    assert _term_block(u, "ZZZZ") == "<term>ZZZZ</term>"
    # the prompt of the glossary call contains the evidence
    from api.services.wiki.understanding.brief_naming import build_glossary
    from api.services.wiki.understanding.model import GlossaryEntry
    u.brief.glossary = [GlossaryEntry(term="Order", meaning="", source="x", confidence="unknown")]
    fake = fixture_fake()
    await build_glossary(Run.create(fake, Settings(language="vi")), u, u.brief)
    sent = [p for st, p, _ in fake.calls if st == "brief.glossary"]
    assert sent and "<identifier" in sent[0]


async def test_i2_planner_failures_fall_back():
    from api.services.wiki.content import RepoUrlContext
    from api.services.wiki.understanding.engine_v2 import generate_v2
    run = Run.create(fixture_fake(**{"plan.A": _boom, "plan.B": _boom}), Settings(language="vi", min_chars=100, retries=0))
    res = await generate_v2(run, FIXTURE_ROOT, depth="comprehensive", repo_name="o",
                            url_ctx=RepoUrlContext(type="local", repo_url=FIXTURE_ROOT, default_branch="main"))
    assert res.structure.pages and res.report["failures"]["plan.A"] >= 1
