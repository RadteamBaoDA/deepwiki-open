"""Fix wave T: status-only UI texts (T0), mock screens (T1), diagrams (T2), page order (T3)."""
import re

import pytest
from fixture_llm import fixture_understanding

from api.services.wiki.understanding.fake import FakeLLM
from api.services.wiki.understanding.files import SourceFile
from api.services.wiki.understanding.fn_diagrams import (
    clean,
    data_model,
    feature_map,
    screen_navigation,
    system_overview,
    use_case_flow,
)
from api.services.wiki.understanding.fn_matrix import build_matrix, build_scenarios
from api.services.wiki.understanding.fn_mock import build_mock, mock_table, render_html, render_mock
from api.services.wiki.understanding.fn_pages import PageBuilder, cell, codespan, cut_sentences
from api.services.wiki.understanding.fn_rules import Rule, build_state_machines, label_transitions, merge_rules
from api.services.wiki.understanding.fn_usecases import Step, UCException, UseCase, _Ctx, _with_ui_texts, build_use_cases
from api.services.wiki.understanding.llm import Run
from api.services.wiki.understanding.model import Fact, FileMeta, Function, Understanding
from api.services.wiki.understanding.parsers import sniff_controls
from api.services.wiki.understanding.validate import mermaid_ok

pytestmark = pytest.mark.asyncio
EVIL = 'A "quoted" [label]: <b>x</b> | a;b #c\nnext line (paren) {brace} <script>alert(1)</script>'


# ---------- T0 ----------

def _t0_world(tmp_path):
    (tmp_path / "ui").mkdir()
    (tmp_path / "app").mkdir()
    ui = ["if (e.status === 409) { show(t('a.conflict')); }",
          "if (e.status === 404 && e.code === 'stale_revision') { show(t('a.missing')); }",
          "if (m === 'Special thing') { show(t('a.special')); }",
          "function other() {",
          "  if (e.status === 410) { show(t('a.gone')); }"]
    (tmp_path / "ui" / "f.tsx").write_text("\n".join(ui), encoding="utf-8")
    py = ["raise HTTPException(status_code=409, detail='First')", "", "",
          "raise HTTPException(status_code=409, detail='Second')", "", "",
          "raise HTTPException(status_code=404, detail='Gone')", "", "",
          "raise HTTPException(status_code=409, detail='Special thing')", "", "",
          "raise HTTPException(status_code=410, detail='Away')"]   # a fact's chunk runs one line past its end
    (tmp_path / "app" / "svc.py").write_text("\n".join(py), encoding="utf-8")
    texts = [Fact(kind="ui.text", key=f"k{i}", path="l/en.json", start=i, end=i, attrs={"key": k, "text": t, "lang": "en"})
             for i, (k, t) in enumerate([("a.conflict", "Conflict."), ("a.missing", "Missing."), ("a.special", "Special."),
                                         ("a.gone", "Gone.")], 1)]
    guards = [Fact(kind="rule.guard", key=f"g{i}", path="app/svc.py", start=i, end=i, attrs={}) for i in (1, 4, 7, 10, 13)]
    fns = {x.id: x for x in (Function(id="ui/f.tsx::f", name="f", qualified="ui/f.tsx::f", path="ui/f.tsx", start=1, end=3),
                             Function(id="ui/f.tsx::other", name="other", qualified="ui/f.tsx::other", path="ui/f.tsx", start=4, end=5))}
    u = Understanding(root=str(tmp_path), facts=[*texts, *guards], functions=fns)
    u.files = {"ui/f.tsx": FileMeta(lines=5, sha256="x", kind="code", component="ui", is_test=False)}
    return u, guards


def _t0_texts(tmp_path, outcomes, picks):
    u, guards = _t0_world(tmp_path)
    excs = [UCException(id=f"E{i}", kind="guard", outcome=o, no_data_change=True, facts=[guards[k].id])
            for i, (o, k) in enumerate(zip(outcomes, picks), 1)]
    return [x.ui_text for x in _with_ui_texts(_Ctx(u, []), [], {"ui/f.tsx::f"}, excs)]


async def test_u1_two_guards_with_one_status_both_get_the_text(tmp_path):
    # neither a code conjunction nor a scope problem: every 409 guard gets what the client shows for 409
    assert _t0_texts(tmp_path, ["First", "Second", "Special thing"], [0, 1, 3]) == ["Conflict.", "Conflict.", "Special."]


async def test_u1a_code_conjunction_refuses_status_match(tmp_path):
    # the 404 test also names the code `stale_revision`, which the guard does not carry
    assert _t0_texts(tmp_path, ["Gone"], [2]) == [""]


async def test_u1b_status_test_outside_reached_function_is_refused(tmp_path):
    # the 410 test sits in `other`, which the use case does not reach (reach is only `f`)
    assert _t0_texts(tmp_path, ["Away"], [4]) == [""]


# ---------- T1 ----------

SCREEN_UI = [
    "<form>",
    '<Label htmlFor="n">{t("name")}</Label>',
    '<Input id="n" value={name} />',
    '<Label htmlFor="b">{t("bio")}</Label>',
    '<textarea id="b" value={bio} />',
    '<Label htmlFor="k">{t("kind")}</Label>',
    '<Select value={kind} onValueChange={setKind}>',
    "</form>",
]


def _screen_world():
    texts = [Fact(kind="ui.text", key=f"k{i}", path="l/en.json", start=i, end=i, attrs={"key": k, "text": t, "lang": "en"})
             for i, (k, t) in enumerate([("name", f"Name {EVIL}"), ("bio", "Bio"), ("kind", "Kind"), ("save", "Save"),
                                         ("cancel", "Cancel"), ("head", "Profile"), ("hint", "Shown to others")], 1)]
    fs = [Fact(kind="ui.screen", key="S", path="ui/f.tsx", start=1, end=1, attrs={"title_key": "head"}),
          Fact(kind="ui.text", key="h", path="ui/f.tsx", start=1, end=1, attrs={"key": "head", "role": "heading", "screen": "S"}),
          Fact(kind="ui.text", key="h2", path="ui/f.tsx", start=1, end=1, attrs={"key": "hint", "role": "hint", "screen": "S"}),
          Fact(kind="ui.field", key="S.name", path="ui/f.tsx", start=2, end=3, attrs={"name": "name", "label_key": "name", "control": "text"}),
          Fact(kind="ui.field", key="S.bio", path="ui/f.tsx", start=4, end=5, attrs={"name": "bio", "label_key": "bio", "control": "textarea"}),
          Fact(kind="ui.field", key="S.kind", path="ui/f.tsx", start=6, end=7, attrs={"name": "kind", "label_key": "kind", "control": "select"}),
          Fact(kind="ui.action", key="S#save", path="ui/f.tsx", start=8, end=8, attrs={"handler": "save", "label_key": "save"}),
          Fact(kind="ui.action", key="S#cancel", path="ui/f.tsx", start=8, end=8, attrs={"handler": "cancel", "label_key": "cancel"}),
          Fact(kind="ui.enable_condition", key="e", path="ui/f.tsx", start=8, end=8,
               attrs={"action": "S#save", "condition_text": "!dirty", "kind": "enabled"})]
    u = Understanding(root=".", facts=[*texts, *fs])
    rules = [Rule(id="BR-1", source="validation", merge_key="a", target="name", constraint="required", statement="Name is required"),
             Rule(id="BR-2", source="validation", merge_key="b", target="name", constraint="max_length",
                  statement="Name must be between 1 and 50 characters long")]
    uc = UseCase(id="UC-1", kind="command", cap="X", entries=[], screen="S", trigger={"label": "Save"}, actors=["Member"],
                 inputs=["name", "bio"], title="Save", trigger_mode="submits", rules=["BR-1", "BR-2"])   # V2: the rules of the screen's use cases
    return u, rules, [uc]


def test_t1_mock_controls_required_and_buttons():
    u, rules, ucs = _screen_world()
    html = render_mock("S", u, "en", rules=rules, ucs=ucs, route="/profile")
    assert html is not None and html.startswith('<div style="max-width:560px') and "\n" not in html
    assert "height:56px" in html and "▾" in html and "yyyy-mm-dd" not in html          # V1: plain boxes
    assert not any(t in html for t in ("<input", "<select", "<textarea", "<button"))
    assert html.count("border:1px solid #8888;border-radius:3px;padding:4px 10px") == 2 and "Cancel</span>" in html
    assert html.index("Save</span>") < html.index("Cancel</span>")            # the submit action comes first
    assert " *</div>" in html and "Name must be between 1 and 50 characters long" in html
    assert "Profile" in html and "Shown to others" in html and "/profile" in html
    assert render_mock("S", u, "en", rules=rules, ucs=ucs, route="/profile") == html   # deterministic
    m = build_mock("S", u, "en", rules=rules, ucs=ucs)
    rows = mock_table(m, cell, codespan, lambda i: i)
    assert rows[0].startswith("| Element | Type | Rule or condition | Use case |")
    assert any("Save | button (primary) | Enabled when not dirty | UC-1" in r for r in rows) and any("BR-1, BR-2" in r for r in rows)


def test_t1_mock_escapes_repository_text():
    u, rules, ucs = _screen_world()
    html = render_mock("S", u, "en", rules=rules, ucs=ucs)
    assert "<script" not in html and "javascript:" not in html and not re.search(r"\son\w+\s*=", html)
    assert "<style" not in html and "class=" not in html and "<img" not in html
    assert "&lt;script&gt;" in html and "&quot;quoted&quot;" in html


def test_t1_nothing_to_draw_gives_none():
    assert render_mock("Nope", Understanding(root="."), "en") is None
    u = Understanding(root=".", facts=[Fact(kind="ui.screen", key="S", path="a.tsx", start=1, end=1, attrs={})])
    assert render_mock("S", u, "en") is None


def test_t1_control_sniffer_fills_text_controls_only():
    lines = ['<Label htmlFor="d">Day</Label>', '<Input id="d" type="date" value={d} />', '<Label>Note</Label>',
             '<textarea name="note" />', '<Label>Pw</Label>', '<Input id="pw" type="password" />',
             '<Label>Kind</Label>', "<Select value={kind} onValueChange={f}>", '<Label>Keep</Label>', '<Select value={keep}>']
    text = "\n".join(lines)
    sf = SourceFile("a.tsx", text, lines, "0" * 64, "code", "a", False, None)
    mk = lambda name, at, control: Fact(kind="ui.field", key=name, path="a.tsx", start=at, end=at,   # noqa: E731
                                        attrs={"name": name, "control": control})
    facts = [mk("d", 1, "text"), mk("note", 3, "input"), mk("pw", 5, "text"), mk("kind", 7, "text"), mk("keep", 9, "radio")]
    assert sniff_controls({"a.tsx": sf}, facts) == 4
    assert [f.attrs["control"] for f in facts] == ["date", "textarea", "password", "select", "radio"]   # radio stays


# ---------- T2 ----------

def _uc(**kw) -> UseCase:
    steps = [Step(id="S1", type="actor_action", slots={"label": "Go"}),
             Step(id="S2", type="validate_input"),
             Step(id="S3", type="read", slots={"entity": "Cart"}),
             Step(id="S4", type="write", slots={"entity": "Order", "op": "create"}),
             Step(id="S5", type="write", slots={"entity": "Cart", "op": "delete", "conditional": True}),
             Step(id="S6", type="transition", slots={"entity": "Order", "from": ["new"], "to": "paid"}),
             Step(id="S7", type="publish", slots={"topic": "order.created"}),
             Step(id="S8", type="result", slots={"message": "Order placed"})]
    base = dict(id="UC-1", kind="command", cap="X", entries=[], screen="Checkout", trigger={"label": "Pay"}, actors=["Buyer"],
                steps=steps, title="Pay", exceptions=[
                    UCException(id=f"E{i}", kind="guard", rule=f"BR-{i}", outcome=f"No {i}", no_data_change=True)
                    for i in range(1, 7)])
    base.update(kw)
    return UseCase(**base)


def _flow(uc: UseCase, **kw) -> str:
    args = dict(title="Pay", actor="Buyer", screen_label="Checkout", entity_name=lambda x: x,
                exc_text=lambda x: (f"cond {x.id}", x.outcome))
    args.update(kw)
    return use_case_flow(uc, **args)


def test_t2_use_case_flow_participants_messages_and_breaks():
    block = _flow(_uc())
    assert block.startswith("```mermaid\nsequenceDiagram") and mermaid_ok(block.split("```mermaid\n")[1].rsplit("\n```", 1)[0])
    order = [ln.split(" as ")[1] for ln in block.splitlines() if "participant" in ln]
    assert order == ["Buyer", "UI Checkout", "System", "Data Cart", "Data Order", "order.created"]
    assert "s1->>s1: validates the request" in block and "s1->>d1: reads" in block and "s1->>d2: creates" in block
    assert "opt may delete Cart" in block and "Note over d2: status: new -> paid" in block
    assert "s1-->>u1: Order placed" in block and "u1-->>a1: Order placed" in block
    assert block.count("\n  break ") == 4 and "2 more exceptions: see table" in block      # at most four breaks
    assert _flow(_uc()) == block


def test_t2_use_case_flow_small_or_empty_gives_nothing():
    assert _flow(_uc(steps=[Step(id="S1", type="read", slots={"entity": "A"})])) == ""
    assert _flow(_uc(steps=[])) == ""


def test_t2_labels_are_cleaned_and_every_block_is_valid():
    assert clean(EVIL).count('"') == 0 and not re.search(r"[\[\](){}<>|#;:\n]", clean(EVIL))
    assert len(clean("x" * 100)) == 60 and clean("x" * 100).endswith("…") and clean(None) == ""
    uc = _uc(exceptions=[UCException(id="E1", kind="guard", outcome=EVIL, no_data_change=True)])
    bad = dict(title=EVIL, actor=EVIL, screen_label=EVIL, entity_name=lambda x: EVIL, exc_text=lambda x: (EVIL, EVIL))
    for block in (use_case_flow(uc, **bad), feature_map([uc], title=lambda u: EVIL, entity_name=lambda x: EVIL,
                                                        screen_label=lambda s: EVIL)[0],
                  screen_navigation([("A", "B", EVIL)], lambda s: EVIL),
                  data_model([("T", EVIL, [{"name": "id", "type": "Mapped[UUID]"}])], {}),
                  system_overview([("c", EVIL, [EVIL], ["x"])], [("x", EVIL)])):
        assert block and mermaid_ok(block.split("```mermaid\n")[1].rsplit("\n```", 1)[0]), block
        assert "<script" not in block and "alert(1)" not in block.replace("alert 1", "")


def test_t2_feature_map_edges():
    cmd = _uc(id="UC-1")
    q1 = UseCase(id="UC-2", kind="query", cap="X", entries=[], screen="List", entity="Order", trigger={}, actors=["Buyer"], title="List")
    q2 = UseCase(id="UC-3", kind="query", cap="X", entries=[], screen="List", entity="Order", trigger={}, actors=["Buyer"], title="List2")
    block, left = feature_map([cmd, q1, q2], title=lambda u: u.title, entity_name=lambda x: x, screen_label=lambda s: s)
    assert left == 0 and block.count("View / search List") == 1                    # queries merged per screen
    assert 'a1("Buyer")' in block and 'e1[("Cart")]' in block and "|\"C\"|" in block and '-.->|"R"|' in block
    many = [_uc(id=f"UC-{i}") for i in range(1, 16)]
    assert feature_map(many, title=lambda u: u.id, entity_name=lambda x: x, screen_label=lambda s: s)[1] == 3
    assert feature_map([], title=lambda u: u.id, entity_name=lambda x: x, screen_label=lambda s: s) == ("", 0)


def test_t2_data_model_relations_and_status():
    ents = [("Task", "Task", [{"name": "id", "type": "string"}, {"name": "goal_id", "type": "string | null"},
                              *({"name": f"f{i}", "type": "int"} for i in range(10)), {"name": "status", "type": "Mapped[str]"}]),
            ("Goal", "Goal", [{"name": "id", "type": "string"}])]
    block = data_model(ents, {"Task": {"status"}})
    assert 'e1["Task"] {' in block and "e1 }o--o| e2" in block and 'str status "state"' in block   # status kept past 8   # W5: `string | null` is a nullable key
    assert block.count("    ") <= 8 + 1 + 1                                                       # 8 + status + goal id
    assert data_model([], {}) == ""
    assert "}o--||" not in data_model([("T", "T", [{"name": "x_id", "type": "int"}])], {})   # no entity named x


def test_t2_system_overview():
    block = system_overview([("a", "Alpha", ["Buyer"], ["q"]), ("b", "Beta", [], [])], [("q", "Queue")])
    assert block.startswith("```mermaid\nflowchart TB") and 'subgraph sys1["System"]' in block
    assert "Queue" in block and "x1" in block and system_overview([], []) == ""


def test_t2_screen_navigation():
    block = screen_navigation([("A", "B", "Open")], lambda s: s)
    assert 's1["A"]' in block and 's1 -->|"Open"| s2' in block and screen_navigation([], lambda s: s) == ""


# ---------- T3 on the fixture app ----------

async def _fixture_builder():
    u, _, _ = await fixture_understanding()
    rules, _ = merge_rules(u, u.brief)
    ucs = build_use_cases(u, u.brief, rules)
    machines = build_state_machines(u, rules)
    label_transitions(machines, ucs)
    matrix = build_matrix(u, ucs)
    scen = build_scenarios(u, ucs, rules, matrix)
    b = PageBuilder(Run.create(FakeLLM(echo=True)), u, u.brief, caps=list(u.brief.capabilities), rules=rules, ucs=ucs,
                    machines=machines, matrix=matrix, scenarios=scen, phrased={}, titles={}, goals={}, unknowns=[],
                    standalone={"UC-ORD-02"}, language="en")
    return b, ucs


async def test_t3_page_order_and_exceptions_table():
    b, ucs = await _fixture_builder()
    md = await b.use_case_page(ucs[1])
    heads = re.findall(r"(?m)^## (.*)$", md)
    want = ["Summary", "Preconditions", "Main Flow", "Alternative and Exception Flows", "Postconditions", "Business Rules",
            "Test Scenarios", "Traceability"]
    assert [h for h in want if h in heads] == [h for h in heads if h in want]       # the order of the brief
    assert md.index("## Summary") < md.index("```mermaid") < md.index("## Main Flow")
    assert "| # | When | Result | Shown to the user | Rule |" in md
    feat = await b.feature(b.caps[0])
    order = [feat.find(h) for h in ("## What It Is For", "## Use Cases", "## Traceability")]
    assert order == sorted(order) and "| Id | Use case |" in feat


async def test_t3_all_generated_mermaid_blocks_pass_the_light_check():
    b, ucs = await _fixture_builder()
    pages = [await sh.build() for sh in b.shells()]
    blocks = [blk for md in pages for blk in re.findall(r"```mermaid\n(.*?)\n```", md, re.S)]
    assert any(x.startswith("sequenceDiagram") for x in blocks) and any(x.startswith("flowchart") for x in blocks)
    assert all(mermaid_ok(x) for x in blocks)
    md = "\n".join(pages)
    assert "<script" not in md and "javascript:" not in md


def test_t1_leak_check_does_not_read_inside_a_mock():
    from api.services.wiki.understanding.fn_pages import _plain_spans
    u, rules, ucs = _screen_world()
    html = render_mock("S", u, "en", rules=rules, ucs=ucs)
    md = f"Before text.\n\n{html}\n\nAfter text.\n"
    seen = "".join(md[a:b] for a, b in _plain_spans(md))
    assert "Before text." in seen and "After text." in seen and "<div" not in seen and "button" not in seen


# ---------- U2 / U3 / U4 ----------

async def test_u2_who_uses_it_falls_back_to_use_case_actors_in_first_seen_order():
    b, ucs = await _fixture_builder()
    cap = b.caps[0]
    mine = b.uc_by_cap[cap.code]
    for uc, actor in zip(mine, ["Zed", "Amy", "Zed"]):
        uc.actors = [actor]
    cap.actors = []
    feat = await b.feature(cap)
    want = list(dict.fromkeys(x for uc in mine for x in uc.actors))
    section = feat.split("## Who Uses It")[1].split("##")[0].split(chr(10))
    got = [x[2:].split(" [")[0] for x in section if x.startswith("- ")]
    assert want[0] == "Zed" and got == want and "](" in section[-3] + section[-2]   # last item carries the citation


async def test_u3_diagrams_name_entities_by_entity_name_not_description():
    b, ucs = await _fixture_builder()
    sentence = "Persistence model representing an actionable owner thing."
    b.ent_names = {k: sentence for k in b.ent_names}
    pages = [await sh.build() for sh in b.shells()]
    blocks = [blk for md in pages for blk in re.findall(r"```mermaid\n(.*?)\n```", md, re.S)]
    assert blocks and not any("Persistence" in x for x in blocks)
    assert any("erDiagram" in x for x in blocks) and any(re.search(r"\bOrder\b", x) for x in blocks)


def test_u4_one_primary_button_the_first_command_in_source_order():
    u, rules, ucs = _screen_world()
    u.facts.append(Fact(kind="ui.text", key="k9", path="l/en.json", start=9, end=9, attrs={"key": "apply", "text": "Apply", "lang": "en"}))
    u.facts.append(Fact(kind="ui.action", key="S#apply", path="ui/f.tsx", start=7, end=7, attrs={"handler": "apply", "label_key": "apply"}))
    ucs.append(UseCase(id="UC-2", kind="command", cap="X", entries=[], screen="S", trigger={"label": "Apply"}, actors=["Member"],
                       inputs=["bio"], title="Apply", trigger_mode="submits"))
    m = build_mock("S", u, "en", rules=rules, ucs=ucs)
    assert [a.label for a in m.actions if a.primary] == ["Apply"] and m.actions[0].label == "Apply"
    html = render_mock("S", u, "en", rules=rules, ucs=ucs)
    assert html.count("border:2px solid currentColor") == 1 and html.count("display:inline-block;border:1px solid #8888") == 3 and "<button" not in html


def test_v1_checkbox_radio_date_are_plain_elements():
    u, rules, ucs = _screen_world()
    for i, (n, c) in enumerate([("agree", "checkbox"), ("pick", "radio"), ("due", "date")], 20):
        u.facts.append(Fact(kind="ui.field", key=f"S.{n}", path="ui/f.tsx", start=i, end=i, attrs={"name": n, "label": n.title(), "control": c}))
    html = render_mock("S", u, "en", rules=rules, ucs=ucs)
    assert "yyyy-mm-dd" in html and "border-radius:50%" in html and "width:14px;height:14px" in html
    assert not any(t in html for t in ("<input", "<select", "<textarea", "<button"))


def test_v2_only_rules_of_the_screens_use_cases_one_per_kind_no_bare_codes():
    u, rules, ucs = _screen_world()
    mk = lambda i, t, c, st, **kw: Rule(id=i, source="validation", merge_key=i, target="name", constraint=c, statement=st, **kw)   # noqa: E731
    rules += [mk("BR-3", "x", "min_length", "Name must be between 1 and 50 characters long"),
              mk("BR-0", "x", "max_length", "Goal name must be between 1 and 99 characters long"),   # another use case's rule
              mk("BR-4", "x", "pattern", "NameFormatInvalid"),                                         # a bare code
              mk("BR-5", "x", "custom", "Name must be unique in its list")]
    ucs[0].rules += ["BR-3", "BR-4", "BR-5"]
    m = build_mock("S", u, "en", rules=rules, ucs=ucs)
    name = next(f for f in m.fields if f.name == "name")
    assert name.rules == ["BR-1", "BR-2", "BR-5"]   # BR-3 is the same kind as BR-2 (first in id order wins); BR-0 and BR-4 dropped
    assert name.statements == ["Name must be between 1 and 50 characters long", "Name must be unique in its list"]
    assert "Goal name" not in render_html(m) and "NameFormatInvalid" not in render_html(m)


def test_v3_cut_sentences_keeps_citations_and_numbers():
    t = ("It scores 1.5 points per task [a/b.py:1-2](). Second sentence. [c.ts:3]() Third one. Fourth one.")
    assert cut_sentences(t, 2) == "It scores 1.5 points per task [a/b.py:1-2](). Second sentence. [c.ts:3]()"
    assert cut_sentences("One. Two.", 3) == "One. Two."
    assert cut_sentences("", 2) == ""
