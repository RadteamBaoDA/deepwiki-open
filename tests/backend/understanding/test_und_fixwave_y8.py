"""Fix wave Y8 (audit accuracy-audit-developer-slice7): one firing case and one must-not-fire case per rule.

Items: 1 raise claims and guard exits, 2 call-pair verb families, 3 exclusivity, 4 counts, 5 read conditions and
triggers, 6 single items (listed symbols, caller-less facade, value references, dangling pronoun), 7 presentation
(Sources lines, internal labels, context:none, meta phrases, orphan Sources, truncated_tails).
No model is called. Fixtures are small: one snapshot file per case, functions given by line range."""
import asyncio
import types

from api.services.wiki.understanding import context as ctxmod
from api.services.wiki.understanding import page_checks as pc
from api.services.wiki.understanding import validate as va
from api.services.wiki.understanding import writer as wr
from api.services.wiki.understanding.files import SourceFile
from api.services.wiki.understanding.llm import Run, Settings
from api.services.wiki.understanding.model import Edge, Fact, Function, Understanding


def fx(files, fns, facts=(), edges=()):
    """files: {path: text}; fns: [(path, name, start, end)]; edges: [(src_name, dst_name)] (call edges)."""
    snap = {p: SourceFile(path=p, text=t, lines=t.split("\n"), sha256="0", kind="code", component="c",
                          is_test=p.startswith("tests/")) for p, t in files.items()}
    functions = {}
    ids = {}
    for p, name, a, b in fns:
        fid = f"{p}::{name}"
        ids[name] = fid
        functions[fid] = Function(id=fid, name=name, qualified=name, path=p, start=a, end=b)
    el = [Edge(src=ids[s], dst=ids[d], line=1, kind="call", conf="exact") for s, d in edges]
    u = Understanding(root="/repo", functions=functions, facts=list(facts), edges=el)
    return u, snap


# ---- Item 1: raise claims -------------------------------------------------------------------------------

SVC = "\n".join([
    "def run_checked(owner):",                       # 1
    "    validate_fences(owner)",                    # 2
    "    return load_rows(owner)",                   # 3
    "",                                              # 4
    "def validate_fences(owner):",                   # 5
    "    if owner is None:",                         # 6
    "        raise ValueError('foreign owner')",     # 7
    "",                                              # 8
    "def list_rows(tz):",                            # 9
    "    try:",                                      # 10
    "        return load_rows(tz)",                  # 11
    "    except LookupError:",                       # 12
    "        raise ValueError('bad zone')",          # 13
    "",                                              # 14
    "def load_rows(x):",                             # 15
    "    return x",                                  # 16
    "",                                              # 17
    "def helper_missing(x):",                        # 18
    "    raise TaskMissing(x)",                      # 19
    "",                                              # 20
    "def caller_helper(x):",                         # 21
    "    return helper_missing(x)",                  # 22
    "",                                              # 23
    "def quiet(x):",                                 # 24
    "    return x",                                  # 25
])
SVC_P = "app/svc.py"
SVC_FNS = [(SVC_P, "run_checked", 1, 3), (SVC_P, "validate_fences", 5, 7), (SVC_P, "list_rows", 9, 13),
           (SVC_P, "load_rows", 15, 16), (SVC_P, "helper_missing", 18, 19), (SVC_P, "caller_helper", 21, 22),
           (SVC_P, "quiet", 24, 25)]


def _svc():
    return fx({SVC_P: SVC}, SVC_FNS, edges=[("run_checked", "validate_fences"), ("run_checked", "load_rows"),
                                            ("caller_helper", "helper_missing")])


def test_1a_raise_in_own_body_is_kept():
    u, snap = _svc()
    md = "`validate_fences` raises `ValueError` when the owner is missing.\n"
    out, n = pc.check_raise_claims(md, u, snap)
    assert out == md and n == 0


def test_1a_raise_in_except_clause_is_kept():
    # Y9-2: a raise inside an except clause counts as raising (Y8 removed this claim; Y9 overrules it)
    u, snap = _svc()
    md = "`list_rows` raises `LookupError` or `ValueError` for a bad zone.\n"
    out, n = pc.check_raise_claims(md, u, snap)
    assert out == md and n == 0


def test_1a_raise_reached_through_one_call_hop_is_kept():
    u, snap = _svc()
    md = "`caller_helper` raises `TaskMissing` when no row is left.\n"
    out, n = pc.check_raise_claims(md, u, snap)
    assert out == md and n == 0


def test_1a_raise_not_reached_is_removed():
    u, snap = _svc()
    md = "`quiet` raises `TaskMissing` for an empty input.\n"
    out, n = pc.check_raise_claims(md, u, snap)
    assert n == 1 and "TaskMissing" not in out


def test_1b_does_not_raise_with_raise_in_body_is_removed():
    u, snap = _svc()
    md = "`validate_fences` does not raise.\n"
    out, n = pc.check_raise_claims(md, u, snap)
    assert n == 1 and out.strip() == ""


def test_1b_never_fails_without_raise_in_body_is_kept():
    u, snap = _svc()
    md = "`quiet` never fails.\n"
    out, n = pc.check_raise_claims(md, u, snap)
    assert out == md and n == 0


def test_1c_return_guard_hint_says_no_error_and_writer_is_told():
    text = "\n".join(["def submit(ok):", "    if not ok:", "        return", "    return 1"])
    snap = {"app/g.py": SourceFile(path="app/g.py", text=text, lines=text.split("\n"), sha256="0", kind="code",
                                   component="c", is_test=False)}
    fn = "app/g.py::submit"
    u = Understanding(root="/r", functions={fn: Function(id=fn, name="submit", qualified="submit",
                                                         path="app/g.py", start=1, end=4)},
                      facts=[Fact(kind="rule.guard", key="submit:guard", attrs={"condition_text": "ok",
                                                                                "outcome": "return_error"},
                                  path="app/g.py", start=2, end=3, fn=fn)])
    hints = ctxmod._hints(u.facts[0], u, snap, {})
    assert "exit: return" in hints
    assert "returns without an error" in hints
    assert "must not be described as an error" in wr.SYSTEM_PAGE


def test_1c_raise_guard_has_no_return_hint():
    text = "\n".join(["def submit(ok):", "    if not ok:", "        raise ValueError('no')", "    return 1"])
    snap = {"app/g.py": SourceFile(path="app/g.py", text=text, lines=text.split("\n"), sha256="0", kind="code",
                                   component="c", is_test=False)}
    fn = "app/g.py::submit"
    u = Understanding(root="/r", functions={fn: Function(id=fn, name="submit", qualified="submit",
                                                         path="app/g.py", start=1, end=4)},
                      facts=[Fact(kind="rule.guard", key="submit:guard", attrs={"condition_text": "ok"},
                                  path="app/g.py", start=2, end=3, fn=fn)])
    hints = ctxmod._hints(u.facts[0], u, snap, {})
    assert "exit: raise" in hints
    assert "returns without an error" not in hints


# ---- Item 2: call pairs, verb families -------------------------------------------------------------------

CP = "\n".join([
    "def run_export(owner):",                        # 1
    "    return load_rows(owner)",                   # 2
    "",                                              # 3
    "def run_checked(owner):",                       # 4
    "    validate_fences(owner)",                    # 5
    "    return load_rows(owner)",                   # 6
    "",                                              # 7
    "def validate_fences(owner):",                   # 8
    "    return owner",                              # 9
    "",                                              # 10
    "def write_task(t):",                            # 11
    "    validate_refs(t)",                          # 12
    "    return t",                                  # 13
    "",                                              # 14
    "def write_task_reconciled(t):",                 # 15
    "    reconcile_links(t)",                        # 16
    "    return t",                                  # 17
    "",                                              # 18
    "def reconcile_links(t):",                       # 19
    "    return t",                                  # 20
    "",                                              # 21
    "def validate_refs(t):",                         # 22
    "    return t",                                  # 23
    "",                                              # 24
    "def quiet(t):",                                 # 25
    "    return t",                                  # 26
])
CP_P = "app/cp.py"
CP_FNS = [(CP_P, "run_export", 1, 2), (CP_P, "run_checked", 4, 6), (CP_P, "validate_fences", 8, 9),
          (CP_P, "write_task", 11, 13), (CP_P, "write_task_reconciled", 15, 17), (CP_P, "reconcile_links", 19, 20),
          (CP_P, "validate_refs", 22, 23), (CP_P, "quiet", 25, 26), (CP_P, "load_rows", 1, 1)]


def _cp():
    return fx({CP_P: CP}, CP_FNS, edges=[("run_checked", "validate_fences"), ("run_checked", "load_rows"),
                                         ("write_task", "validate_refs"),
                                         ("write_task_reconciled", "reconcile_links")])


def test_2a_through_object_without_call_edge_is_removed():
    u, snap = _cp()
    md = "`run_export` returns rows and checks fences through `validate_fences`.\n"
    out, n = pc.check_call_pairs(md, u, snap)
    assert n == 1 and out.strip() == ""


def test_2a_through_object_with_call_edge_is_kept():
    u, snap = _cp()
    md = "`run_checked` checks fences through `validate_fences`.\n"
    out, n = pc.check_call_pairs(md, u, snap)
    assert out == md and n == 0


def test_2b_reconciles_without_reconcile_callee_is_removed():
    u, snap = _cp()
    md = "`write_task` creates tasks and reconciles goal links.\n"
    out, n = pc.check_verb_families(md, u, snap)
    assert n == 1 and out.strip() == ""


def test_2b_reconciles_with_reconcile_callee_is_kept():
    u, snap = _cp()
    md = "`write_task_reconciled` reconciles goal links.\n"
    out, n = pc.check_verb_families(md, u, snap)
    assert out == md and n == 0


def test_2b_validates_object_in_a_function_with_no_callees_is_kept():
    # Y10-1c: `quiet` has no callee; its own def line used to count as one. A function with no callee keeps its claim.
    u, snap = _cp()
    md = "`quiet` validates fences before a page is returned.\n"
    out, n = pc.check_verb_families(md, u, snap)
    assert out == md and n == 0


def test_2b_validates_object_with_valid_callee_is_kept():
    u, snap = _cp()
    md = "`write_task` validates refs before saving.\n"
    out, n = pc.check_verb_families(md, u, snap)
    assert out == md and n == 0


def test_2b_no_code_span_subject_is_never_checked():
    u, snap = _cp()
    md = "The service reconciles goal links.\n"
    out, n = pc.check_verb_families(md, u, snap)
    assert out == md and n == 0


# ---- Item 3: exclusivity --------------------------------------------------------------------------------

EX_PUB = "app/auth/public.py"
EX_ROUTES = "app/auth/routes.py"
EX_TEXT = "\n".join(["class AuthSession:", "    pass", "def open_session(s):", "    s.add(AuthSession())"])


def _ex(facts):
    snap = {p: SourceFile(path=p, text=EX_TEXT, lines=EX_TEXT.split("\n"), sha256="0", kind="code",
                          component="auth", is_test=False) for p in (EX_PUB, EX_ROUTES)}
    return Understanding(root="/r", facts=facts), snap


def _effect(path, op, entity="AuthSession"):
    return Fact(kind="data.effect", key=f"{entity}:{op}:{path}", attrs={"entity": entity, "op": op, "via": "add"},
                path=path, start=4, end=4)


def test_3_only_place_with_write_outside_file_is_removed():
    u, snap = _ex([_effect(EX_PUB, "create"), _effect(EX_ROUTES, "create")])
    md = "`app/auth/public.py` is the only place that reads or writes sign-in sessions.\n"
    out, n = pc.check_exclusive(md, u, snap)
    assert n == 1 and out.strip() == ""


def test_3_only_place_with_all_facts_inside_file_is_kept():
    u, snap = _ex([_effect(EX_PUB, "create"), _effect(EX_PUB, "read")])
    md = "`app/auth/public.py` is the only place that reads or writes sign-in sessions.\n"
    out, n = pc.check_exclusive(md, u, snap)
    assert out == md and n == 0


# Y9-1: the Y8 count tests (item 4) are removed: counts are never rewritten or removed by code


# ---- Item 5: read conditions and triggers ---------------------------------------------------------------

READ_TEXT = "\n".join([
    "def auth_session(req):",                        # 1
    "    if req.csrf_ok:",                           # 2
    "        row = session.scalar(AuthSession)",     # 3
    "    return row",                                # 4
    "def plain(req):",                               # 5
    "    row = session.scalar(AuthSession)",         # 6
    "    return row",                                # 7
])
READ_SNAP = {"app/r.py": SourceFile(path="app/r.py", text=READ_TEXT, lines=READ_TEXT.split("\n"), sha256="0",
                                    kind="code", component="c", is_test=False)}


def _read_fx():
    fns = {"app/r.py::auth_session": Function(id="app/r.py::auth_session", name="auth_session",
                                              qualified="auth_session", path="app/r.py", start=1, end=4),
           "app/r.py::plain": Function(id="app/r.py::plain", name="plain", qualified="plain", path="app/r.py",
                                       start=5, end=7)}
    facts = [Fact(kind="data.effect", key="AuthSession:read:scalar", attrs={"entity": "AuthSession", "op": "read"},
                  path="app/r.py", start=3, end=3, fn="app/r.py::auth_session"),
             Fact(kind="data.effect", key="AuthSession:read:plain", attrs={"entity": "AuthSession", "op": "read"},
                  path="app/r.py", start=6, end=6, fn="app/r.py::plain")]
    return Understanding(root="/r", functions=fns, facts=facts)


def test_5_read_fact_under_if_gets_only_when_hint():
    u = _read_fx()
    hints = ctxmod._hints(u.facts[0], u, READ_SNAP, {})
    assert "only when req.csrf_ok" in hints


def test_5_read_fact_without_if_gets_no_condition_hint():
    u = _read_fx()
    hints = ctxmod._hints(u.facts[1], u, READ_SNAP, {})
    assert not any(h.startswith("only when") for h in hints)


def test_5_on_each_request_with_conditional_handler_is_removed():
    u = _read_fx()
    md = "On each request, `auth_session` reads the `AuthSession` row.\n"
    out, n = pc.check_triggers(md, u, READ_SNAP)
    assert n == 1 and out.strip() == ""


def test_5_on_each_request_with_unconditional_handler_is_kept():
    u = _read_fx()
    md = "On each request, `plain` reads the `AuthSession` row.\n"
    out, n = pc.check_triggers(md, u, READ_SNAP)
    assert out == md and n == 0


# ---- Item 6: single items -------------------------------------------------------------------------------

LIST_TEXT = "def keep_me():\n    keep_two()\n    return 1\n"
LIST_SNAP = {"core/a.py": SourceFile(path="core/a.py", text=LIST_TEXT, lines=LIST_TEXT.split("\n"), sha256="0",
                                     kind="code", component="c", is_test=False)}


def test_6a_listed_symbols_not_in_the_cited_file_are_dropped():
    u = Understanding(root="/r")
    md = "`core/a.py` has `keep_me`, `drop_me`, and `keep_two`.\n"
    out, n = pc.check_listed_symbols(md, u, LIST_SNAP)
    assert out == "`core/a.py` has `keep_me`, and `keep_two`.\n" and n == 1


def test_6a_list_with_only_present_symbols_is_kept():
    u = Understanding(root="/r")
    md = "`core/a.py` has `keep_me` and `keep_two`.\n"
    out, n = pc.check_listed_symbols(md, u, LIST_SNAP)
    assert out == md and n == 0


def _facade_fx(caller):
    text = "class GoalService:\n    def list_all(self):\n        return 1\n"
    files = {"modules/goals/public.py": text}
    if caller:
        files["modules/goals/routes.py"] = "from modules.goals.public import GoalService\nsvc = GoalService()\n"
    return fx(files, [("modules/goals/public.py", "GoalService.list_all", 2, 3)])


def test_6b_caller_less_facade_described_as_path_is_removed():
    u, snap = _facade_fx(caller=False)
    md = "`GoalService` performs all goal reads and writes.\n"
    out, n = pc.check_unused_paths(md, u, snap)
    assert n == 1 and out.strip() == ""


def test_6b_facade_with_a_caller_outside_its_file_is_kept():
    u, snap = _facade_fx(caller=True)
    md = "`GoalService` performs all goal reads and writes.\n"
    out, n = pc.check_unused_paths(md, u, snap)
    assert out == md and n == 0


def test_6b_hint_for_caller_less_method():
    u, snap = _facade_fx(caller=False)
    f = Fact(kind="data.effect", key="Goal:read:list", attrs={"entity": "Goal", "op": "read"},
             path="modules/goals/public.py", start=3, end=3, fn="modules/goals/public.py::GoalService.list_all")
    u.facts.append(f)
    hints = ctxmod._hints(f, u, snap, {})
    assert "no callers found; do not describe as a used path" in hints


def _get_fx(referenced):
    pub = "def _get(x):\n    return x\n"
    tools = '{"goals.get": _get}\n'
    test = "from modules.goals.public import _get\ndef test_it():\n    _get(1)\n"
    files = {"modules/goals/public.py": pub, "tests/unit/t.py": test}
    if referenced:
        files["modules/goals/tools.py"] = tools
    fns = [("modules/goals/public.py", "_get", 1, 2), ("tests/unit/t.py", "test_it", 2, 3)]
    return fx(files, fns, edges=[("test_it", "_get")])


def test_6c_registered_handler_is_not_test_only():
    u, snap = _get_fx(referenced=True)
    f = Fact(kind="ui.action", key="goals.get", attrs={"handler": "_get"}, path="modules/goals/tools.py",
             start=1, end=1, fn="modules/goals/public.py::_get")
    u.facts.append(f)
    hints = ctxmod._hints(f, u, snap, {})
    assert "used only by tests" not in hints


def test_6c_test_only_function_keeps_the_hint():
    u, snap = _get_fx(referenced=False)
    f = Fact(kind="rule.validation", key="x:required", attrs={}, path="modules/goals/public.py", start=1,
             end=1, fn="modules/goals/public.py::_get")
    u.facts.append(f)
    hints = ctxmod._hints(f, u, snap, {})
    assert "used only by tests" in hints


def test_6d_sentence_after_a_removed_one_that_starts_with_it_is_removed():
    md = ("The provided context does not include build material. It has no build scripts or CI.\n")
    out, n = pc.strip_meta(md)
    assert "It has" not in out
    assert n >= 1


def test_6d_pronoun_after_a_kept_sentence_is_kept():
    md = "The service stores sessions in `AuthSession`. It has no build scripts.\n"
    out, _ = pc.strip_meta(md)
    assert out == md


# ---- Item 7: presentation -------------------------------------------------------------------------------

def test_7a_prose_in_a_sources_line_is_stripped():
    md = "Sources: [a/b.py:1-2](), [c/d.py:3-4]() is not a valid label, so this is grounded.\n"
    out, _ = pc.strip_sources_prose(md)
    assert out == "Sources: [a/b.py:1-2](), [c/d.py:3-4]()\n"


def test_7a_sources_line_with_only_citations_is_kept():
    md = "Sources: [a/b.py:1-2]()\n"
    out, _ = pc.strip_sources_prose(md)
    assert out == md


def test_7a_sources_line_moves_to_the_paragraph_that_names_its_function():
    text = "def g_one(x):\n    return x\n"
    snap = {"app/g.py": SourceFile(path="app/g.py", text=text, lines=text.split("\n"), sha256="0", kind="code",
                                   component="c", is_test=False)}
    u = Understanding(root="/r", functions={"app/g.py::g_one": Function(id="app/g.py::g_one", name="g_one",
                                                                       qualified="g_one", path="app/g.py",
                                                                       start=1, end=2)})
    md = ("Intro paragraph about the page.\n\n"
          "Sources: [app/g.py:1-2]()\n\n"
          "The function `g_one` returns its input.\n")
    out, n = pc.realign_sources(md, u)
    assert out == ("Intro paragraph about the page.\n\n"
                   "The function `g_one` returns its input.\n\n"
                   "Sources: [app/g.py:1-2]()\n")
    assert n == 1


def test_7a_sources_line_already_after_its_paragraph_is_not_moved():
    text = "def g_one(x):\n    return x\n"
    snap = {"app/g.py": SourceFile(path="app/g.py", text=text, lines=text.split("\n"), sha256="0", kind="code",
                                   component="c", is_test=False)}
    u = Understanding(root="/r", functions={"app/g.py::g_one": Function(id="app/g.py::g_one", name="g_one",
                                                                       qualified="g_one", path="app/g.py",
                                                                       start=1, end=2)})
    md = ("The function `g_one` returns its input.\n\n"
          "Sources: [app/g.py:1-2]()\n\n"
          "Intro paragraph about the page.\n")
    out, n = pc.realign_sources(md, u)
    assert out == md and n == 0


def test_7b_internal_label_is_stripped():
    out, _ = pc.strip_internal_labels("Lists are shown in table:http_endpoints below the summary.\n")
    assert out == "Lists are shown below the summary.\n"


def test_7b_sentence_the_label_leaves_dangling_goes_whole():
    out, _ = pc.strip_internal_labels("The routes are in table:http_endpoints.\n")
    assert out.strip() == ""


def test_7b_text_without_a_label_is_unchanged():
    md = "The table below lists routes.\n"
    out, _ = pc.strip_internal_labels(md)
    assert out == md


def test_7c_context_none_citation_line_is_removed():
    md = "A paragraph.\n\nSources: [context:none]()\n"
    out, _ = pc.strip_internal_labels(md)
    assert "context:none" not in out and "Sources" not in out


def test_7d_available_material_sentence_is_removed():
    out, n = pc.strip_meta("The available material does not include build commands.\n")
    assert out.strip() == "" and n == 1


def test_7d_snippet_and_sources_phrases_are_removed():
    out, n = pc.strip_meta("The snippet does not show the logic.\n\nThe sources do not show the comparison.\n")
    assert out.strip() == "" and n == 2


def test_7d_ordinary_sentence_is_kept():
    md = "The worker shows progress in `worker.py`.\n"
    out, n = pc.strip_meta(md)
    assert out == md and n == 0


def test_7e_orphan_sources_after_removed_paragraph_is_removed():
    md = "The context does not list the one-line file.\n\nSources: [core/__init__.py:1-1]()\n\nNext paragraph.\n"
    out, _ = pc.strip_meta(md)
    assert "Sources" not in out and "Next paragraph." in out


def test_7e_sources_after_kept_paragraph_is_kept():
    md = "Kept paragraph about `x`.\n\nSources: [core/x.py:1-1]()\n"
    out, _ = pc.strip_meta(md)
    assert out == md


def test_7f_truncated_tail_is_recorded_with_its_page():
    class Fake:
        model_id = "fake"

        async def __call__(self, prompt, *, step, temperature, max_tokens):
            return ""

    from api.services.wiki.understanding import llm as llmmod
    run = Run.create(Fake(), Settings())
    llmmod.PAGE.set("overview")   # the engine sets the page per task; finish_answer reads it
    asyncio.run(wr.finish_answer(run, "sys", "Intro sentence.\n\nA cut off tail without end", "x", 1))
    assert run.tails == [{"page": "overview", "text": "A cut off tail without end"}]


def test_validate_clean_wires_the_new_checks():
    u, snap = _svc()
    page = types.SimpleNamespace(key="architecture", files=[SVC_P], facts=[])
    md = "`validate_fences` does not raise.\n\nSentence that stays about `quiet`.\n"
    out = va._clean(md, page, snap, set(), set(), u, None)
    assert "does not raise" not in out
    assert "Sentence that stays" in out


# ---- Y8b-1: verb families check the body and the object's head noun ------------------------------------

AUTH = "\n".join([
    "def erase_guard(scope):",                       # 1
    "    if scope.owner_id is None:",                # 2
    "        raise PermissionError('denied')",       # 3
    "    return scope",                              # 4
])
AUTH_P = "app/erase.py"


def test_2b_y8b_checks_scope_inline_without_callee_is_kept():
    # the authorize_account_erasure shape: the check is inline, the body names the object `scope`
    u, snap = fx({AUTH_P: AUTH}, [(AUTH_P, "erase_guard", 1, 4)])
    md = "`erase_guard` checks the durable operation scope.\n"
    out, n = pc.check_verb_families(md, u, snap)
    assert out == md and n == 0


LINKS = "\n".join([
    "def sync_task(t):",                             # 1
    "    linked = t.goal_id",                        # 2
    "    return linked",                             # 3
])
LINKS_P = "app/sync.py"


def test_2b_y8b_reconciles_with_object_token_in_body_is_kept():
    u, snap = fx({LINKS_P: LINKS}, [(LINKS_P, "sync_task", 1, 3)])
    md = "`sync_task` creates tasks and reconciles goal links.\n"
    out, n = pc.check_verb_families(md, u, snap)
    # no reconcil token, but the body has `linked`, which holds the object head noun stem `link`: kept
    assert out == md and n == 0


# ---- Y8b-2: an H2 emptied by removals keeps its heading and gets the fixed line -------------------------

def test_2_y8b_h2_emptied_by_removal_keeps_heading_with_fixed_line():
    md = "## Build and Deployment\n\n[app/x.py:1-2]()\n\n## Next\n\nKept.\n"
    out = pc.tidy_after_removal(md)
    assert out == "## Build and Deployment\n\nNot covered by the indexed sources.\n\n## Next\n\nKept.\n"


def test_2_y8b_empty_h3_is_still_dropped():
    md = "## Top\n\nKept.\n\n### Sub\n\n[a.py:1-2]()\n"
    out = pc.tidy_after_removal(md)
    assert "### Sub" not in out and "Not covered" not in out and "Kept." in out


def test_2_y8b_h2_emptied_by_an_earlier_check_keeps_heading_when_before_is_given():
    # the meta check emptied the section before tidy ran; `before` is the page as it entered the cleanup
    before = "## Build and Deployment\n\nSome sentence.\n\n## Next\n\nKept.\n"
    md = "## Build and Deployment\n\n## Next\n\nKept.\n"
    out = pc.tidy_after_removal(md, before=before)
    assert out == "## Build and Deployment\n\nNot covered by the indexed sources.\n\n## Next\n\nKept.\n"
