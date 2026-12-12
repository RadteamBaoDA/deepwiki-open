import re
import pytest
from fixture_llm import fixture_understanding

from api.services.wiki.content import RepoUrlContext, _citation_link
from api.services.wiki.understanding.fake import FakeLLM
from api.services.wiki.understanding.fn_matrix import build_matrix, build_scenarios
from api.services.wiki.understanding.fn_pages import FnPage, find_leaks, fix_leaks, llm_part, render_citations
from api.services.wiki.understanding.fn_rules import merge_rules
from api.services.wiki.understanding.fn_usecases import build_use_cases
from api.services.wiki.understanding.llm import Run, Settings

pytestmark = pytest.mark.asyncio


def _page(md: str) -> FnPage:
    return FnPage(key="fn-uc--UC-ORD-02", title="t", section="Use Cases", importance="high", files=[], issues=[],
                  md=md)


async def test_leak_repaired_or_replaced():                              # AC-80
    u, snap, _ = await fixture_understanding()
    page = _page("## Main Flow\n\nThe system calls OrderService.approve to finish [x.java:1-2]().\n\n"
                 "## Traceability\n\n| Item | Code |\n|---|---|\n| S2 | `OrderService.approve` [x.java:1-2]() |\n")
    run = Run.create(FakeLLM({"repair": "## Main Flow\n\nThe system still calls OrderService.approve.\n"}))
    out = await fix_leaks(run, page, u, snap)
    body, trace = out.md.split("## Traceability")
    assert "OrderService.approve" not in body and "Duyệt đơn" in body and "OrderService.approve" in trace
    assert out.stats == {"fixed": 0, "replaced": 1}


async def test_find_leaks():                                             # FA-PRF-06
    u, snap, _ = await fixture_understanding()
    md = "Use `x.y` and order_service and OrderService.approve here.\n\n## Traceability\n\n| a | OrderService.approve |"
    assert find_leaks(md, u, snap) == ["order_service", "OrderService.approve"]
    assert find_leaks("Plain words only, nothing to see.", u, snap) == []


async def test_llm_part_keeps_only_referenced_sentences():               # PC-30
    records = [("Orders are created by sales staff.", ["backend/src/a.java:1-3"]),
               ("Orders are approved by managers.", ["backend/src/b.java:5-9"])]
    run = Run.create(FakeLLM({"fn.page": "Sales create orders [E1]. Managers approve them [E2]. Nothing cited."}))
    text, removed = await llm_part(run, "the purpose", "digest", records, "en")
    assert "Sales create orders. [backend/src/a.java:1-3]()" in text
    assert "Managers approve them. [backend/src/b.java:5-9]()" in text
    assert "Nothing cited" not in text and removed == 1


def test_render_citations():                                             # M-2 / R-5: the developer wiki's own helper
    ctx = RepoUrlContext(type="github", repo_url="https://github.com/o/r", default_branch="main")
    assert render_citations("Text [src/a.py:1-2]().", ctx) == "Text " + _citation_link("src/a.py", "1", "2", ctx) + "."
    assert render_citations("[src/a.py:7]()", ctx) == _citation_link("src/a.py", "7", None, ctx)
    gl = RepoUrlContext(type="gitlab", repo_url="https://gitlab.com/o/r", default_branch="main")
    assert render_citations("[src/a.py:1-2]()", gl) == _citation_link("src/a.py", "1", "2", gl)
    local = RepoUrlContext(type="local", repo_url=None, default_branch="main")
    assert render_citations("Text [src/a.py:1-2]().", local) == "Text [src/a.py:1-2]()."


async def test_scenario_titles_follow_language():                        # fn_matrix uses fn_phrase templates
    u, _, _ = await fixture_understanding()
    rules, _ = merge_rules(u, u.brief)
    ucs = build_use_cases(u, u.brief, rules)
    m = build_matrix(u, ucs)
    en = build_scenarios(u, ucs, rules, m, language="en")["UC-ORD-01"]
    vi = build_scenarios(u, ucs, rules, m, language="vi")["UC-ORD-01"]
    fr = build_scenarios(u, ucs, rules, m, language="fr")["UC-ORD-01"]
    assert en[0].title.endswith("main flow") and vi[0].title.endswith("luồng chính")
    assert [s.title for s in fr] == [s.title for s in en]                # other languages fall back to en
    assert [s.words for s in vi] == [s.words for s in en]                # coverage words do not depend on language
    assert [s.kind for s in vi] == [s.kind for s in en]
    assert any("Giá trị biên" in s.title for s in vi)


MAIN = ("## Main Flow\n\n1. Check stock via OrderService.approve [backend/src/main/java/com/acme/order/service/OrderService.java:39-41]()\n"
        "2. Update order [backend/src/main/java/com/acme/order/domain/OrderRepository.java:10-10]()\n\n"
        "## Traceability\n\n|a|b|\n")


async def test_c1_locked_section_never_repaired():                        # review C-1
    u, snap, _ = await fixture_understanding()
    rep = "## Main Flow\n\n1. The order is deleted.\n2. The system checks the stock.\n3. An administrator signs off."
    run = Run.create(FakeLLM({"repair": rep}))
    out = await fix_leaks(run, _page(MAIN), u, snap)
    assert not [c for c in run.llm.calls if c[0] == "repair"]
    body = out.md.split("## Traceability")[0]
    assert "administrator" not in body and "OrderService.approve" not in body
    assert body.count("OrderService.java:39-41") == 1 and body.count("OrderRepository.java:10-10") == 1
    assert len(re.findall(r"(?m)^\d+\. ", body)) == 2


async def test_c1_free_text_repair_needs_same_citations_and_items():
    u, snap, _ = await fixture_understanding()
    src = "## Purpose and Scope\n\n- Orders go through OrderService.approve [a/x.py:1-2]().\n- Second [a/y.py:3-4]().\n\n## Traceability\n\nx\n"
    same = "## Purpose and Scope\n\n- Orders get approved [a/x.py:1-2]().\n- Second [a/y.py:3-4]().\n"
    other = "## Purpose and Scope\n\n- Orders get approved.\n- Second.\n- Third.\n"
    ok = await fix_leaks(Run.create(FakeLLM({"repair": same})), _page(src), u, snap)
    assert "Orders get approved" in ok.md and ok.stats == {"fixed": 1, "replaced": 0}
    bad = await fix_leaks(Run.create(FakeLLM({"repair": other})), _page(src), u, snap)
    assert "Third" not in bad.md and "a/x.py:1-2" in bad.md and bad.stats["replaced"] == 1


async def test_i10_refs_after_the_period():                              # review I-10
    records = [("Sales create orders.", ["a.java:1-3"]), ("Managers approve them.", ["b.java:1-3"])]
    run = Run.create(FakeLLM({"fn.page": "Sales create orders. [E1] Managers approve them. [E2]"}))
    text, removed = await llm_part(run, "x", "d", records, "en")
    assert text == "Sales create orders. [a.java:1-3]() Managers approve them. [b.java:1-3]()" and removed == 0


async def test_i11_sentence_naming_role_state_or_id_outside_records_is_dropped():   # FA-PRF-05.4
    records = [("Managers approve pending orders under BR-ORD-07.", ["a.java:1-3"])]
    answer = ("Managers approve pending orders [E1]. Sales can also cancel orders [E1]. "
              "Orders may be approved [E1]. See UC-ORD-09 [E1]. The rule BR-ORD-07 applies [E1].")
    vocab = ({"PENDING", "APPROVED", "CANCELLED"}, {"MANAGER", "SALES"})
    text, removed = await llm_part(Run.create(FakeLLM({"fn.page": answer})), "x", "d", records, "en", vocab)
    assert removed == 3
    assert "Managers approve pending orders" in text and "BR-ORD-07 applies" in text
    assert "Sales" not in text and "UC-ORD-09" not in text and "may be approved" not in text


def test_m18_cell_escapes_markup():
    from api.services.wiki.understanding.fn_pages import cell, codespan
    assert cell("a|b <img src=x onerror=1>\nnext") == "a\\|b &lt;img src=x onerror=1&gt; next"
    assert codespan("a|b`c") == "`a\\|b'c`"


async def _builder(notes):
    from api.services.wiki.understanding.fn_pages import PageBuilder
    from api.services.wiki.understanding.fn_rules import build_state_machines, label_transitions
    u, _, _ = await fixture_understanding()
    rules, _ = merge_rules(u, u.brief)
    ucs = build_use_cases(u, u.brief, rules)
    ucs[1] = ucs[1].model_copy(update={"notes": notes})
    machines = build_state_machines(u, rules)
    label_transitions(machines, ucs)
    matrix = build_matrix(u, ucs)
    scen = build_scenarios(u, ucs, rules, matrix)
    b = PageBuilder(Run.create(FakeLLM(echo=True)), u, u.brief, caps=list(u.brief.capabilities), rules=rules,
                    ucs=ucs, machines=machines, matrix=matrix, scenarios=scen, phrased={}, titles={}, goals={},
                    unknowns=[], standalone={"UC-ORD-02"}, language="en")
    return b, ucs


async def test_i9_use_case_notes_are_shown():
    b, ucs = await _builder(["flow may be incomplete", "+3 more in the rule catalogue"])
    md = await b.use_case_page(ucs[1])
    assert "> Note: flow may be incomplete [" in md and "## Open Questions" in md
    assert "- +3 more in the rule catalogue [" in md
    quiet, ucs2 = await _builder([])
    assert "Open Questions" not in await quiet.use_case_page(ucs2[1])


async def test_m4_features_table_cells_match_header():
    b, _ = await _builder([])
    md = await b.overview()
    rows = [ln for ln in md.splitlines() if "](fn-feature--" in ln and ln.startswith("| ")]
    assert rows and all(len(re.findall(r"(?<!\\)\|", ln)) - 1 == 4 for ln in rows)   # T3: 4 columns, Page last


async def test_i6_trigger_line_without_screen():
    b, ucs = await _builder([])
    uc = ucs[1].model_copy(update={"screen": None, "trigger": {"screen": "", "label": "POST /api/reports"}})
    md = b.uc_body(uc, "##", page=True)
    row = next(ln for ln in md.splitlines() if ln.startswith("| UC-"))   # T3: the summary is a table
    assert "| POST /api/reports |" in row and " on " not in row.split("| POST /api/reports |")[0].rsplit("|", 1)[-1]


async def test_m1_unworded_rule_condition_in_traceability_column():
    from api.services.wiki.understanding.fn_phrase import phrase_rules
    b, ucs = await _builder([])
    rule = next(r for r in b.rules if r.source == "guard")
    rule.unworded, rule.condition_text, rule.statement = True, "!stock.ok()", "fixed sentence"
    cap = b.caps[0]
    md = await b.rules_page(cap)
    stmt, trace = md.split("## Traceability")
    assert "!stock.ok()" not in stmt and "Condition: `!stock.ok()`" in trace


async def test_llm_part_escapes_html_from_the_model():
    from api.services.wiki.understanding.fake import FakeLLM
    from api.services.wiki.understanding.llm import Run, Settings
    run = Run.create(FakeLLM({"fn.page": ["Orders are <img src=x onerror=alert(1)> approved [E1]."]}), Settings())
    text, removed = await llm_part(run, "the purpose", "", [("Managers approve orders", ["a.py:1-2"])], "en")
    assert "<img" not in text and "&lt;img" in text and removed == 0
