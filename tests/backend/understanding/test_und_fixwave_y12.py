"""Fix wave Y12 (audit accuracy-audit-developer-slice11, must-fix list): component display path, widened W rules,
Sources lines that stay under their own paragraph, precision of the dangling chain and the identifier check,
repair-pass citations. Each rule has a must-fire and a must-not-fire case taken from the audit text. No model is
called."""
import types

from api.services.wiki.understanding import page_checks as pc
from api.services.wiki.understanding import validate as va
from api.services.wiki.understanding.context import assemble
from api.services.wiki.understanding.files import SourceFile, component_dir, component_of
from api.services.wiki.understanding.frame import Slot, build_frame, slot_key
from api.services.wiki.understanding.generated import component_diagram
from api.services.wiki.understanding.llm import Settings
from api.services.wiki.understanding.model import (
    Component, ComponentSummary, Edge, Fact, FileMeta, Function, Understanding)


def sf(path, text, component="c"):
    return SourceFile(path=path, text=text, lines=text.split("\n"), sha256="0", kind="code", component=component,
                      is_test=False)


def fx(files, fns=(), facts=()):
    snap = {p: sf(p, t, component="/".join(p.split("/")[:2])) for p, t in files.items()}
    functions = {f"{p}::{n}": Function(id=f"{p}::{n}", name=n, qualified=n, path=p, start=a, end=b)
                 for p, n, a, b in fns}
    fmeta = {p: FileMeta(lines=len(t.split("\n")), sha256="0", kind="code", component="/".join(p.split("/")[:2]),
                         is_test=False) for p, t in files.items()}
    return Understanding(root="/repo", files=fmeta, functions=functions, facts=list(facts)), snap


# ---- Item 1: component display path keeps `src` ---------------------------------------------------------------

WEB = ["apps/web/src/modules/goals/proposal-review.tsx", "apps/web/src/modules/goals/api.ts",
       "apps/web/src/modules/goals/hooks/use-goal.ts"]


def _web_world():
    key = component_of(WEB[0], {})
    snap = {p: sf(p, "export const x = 1;\n", component=key) for p in WEB}
    comp = Component(key=key, unit="apps", files=sorted(WEB), loc=3)
    u = Understanding(root="/r", components={key: comp},
                      files={p: FileMeta(lines=2, sha256="0", kind="code", component=key, is_test=False)
                             for p in WEB},
                      component_summaries={key: ComponentSummary(key=key, purpose="goal UI", sources=[])})
    return key, comp, u, snap


def test_1_component_id_drops_src_but_display_path_keeps_it():
    key, comp, _, _ = _web_world()
    assert key == "apps/web/modules/goals"                       # the id and the slug do not change
    assert component_dir(comp.files, key) == "apps/web/src/modules/goals"
    assert slot_key("component", key) == "component--apps-web-modules-goals"


def test_1_display_path_falls_back_to_the_key_without_files_or_common_directory():
    assert component_dir([], "core/auth") == "core/auth"
    assert component_dir(["a.py", "b/c.py"], "(root)") == "(root)"


def test_1_page_title_diagram_and_writer_context_show_the_real_directory():
    key, comp, u, snap = _web_world()
    slot = next(s for s in build_frame(u, "comprehensive") if s.doc_type == "component")
    assert slot.key == "component--apps-web-modules-goals" and slot.scope == key
    assert slot.title == "apps/web/src/modules/goals"            # index link labels read the title
    assert 'apps/web/src/modules/goals' in component_diagram(u, snap)
    assert '["apps/web/modules/goals"]' not in component_diagram(u, snap)
    slot.files = list(comp.files)
    ctx = assemble(slot, u, snap, Settings(), fixed_tokens=100)
    summary = "\n".join(ctx.blocks[3])
    assert f'<summary of="{key}" dir="apps/web/src/modules/goals"' in summary


def test_1_writer_context_has_no_dir_attribute_when_the_key_is_the_directory():
    comp = Component(key="core/auth", unit="core", files=["core/auth/a.py"], loc=1)
    u = Understanding(root="/r", components={"core/auth": comp},
                      component_summaries={"core/auth": ComponentSummary(key="core/auth", purpose="auth")})
    slot = Slot(key="component--core-auth", doc_type="component", section="Components", title="core/auth",
                required=False, scope="core/auth", unit="core", outline=[], cand_files=[], cand_symbols=[],
                facts=[], generated=[])
    ctx = assemble(slot, u, {}, Settings(), fixed_tokens=100)
    assert " dir=" not in "\n".join(ctx.blocks[3])


def test_1_identifier_check_knows_the_real_directory_and_the_diagram_label_resolves_to_the_component():
    key, comp, u, snap = _web_world()
    md = "The goals UI lives in `apps/web/src/modules/goals`.\n"
    out, n = pc.check_identifiers(md, u, snap)
    assert out == md and n == 0
    assert pc._entity("apps/web/src/modules/goals", u, snap, set()) == ("comp", key)


# ---- Item 2a: "rather than / instead of ... entered by hand" ---------------------------------------------------

GOAL_ENTITY = Fact(kind="data.entity", key="Goal", path="modules/goals/models.py", start=1, end=9,
                   attrs={"fields": [{"name": "id"}, {"name": "progress"}, {"name": "manual_progress"}]})


def _stored_u():
    return fx({"modules/goals/models.py": "class Goal:\n    progress = 0\n"}, facts=[GOAL_ENTITY])[0]


def test_2a_calculated_rather_than_entered_by_hand_is_removed():   # audit key_flows site
    md = "Goal progress is calculated from milestones rather than entered by hand.\n"
    out, n = pc.check_stored_claims(md, _stored_u())
    assert n == 1 and out.strip() == ""


def test_2a_instead_of_stored_is_removed():
    md = "Goal progress is computed from milestones instead of being stored.\n"
    out, n = pc.check_stored_claims(md, _stored_u())
    assert n == 1 and out.strip() == ""


def test_2a_rather_than_about_an_unknown_model_or_other_wording_is_kept():
    u = _stored_u()
    md = "Ticket progress is calculated from milestones rather than entered by hand.\n"
    assert pc.check_stored_claims(md, u) == (md, 0)
    md2 = "Goal progress is calculated from milestones rather than from tasks.\n"
    assert pc.check_stored_claims(md2, u) == (md2, 0)


# ---- Item 2b: "does not raise an error / simply stops / plain return" ---------------------------------------------

GUARD_P = "apps/web/src/modules/account/reload.ts"
GUARD_CALL = "\n".join([
    "export function discardAndReload(latest) {",   # 1
    "  if (!latest) {",                             # 2
    "    setReloadError(true);",                    # 3
    "    return;",                                  # 4
    "  }",                                          # 5
    "  return 1;",                                  # 6
    "}",                                            # 7
])
GUARD_BARE = GUARD_CALL.replace("    setReloadError(true);\n", "")


def _guard(text):
    fn = f"{GUARD_P}::discardAndReload"
    facts = [Fact(kind="rule.guard", key="g:1", attrs={"condition_text": "!latest"}, path=GUARD_P, start=2, end=4,
                  fn=fn)]
    return fx({GUARD_P: text}, fns=[(GUARD_P, "discardAndReload", 1, 7)], facts=facts)


def test_2b_plain_return_does_not_raise_and_simply_stops_is_removed_when_the_block_calls():   # audit `!latest`
    u, snap = _guard(GUARD_CALL)
    md = ("`discardAndReload` runs the reload.\n"
          "In both cases the function exits with a plain `return` and does not raise an error, "
          "so the reload action simply stops.\n")
    out, n = pc.check_guard_exits(md, u, snap)
    assert n >= 1 and "simply stops" not in out and "plain" not in out
    assert out.startswith("`discardAndReload` runs the reload.")


def test_2b_new_wording_is_kept_when_the_guarded_block_makes_no_call():
    u, snap = _guard(GUARD_BARE)
    md = "`discardAndReload` exits with a plain `return` and does not raise an error, so it simply stops.\n"
    assert pc.check_guard_exits(md, u, snap) == (md, 0)


def test_2b_does_not_raise_about_a_function_that_is_not_a_guard_is_kept():
    u, snap = fx({GUARD_P: GUARD_CALL}, fns=[(GUARD_P, "discardAndReload", 1, 7)])
    md = "`discardAndReload` does not raise an error on a stale list.\n"
    assert pc.check_guard_exits(md, u, snap) == (md, 0)


# ---- Item 3: a Sources line never moves up into an earlier paragraph --------------------------------------------

def _two_fn_world():
    text = "def alpha(x):\n    return x\n\ndef beta(x):\n    return x\n"
    u, snap = fx({"app/g.py": text}, fns=[("app/g.py", "alpha", 1, 2), ("app/g.py", "beta", 4, 5)])
    return u


def test_3_sources_line_stays_after_its_own_paragraph_when_an_earlier_paragraph_names_the_function():
    u = _two_fn_world()
    md = ("Read `alpha` first.\n\nSources: [app/g.py:1-2]()\n\n"
          "The helpers for removal are in the range below, see `alpha` and `beta`.\n\n"
          "Sources: [app/g.py:4-5]()\n")
    out, n = pc.realign_sources(md, u)
    assert out == md and n == 0


def test_3_duplicate_cite_lines_each_keep_their_paragraph_and_are_not_merged():   # audit architecture :211
    md = ("Route roles are checked in the handler.\n\nSources: [a/b.py:5-9]()\n\n"
          "Validation runs before the write.\n\nSources: [a/b.py:5-9]()\n")
    out, n = pc.merge_sources(md)
    assert out == md and n == 0


def test_3_a_line_before_its_paragraph_still_moves_down():   # Y8-7a behaviour is kept
    u = _two_fn_world()
    md = "Intro.\n\nSources: [app/g.py:1-2]()\n\nThe function `alpha` returns its input.\n"
    out, n = pc.realign_sources(md, u)
    assert out == "Intro.\n\nThe function `alpha` returns its input.\n\nSources: [app/g.py:1-2]()\n" and n == 1


# ---- Item 4a: page-subject openers are not dangling --------------------------------------------------------------

def test_4a_this_component_after_a_removed_sentence_is_kept():   # audit #35
    u, snap = fx({"core/auth/a.py": "auth = 1\n"})
    md = "The mount is `core/auth/invented_dir`. This component exposes its own HTTP interface under `/api/v1/auth`.\n"
    out, n = pc.check_identifiers(md, u, snap)
    assert n == 1 and out.strip() == "This component exposes its own HTTP interface under `/api/v1/auth`."


def test_4a_other_pronoun_after_a_removed_sentence_still_goes():
    u, snap = fx({"core/auth/a.py": "x = 1\n"})
    md = "The mount is `core/auth/invented_dir`. It exposes its own HTTP interface under `/api/v1/auth`.\n"
    out, n = pc.check_identifiers(md, u, snap)
    assert out.strip() == ""


def _clean(md, doc_type, scope):
    u, snap = fx({"a/b.py": "x = 1\n"})
    page = types.SimpleNamespace(key="p", files=[], facts=[], doc_type=doc_type, scope=scope)
    return va._clean(md, page, snap, set(), set(), u, {"meta": 0, "identifiers": 0, "edges": 0})


META = "The context lists no events or other external calls for this component."
ITS = "Its only outbound interface is the HTTP contract above, so the web UI reaches goal data only through six calls."


def test_4a_its_after_a_removed_meta_sentence_is_kept_on_a_one_subject_page():   # audit #62
    out = _clean(f"{META} {ITS}\n", "component", "a/b")
    assert ITS in out and "context lists" not in out


def test_4a_its_after_a_removed_meta_sentence_still_goes_on_a_multi_subject_page():
    assert ITS not in _clean(f"{META} {ITS}\n", "other", "a/b,a/c")
    assert ITS not in _clean(f"{META} {ITS}\n", "core", None)


# ---- Item 4b: regex spans in table cells are not identifiers ------------------------------------------------------

def test_4b_regex_in_a_table_cell_is_kept():   # audit #72 / slice9 #30
    u, snap = fx({"a/b.py": "TaskFields dueAt\n"})
    md = ("| Field | Name | Kind | Pattern | Layer |\n|---|---|---|---|---|\n"
          "| `TaskFields` | `dueAt` | pattern | `/(Z\\|[+-]\\d{2}:\\d{2})$/i` | UI |\n")
    out, n = pc.check_identifiers(md, u, snap)
    assert n == 0 and "dueAt" in out and "$/i`" in out


def test_4b_unknown_path_in_a_table_cell_and_regex_in_prose_are_still_removed():
    u, snap = fx({"a/b.py": "x = 1\n"})
    md = "| Name | Where |\n|---|---|\n| thing | `apps/web/modules/nowhere` |\n"
    out, n = pc.check_identifiers(md, u, snap)
    assert n == 1 and "nowhere" not in out
    prose = "The guard matches `/(Z\\|[+-]\\d{2})$/i` on input.\n"
    out2, n2 = pc.check_identifiers(prose, u, snap)
    assert n2 == 1


# ---- Item 5: repair-pass citations ----------------------------------------------------------------------------------

def test_5_self_link_cites_of_snapshot_files_become_generator_cites():   # audit architecture Purpose (8 cites)
    _, snap = fx({"modules/goals/descriptor.py": "x\n" * 50, "apps/web/src/modules/goals/api.ts": "y\n" * 90})
    md = ("Purpose text.\n\nSources: [modules/goals/descriptor.py:1-42](modules/goals/descriptor.py:1-42), "
          "[apps/web/src/modules/goals/api.ts:1-87](apps/web/src/modules/goals/api.ts:1-87)\n")
    log = []
    out, _ = pc.strip_sources_prose(md, log, snap)
    assert out.endswith("Sources: [modules/goals/descriptor.py:1-42](), [apps/web/src/modules/goals/api.ts:1-87]()\n")
    assert log == []


def test_5_self_link_to_a_file_outside_the_snapshot_is_still_prose():
    _, snap = fx({"a/b.py": "x\n"})
    md = "Sources: [no/such.py:1-2](no/such.py:1-2)\n"
    log = []
    out, _ = pc.strip_sources_prose(md, log, snap)
    assert out.strip() == "" and len(log) == 1


def test_5_bare_sources_label_with_list_item_cites_becomes_one_line():   # audit configuration #87/#88
    md = "Settings are read in the service.\n\nSources:\n- [core/auth/service.py:1-32]()\n"
    out, n = pc.strip_raw_labels(md)
    assert out == "Settings are read in the service.\n\nSources: [core/auth/service.py:1-32]()\n" and n == 1


def test_5_bare_sources_label_with_nothing_under_it_still_goes():
    log = []
    out, n = pc.strip_raw_labels("Text.\n\nSources:\n\nMore text.\n", log)
    assert "Sources:" not in out and n == 1 and len(log) == 1
