"""Fix wave Y10 (audit accuracy-audit-developer-slice9): one firing case and one must-not-fire case per rule.

Items: 1 caller count (own definition, own methods, own def line, same-name super calls do not count) and the
"X is the way it is done" sentence with no call site for X; 2 exclusivity with a path or dotted module anchor;
3 endpoint counts on component pages (drop only); 4 "not stored" claims against the model columns; 5 dangling
openers after a removal; 6 Sources-line hygiene; 7 six meta clauses; 8 near-duplicate sentences (0.8 and same
code spans). No model is called. Fixtures are small: one snapshot per case, functions given by line range."""
import types

from api.services.wiki.understanding import context as ctxmod
from api.services.wiki.understanding import engine_v2 as eng
from api.services.wiki.understanding import page_checks as pc
from api.services.wiki.understanding import validate as va
from api.services.wiki.understanding.files import SourceFile
from api.services.wiki.understanding.model import Edge, Fact, FileMeta, Function, Understanding


def sf(path, text, is_test=False, component="c"):
    return SourceFile(path=path, text=text, lines=text.split("\n"), sha256="0", kind="code", component=component,
                      is_test=is_test)


def fx(files, fns=(), facts=(), edges=(), comps=None):
    """files: {path: text}; fns: [(path, name, start, end)]; edges: [(src_name, dst_name)] (call edges).
    comps: {path: component key} (default: the path's first two segments)."""
    snap = {p: sf(p, t, is_test=p.startswith("tests/"),
                  component=(comps or {}).get(p, "/".join(p.split("/")[:2]))) for p, t in files.items()}
    functions, ids = {}, {}
    for p, name, a, b in fns:
        fid = f"{p}::{name}"
        ids[name] = fid
        functions[fid] = Function(id=fid, name=name, qualified=name, path=p, start=a, end=b)
    el = [Edge(src=ids[s], dst=ids[d], line=1, kind="call", conf="exact") for s, d in edges]
    fmeta = {p: FileMeta(lines=len(t.split("\n")), sha256="0", kind="code", component=sf(p, t).component,
                         is_test=p.startswith("tests/")) for p, t in files.items()}
    u = Understanding(root="/repo", files=fmeta, functions=functions, facts=list(facts), edges=el)
    return u, snap


def page(key="architecture", files=(), doc_type="core", scope=None):
    return types.SimpleNamespace(key=key, files=list(files), facts=[], doc_type=doc_type, scope=scope)


def acc():
    return {"meta": 0, "identifiers": 0, "edges": 0}


# ---- Item 1: caller count and way-claims --------------------------------------------------------------------

GOALS = "\n".join([
    "class GoalConflict(Exception):",                                      # 1
    "    def __init__(self, code, message):",                              # 2
    "        super().__init__(message)",                                    # 3
    "",                                                                     # 4
    "class GoalService:",                                                   # 5
    "    def __init__(self, session):",                                     # 6
    "        self.session = session",                                       # 7
    "",                                                                     # 8
    "    async def get_goal(self, goal_id):",                               # 9
    "        return goal_id",                                               # 10
])
GOALS_P = "modules/goals/public.py"


def _goals_u(extra_files=None, extra_edges=()):
    files = {GOALS_P: GOALS}
    files.update(extra_files or {})
    return fx(files, fns=[(GOALS_P, "GoalConflict.__init__", 2, 3), (GOALS_P, "GoalService.__init__", 6, 7),
                          (GOALS_P, "GoalService.get_goal", 9, 10)],
              edges=[("GoalConflict.__init__", "GoalService.__init__"), *extra_edges])


def test_1a_super_init_is_not_a_caller_of_the_class_init():
    u, snap = _goals_u()
    fids = pc._group(u, "GoalService")
    assert pc.has_callers(u, snap, fids, "GoalService") is False


def test_1a_call_from_another_file_is_a_caller():
    u, snap = _goals_u({"api/routes.py": "def list_goals():\n    return GoalService\n"},
                       extra_edges=())
    u.edges.append(Edge(src="api/routes.py::list_goals", dst=f"{GOALS_P}::GoalService.get_goal", line=2,
                        kind="call", conf="exact"))
    u.functions["api/routes.py::list_goals"] = Function(id="api/routes.py::list_goals", name="list_goals",
                                                        qualified="list_goals", path="api/routes.py", start=1, end=2)
    assert pc.has_callers(u, snap, pc._group(u, "GoalService"), "GoalService") is True


def test_1a_value_use_in_another_file_is_a_caller():
    u, snap = _goals_u({"api/registry.py": "REGISTRY = {'goals': GoalService}\n"})
    assert pc.has_callers(u, snap, pc._group(u, "GoalService"), "GoalService") is True


def test_1a_use_inside_its_own_methods_is_not_a_caller():
    text = GOALS.replace("        return goal_id", "        return GoalService")
    u, snap = fx({GOALS_P: text}, fns=[(GOALS_P, "GoalConflict.__init__", 2, 3), (GOALS_P, "GoalService.__init__", 6, 7),
                                        (GOALS_P, "GoalService.get_goal", 9, 10)])
    assert pc.has_callers(u, snap, pc._group(u, "GoalService"), "GoalService") is False


def test_1a_module_level_use_in_the_same_file_is_a_caller():
    text = GOALS + "\nDEFAULT_SERVICE = GoalService\n"
    u, snap = fx({GOALS_P: text}, fns=[(GOALS_P, "GoalService.get_goal", 9, 10)])
    assert pc.has_callers(u, snap, pc._group(u, "GoalService"), "GoalService") is True


WAY_TEXT = "Reads go through the `GoalService` facade over an async SQLAlchemy session.\n"


def test_1b_facade_with_no_caller_is_named_as_the_way_and_is_removed():
    u, snap = _goals_u()
    out, n = pc.check_way_claims(WAY_TEXT, u, snap)
    assert n == 1 and out.strip() == ""


def test_1b_facade_with_a_caller_elsewhere_is_kept():
    u, snap = _goals_u({"api/routes.py": "def list_goals():\n    return GoalService\n"})
    u.edges.append(Edge(src="api/routes.py::list_goals", dst=f"{GOALS_P}::GoalService.get_goal", line=2,
                        kind="call", conf="exact"))
    u.functions["api/routes.py::list_goals"] = Function(id="api/routes.py::list_goals", name="list_goals",
                                                        qualified="list_goals", path="api/routes.py", start=1, end=2)
    out, n = pc.check_way_claims(WAY_TEXT, u, snap)
    assert out == WAY_TEXT and n == 0


PWD_ROUTE = "\n".join([
    "@router.post('/password')",                                            # 1
    "async def change_password(payload):",                                  # 2
    "    return verify_password(payload)",                                  # 3
])
PWD_P = "core/auth/routes.py"


def _pwd_u(extra=None):
    files = {PWD_P: PWD_ROUTE}
    files.update(extra or {})
    return fx(files, fns=[(PWD_P, "change_password", 2, 3)])


def test_1b_uses_of_an_uncalled_plain_function_is_removed():
    # Y10-1e: the same function without its route decorator has no caller and no framework entry point
    text = "\n".join(PWD_ROUTE.splitlines()[1:])
    u, snap = fx({PWD_P: text}, fns=[(PWD_P, "change_password", 1, 2)])
    md = "Account preferences and password changes use `change_password`.\n"
    out, n = pc.check_way_claims(md, u, snap)
    assert n == 1 and out.strip() == ""


def test_1b_uses_of_an_uncalled_decorated_handler_is_kept():
    # Y10-1e: a route handler is reached by its framework; the "uses" claim is kept (the W case is reported)
    u, snap = _pwd_u()
    md = "Account preferences and password changes use `change_password`.\n"
    out, n = pc.check_way_claims(md, u, snap)
    assert out == md and n == 0


def test_1b_uses_of_a_handler_called_from_another_file_is_kept():
    u, snap = _pwd_u({"core/auth/service.py": "def run():\n    return change_password({})\n"})
    u.functions["core/auth/service.py::run"] = Function(id="core/auth/service.py::run", name="run", qualified="run",
                                                        path="core/auth/service.py", start=1, end=2)
    u.edges.append(Edge(src="core/auth/service.py::run", dst=f"{PWD_P}::change_password", line=2, kind="call",
                        conf="exact"))
    md = "Account preferences and password changes use `change_password`.\n"
    out, n = pc.check_way_claims(md, u, snap)
    assert out == md and n == 0


def test_1b_handles_form_on_a_decorated_route_handler_is_kept():
    u, snap = _pwd_u()
    md = "`change_password` handles the password request.\n"
    out, n = pc.check_way_claims(md, u, snap)
    assert out == md and n == 0


def test_1b_handles_form_on_an_uncalled_plain_function_is_removed():
    text = "def sweep_jobs(now):\n    return now\n"
    u, snap = fx({"ops/jobs.py": text}, fns=[("ops/jobs.py", "sweep_jobs", 1, 2)])
    md = "`sweep_jobs` handles the nightly cleanup.\n"
    out, n = pc.check_way_claims(md, u, snap)
    assert n == 1 and out.strip() == ""


def test_1b_sentence_naming_a_callee_through_its_caller_is_kept_when_the_callee_has_a_caller():
    text = "def a():\n    return b()\n\ndef b():\n    return 1\n"
    u, snap = fx({"ops/x.py": text}, fns=[("ops/x.py", "a", 1, 2), ("ops/x.py", "b", 4, 5)], edges=[("a", "b")])
    md = "The request runs through `b` before it returns.\n"
    out, n = pc.check_way_claims(md, u, snap)
    assert out == md and n == 0


def test_1c_callee_names_do_not_count_the_own_def_line():
    text = "async def change_password(payload):\n    return verify_password(payload)\n"
    u, snap = fx({"core/auth/routes.py": text}, fns=[("core/auth/routes.py", "change_password", 1, 2)])
    assert pc._callee_names(u, snap, "core/auth/routes.py::change_password") == {"verify_password"}


# ---- Item 2: exclusivity with a path or dotted module anchor -----------------------------------------------

AUTH_PUBLIC = "from core.auth.models import AuthSession\n\ndef get_session():\n    return AuthSession\n"


def _mod_u(importer_text=None, importer="modules/tasks/worker.py"):
    files = {"core/auth/public.py": "def public():\n    return 1\n",
             "core/auth/models.py": "class AuthSession:\n    pass\n"}
    if importer_text is not None:
        files[importer] = importer_text
    return fx(files)


PRIVATE_PATH = ("Session storage is private to `core/auth`, so other code reaches it only through the package's "
                "public interface.\n")


def test_2_path_module_private_claim_is_removed_when_outside_code_imports_an_internal_module():
    u, snap = _mod_u("from core.auth.models import AuthSession\n\ndef run():\n    return AuthSession\n")
    out, n = pc.check_exclusive(PRIVATE_PATH, u, snap)
    assert n == 1 and out.strip() == ""


def test_2_dotted_module_private_claim_is_removed_when_outside_code_imports_an_internal_module():
    u, snap = _mod_u("from core.auth.models import AuthSession\n\ndef run():\n    return AuthSession\n")
    md = "Session storage is private to `core.auth`, so other code reaches it only through the public interface.\n"
    out, n = pc.check_exclusive(md, u, snap)
    assert n == 1 and out.strip() == ""


def test_2_private_claim_is_kept_when_outside_code_imports_only_the_public_module():
    u, snap = _mod_u("from core.auth.public import get_session\n\ndef run():\n    return get_session()\n")
    out, n = pc.check_exclusive(PRIVATE_PATH, u, snap)
    assert out == PRIVATE_PATH and n == 0


def test_2_private_claim_is_kept_when_the_contradicting_file_is_not_indexed():
    u, snap = _mod_u(None)
    out, n = pc.check_exclusive(PRIVATE_PATH, u, snap)
    assert out == PRIVATE_PATH and n == 0


def test_2_import_from_inside_the_module_is_not_a_contradiction():
    u, snap = _mod_u("from core.auth.models import AuthSession\n", importer="core/auth/deletion.py")
    out, n = pc.check_exclusive(PRIVATE_PATH, u, snap)
    assert out == PRIVATE_PATH and n == 0


# ---- Item 3: endpoint counts on component pages (drop only) ------------------------------------------------

ACCOUNT_CODE = "\n".join([
    "export function Account() {",
    "  apiRequest<A>('/api/v1/auth/password', { method: 'POST' });",
    "  apiRequest<B>('/api/v1/auth/google/status');",
    "  apiRequestRaw('/api/v1/auth/account/deletion-status', { signal });",
    "  fetch('/api/v1/settings/preferences', { method: 'PUT' });",
    "  apiRequest<C>('/api/v1/auth/password', { method: 'POST' });",
    "}",
])
ACCOUNT_P = "apps/web/src/modules/account/panel.tsx"


def _account_u():
    files = {ACCOUNT_P: ACCOUNT_CODE,
             "apps/web/src/modules/account/panel.test.tsx": "apiRequest('/api/v1/tests/only');\n",
             "apps/web/src/modules/goals/other.tsx": "apiRequest('/api/v1/goals/one');\n"}
    comps = {ACCOUNT_P: "account", "apps/web/src/modules/account/panel.test.tsx": "account",
             "apps/web/src/modules/goals/other.tsx": "goals"}
    u, snap = fx(files, comps=comps)
    for p in files:
        u.files[p].component = comps[p]
    u.files["apps/web/src/modules/account/panel.test.tsx"].is_test = True
    snap["apps/web/src/modules/account/panel.test.tsx"].is_test = True
    return u, snap


COMP = dict(doc_type="component", scope="account")


def test_3_component_page_with_fewer_stated_endpoints_than_client_urls_drops_the_sentence():
    u, snap = _account_u()
    md = "The component calls two backend HTTP endpoints under `/api/v1`.\n"
    out, n = pc.check_endpoint_counts(md, page(files=[ACCOUNT_P], **COMP), u, snap)
    assert n == 1 and out.strip() == ""


def test_3_stated_number_at_or_above_the_count_is_kept():
    u, snap = _account_u()
    md = "The component calls five backend HTTP endpoints under `/api/v1`.\n"
    out, n = pc.check_endpoint_counts(md, page(files=[ACCOUNT_P], **COMP), u, snap)
    assert out == md and n == 0


def test_3_api_calls_noun_counts_too():
    u, snap = _account_u()
    md = "The module makes 2 API calls to the server.\n"
    out, n = pc.check_endpoint_counts(md, page(files=[ACCOUNT_P], **COMP), u, snap)
    assert n == 1 and out.strip() == ""


def test_3_key_flows_three_endpoints_is_not_a_component_page():
    u, snap = _account_u()
    md = "The page lists three endpoints for the flow.\n"
    out, n = pc.check_endpoint_counts(md, page(key="key_flows", files=[ACCOUNT_P], doc_type="core", scope=None),
                                      u, snap)
    assert out == md and n == 0


def test_3_core_auth_four_tables_is_not_endpoints():
    u, snap = _account_u()
    md = "The component stores four tables for the account.\n"
    out, n = pc.check_endpoint_counts(md, page(files=[ACCOUNT_P], **COMP), u, snap)
    assert out == md and n == 0


def test_3_counts_only_the_component_own_non_test_files():
    u, snap = _account_u()
    md = "The component calls three backend HTTP endpoints under `/api/v1`.\n"
    # 4 distinct URLs in the account files (tests and goals excluded): 3 is below it, so it goes
    out, n = pc.check_endpoint_counts(md, page(files=[ACCOUNT_P], **COMP), u, snap)
    assert n == 1


# ---- Item 4: "not stored" claims against the model columns -------------------------------------------------

GOAL_ENTITY = Fact(kind="data.entity", key="Goal", path="modules/goals/models.py", start=1, end=9,
                   attrs={"fields": [{"name": "id"}, {"name": "progress"}, {"name": "manual_progress"}]})


def _stored_u():
    u, snap = fx({"modules/goals/models.py": "class Goal:\n    progress = 0\n"}, facts=[GOAL_ENTITY])
    return u, snap


def test_4_not_stored_claim_about_a_model_column_is_removed():
    u, _ = _stored_u()
    md = "Goal progress is computed from milestones, not stored as a manual value.\n"
    out, n = pc.check_stored_claims(md, u)
    assert n == 1 and out.strip() == ""


def test_4_computed_on_the_fly_claim_about_a_column_is_removed():
    u, _ = _stored_u()
    md = "The goal progress is computed on the fly from the milestones.\n"
    out, n = pc.check_stored_claims(md, u)
    assert n == 1 and out.strip() == ""


def test_4_not_stored_claim_about_a_field_without_a_column_is_kept():
    u, _ = _stored_u()
    md = "Session cookie is not stored in the database.\n"
    out, n = pc.check_stored_claims(md, u)
    assert out == md and n == 0


def test_4_not_stored_claim_about_an_unknown_model_is_kept():
    u, _ = _stored_u()
    md = "Ticket progress is computed from milestones, not stored as a value.\n"
    out, n = pc.check_stored_claims(md, u)
    assert out == md and n == 0


# ---- Item 5: dangling openers after a removal --------------------------------------------------------------

def test_5_opener_after_a_meta_removal_is_removed():
    md = "The provided context has no build files. Its layout is shown below.\n"
    out = va._clean(md, page(), fx({"a.py": "x = 1\n"})[1], set(), set(), None, acc())
    assert "Its layout" not in out


def test_5_opener_after_a_kept_sentence_is_kept():
    md = "The layout has three areas. Its first area holds the routes.\n"
    log = []
    out, n = pc.strip_meta(md, log)
    assert out == md and n == 0


def test_5_also_after_a_removed_sentence_is_removed_on_the_claim_path():
    u, snap = _mod_u("from core.auth.models import AuthSession\n\ndef run():\n    return AuthSession\n")
    md = PRIVATE_PATH.strip() + " Also the tasks module reads it.\n"
    out, n = pc.check_exclusive(md, u, snap)
    assert "Also" not in out


def test_5_therefore_after_a_duplicate_removal_is_removed():
    md = ("The web frontend reaches the backend only over HTTP for every single request.\n\n"
          "## Purpose and Scope\n\n"
          "The web frontend reaches the backend only over HTTP for every single request. Therefore the tests pass.\n")
    out, n = pc.drop_duplicate_sentences(md)
    assert "Therefore" not in out and n == 2


def test_5_thus_after_a_kept_sentence_is_kept():
    md = "The table has four rows. Thus the page is short.\n"
    out, n = pc.strip_meta(md)
    assert out == md and n == 0


# ---- Item 6: Sources-line hygiene --------------------------------------------------------------------------

def test_6a_sources_line_ending_with_a_bare_citation_gets_its_link():
    md = "Body text here.\n\nSources: [core/auth/routes.py:1-2](), [core/auth/routes.py:1260-1260]\n"
    out = pc.strip_sources_prose(md)[0]
    assert out.endswith("[core/auth/routes.py:1260-1260]()\n")


def test_6a_sources_line_with_only_bare_citations_gets_its_links():
    out = pc.strip_sources_prose("Sources: [a/b.py:5-6]\n")[0]
    assert out == "Sources: [a/b.py:5-6]()\n"


def test_6b_two_identical_sources_lines_in_a_row_become_one():
    md = "Para.\n\nSources: [a/b.py:1-2]()\n\nSources: [a/b.py:1-2]()\n"
    out, n = pc.merge_sources(md)
    assert out == "Para.\n\nSources: [a/b.py:1-2]()\n" and n == 1


def test_6c_stacked_sources_lines_merge_with_unique_citations_in_order():
    md = ("- one\n- two\n\nSources: [a/b.py:1-2](), [c/d.py:3-4]()\n\n"
          "Sources: [c/d.py:3-4](), [e/f.py:5-6]()\n")
    out, n = pc.merge_sources(md)
    assert out.endswith("Sources: [a/b.py:1-2](), [c/d.py:3-4](), [e/f.py:5-6]()\n")
    assert out.count("Sources:") == 1 and n == 1


def test_6_sources_line_after_prose_is_not_merged():
    md = "Para one.\n\nSources: [a/b.py:1-2]()\n\nPara two.\n\nSources: [a/b.py:1-2]()\n"
    out, n = pc.merge_sources(md)
    assert out == md and n == 0


# ---- Item 7: six surviving meta clauses -------------------------------------------------------------------

META_SURVIVORS = [
    "The summary lists no separate key symbols for this file.",
    "The file does not show how the view model is created.",
    "The context records no other dependencies for this part.",
    "The material names no database or external service explicitly.",
    "The summaries available for this component do not name any function symbols.",
    "The routes are listed in these references below.",
]


def test_7_each_surviving_meta_clause_is_removed():
    for s in META_SURVIVORS:
        out, _ = pc.strip_meta(s + "\n")
        assert out.strip() == "", s


def test_7_true_sentence_with_file_as_a_noun_is_kept():
    md = "The file format is JSON, and the list of routes is in the table.\n"
    out, n = pc.strip_meta(md)
    assert out == md and n == 0


# ---- Item 8: near-duplicate sentences (0.8 with the same code spans) -------------------------------------

ARCH_A = ("Session storage is private to `core/auth`, so other code reaches it only through the package's "
          "public interface.")
ARCH_B = "Session storage is private to `core/auth`, and other code reaches it only through the public interface."


def test_8_point_eight_overlap_with_same_code_spans_drops_the_later_copy():
    md = f"{ARCH_A}\n\nOther text.\n\n{ARCH_B}\n"
    out, n = pc.drop_duplicate_sentences(md)
    assert n == 1 and ARCH_A in out and ARCH_B not in out


def test_8_point_eight_overlap_with_different_code_spans_is_kept():
    b = ARCH_B.replace("`core/auth`", "`core/session`")
    md = f"{ARCH_A}\n\n{b}\n"
    out, n = pc.drop_duplicate_sentences(md)
    assert n == 0 and out == md


def test_8_below_point_eight_is_kept():
    a = "The barrel file `apps/web/src/modules/goals/index.ts` is the single public entry point, so other modules can import these components and the module's public API from one place."
    b = "The barrel file `apps/web/src/modules/goals/index.ts` is the public entry point for the goals feature."
    md = f"{a}\n\n{b}\n"
    out, n = pc.drop_duplicate_sentences(md)
    assert n == 0 and out == md


def test_8_five_word_exact_repeat_is_dropped():
    md = "Mutating calls add CSRF headers.\n\nMutating calls add CSRF headers.\n"
    out, n = pc.drop_duplicate_sentences(md)
    assert n == 1 and out.count("Mutating calls add CSRF headers.") == 1


# ---- Item 1d (verb families): a non-subject code span that the subject's body names keeps the verb claim ------

VERB_TEXT = "\n".join([
    "def read_status(resp):",                                  # 1
    "    if not resp.ok:",                                     # 2
    "        raise ValueError('bad')",                         # 3
    "    return load()",                                       # 4
])


def _verb_u():
    return fx({"app/status.py": VERB_TEXT}, fns=[("app/status.py", "read_status", 1, 4)])


def test_1d_checks_with_an_object_the_body_names_is_kept():
    # the body tests `resp.ok`, so "checks `resp.ok`" is true even with no callee named `check...`
    u, snap = _verb_u()
    md = "`read_status` checks `resp.ok` before it returns.\n"
    out, n = pc.check_verb_families(md, u, snap)
    assert out == md and n == 0


def test_1d_validates_with_an_object_the_body_never_names_is_removed():
    u, snap = _verb_u()
    md = "`read_status` validates `tokens` before it returns.\n"
    out, n = pc.check_verb_families(md, u, snap)
    assert n == 1 and out.strip() == ""


# ---- Log names (audit classes): a merged Sources line is "sources-merge"; an opener chained after a dropped
# duplicate is "dangling", a true duplicate is "duplicate" ---------------------------------------------------------

def test_log_merged_sources_line_is_named_sources_merge():
    log = []
    out, n = pc.merge_sources("Para.\n\nSources: [a/b.py:1-2]()\n\nSources: [a/b.py:1-2]()\n", log)
    assert n == 1 and [e["check"] for e in log] == ["sources-merge"]


def test_log_opener_chained_after_a_duplicate_is_named_dangling():
    md = ("The web frontend reaches the backend only over HTTP for every single request.\n"
          "\n## Purpose and Scope\n"
          "The web frontend reaches the backend only over HTTP for every single request. Therefore the tests pass.\n")
    log = []
    out, n = pc.drop_duplicate_sentences(md, log)
    assert n == 2 and sorted(e["check"] for e in log) == ["dangling", "duplicate"]
    assert [e["check"] for e in log if e["text"].startswith("Therefore")] == ["dangling"]

# ---- Y10b-1: "no reference" rules fire only on a whole-repository run (D-41) -----------------------------------

def test_y10b_1_partial_run_keeps_the_way_sentence_when_the_caller_is_outside_the_snapshot():
    u, snap = _goals_u()
    out, n = pc.check_way_claims(WAY_TEXT, u, snap, whole_repo=False)
    assert out == WAY_TEXT and n == 0


def test_y10b_1_partial_run_keeps_the_way_sentence_through_the_page_clean_step():
    u, snap = _goals_u()
    out = va._clean(WAY_TEXT, page(), snap, set(), set(), u, acc(), whole_repo=False)
    assert "Reads go through the `GoalService` facade" in out


def test_y10b_1_whole_run_with_no_caller_still_removes_the_way_sentence():
    u, snap = _goals_u()
    out = va._clean(WAY_TEXT, page(), snap, set(), set(), u, acc(), whole_repo=True)
    assert "GoalService" not in out


def test_y10b_1_partial_run_unused_path_claim_is_kept():
    u, snap = _goals_u()
    md = "`GoalService` performs all goal reads and writes.\n"
    out, n = pc.check_unused_paths(md, u, snap, whole_repo=False)
    assert out == md and n == 0


def test_y10b_1_partial_run_gives_no_no_callers_hint():
    u, snap = _goals_u()
    f = Fact(kind="data.effect", key="Goal:read:get", attrs={"entity": "Goal", "op": "read"},
             path=GOALS_P, start=9, end=10, fn=f"{GOALS_P}::GoalService.get_goal")
    u.facts.append(f)
    assert "no callers found; do not describe as a used path" in ctxmod._hints(f, u, snap, {})
    hints = ctxmod._hints(f, u, snap, {}, whole_repo=False)
    assert "no callers found; do not describe as a used path" not in hints


def test_y10b_1_partial_run_gives_no_used_only_by_tests_hint():
    # a function whose only caller is in a test file; no code outside the snapshot is assumed
    snap_files = {"modules/goals/public.py": "def _get(x):\n    return x\n",
                  "tests/unit/t.py": "from modules.goals.public import _get\ndef test_it():\n    _get(1)\n"}
    u, snap = fx(snap_files, [("modules/goals/public.py", "_get", 1, 2), ("tests/unit/t.py", "test_it", 2, 3)],
                 edges=[("test_it", "_get")])
    f = Fact(kind="rule.validation", key="x:required", attrs={}, path="modules/goals/public.py", start=1,
             end=1, fn="modules/goals/public.py::_get")
    u.facts.append(f)
    assert "used only by tests" in ctxmod._hints(f, u, snap, {})
    assert "used only by tests" not in ctxmod._hints(f, u, snap, {}, whole_repo=False)


def test_y10b_1_whole_run_flag_is_false_for_any_included_dir_or_file():
    assert eng.is_whole_repo(None) is True
    assert eng.is_whole_repo({}) is True
    assert eng.is_whole_repo({"excluded_dirs": ["vendor"], "included_dirs": None}) is True
    assert eng.is_whole_repo({"included_dirs": ["tasks", "goals"]}) is False
    assert eng.is_whole_repo({"included_files": ["a/b.py"]}) is False


# ---- Y10b-2: a Sources line orphaned by a meta removal keeps its citations -----------------------------------

ORPHAN_MERGE = ("## Overview\n\n"
                "Goal reads are handled by the web client.\nSources: [apps/web/a.ts:1-5]()\n\n"
                "The file does not show how the view model is created.\n"
                "Sources: [apps/web/b.ts:3-9](), [apps/web/a.ts:1-5]()\n")


def test_y10b_2_orphan_citations_merge_into_the_previous_paragraph_sources_line():
    out, _ = pc.strip_meta(ORPHAN_MERGE)
    assert "The file does not show" not in out
    assert "Sources: [apps/web/a.ts:1-5](), [apps/web/b.ts:3-9]()" in out
    assert out.count("Sources:") == 1


def test_y10b_2_orphan_citations_attach_as_the_previous_paragraph_sources_line():
    md = ("## Overview\n\n"
          "Goal reads are handled by the web client.\n\n"
          "The file does not show how the view model is created.\n"
          "Sources: [apps/web/b.ts:3-9]()\n")
    out, _ = pc.strip_meta(md)
    assert "Goal reads are handled by the web client.\nSources: [apps/web/b.ts:3-9]()" in out


def test_y10b_2_orphan_citations_are_dropped_with_no_previous_paragraph_in_the_section():
    md = ("## Overview\n\n"
          "The file does not show how the view model is created.\n"
          "Sources: [apps/web/b.ts:3-9]()\n")
    out, _ = pc.strip_meta(md)
    assert "The file does not show" not in out
    assert "b.ts" not in out
