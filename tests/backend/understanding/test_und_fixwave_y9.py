"""Fix wave Y9 (audit accuracy-audit-developer-slice8): one firing case and one must-not-fire case per rule.

Items: 1 counts are never rewritten or removed by code, 2 raise and trigger claims checked against the body
(except-clause raises count, validators raise by design), 3 guard exits, 4 test-only on registered handlers,
5 caller attribution, 6 exclusivity with a module anchor, 7 dangling text after removals, 8 near-duplicate sentences.
No model is called. Fixtures are small: one snapshot per case, functions given by line range."""
import types

from api.services.wiki.understanding import context as ctxmod
from api.services.wiki.understanding import page_checks as pc
from api.services.wiki.understanding import validate as va
from api.services.wiki.understanding.files import SourceFile
from api.services.wiki.understanding.model import Edge, Fact, Function, Understanding


def sf(path, text, is_test=False):
    return SourceFile(path=path, text=text, lines=text.split("\n"), sha256="0", kind="code", component="c",
                      is_test=is_test)


def fx(files, fns=(), facts=(), edges=()):
    """files: {path: text}; fns: [(path, name, start, end)]; edges: [(src_name, dst_name)] (call edges)."""
    snap = {p: sf(p, t, is_test=p.startswith("tests/")) for p, t in files.items()}
    functions, ids = {}, {}
    for p, name, a, b in fns:
        fid = f"{p}::{name}"
        ids[name] = fid
        functions[fid] = Function(id=fid, name=name, qualified=name, path=p, start=a, end=b)
    el = [Edge(src=ids[s], dst=ids[d], line=1, kind="call", conf="exact") for s, d in edges]
    u = Understanding(root="/repo", functions=functions, facts=list(facts), edges=el)
    return u, snap


def page(key="architecture", files=()):
    return types.SimpleNamespace(key=key, files=list(files), facts=[])


# ---- Item 1: counts are never rewritten or removed by code ------------------------------------------------

def test_1_count_rewrite_path_is_deleted():
    assert not hasattr(pc, "check_counts")
    assert not hasattr(va, "check_counts")


def test_1_provider_count_is_kept_as_written_even_when_facts_disagree():
    facts = [Fact(kind="contract.http.provides", key="GET /a", attrs={"method": "GET", "path": "/a"},
                  path="r1.py", start=1, end=1),
             Fact(kind="contract.http.provides", key="POST /b", attrs={"method": "POST", "path": "/b"},
                  path="r2.py", start=1, end=1)]
    u, snap = fx({"r1.py": "def a():\n    return 1\n", "r2.py": "def b():\n    return 2\n"}, facts=facts)
    md = "The repository provides 4 HTTP endpoints across three route modules.\n"
    acc = {"meta": 0, "identifiers": 0, "edges": 0}
    out = va._clean(md, page(files=["r1.py", "r2.py"]), snap, set(), set(), u, acc)
    assert out == md
    assert not [x for x in acc.get("units", []) if x["check"] == "count"]


def test_1_unscoped_count_is_kept_with_its_number():
    u, snap = fx({"app/a.py": "def a():\n    return 1\n"})
    md = "The goal team owns three handlers in this area.\n"
    acc = {"meta": 0, "identifiers": 0, "edges": 0}
    assert va._clean(md, page(files=["app/a.py"]), snap, set(), set(), u, acc) == md


# ---- Item 2: raise claims (except clauses count, validators raise by design) and trigger wording ------------

ENTITY = "\n".join([
    "async def validate_entity_references_for_write(session, entity_ids, *, scope):",  # 1
    "    if not entity_ids:",                                                           # 2
    "        return",                                                                   # 3
    "    try:",                                                                         # 4
    "        await get_entity_refs(session, list(entity_ids), for_write=True, scope=scope)",  # 5
    "    except LookupError as exc:",                                                   # 6
    "        raise ValueError('entity_ids must identify current canonical entities') from exc",  # 7
])
ENTITY_P = "app/tasks_public.py"

DUE = "\n".join([
    "class TaskCreate(BaseModel):",                                                     # 1
    "    @field_validator('due_at')",                                                   # 2
    "    @classmethod",                                                                 # 3
    "    def due_at_must_be_aware(cls, value):",                                        # 4
    "        if value is not None and value.tzinfo is None:",                           # 5
    "            raise ValueError('due_at must include a timezone offset')",            # 6
    "        return value",                                                             # 7
])
DUE_P = "app/schemas.py"

DUE_NO_RAISE = "\n".join([
    "class TaskPatch(BaseModel):",                                                      # 1
    "    @field_validator('due_at')",                                                   # 2
    "    @classmethod",                                                                 # 3
    "    def normalise(cls, value):",                                                   # 4
    "        return value",                                                             # 5
])


def test_2_1_raise_in_except_clause_counts_as_raising():
    text = "\n".join([
        "def list_rows(tz):",                                                           # 1
        "    try:",                                                                     # 2
        "        return load(tz)",                                                      # 3
        "    except LookupError:",                                                      # 4
        "        raise ValueError('bad zone')",                                         # 5
    ])
    u, snap = fx({"app/rows.py": text}, [("app/rows.py", "list_rows", 1, 5)])
    md = "`list_rows` raises `LookupError` or `ValueError` for a bad zone.\n"
    out, n = pc.check_raise_claims(md, u, snap)
    assert out == md and n == 0


def test_2_2_entity_validation_shape_raises_valueerror_in_except_is_kept():
    u, snap = fx({ENTITY_P: ENTITY}, [(ENTITY_P, "validate_entity_references_for_write", 1, 7)])
    md = "`validate_entity_references_for_write` raises when `entities.get_entity_refs` raises `LookupError`.\n"
    out, n = pc.check_raise_claims(md, u, snap)
    assert out == md and n == 0


def test_2_3_field_validator_raises_by_design_is_kept_when_body_has_no_raise():
    u, snap = fx({DUE_P: DUE_NO_RAISE}, [(DUE_P, "TaskPatch.normalise", 4, 5)])
    md = "`TaskPatch.normalise` raises `ValueError` when the value is naive.\n"
    out, n = pc.check_raise_claims(md, u, snap)
    assert out == md and n == 0


def test_2_3_field_validator_does_not_raise_claim_is_removed_when_body_raises():
    u, snap = fx({DUE_P: DUE}, [(DUE_P, "TaskCreate.due_at_must_be_aware", 4, 7)])
    md = "`TaskCreate.due_at_must_be_aware` does not raise.\n"
    out, n = pc.check_raise_claims(md, u, snap)
    assert n == 1 and out.strip() == ""


def test_2_4_due_at_raise_sentence_with_always_is_not_a_trigger():
    u, snap = fx({DUE_P: DUE}, [(DUE_P, "TaskCreate.due_at_must_be_aware", 4, 7)],
                 facts=[Fact(kind="rule.guard", key="guard", attrs={}, path=DUE_P, start=6, end=6,
                             fn=f"{DUE_P}::TaskCreate.due_at_must_be_aware")])
    md = ("`TaskCreate.due_at_must_be_aware` raises `ValueError` when `due_at` lacks a timezone offset, "
          "so stored deadlines always identify a real instant.\n")
    out, n = pc.check_triggers(md, u, snap)
    assert out == md and n == 0


def test_2_4_on_each_request_with_conditional_handler_is_still_a_trigger():
    text = "\n".join(["def auth_session(req):", "    if req.csrf_ok:", "        return req.session", "    return None"])
    u, snap = fx({"app/auth.py": text}, [("app/auth.py", "auth_session", 1, 4)],
                 facts=[Fact(kind="data.effect", key="r", attrs={"op": "read", "entity": "Session"},
                             path="app/auth.py", start=3, end=3, fn="app/auth.py::auth_session")])
    md = "On each request, `auth_session` reads the session.\n"
    out, n = pc.check_triggers(md, u, snap)
    assert out.strip() == "" and n == 1


# ---- Item 3: guard exits: a bare return cannot be an error; a raise is named ---------------------------------

GUARD = "\n".join([
    "def submit(ok):",                    # 1
    "    if not ok:",                     # 2
    "        return",                     # 3
    "    return 1",                       # 4
])
GUARD_NONE = GUARD.replace("        return\n", "        return None\n")
GUARD_RAISE = "\n".join([
    "def submit(ok):",                    # 1
    "    if not ok:",                     # 2
    "        raise ValueError('no')",     # 3
    "    return 1",                       # 4
])
GUARD_VALUE = "\n".join([
    "def submit(ok):",                    # 1
    "    if not ok:",                     # 2
    "        return error_outcome",       # 3
    "    return 1",                       # 4
])


def _guard(text, with_fact=True):
    fn = "app/g.py::submit"
    facts = [Fact(kind="rule.guard", key="submit:guard", attrs={"condition_text": "ok"},
                  path="app/g.py", start=2, end=3, fn=fn)] if with_fact else []
    return fx({"app/g.py": text}, [("app/g.py", "submit", 1, 4)], facts=facts)


def test_3_bare_return_guard_returns_an_error_claim_is_removed():
    u, snap = _guard(GUARD)
    md = "`submit` returns an error when `ok` is false.\n"
    out, n = pc.check_guard_exits(md, u, snap)
    assert n == 1 and out.strip() == ""


def test_3_return_none_skip_guard_returns_none_claim_is_removed():
    u, snap = _guard(GUARD_NONE)
    md = "`submit` returns `None` when `ok` is false.\n"
    out, n = pc.check_guard_exits(md, u, snap)
    assert n == 1 and out.strip() == ""


def test_3_raise_guard_returns_an_error_is_rewritten_to_raises():
    u, snap = _guard(GUARD_RAISE)
    md = "`submit` returns an error when `ok` is false.\n"
    out, n = pc.check_guard_exits(md, u, snap)
    assert out == "`submit` raises `ValueError` when `ok` is false.\n" and n == 1


def test_3_fails_closed_wording_on_a_bare_return_guard_is_kept():
    # the get_active_account shape (key_flows): "fails closed" is a deny, the audit reads it as correct
    u, snap = _guard(GUARD)
    md = "`submit` fails closed for a false `ok`, and it returns no value otherwise.\n"
    out, n = pc.check_guard_exits(md, u, snap)
    assert out == md and n == 0


def test_3_guard_returning_a_value_keeps_its_error_claim():
    u, snap = _guard(GUARD_VALUE)
    md = "`submit` returns an error when `ok` is false.\n"
    out, n = pc.check_guard_exits(md, u, snap)
    assert out == md and n == 0


def test_3_claim_about_a_function_without_a_guard_fact_is_kept():
    u, snap = _guard(GUARD, with_fact=False)
    md = "`submit` returns an error when `ok` is false.\n"
    out, n = pc.check_guard_exits(md, u, snap)
    assert out == md and n == 0


def test_3_validate_clean_wires_guard_exit_check():
    u, snap = _guard(GUARD)
    md = "`submit` returns an error when `ok` is false.\n\nA sentence that stays about `submit`.\n"
    out = va._clean(md, page(files=["app/g.py"]), snap, set(), set(), u, None)
    assert "returns an error" not in out
    assert "A sentence that stays" in out


# ---- Item 4: test-only on a registered handler (value, decorator, getattr table) -----------------------------

TOOLS_DICT = "\n".join([
    "def _get(arguments, context):",            # 1
    "    return get_goal(arguments)",           # 2
    "",                                          # 3
    "TOOLS = {",                                 # 4
    "    'goals.get': _get,",                    # 5
    "}",                                         # 6
])
TOOLS_DECO = "\n".join([
    "@tool('goals.get')",                        # 1
    "def _get2(arguments, context):",           # 2
    "    return get_goal(arguments)",           # 3
])
TOOLS_GETATTR = "\n".join([
    "def _get3(arguments, context):",           # 1
    "    return get_goal(arguments)",           # 2
    "",                                          # 3
    "TABLE = {'goals.get': getattr(MODULE, '_get3')}",  # 4
])
TEST_GET = "def test_get():\n    _get({})\n    _get2({})\n    _get3({})\n"


def _tool_case(text, name, start, end):
    files = {"app/tools.py": text, "tests/test_goal.py": TEST_GET}
    fns = [("app/tools.py", name, start, end), ("tests/test_goal.py", "test_get", 1, 4)]
    u, snap = fx(files, fns, edges=[("test_get", name)])
    return u, snap, u.functions[f"app/tools.py::{name}"]


def test_4_dict_value_registration_in_owner_file_is_not_test_only():
    u, snap, fn = _tool_case(TOOLS_DICT, "_get", 1, 2)
    assert ctxmod._test_only(fn, u, snap, {}) is False


def test_4_decorator_registration_is_not_test_only():
    u, snap, fn = _tool_case(TOOLS_DECO, "_get2", 2, 3)
    assert ctxmod._test_only(fn, u, snap, {}) is False


def test_4_getattr_table_registration_is_not_test_only():
    u, snap, fn = _tool_case(TOOLS_GETATTR, "_get3", 1, 2)
    assert ctxmod._test_only(fn, u, snap, {}) is False


def test_4_function_called_only_from_tests_stays_test_only():
    text = "def _only(x):\n    return x\n"
    files = {"app/lib.py": text, "tests/test_lib.py": "def test_it():\n    _only(1)\n"}
    u, snap = fx(files, [("app/lib.py", "_only", 1, 2), ("tests/test_lib.py", "test_it", 1, 2)],
                 edges=[("test_it", "_only")])
    assert ctxmod._test_only(u.functions["app/lib.py::_only"], u, snap, {}) is True


# ---- Item 5: caller attribution needs an import or a name in the body (one hop) ------------------------------

SVC_P = "app/service.py"
SVC = "\n".join(["def create_goal(data):", "    return data"])
ROUTES_P = "app/routes.py"
ROUTES = "\n".join([
    "def create_route(data):",                   # 1
    "    return helper(data)",                   # 2
    "",                                          # 3
    "def helper(data):",                         # 4
    "    return create_goal(data)",              # 5
])
ROUTES_IMPORT = "\n".join([
    "from app.service import create_goal",       # 1
    "",                                          # 2
    "def create_route(data):",                   # 3
    "    return create_goal(data)",              # 4
])


def _attr(routes_text):
    files = {SVC_P: SVC, ROUTES_P: routes_text}
    fns = [(SVC_P, "create_goal", 1, 2), (ROUTES_P, "create_route", 1, 2), (ROUTES_P, "helper", 4, 5)]
    return fx(files, fns, edges=[("create_route", "helper")])


def test_5_used_by_without_import_or_name_is_removed():
    routes = "def create_route(data):\n    return 0\n"
    u, snap = fx({SVC_P: SVC, ROUTES_P: routes},
                 [(SVC_P, "create_goal", 1, 2), (ROUTES_P, "create_route", 1, 2)])
    md = "`create_goal` is used by `create_route` to store the row.\n"
    out, n = pc.check_caller_claims(md, u, snap)
    assert n == 1 and "create_goal" not in out


def test_5_calls_without_import_or_name_is_removed():
    routes = "\n".join([
        "def create_route(data):",               # 1
        "    return 0",                          # 2
        "",                                      # 3
        "def create_goal_wrapper(data):",        # 4
        "    return 1",                          # 5
    ])
    u, snap = fx({SVC_P: SVC, ROUTES_P: routes},
                 [(SVC_P, "create_goal", 1, 2), (ROUTES_P, "create_route", 1, 2)])
    md = "`create_route` calls `create_goal` to store the row.\n"
    out, n = pc.check_caller_claims(md, u, snap)
    assert n == 1 and "create_goal" not in out


def test_5_used_by_with_import_is_kept():
    u, snap = _attr(ROUTES_IMPORT)
    md = "`create_goal` is used by `create_route` to store the row.\n"
    out, n = pc.check_caller_claims(md, u, snap)
    assert out == md and n == 0


def test_5_used_by_through_one_hop_name_is_kept():
    u, snap = _attr(ROUTES)
    md = "`create_goal` is used by `create_route` to store the row.\n"
    out, n = pc.check_caller_claims(md, u, snap)
    assert out == md and n == 0


def test_5_object_that_is_not_a_code_span_never_fires():
    u, snap = _attr(ROUTES)
    md = "`create_goal` is used by the routes.\n"
    out, n = pc.check_caller_claims(md, u, snap)
    assert out == md and n == 0


# ---- Item 6: exclusivity phrasings with a module anchor ------------------------------------------------------

EXCL_FILES = {
    "core/auth/public.py": "def write_session(db, row):\n    db.add(row)\n",
    "app/worker/main.py": "def sweep(db):\n    db.execute('delete')\n",
}


def _excl(facts):
    return fx(EXCL_FILES, [], facts=facts)


def _session_fact(path):
    return Fact(kind="data.effect", key=f"{path}:session", attrs={"op": "create", "entity": "AuthSession"},
                path=path, start=1, end=1)


def test_6_private_to_module_with_write_outside_the_module_is_removed():
    u, snap = _excl([_session_fact("app/worker/main.py")])
    md = "Sessions are private to `core/auth`, and it writes the sessions.\n"
    out, n = pc.check_exclusive(md, u, snap)
    assert n == 1 and out.strip() == ""


def test_6_only_via_with_write_outside_the_file_is_removed():
    u, snap = _excl([_session_fact("app/worker/main.py")])
    md = "Sessions are written only via `core/auth/public.py`, which writes the sessions.\n"
    out, n = pc.check_exclusive(md, u, snap)
    assert n == 1 and out.strip() == ""


def test_6_private_to_module_with_all_writes_inside_the_module_is_kept():
    u, snap = _excl([_session_fact("core/auth/public.py")])
    md = "Sessions are private to `core/auth`, and it writes the sessions.\n"
    out, n = pc.check_exclusive(md, u, snap)
    assert out == md and n == 0


def test_6_private_to_without_a_read_or_write_claim_is_kept():
    u, snap = _excl([_session_fact("app/worker/main.py")])
    md = ("Session persistence is private to `core/auth`, and other code reaches it only through the public "
          "interface.\n")
    out, n = pc.check_exclusive(md, u, snap)
    assert out == md and n == 0


# ---- Item 7: dangling text after removals -----------------------------------------------------------------

def _strip(md):
    log = []
    out, n = pc.strip_meta(md, log)
    return out


def test_7_it_sentence_after_a_removed_sentence_is_removed():
    out = _strip("The provided context does not include build commands. It covers the flags.\n")
    assert "It covers" not in out


def test_7_it_sentence_after_a_kept_sentence_is_kept():
    out = _strip("Flags are read at start. It covers the flags.\n")
    assert "It covers the flags." in out


def test_7_ordinal_follow_up_after_a_removed_sentence_is_removed():
    out = _strip("The provided context does not list the settings.\n\n"
                 "The first is `public_origin`, which the origin check uses.\n")
    assert "The first" not in out


def test_7_ordinal_follow_up_after_a_kept_sentence_is_kept():
    out = _strip("Two settings matter here.\n\nThe first is `public_origin`, which the origin check uses.\n")
    assert "The first is `public_origin`" in out


def test_7_both_and_each_of_these_after_removed_sentence_are_removed():
    out = _strip("The provided context does not show the paths. Both are read at start.\n\n"
                 "The provided context does not show the modes. Each of these is optional.\n")
    assert "Both are read" not in out and "Each of these" not in out


def test_7_list_intro_left_without_items_is_removed():
    before = "The steps are:\n\n- The provided context does not show the order.\n\nThe next paragraph is kept.\n"
    acc = {"meta": 0, "identifiers": 0, "edges": 0}
    out = va._clean(before, page(), {}, set(), set(), None, acc)
    assert "The steps are:" not in out
    assert "The next paragraph is kept." in out


def test_7_list_intro_with_items_left_is_kept():
    before = "The steps are:\n\n- Build the image.\n- The provided context does not show the order.\n"
    acc = {"meta": 0, "identifiers": 0, "edges": 0}
    out = va._clean(before, page(), {}, set(), set(), None, acc)
    assert "The steps are:" in out and "- Build the image." in out


# ---- Item 8: near-duplicate sentences (Jaccard >= 0.9 on normalised tokens) ---------------------------------

BASE = "The goal service loads each seed goal from the workspace scoped table before any write happens here"


def test_8_near_duplicate_sentence_is_dropped():
    md = f"{BASE}.\n\nSome other sentence that stays on this page and says something else entirely now.\n\n" \
         f"{BASE} today.\n"
    log = []
    out, n = pc.drop_duplicate_sentences(md, log)
    assert n == 1 and out.count("loads each seed goal") == 1
    assert log and log[0]["check"] == "duplicate"


def test_8_sentence_below_the_threshold_is_kept():
    other = "The goal service loads each seed goal from a different table on another day entirely"
    md = f"{BASE}.\n\n{other}.\n"
    out, n = pc.drop_duplicate_sentences(md)
    assert out == md and n == 0
