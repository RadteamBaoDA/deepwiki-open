"""Fix wave X4: lost facts (checkbox disabled, shown text, 409 binding), humanised cells, duplicates, empty cells."""
import re

import pytest

from api.services.wiki.understanding.files import SourceFile
from api.services.wiki.understanding.model import Fact
from api.services.wiki.understanding.parsers import sniff_controls


def _sf(lines, path="a.tsx"):
    return SourceFile(path, "\n".join(lines), lines, "0" * 64, "code", "a", False, None)


# ---------- 1a: the disabled prop of every control, also inside `.map(...)` ----------

def test_x4_1a_checkbox_in_a_list_item_keeps_its_disabled_expression():
    lines = ["{rows.map((task) => (", "  <li key={task.id}>", "    <Checkbox", "      checked={task.status === 'done'}",
             "      disabled={isAdminViewer || toggleMutation.isPending}", "      onCheckedChange={go}",
             "      aria-label={t('toggleTask', { title: task.title })}", "    />", "  </li>", "))}"]
    f = Fact(kind="ui.field", key="done", path="a.tsx", start=3, end=8, attrs={"name": "done", "control": "checkbox"})
    sniff_controls({"a.tsx": _sf(lines)}, [f])
    assert f.attrs["disabled_when"] == "isAdminViewer || toggleMutation.isPending"


# ---------- 1c: a status test bound to the use case's client call needs no call-graph edge to its component ----------

def _ui_world(tmp_path, files, texts=(("goal.conflictDraftRetained", "Draft kept."), ("task.updateFailed", "Could not update."))):
    from api.services.wiki.understanding.model import FileMeta, Understanding
    (tmp_path / "ui").mkdir()
    for name, lines in files.items():
        (tmp_path / "ui" / name).write_text("\n".join(lines), encoding="utf-8")
    facts = [Fact(kind="ui.text", key=f"k{i}", path="l/en.json", start=i, end=i, attrs={"key": k, "text": t, "lang": "en"})
             for i, (k, t) in enumerate(texts, 1)]
    u = Understanding(root=str(tmp_path), facts=facts)
    u.files = {f"ui/{n}": FileMeta(lines=len(v), sha256="x", kind="code", component="ui", is_test=False) for n, v in files.items()}
    return u


HOOKED = ["function useSave() {", "  return useMutation({ mutationFn: (v) => updateGoal(v) });", "}",
          "function Form() {", "  const mutation = useSave();",
          "  const conflict = mutation.error instanceof ApiError && mutation.error.status === 409;",
          "  return <p>{conflict ? t('goal.conflictDraftRetained') : null}</p>;", "}"]


def test_x4_1c_status_test_bound_by_the_call_is_used_although_its_component_is_out_of_scope(tmp_path):
    from api.services.wiki.understanding.ui_errors import find_ui_text
    u = _ui_world(tmp_path, {"form.tsx": HOOKED})
    hit = find_ui_text(u, "en", ["ui/form.tsx"], [], "x", None, lambda p, n: False, [409], {"updateGoal"}, {"updateGoal"}, set())
    assert hit and hit[0] == "Draft kept."
    other = find_ui_text(u, "en", ["ui/form.tsx"], [], "x", None, lambda p, n: False, [409], {"deleteGoal"}, {"updateGoal", "deleteGoal"}, set())
    assert other is None   # bound to another call: refused
    unresolved = ["function Page(props) {", "  const c = props.thing.status === 409;", "  return <p>{c ? t('goal.conflictDraftRetained') : null}</p>;", "}"]
    u2 = _ui_world(tmp_path / "o", {"p.tsx": unresolved}) if (tmp_path / "o").mkdir() is None else None
    assert find_ui_text(u2, "en", ["ui/p.tsx"], [], "x", None, lambda p, n: False, [409], {"updateGoal"}, {"updateGoal"}, set()) is None


# ---------- 1b: one text for every error of the call ----------

ONE_TEXT = ["function List(vm) {", "  const { toggleMutation } = vm;", "  return (<>", "    {toggleMutation.error && (",
            "      <div role=\"alert\">", "        <p>{t('task.updateFailed')}</p>", "      </div>", "    )}", "  </>);", "}",
            "function useVm() {", "  const toggleMutation = useMutation({ mutationFn: (v) => updateTask(v) });", "  return { toggleMutation };", "}"]


def test_x4_1b_one_error_text(tmp_path):
    from api.services.wiki.understanding.ui_errors import one_error_text
    u = _ui_world(tmp_path, {"list.tsx": ONE_TEXT})
    hit = one_error_text(u, "en", ["ui/list.tsx"], {"updateTask"}, {"updateTask"})
    assert hit and hit[0] == "Could not update." and hit[1] == "task.updateFailed"
    assert one_error_text(u, "en", ["ui/list.tsx"], {"deleteTask"}, {"updateTask", "deleteTask"}) is None   # another call
    tested = [x.replace("<p>{t('task.updateFailed')}</p>", "<p>{toggleMutation.error.status === 409 ? t('task.updateFailed') : null}</p>") for x in ONE_TEXT]
    u2 = _ui_world(tmp_path / "o", {"list.tsx": tested}) if (tmp_path / "o").mkdir() is None else None
    assert one_error_text(u2, "en", ["ui/list.tsx"], {"updateTask"}, {"updateTask"}) is None   # a status test: not one text for all


def test_x4_1b_catch_and_on_error_forms(tmp_path):
    from api.services.wiki.understanding.ui_errors import one_error_text
    catch = ["async function go() {", "  try {", "    await updateTask(1);", "  } catch (e) {", "    setMsg(t('task.updateFailed'));", "  }", "}"]
    assert one_error_text(_ui_world(tmp_path, {"c.tsx": catch}), "en", ["ui/c.tsx"], {"updateTask"}, {"updateTask"})[0] == "Could not update."
    onerr = ["function useIt() {", "  return useMutation({", "    mutationFn: (v) => updateTask(v),", "    onError: () => setMsg(t('task.updateFailed')),", "  });", "}"]
    (tmp_path / "o2").mkdir()
    assert one_error_text(_ui_world(tmp_path / "o2", {"e.tsx": onerr}), "en", ["ui/e.tsx"], {"updateTask"}, {"updateTask"})[0] == "Could not update."


# ---------- 2a: enable/disable expressions in words ----------

@pytest.mark.parametrize("expr,words", [
    ("!x", "x is not set"), ("!!x", "x is set"), ("x", "x is set"), ("!!dueAt", "due at is set"),
    ("a || b", "a is set or b is set"), ("a && b", "a is set and b is set"),
    ("m.isPending", "m is in progress"), ("isPending", "the action is in progress"), ("!ready", "not ready"),
    ("isAdmin || m.isPending", "admin is set or m is in progress"),
    ("!ready || change.isPending", "not ready or change is in progress"),
    ("!(isAdminViewer || toggleMutation.isPending)", "not (admin viewer is set or toggle mutation is in progress)"),
    ("refreshing", "refreshing is set"), ("snake_case_flag", "snake case flag is set"),
])
def test_x4_2a_condition_words(expr, words):
    from api.services.wiki.understanding.textutil import condition_words
    assert condition_words(expr) == words


@pytest.mark.parametrize("expr", ["pageIndex > 0", "a === 'x'", "f(x)", "a ? b : c", ""])
def test_x4_2a_anything_else_stays_code(expr):
    from api.services.wiki.understanding.textutil import condition_words
    assert condition_words(expr) is None


def test_x4_2a_mock_table_words_with_a_code_span_fallback():
    from api.services.wiki.understanding.fn_mock import MockAction, MockField, MockScreen, mock_table
    m = MockScreen(key="S", label="S", route="")
    m.fields = [MockField("d", "Date", "date", False, [], [], [], "x", "!!dueAt"), MockField("e", "E", "text", False, [], [], [], "x", "n > 1")]
    m.actions = [MockAction("Go", False, "!ready || change.isPending", [], "x"), MockAction("Next", False, "pageIndex > 0", [], "x")]
    rows = mock_table(m, str, lambda x: f"`{x}`", lambda x: x)
    assert "Disabled when due at is set" in rows[2] and "Disabled when `n > 1`" in rows[3]
    assert "Enabled when not ready or change is in progress" in rows[4] and "Enabled when `pageIndex > 0`" in rows[5]


# ---------- 2b / 2f / 2g / 2i: wording helpers ----------

def test_x4_2b_placeholders_one_style():
    from api.services.wiki.understanding.textutil import placeholders_in_words as p
    assert p("Mark {title} {state}") == "Mark (title) (state)"
    assert p("Expected revision {expected_revision} but task is at {task.revision}") == "Expected revision (expected revision) but task is at (revision)"
    assert p("a { b: 1 } and {0}") == "a { b: 1 } and {0}"


def test_x4_2i_labels_are_cut_at_a_word_boundary():
    from api.services.wiki.understanding.textutil import cut_label
    assert cut_label("Action refresh current goal now", 60) == "Action refresh current goal now"
    out = cut_label("Action refresh current goal and the whole page again", 30)
    assert out.endswith("…") and out[:-1] in "Action refresh current goal and the whole page again" and out == "Action refresh current goal…"
    assert cut_label("Action refresh current goal", 22) == "Action refresh…"
    assert cut_label("Averyveryverylongwordwithoutspaces", 10).endswith("…")


def test_x4_2f_2g_check_and_redirect_sentences():
    from api.services.wiki.understanding.fn_phrase import template_sentence
    from api.services.wiki.understanding.fn_usecases import Step, UCException
    st = Step(id="S1", type="check", slots={"kind": "condition", "subjects": ["cookie", "submitted", "cookie"]})
    assert template_sentence(st, {"subject": "cookie, submitted, cookie", "kind": "condition", "rule": ""}, "en") == "The system checks cookie and submitted."
    ck = Step(id="S2", type="check", slots={"kind": "condition"})
    assert template_sentence(ck, {"subject": "", "kind": "condition", "rule": "stale_revision"}, "en").endswith("rule: stale revision.")
    ex = UCException(id="E1", kind="guard", redirect="/x", checks=6, outcome="", no_data_change=True)
    assert template_sentence(ex, {"outcome": "", "checks": "6"}, "en") == "any of the 6 checks of this step fails"


def test_x4_2b_2h_polish_only_touches_running_text():
    from api.services.wiki.understanding.fn_pages import polish
    md = "Mark {title} done.; ok\n\n`keep {title}.;`\n\n```mermaid\nA{x}\n```\n"
    assert polish(md) == "Mark (title) done; ok\n\n`keep {title}.;`\n\n```mermaid\nA{x}\n```\n"


# ---------- 2c / 3: Field Limits: written name, one row per (field, limit) ----------

@pytest.mark.asyncio
async def test_x4_2c_3_field_limits_use_the_written_name_and_are_unique():
    from fixture_llm import fixture_understanding
    from test_und_fixwave_f import _builder
    from api.services.wiki.understanding.fn_rules import Rule
    b, _ = await _builder()
    facts = [Fact(kind="rule.validation", key=f"v{i}", path="app/r.py", start=i, end=i,
                  attrs={"target": "expected_revision", "constraint": "max", "value": "99", "layer": "api"}) for i in (1, 2)]
    b.u.facts += facts
    rules = [Rule(id=f"BR-X-{i}", cls="validation", source="validation", merge_key=f"x{i}", target="expectedrevision", constraint="max",
                  values={"api": "99"}, facts=[f.id]) for i, f in enumerate(facts, 1)]
    for r in rules:
        b.rule_by_id[r.id] = r
    uc = b.ucs[0].model_copy(update={"rules": [r.id for r in rules]})
    out = "\n".join(b.field_limits(b.caps[0], [uc]))
    assert "| expected revision |" in out and "expectedrevision" not in out
    assert out.count("| expected revision |") == 1


def test_x4_2c_a_camel_case_constant_is_not_a_rule_statement():
    from api.services.wiki.understanding.fn_rules import merge_rules
    from api.services.wiki.understanding.model import Brief, Understanding
    f = Fact(kind="rule.validation", key="v", path="ui/f.tsx", start=1, end=1,
             attrs={"target": "dueAt", "constraint": "custom", "layer": "ui", "message": "DueInstantOffsetRequired"})
    g = Fact(kind="rule.validation", key="w", path="ui/g.tsx", start=1, end=1, attrs={"target": "dueAt", "constraint": "custom", "layer": "ui", "message": "dueInstantOffsetRequired"})
    assert [r.statement for r in merge_rules(Understanding(root=".", facts=[g]), Brief())[0]] == ["Due instant offset required"]
    rules, _ = merge_rules(Understanding(root=".", facts=[f]), Brief())
    assert [r.statement for r in rules if r.source == "validation"] == ["Due instant offset required"]


# ---------- 2d / 2e: constants are no entity; one node per entity ----------

def test_x4_2e_a_merged_step_gives_one_node_per_entity_and_2d_no_constant():
    from api.services.wiki.understanding.fn_diagrams import feature_map, use_case_flow
    from api.services.wiki.understanding.fn_usecases import Step, UseCase
    steps = [Step(id="S1", type="check", slots={"kind": "request"}),
             Step(id="S2", type="write", slots={"entity": ["AuthSession", "Owner", "SESSION_COOKIE"], "op": "update"}),
             Step(id="S3", type="result", slots={"message": "ok"})]
    uc = UseCase(id="UC-1", kind="command", cap="X", entries=[], screen=None, trigger={}, actors=["User"], inputs=[], title="Go", steps=steps)
    flow = use_case_flow(uc, title="Go", actor="User", screen_label="", entity_name=lambda e: e, exc_text=lambda x: ("", ""))
    assert "Data AuthSession" in flow and "Data Owner" in flow and " , " not in flow and "SESSION" not in flow
    fmap, _ = feature_map([uc], title=lambda x: x.title, entity_name=lambda e: e, screen_label=lambda s: s)
    assert fmap.count("AuthSession") == 1 and fmap.count("Owner") == 1 and "SESSION" not in fmap


# ---------- 3: one rule for one statement ----------

def test_x4_3_same_statement_target_and_constraint_is_one_rule():
    from api.services.wiki.understanding.fn_rules import Rule, _merge_same_statement
    mk = lambda i, st, cons="max_length", **kw: Rule(cls="validation", source="validation", merge_key=f"k{i}", target="title", constraint=cons,
                                                     statement=st, facts=[f"f{i}"], enforced_at=["api"], values={"api": 5}, **kw)
    out = _merge_same_statement([mk(1, "Title must be at most 5 characters."), mk(2, "title must be at most 5 characters"),
                                 mk(3, "Title must be at most 5 characters.", "min_length"), mk(4, "Other.", inconsistency=True),
                                 mk(5, "Other.", inconsistency=True)])
    assert [r.merge_key for r in out] == ["k1", "k3", "k4", "k5"] and out[0].facts == ["f1", "f2"]


@pytest.mark.asyncio
async def test_x4_3_an_entity_listed_twice_is_one_node_of_the_data_diagram():
    from test_und_fixwave_f import _builder
    b, _ = await _builder()
    cap = b.caps[0]
    ents = [e for e in cap.entities if b.idx.get(e) is not None and isinstance(b.idx[e].attrs.get("fields"), list)]
    assert ents
    one = b.data_diagram(cap.model_copy(update={"entities": ents[:1]}))
    twice = b.data_diagram(cap.model_copy(update={"entities": [ents[0], ents[0], "data.entity:" + ents[0].split(":", 1)[-1]]}))
    assert one and one == twice


@pytest.mark.asyncio
async def test_x4_4_the_goal_cell_of_a_use_case_is_never_empty():
    from test_und_fixwave_f import _builder
    probe, _ = await _builder()
    ucs = probe.uc_by_cap[probe.caps[0].code]
    assert len(ucs) >= 1
    long_goal = "The person reviews every detail of the order before they confirm it and keep going " * 3
    b, _ = await _builder(goals={ucs[0].id: long_goal})
    md = await b.feature(b.caps[0])
    table = md.split("## Use Cases")[1].split(chr(10) + "## ")[0]
    rows = [ln for ln in table.splitlines() if ln.startswith("| UC-")]
    assert rows and all(ln.split("|")[3].strip() for ln in rows)
    assert rows[0].split("|")[3].strip().endswith("…") and len(rows[0].split("|")[3].strip()) <= 100


@pytest.mark.asyncio
async def test_x4_5_a_ui_use_case_goal_is_actor_label_entity_not_the_system_creates_goal():
    from api.services.wiki.understanding.fn_phrase import phrase_use_case
    from api.services.wiki.understanding.fn_usecases import Step, UseCase
    from api.services.wiki.understanding.model import Understanding

    class Run:
        async def call(self, *a, **k):
            raise RuntimeError("down")
    steps = [Step(id="S1", type="actor_action", slots={"actor": "Member", "label": "Create goal"}),
             Step(id="S2", type="write", slots={"entity": "Goal", "op": "create"})]
    uc = UseCase(id="UC-1", kind="command", cap="X", entries=[], title="Create goal", trigger={"label": "Create goal"},
                 trigger_mode="chooses", actors=["Member"], entity="Goal", steps=steps)
    out = await phrase_use_case(Run(), uc, Understanding(root="."), None, "en")
    assert out["goal"] == "Member create goal (Goal)"
    api = uc.model_copy(update={"trigger_mode": None, "trigger": {}})
    assert (await phrase_use_case(Run(), api, Understanding(root="."), None, "en"))["goal"] == "The system creates Goal."


def test_x4_4_exception_scenarios_have_an_expected_result_or_no_row():
    from api.services.wiki.understanding.fn_matrix import _exception
    from api.services.wiki.understanding.fn_usecases import UCException, UseCase
    uc = UseCase(id="UC-1", kind="command", cap="X", entries=[], title="T", trigger={}, actors=[])
    mk = lambda **kw: UCException(id="E1", kind="guard", no_data_change=True, **kw)
    assert _exception(uc, mk(outcome=""), "en") is None   # nothing known: no row
    assert _exception(uc, mk(outcome="", status=409), "en").expected == "The request is rejected (HTTP 409); no data changed"
    assert _exception(uc, mk(outcome="Stale."), "en").expected == "Stale; no data changed"   # no ".;"


def test_x4_2a_a_disabled_flag_and_python_not_stay_honest():
    from api.services.wiki.understanding.textutil import condition_words
    assert condition_words("disabled") is None and condition_words("not save.isPending") == "save is not in progress"
    from api.services.wiki.understanding.fn_mock import esc
    assert esc("Mark {title}") == "Mark (title)"
