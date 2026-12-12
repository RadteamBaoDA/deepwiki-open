"""Fix wave Q1: guards a use case cannot reach (by call arguments), actors from the handler chain, UI texts of errors."""
from api.services.wiki.understanding.actors import (
    EXTERNAL_CLIENT,
    SIGNED_IN,
    UNKNOWN_USER,
    VISITOR,
    ActorClassifier,
    is_role_subject,
)
from api.services.wiki.understanding.brief import build_skeleton
from api.services.wiki.understanding.fn_rules import Rule, merge_rules
from api.services.wiki.understanding.fn_usecases import _internal_check, build_use_cases
from api.services.wiki.understanding.graph import find_entries
from api.services.wiki.understanding.model import Edge, Entry, Fact, FileMeta, Function, Understanding
from api.services.wiki.understanding.reach import UNKNOWN, Reach
from api.services.wiki.understanding.ui_errors import find_ui_text, ui_files

H = "app/routes.py::create"
SVC = "app/svc.py::make"
CHK = "app/svc.py::check"
OUT = "app/svc.py::outer"
INN = "app/svc.py::inner"
TWI = "app/svc.py::twice"

ROUTES = ["async def create(body):",
          "    await make(body, ids=[body.a])",
          "    await check(body.limit, flag=False)",
          "    await outer()",
          "    await twice(None)",
          "    await twice(body.q)"]
SVC_SRC = ["def make(body, key=None, ids=None):",
           "    if key is not None:",
           "        if key == 'x':",
           "            raise ValueError('bad key')",
           "    if len(ids) > 2:",
           "        raise ValueError('too many')",
           "    return 1",
           "",
           "def check(limit, flag=True):",
           "    if flag:",
           "        if limit > 5:",
           "            raise ValueError('limit')",
           "    if limit > 9:",
           "        raise ValueError('nine')",
           "",
           "def outer(p=None):",
           "    return inner(p=p)",
           "",
           "def inner(p):",
           "    if p:",
           "        raise ValueError('p set')",
           "",
           "def twice(q):",
           "    if q is None:",
           "        raise ValueError('q missing')"]
RANGES = {H: (1, 6), SVC: (1, 7), CHK: (9, 14), OUT: (16, 17), INN: (19, 21), TWI: (23, 25)}
GUARDS = {"bad": (SVC, 3, 4), "many": (SVC, 5, 6), "flagged": (CHK, 11, 12), "nine": (CHK, 13, 14),
          "pset": (INN, 20, 21), "qmiss": (TWI, 24, 25)}
MSG = {"bad": "bad key", "many": "too many", "flagged": "limit", "nine": "nine", "pset": "p set", "qmiss": "q missing"}


def _world(tmp_path):
    (tmp_path / "app").mkdir(exist_ok=True)
    (tmp_path / "app" / "routes.py").write_text("\n".join(ROUTES), encoding="utf-8")
    (tmp_path / "app" / "svc.py").write_text("\n".join(SVC_SRC), encoding="utf-8")
    fns = {fid: Function(id=fid, name=fid.split("::")[1], qualified=fid.split("::")[1], path=fid.split("::")[0],
                         start=a, end=b) for fid, (a, b) in RANGES.items()}
    edges = [Edge(src=H, dst=SVC, line=2, kind="call", conf="exact"), Edge(src=H, dst=CHK, line=3, kind="call", conf="exact"),
             Edge(src=H, dst=OUT, line=4, kind="call", conf="exact"), Edge(src=OUT, dst=INN, line=17, kind="call", conf="exact"),
             Edge(src=H, dst=TWI, line=5, kind="call", conf="exact"), Edge(src=H, dst=TWI, line=6, kind="call", conf="exact")]
    facts = [Fact(kind="contract.http.provides", key="POST /api/x", path="app/routes.py", start=1, end=6, fn=H,
                  attrs={"method": "POST", "path": "/api/x", "handler": "create"}),
             Fact(kind="data.effect", key="effect:make", path="app/svc.py", start=7, end=7, fn=SVC,
                  attrs={"entity": "Thing", "op": "create"})]
    for key, (fid, a, b) in GUARDS.items():
        facts.append(Fact(kind="rule.guard", key=key, path="app/svc.py", start=a, end=b, fn=fid,
                          attrs={"condition_text": "x", "outcome": "throw", "exception_type": "ValueError",
                                 "message": MSG[key], "subjects": ["x"]}))
    return Understanding(root=str(tmp_path), facts=facts, functions=fns, edges=edges,
                         entries=find_entries(facts, fns, edges))


def _dead(u):
    reach = Reach(u, {H}, u.edges)
    return {f.key for f in u.facts_of("rule.guard") if reach.dead_fact(f)}, reach


# ---------- A: reachability by argument ----------

def test_q1a_omitted_default_literal_and_one_element_wrap_prove_a_guard_unreachable(tmp_path):
    dead, _ = _dead(_world(tmp_path))
    assert "bad" in dead      # `key` omitted, default None: the branch `if key is not None:` never runs
    assert "many" in dead     # `ids=[body.a]`: one element cannot fail `len(ids) > 2`
    assert "flagged" in dead  # `flag=False` at the only call site
    assert "pset" in dead     # `inner(p=p)` passes through `outer()` that omits p (default None)


def test_q1a_derived_arguments_and_differing_call_sites_are_not_decided(tmp_path):
    dead, _ = _dead(_world(tmp_path))
    assert "nine" not in dead   # `limit` is `body.limit`: nothing is known
    assert "qmiss" not in dead  # twice(None) and twice(body.q): the call sites differ


def test_q1a_entry_handler_parameters_are_never_decided(tmp_path):
    u = _world(tmp_path)
    reach = Reach(u, {SVC}, u.edges)   # as if `make` were the entry: its caller is a framework
    assert reach.bind(SVC, "key") is UNKNOWN and reach.dead_fact(next(f for f in u.facts if f.key == "bad")) == ""


def test_q1a_proof_names_the_call_site(tmp_path):
    u = _world(tmp_path)
    _, reach = _dead(u)
    why = reach.why(SVC, "key is not None")
    assert "key = app/routes.py:2 (omitted, default)" in why


def test_q1a_use_case_drops_unreachable_guards_and_lists_the_proof(tmp_path):
    u = _world(tmp_path)
    rules, _ = merge_rules(u, build_skeleton(u))
    uc = build_use_cases(u, build_skeleton(u), rules)[0]
    shown = {x.outcome for x in uc.exceptions}
    assert {"nine", "q missing"} <= shown
    assert not shown & {"bad key", "too many", "limit", "p set"}
    assert len(uc.unreachable) == 4 and all("cannot hold" in x or "`" in x for x in uc.unreachable)
    dropped_rules = {r.id for r in rules if r.message in ("bad key", "too many", "limit", "p set")}
    assert not dropped_rules & set(uc.rules)   # not listed either


def test_q1a_internal_check_is_only_a_guard_with_no_message_code_or_status():
    bare = Fact(kind="rule.guard", key="g", path="a.py", start=1, end=2,
                attrs={"outcome": "throw", "exception_type": "RuntimeError"})
    assert _internal_check(Rule(source="guard", merge_key="k"), bare)
    assert not _internal_check(Rule(source="guard", merge_key="k", message="Goal link is missing"), bare)
    assert not _internal_check(Rule(source="guard", merge_key="k", code="stale_revision"), bare)
    assert not _internal_check(Rule(source="guard", merge_key="k", **{"class": "authorization"}), bare)
    domain = bare.model_copy(update={"attrs": {"outcome": "throw", "exception_type": "GoalMissing"}})
    assert not _internal_check(Rule(source="guard", merge_key="k"), domain)   # a 404 is not an invariant
    hold = Rule(source="guard", merge_key="k", form="hold")
    assert _internal_check(hold, bare.model_copy(update={"attrs": {"outcome": "throw"}}))


# ---------- B: actors ----------

def _entry(kind="endpoint", handler=H):
    return Entry(id="e", kind=kind, fact="contract.http.provides:POST /api/x", handler=handler, reach=[handler])


def _classifier(extra=(), screens=False):
    facts = [Fact(kind="contract.http.provides", key="POST /api/x", path="a.py", start=1, end=1,
                  attrs={"method": "POST", "path": "/api/x", "handler": "create"}), *extra]
    if screens:
        facts.append(Fact(kind="ui.screen", key="Login", path="ui/login.tsx", start=1, end=1))
    return ActorClassifier(Understanding(root=".", facts=facts))


def _guard(msg="", cond="x"):
    return Fact(kind="rule.guard", key="g", path="a.py", start=1, end=1, fn=H,
                attrs={"message": msg, "condition_text": cond, "outcome": "throw", "subjects": []})


def _perm(action):
    return Fact(kind="auth.permission", key="p:" + action, path="a.py", start=1, end=1, fn=H,
                attrs={"subject": "", "action": action, "object": "POST /api/x", "layer": "api"})


def test_q1b_ladder():
    e = _entry()
    assert _classifier([_perm("workspace write")]).of([e], {H}) == "User with workspace write access"
    assert _classifier([_perm("account")]).of([e], {H}) == SIGNED_IN   # the dependency says only sign-in
    assert _classifier([_guard("Authentication required")]).of([e], {H}) == SIGNED_IN
    assert _classifier([_guard("Bad", "not cookie or not submitted")], screens=True).of([e], {H}) == VISITOR
    assert _classifier([_guard("Bad", "not cookie")]).of([e], {H}) == EXTERNAL_CLIENT   # no screen in the repository
    assert _classifier().of([e], {H}) == EXTERNAL_CLIENT
    assert _classifier().of([_entry("ui_action")], {H}) == UNKNOWN_USER


def test_q1b_a_dependency_name_is_not_a_role():
    assert not is_role_subject("require_account_write") and not is_role_subject("getCurrentUser")
    assert is_role_subject("ADMIN") and is_role_subject("non-admin viewer")


def test_q1b_session_object_of_the_database_is_not_a_browser_check():
    c = _classifier([_guard("Missing", "await session.scalar(select(X)) is None")], screens=True)
    assert c.of([_entry()], {H}) == EXTERNAL_CLIENT


# ---------- C: the client's text for a rejection ----------

UI = ["const msg = error.status === 409",
      "  ? t('task.conflict')",
      "  : 'x';",
      "",
      "if (error.status === 429) {",
      "  a = 'password.tooMany'; b = 'password.incorrect';",
      "}",
      "switch (error.code) {",
      "  case 'bad_state': return t('task.unknownKey');",
      "}"]


def _ui_world(tmp_path):
    (tmp_path / "ui").mkdir()
    (tmp_path / "ui" / "form.tsx").write_text("\n".join(UI), encoding="utf-8")
    (tmp_path / "app").mkdir()
    (tmp_path / "app" / "svc.py").write_text("raise HTTPException(status_code=409, detail='Changed')\n"
                                             "raise Conflict('stale_revision', 'Task changed', 3)\n"
                                             "raise HTTPException(status_code=429, detail='Slow down')\n"
                                             "raise Conflict('bad_state', 'Bad')\n", encoding="utf-8")
    texts = [Fact(kind="ui.text", key=f"k{i}", path="locales/en/x.json", start=i, end=i,
                  attrs={"key": k, "text": t, "lang": "en"})
             for i, (k, t) in enumerate([("task.conflict", "The task changed elsewhere."),
                                         ("password.tooMany", "Too many tries."),
                                         ("password.incorrect", "Wrong password.")], 1)]
    u = Understanding(root=str(tmp_path), facts=texts)
    u.files = {"ui/form.tsx": FileMeta(lines=10, sha256="x", kind="code", component="ui", is_test=False)}
    return u


def _g(line, **attrs):
    return Fact(kind="rule.guard", key=f"g{line}", path="app/svc.py", start=line, end=line, attrs=attrs)


def test_q1c_status_test_within_six_lines_gives_the_catalogue_text(tmp_path):
    u = _ui_world(tmp_path)
    hit = find_ui_text(u, "en", ["ui/form.tsx"], [_g(1)], "Changed")
    assert hit == ("The task changed elsewhere.", "task.conflict", ["ui/form.tsx:1-1", "locales/en/x.json:1-1"])


def test_q1c_two_keys_at_the_same_place_are_not_guessed(tmp_path):
    u = _ui_world(tmp_path)
    assert find_ui_text(u, "en", ["ui/form.tsx"], [_g(3)], "Slow down") is None


def test_q1c_a_key_the_catalogue_does_not_know_is_never_used(tmp_path):
    u = _ui_world(tmp_path)
    assert find_ui_text(u, "en", ["ui/form.tsx"], [_g(4)], "Bad") is None


def test_q1c_no_marker_no_text(tmp_path):
    u = _ui_world(tmp_path)
    assert find_ui_text(u, "en", ["ui/form.tsx"], [_g(2, message="Nothing like it")], "") is None


def test_q1c_ui_files_adds_one_import_level_and_skips_tests(tmp_path):
    u = _ui_world(tmp_path)
    (tmp_path / "ui" / "form.tsx").write_text("import { x } from './api';\n", encoding="utf-8")
    (tmp_path / "ui" / "api.ts").write_text("export const x = 1;\n", encoding="utf-8")
    u.files["ui/api.ts"] = FileMeta(lines=1, sha256="y", kind="code", component="ui", is_test=False)
    assert ui_files(u, {"ui/form.tsx"}) == ["ui/api.ts", "ui/form.tsx"]
