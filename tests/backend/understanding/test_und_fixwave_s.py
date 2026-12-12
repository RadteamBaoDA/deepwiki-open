"""Fix wave S: guards the extraction missed, UI text of an error by status flag, generic actors, direction of checks."""
from api.services.wiki.understanding.actors import is_generic_actor, mentions_generic_actor
from api.services.wiki.understanding.files import SourceFile
from api.services.wiki.understanding.fn_phrase import _actors_attr, _vocab, template_sentence
from api.services.wiki.understanding.fn_usecases import MAX_EXCEPTIONS, Step, UseCase
from api.services.wiki.understanding.model import Brief, Call, Fact, FileMeta, Function, Understanding
from api.services.wiki.understanding.parsers import sniff_guards
from api.services.wiki.understanding.ui_errors import find_ui_text

PY = '''ERR = {"message": "Password is incorrect", "code": "password_incorrect"}


async def change(body):
    if not verify(body.current):
        raise HTTPException(status_code=403, detail=ERR)
    if body.new == body.current:
        raise HTTPException(
            status_code=422, detail="New password must differ"
        )
    if body.x is None:
        raise Missing
    if body.y > 3:
        raise Bad("y is too big")
    if body.z:
        abort(409, "z taken")
    if body.w:
        return JSONResponse(status_code=400, content={})
    if body.ok:
        raise HTTPException(status_code=200, detail="fine")
    if body.v:
        x = 1
        if body.u:
            raise Deep("inner")
    if body.k is None:
        raise KeyError("k")
    return 1
'''
TS = '''export function f(a) {
  if (a.bad) {
    throw new Error('Bad input');
  }
  if (!a.ok) return fail(401, 'Nope');
}
'''


def sf(path, text):
    return SourceFile(path, text, text.split("\n"), "0" * 64, "code", path, False, None)


def fn(path, q, start, end):
    return Function(id=f"{path}::{q}", name=q, qualified=q, path=path, start=start, end=end, calls=[Call(name="x", line=start)])


def test_s1_sniffs_raise_forms_with_status_message_and_constant_dict():
    got = sniff_guards({"a.py": sf("a.py", PY)}, {"a.py::change": fn("a.py", "change", 4, 30)}, [])
    by = {f.start: f.attrs for f in got}
    assert by[5]["status"] == 403 and by[5]["message"] == "Password is incorrect" and by[5]["exception_type"] == "HTTPException"
    assert by[5]["condition_text"] == "not verify(body.current)"
    assert by[7]["message"] == "New password must differ" and by[7]["status"] == 422
    assert by[11] == {"condition_text": "body.x is None", "negated": False, "subjects": [], "exception_type": "Missing",
                      "outcome": "throw"}
    assert by[13]["message"] == "y is too big" and by[15]["status"] == 409 and by[17]["outcome"] == "return_error"
    assert 19 not in by and 25 not in by   # a 200 is no error; a KeyError is plumbing
    assert 21 not in by and by[23]["exception_type"] == "Deep"   # the outer `if` has no direct raise: the inner one counts
    f = next(x for x in got if x.start == 5)
    assert (f.kind, f.conf, f.key, f.fn, f.end) == ("rule.guard", "inferred", "guard:a.py:5", "a.py::change", 6)


def test_s1_skips_overlap_with_an_extracted_guard_and_caps_per_file():
    known = Fact(kind="rule.guard", key="k", path="a.py", start=5, end=6, attrs={"condition_text": "x"})
    got = sniff_guards({"a.py": sf("a.py", PY)}, {"a.py::change": fn("a.py", "change", 4, 30)}, [known])
    assert 5 not in {f.start for f in got}
    many = "\n".join(f"if a{i}:\n    raise Bad('m{i}')" for i in range(50))
    got = sniff_guards({"b.py": sf("b.py", "def g():\n" + many)}, {"b.py::g": fn("b.py", "g", 1, 101)}, [])
    assert len(got) == 30


def test_s1_ts_throw_and_one_line_error_call():
    got = sniff_guards({"a.ts": sf("a.ts", TS)}, {"a.ts::f": fn("a.ts", "f", 1, 7)}, [])
    assert [(f.start, f.attrs["condition_text"], f.attrs["exception_type"]) for f in got if f.start == 2] == [(2, "a.bad", "Error")]
    assert any(f.start == 5 and f.attrs["outcome"] == "return_error" and f.attrs.get("status") == 401 for f in got)


UI = ["const conflict = mutation.error instanceof ApiError && mutation.error.status === 409;",
      "const [stale, setStale] = useState(false);",
      "function Panel({ conflict }) {",
      "  return <p>{conflict ? t('task.conflictDraft') : t('task.writeFailed')}</p>;",
      "}",
      "if (err.status === 412) {",
      "  setKind('precondition');",
      "}",
      "const x = kind === 'precondition' ? t('task.stale') : null;",
      "function key(e) { if (e.status === 418) return 'teapot'; }",
      "const MAP = { teapot: 'task.teapotKey' };",
      "<Show open={conflict} />"]


def _world(tmp_path):
    (tmp_path / "ui").mkdir()
    (tmp_path / "ui" / "f.tsx").write_text("\n".join(UI), encoding="utf-8")
    texts = [Fact(kind="ui.text", key=f"k{i}", path="l/en.json", start=i, end=i, attrs={"key": k, "text": t, "lang": "en"})
             for i, (k, t) in enumerate([("task.conflictDraft", "Changed elsewhere."), ("task.writeFailed", "Save failed."),
                                         ("task.stale", "Stale."), ("task.teapotKey", "I am a teapot.")], 1)]
    u = Understanding(root=str(tmp_path), facts=texts)
    u.files = {"ui/f.tsx": FileMeta(lines=len(UI), sha256="x", kind="code", component="ui", is_test=False)}
    return u


def _g(**attrs):
    return Fact(kind="rule.guard", key="g", path="app/svc.py", start=1, end=1, attrs=attrs)


def test_s2_status_flag_is_followed_to_the_text_it_decides(tmp_path):
    u = _world(tmp_path)
    (tmp_path / "app").mkdir()
    (tmp_path / "app" / "svc.py").write_text("raise HTTPException(status_code=409, detail='Changed')\n", encoding="utf-8")
    hit = find_ui_text(u, "en", ["ui/f.tsx"], [_g()], "Changed")
    assert hit[0] == "Changed elsewhere." and hit[1] == "task.conflictDraft"   # the `then` branch only, not the fallback key


def test_s2_state_set_in_the_branch_and_error_key_helper(tmp_path):
    u = _world(tmp_path)
    (tmp_path / "app").mkdir()
    (tmp_path / "app" / "svc.py").write_text("raise HTTPException(status_code=412, detail='Pre')\n"
                                             "raise HTTPException(status_code=418, detail='Tea')\n", encoding="utf-8")
    assert find_ui_text(u, "en", ["ui/f.tsx"], [_g()], "Pre")[:2] == ("Stale.", "task.stale")
    g2 = Fact(kind="rule.guard", key="g2", path="app/svc.py", start=2, end=2, attrs={})
    assert find_ui_text(u, "en", ["ui/f.tsx"], [g2], "Tea")[:2] == ("I am a teapot.", "task.teapotKey")


def test_s3_generic_actors_stay_out_of_title_prompt_and_vocab():
    assert all(is_generic_actor(a) for a in ("Signed-in user", "Visitor", "External client", "User with account write access"))
    assert not is_generic_actor("Workspace admin")
    assert mentions_generic_actor("Issue a CSRF token to an external client")
    assert mentions_generic_actor("A signed-in user changes the password")
    assert not mentions_generic_actor("Change the user password")
    uc = UseCase(id="UC-1", kind="command", cap="x", entries=[], trigger={}, actors=["Visitor", "Workspace admin"])
    assert _actors_attr(uc) == ' actors="Workspace admin"'
    assert _actors_attr(UseCase(id="UC-2", kind="command", cap="x", entries=[], trigger={}, actors=["External client"])) == ""
    from api.services.wiki.understanding.model import Actor
    _, roles = _vocab(Brief(actors=[Actor(id="a", name="Visitor", kind="human"), Actor(id="b", name="Workspace admin", kind="human")]), None)
    assert roles == {"Workspace admin"}


def test_s4_exception_cap_is_25():
    assert MAX_EXCEPTIONS == 25


def test_s5_check_without_message_verifies_the_subject():
    st = Step(id="S4", type="check", slots={"kind": "condition", "rule": "BR-1"})
    assert template_sentence(st, {"kind": "condition", "subject": "task.revision, goal_id", "rule": ""}, "en") == \
        "The system checks task revision and goal id."
