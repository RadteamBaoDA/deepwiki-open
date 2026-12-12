"""Fix wave Y13 (audit accuracy-audit-developer-slice12, must-fix list): precision of the post-generation checks.
Containment edges in diagrams, trigger and verb checks, the dangling chain on every removal path, section-anchor
cites, page titles from the real directory. Each rule has a must-fire and a must-not-fire case taken from the audit
text. No model is called."""
from api.services.wiki.understanding import page_checks as pc
from api.services.wiki.understanding import planner
from api.services.wiki.understanding import validate as va
from api.services.wiki.understanding.files import SourceFile
from api.services.wiki.understanding.frame import Slot
from api.services.wiki.understanding.model import (
    Component, ComponentSummary, Edge, Fact, FileMeta, Function, Understanding)


def sf(path, text, component="c"):
    return SourceFile(path=path, text=text, lines=text.split("\n"), sha256="0", kind="code", component=component,
                      is_test=False)


def world(files, fns=(), facts=(), edges=()):
    """files: {path: text}; fns: (path, name, start, end); edges: (src name, dst name) call edges."""
    snap = {p: sf(p, t) for p, t in files.items()}
    functions = {f"{p}::{n}": Function(id=f"{p}::{n}", name=n, qualified=n, path=p, start=a, end=b)
                 for p, n, a, b in fns}
    by_name = {f.name: f.id for f in functions.values()}
    es = [Edge(src=by_name[a], dst=by_name[b], kind="call", conf="exact") for a, b in edges]
    fmeta = {p: FileMeta(lines=len(t.split("\n")), sha256="0", kind="code", component="c", is_test=False)
             for p, t in files.items()}
    return Understanding(root="/r", files=fmeta, functions=functions, facts=list(facts), edges=es), snap


# ---- Item 1: containment is not dependency ---------------------------------------------------------------------

WEB = ["apps/web/src/modules/goals/api.ts", "apps/web/src/modules/goals/form.tsx"]


def _web():
    key = "apps/web/modules/goals"
    snap = {p: sf(p, "export const x = 1;\n", component=key) for p in WEB}
    comp = Component(key=key, unit="apps", files=sorted(WEB), loc=2)
    u = Understanding(root="/r", components={key: comp}, files={
        p: FileMeta(lines=2, sha256="0", kind="code", component=key, is_test=False) for p in WEB},
        component_summaries={key: ComponentSummary(key=key, purpose="goal UI", sources=[])})
    return u, snap


def test_1_directory_to_its_own_descendant_is_never_removed():   # audit #6-#8
    u, snap = _web()
    md = "```mermaid\ngraph TD\n  A[apps/web] --> G[apps/web/src/modules/goals]\n```\n"
    out, n = pc.check_diagrams(md, WEB, u, snap)
    assert out == md and n == 0


def test_1_two_unrelated_components_without_an_import_are_still_removed():
    u, snap = _web()
    other = ["apps/admin/src/panel.ts"]
    snap[other[0]] = sf(other[0], "export const y = 1;\n", component="apps/admin")
    u.components["apps/admin"] = Component(key="apps/admin", unit="apps", files=other, loc=1)
    md = ("```mermaid\ngraph TD\n  A[apps/admin] --> G[apps/web/src/modules/goals]\n"
          "  G --> B[apps/admin]\n```\n")
    out, n = pc.check_diagrams(md, WEB + other, u, snap)
    assert n == 2


def test_1_contains_helper():
    assert pc._contains("apps/web", "apps/web/src/modules/goals")
    assert not pc._contains("apps/web", "apps/webx/src")
    assert not pc._contains("apps/web/src", "apps/web")
    assert not pc._contains("", "a/b")


# ---- Item 2: trigger check precision ---------------------------------------------------------------------------

DEP_TEXT = "\n".join([
    "async def _account_session(req):",            # 1
    "    if req.expired:",                         # 2
    "        row = session.scalar(AuthSession)",   # 3
    "    return row",                              # 4
])
OTHER_TEXT = "\n".join([
    "def handler(req):",                           # 1
    "    if req.ok:",                              # 2
    "        row = session.scalar(AuthSession)",   # 3
    "    return row",                              # 4
])


def _trig(path, text, name):
    fid = f"{path}::{name}"
    fns = {fid: Function(id=fid, name=name, qualified=name, path=path, start=1, end=4)}
    facts = [Fact(kind="data.effect", key="AuthSession:read:scalar", attrs={"entity": "AuthSession", "op": "read"},
                  path=path, start=3, end=3, fn=fid)]
    return Understanding(root="/r", functions=fns, facts=facts), {path: sf(path, text)}


def test_2_per_request_dependency_in_dependencies_py_is_kept():   # audit #23
    u, snap = _trig("core/auth/dependencies.py", DEP_TEXT, "_account_session")
    md = "- Validates live sessions on each request, enforcing expiry (`_account_session`).\n"
    out, n = pc.check_triggers(md, u, snap)
    assert out == md and n == 0


def test_2_depends_target_elsewhere_is_kept():
    u, snap = _trig("app/guards.py", OTHER_TEXT, "handler")
    snap["app/routes.py"] = sf("app/routes.py", "def r(x=Depends(handler)):\n    pass\n")
    md = "On each request, `handler` reads the `AuthSession` row.\n"
    out, n = pc.check_triggers(md, u, snap)
    assert out == md and n == 0


def test_2_own_condition_in_the_sentence_is_kept():   # audit #24
    u, snap = _trig("app/guards.py", OTHER_TEXT, "handler")
    md = "`handler` refreshes the row only when it is older than the limit, which limits writes on each request.\n"
    out, n = pc.check_triggers(md, u, snap)
    assert out == md and n == 0


def test_2_every_request_in_a_purpose_clause_is_kept():
    u, snap = _trig("app/guards.py", OTHER_TEXT, "handler")
    md = "`handler` caches the row so that the database is not hit on each request.\n"
    out, n = pc.check_triggers(md, u, snap)
    assert out == md and n == 0


def test_2_plain_every_request_claim_on_a_conditional_handler_is_still_removed():
    u, snap = _trig("app/guards.py", OTHER_TEXT, "handler")
    md = "On each request, `handler` reads the `AuthSession` row.\n"
    out, n = pc.check_triggers(md, u, snap)
    assert n == 1 and out.strip() == ""


# ---- Item 3: verb check precision ------------------------------------------------------------------------------

REG_TEXT = "\n".join([
    "def register_task_tools(app):",       # 1
    "    app.add(1)",                      # 2
    "    app.flush()",                     # 3
    "def create_task_row(s):",             # 4
    "    s.add(1)",                        # 5
    "    s.flush()",                       # 6
])


def test_3a_a_name_inside_a_list_is_not_the_subject():   # audit #29
    u, snap = world({"m/p.py": REG_TEXT}, [("m/p.py", "register_task_tools", 1, 3)])
    md = ("It covers owner-scoped export pages, a lazy re-export of `register_task_tools`, "
          "task create and update with goal reconciliation.\n")
    out, n = pc.check_verb_families(md, u, snap)
    assert out == md and n == 0


def test_3a_the_grammatical_subject_is_still_judged():
    u, snap = world({"m/p.py": REG_TEXT}, [("m/p.py", "register_task_tools", 1, 3)])
    md = "`register_task_tools` reconciles goal links.\n"
    out, n = pc.check_verb_families(md, u, snap)
    assert n == 1 and out.strip() == ""


ADD_TEXT = "\n".join([
    "function addMilestone(value) {",                  # 1
    "  if (!value || milestones.length >= 100) return;",   # 2
    "  setMilestones(prev => [...prev, value]);",      # 3
    "}",                                               # 4
])
ADD_NO_CHECK = "\n".join([
    "function addMilestone(value) {",
    "  setMilestones(prev => [...prev, value]);",
    "  render();",
    "}",
])


def test_3b_inline_comparison_then_return_counts_as_a_check():   # audit #41
    u, snap = world({"w/f.tsx": ADD_TEXT}, [("w/f.tsx", "addMilestone", 1, 4)])
    md = "`addMilestone` checks the same 100-item limit before adding.\n"
    out, n = pc.check_verb_families(md, u, snap)
    assert out == md and n == 0


def test_3b_without_a_comparison_guard_the_claim_still_goes():
    u, snap = world({"w/f.tsx": ADD_NO_CHECK}, [("w/f.tsx", "addMilestone", 1, 4)])
    md = "`addMilestone` checks the same 100-item limit before adding.\n"
    out, n = pc.check_verb_families(md, u, snap)
    assert n == 1 and out.strip() == ""


ROWS_TEXT = "\n".join([
    "def create_row(s):",              # 1
    "    s.add(1)",                    # 2
    "    s.flush()",                   # 3
    "def update_row(s):",              # 4
    "    reconcile_all(s)",            # 5
])


def test_3c_compound_subject_is_false_for_one_name_and_goes():   # audit H
    u, snap = world({"m/t.py": ROWS_TEXT}, [("m/t.py", "create_row", 1, 3), ("m/t.py", "update_row", 4, 5)])
    md = "`create_row` and `update_row` reconcile the milestone with its goal.\n"
    out, n = pc.check_verb_families(md, u, snap)
    assert n == 1 and out.strip() == ""


def test_3c_compound_subject_true_for_each_name_is_kept():
    u, snap = world({"m/t.py": ROWS_TEXT}, [("m/t.py", "create_row", 1, 3), ("m/t.py", "update_row", 4, 5)])
    md = "`update_row` and `update_row` reconcile the milestone with its goal.\n"
    out, n = pc.check_verb_families(md, u, snap)
    assert out == md and n == 0


# ---- Item 4: dangling chain on every removal path ---------------------------------------------------------------

def test_4_pronoun_after_a_sentence_removed_by_a_map_sentences_check_goes():   # audit core-auth :170, tasks :116
    u, snap = world({"m/t.py": ROWS_TEXT}, [("m/t.py", "create_row", 1, 3)])
    md = ("`create_row` reconciles goal links. It first calls `_admit` with a lock. "
          "It then does the same for each goal id. This component also keeps rows.\n")
    log = []
    out, n = pc.check_verb_families(md, u, snap, log)
    assert out.strip() == "This component also keeps rows."          # the page subject is exempt (Y12)
    assert [e["check"] for e in log] == ["verb", "dangling", "dangling"]


def test_4_pronoun_after_a_dropped_duplicate_goes():
    s = "The facade module offers a single entry point for every caller of the tasks module."
    md = f"{s}\n\n## Purpose and Scope\n{s} It routes every call. Other text stays.\n"
    log = []
    out, n = pc.drop_duplicate_sentences(md, log)
    assert "It routes" not in out and "Other text stays." in out
    assert "dangling" in [e["check"] for e in log]


def test_4_unrelated_sentence_after_a_removed_one_is_kept():
    u, snap = world({"m/t.py": ROWS_TEXT}, [("m/t.py", "create_row", 1, 3)])
    md = "`create_row` reconciles goal links. Rows are stored in a table.\n"
    out, n = pc.check_verb_families(md, u, snap)
    assert out.strip() == "Rows are stored in a table."


def test_4_strict_opener_after_a_clause_level_meta_removal_goes():   # audit web goals :50
    md = "The index exports four components, but the context does not list any symbols. None are listed here.\n"
    out, n = pc.strip_meta(md)
    assert "None are listed here" not in out


def test_4_sentence_after_a_clause_level_removal_without_opener_is_kept():
    md = "The index exports four components, but the context does not list any symbols. Rows are cached.\n"
    out, n = pc.strip_meta(md)
    assert "Rows are cached." in out


# ---- Item 5: section-anchor cites ---------------------------------------------------------------------------

def test_5_section_anchor_cite_goes_and_the_empty_line_with_it():   # audit architecture :32, :36, :44
    md = "## Purpose\n\nText.\n\nSources: [Components]()\n\n## Next\n\nMore.\n\nSources: [a/b.py:1-3]()\n"
    out, _ = pc.strip_internal_labels(md)
    assert "[Components]" not in out and "[a/b.py:1-3]()" in out
    assert "Sources:" not in out.split("## Next")[0]


def test_5_path_cites_beside_an_anchor_cite_stay():
    md = "Text.\n\nSources: [Dependencies](), [core/a.py:1-3](), [Makefile.in]()\n"
    out, _ = pc.strip_internal_labels(md)
    assert "Sources: [core/a.py:1-3](), [Makefile.in]()" in out and "Dependencies" not in out


def test_5_section_left_without_a_cite_is_a_problem_for_the_repair_pass():
    snap = {"a/b.py": sf("a/b.py", "x = 1\n" * 5)}
    md = "## Purpose\n\nText about it.\n\nSources: [Components]()\n"
    cleaned, _ = pc.strip_internal_labels(md)
    assert va._scan(cleaned, snap, {"a/b.py:1-5"}) != {}


# ---- Item 6: titles from the real directory -------------------------------------------------------------------

def _slots():
    key = "apps/web/modules/goals"
    comp = Slot(key="component--apps-web-modules-goals", doc_type="component", section="Components",
                title="apps/web/src/modules/goals", required=False, scope=key, unit="apps", outline=[],
                cand_files=["apps/web/src/modules/goals/api.ts"], cand_symbols=[], facts=[], generated=[])
    return key, comp


def test_6_model_title_with_the_component_id_shows_the_real_directory():   # audit page titles
    key, comp = _slots()
    plan = planner.PassA(slots=[planner.ASlot(key=comp.key, title=f"Web Goals Feature ({key})", importance="high")])
    u = Understanding(root="/r")
    pages, _ = planner.post([comp], plan, u, "concise", planner.Settings())
    page = next(p for p in pages if p.key == comp.key)
    assert "apps/web/src/modules/goals" in page.title and key not in page.title
    assert page.key == "component--apps-web-modules-goals"              # slug unchanged


def test_6_title_without_the_id_is_kept_and_fallback_uses_the_directory():
    key, comp = _slots()
    plan = planner.PassA(slots=[planner.ASlot(key=comp.key, title="Goals UI", importance="high")])
    pages, _ = planner.post([comp], plan, Understanding(root="/r"), "concise", planner.Settings())
    assert pages[0].title == "Goals UI"
    fb = planner.fallback([comp], Understanding(root="/r"))
    assert fb[0].title == "apps/web/src/modules/goals"
