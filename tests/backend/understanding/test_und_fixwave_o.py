"""Fix wave O: short function ranges, rule placement, label crossing, actors, branch conditions."""
import asyncio

from api.services.wiki.understanding.brief import build_skeleton
from api.services.wiki.understanding.branches import branch_when
from api.services.wiki.understanding.fake import FakeLLM
from api.services.wiki.understanding.files import SourceFile
from api.services.wiki.understanding.fn_phrase import code_like, field_label, phrase_rules, template_sentence
from api.services.wiki.understanding.fn_rules import Rule, merge_rules
from api.services.wiki.understanding.fn_usecases import Step, UCException, build_use_cases
from api.services.wiki.understanding.llm import Run
from api.services.wiki.understanding.model import Call, Fact, Function, Understanding
from api.services.wiki.understanding.parsers import _perm_name
from api.services.wiki.understanding.ranges import repair_function_ranges
from tests.backend.understanding.test_und_fixwave_m import H, _val, _world


def _snap(path, text):
    return {path: SourceFile(path, text, text.splitlines(), "x", "code", "c", False)}


def _fn(path, name, start, end, qualified=None, calls=()):
    return Function(id=f"{path}::{qualified or name}", name=name, qualified=qualified or name, path=path,
                    start=start, end=end, calls=[Call(name=n, line=ln) for n, ln in calls])


PY = '''import x

@decorator
def outer(a,
          b):
    """def fake(): not a function"""
    s = "def nope("
    # call_in_comment()
    first(a)
    def inner():
        return deep(b)
    if a:
        second(b)
    return inner

def after():
    return 1

class K:
    def m1(self):
        self.helper()
        return len(self.x)

    def m2(self):
        return 2
'''


def test_o0_python_ranges_extend_to_the_indent_boundary_and_add_calls():
    snap = _snap("a.py", PY)
    fns = {f.id: f for f in [
        _fn("a.py", "outer", 4, 6), _fn("a.py", "inner", 10, 10),
        _fn("a.py", "after", 16, 17), _fn("a.py", "m1", 20, 20, "K.m1")]}
    stats = repair_function_ranges(fns, snap)
    assert fns["a.py::outer"].end == 14                       # decorator of `after` is not part of it
    assert fns["a.py::inner"].end == 11                       # nested function ends at its own indent
    assert fns["a.py::after"].end == 17                       # already right: never shortened
    assert fns["a.py::K.m1"].end == 22                        # the next method is a boundary
    names = [c.name for c in fns["a.py::outer"].calls]
    assert names == ["first", "deep", "second"]               # no `def`, string or comment tokens, no `len`
    assert [c.name for c in fns["a.py::K.m1"].calls] == ["self.helper"]
    assert stats["ranges_extended_py"] == 3 and stats["range_calls_added"] == 5


TS = '''export function load(a: number) {
  const s = `x ${fmt({ k: a })} }`;
  if (a) {
    run(a);
  }
  return s;
}
const arrow = (v: string) => lookup(v, {
  deep: 1,
});
const block = useCallback((v) => {
  /* } */ other(v);
}, []);
'''


def test_o0_ts_ranges_count_braces_outside_strings_and_end_expression_arrows():
    snap = _snap("a.ts", TS)
    fns = {f.id: f for f in [_fn("a.ts", "load", 1, 3), _fn("a.ts", "arrow", 8, 8), _fn("a.ts", "block", 11, 11)]}
    repair_function_ranges(fns, snap)
    assert fns["a.ts::load"].end == 7
    assert fns["a.ts::arrow"].end == 10
    assert fns["a.ts::block"].end == 13
    assert [c.name for c in fns["a.ts::load"].calls] == ["run"]   # `fmt` sits in the template: line 2 is recorded


def test_o0_unsure_scan_keeps_the_recorded_end():
    snap = _snap("b.ts", "function f() {\n  if (a) {\n    g();\n")      # never closes
    fns = {"b.ts::f": _fn("b.ts", "f", 1, 2)}
    repair_function_ranges(fns, snap)
    assert fns["b.ts::f"].end == 2


def _rule_world():
    # two capabilities: TAS owns component `tasks` (3 of 4 entries), GOA the rest; one rule in tasks/schemas.py
    from api.services.wiki.understanding.model import Brief, Capability, Entry, FileMeta
    fns = {f"tasks/h{i}.py::h{i}": Function(id=f"tasks/h{i}.py::h{i}", name=f"h{i}", qualified=f"h{i}",
                                            path=f"tasks/h{i}.py", start=1, end=5) for i in range(4)}
    u = Understanding(root=".", functions=fns, facts=[Fact(
        kind="rule.guard", key="g", path="tasks/schemas.py", start=3, end=3,
        attrs={"condition_text": "x", "message": "Nope", "outcome": "throw", "subjects": ["x"]})])
    u.files = {"tasks/schemas.py": FileMeta(lines=9, sha256="x", kind="code", component="tasks", is_test=False),
               **{p.path: FileMeta(lines=9, sha256="x", kind="code", component="tasks", is_test=False)
                  for p in fns.values()}}
    u.entries = [Entry(id=f"e{i}", kind="endpoint", fact="f", handler=f"tasks/h{i}.py::h{i}") for i in range(4)]
    brief = Brief(capabilities=[Capability(id="c1", code="TAS", entries=["e0", "e1", "e2"]),
                                Capability(id="c2", code="GOA", entries=["e3"])])
    return u, brief


def test_o1_rule_in_a_component_goes_to_the_capability_that_owns_it():
    u, brief = _rule_world()
    from api.services.wiki.understanding.fn_rules import rule_capabilities
    rule = Rule(source="guard", merge_key="k", facts=[u.facts[0].id])
    assert rule_capabilities(u, brief, rule, entry_cap={"e0": "TAS", "e1": "TAS", "e2": "TAS", "e3": "GOA"}) == ["TAS"]
    # 50 / 50: no owner, so the rule stays in GEN
    assert rule_capabilities(u, brief, rule, entry_cap={"e0": "TAS", "e1": "TAS", "e2": "GOA", "e3": "GOA"}) == []


def test_o1_rule_reached_by_two_capabilities_falls_through_instead_of_stopping():
    u, brief = _rule_world()
    fn = "tasks/h0.py::h0"
    u.facts[0].fn = fn
    u.entries[0].reach = [fn]
    u.entries[3].reach = [fn]
    from api.services.wiki.understanding.fn_rules import rule_capabilities
    rule = Rule(source="guard", merge_key="k", facts=[u.facts[0].id])
    assert rule_capabilities(u, brief, rule, entry_cap={"e0": "TAS", "e1": "TAS", "e2": "TAS", "e3": "GOA"}) == ["TAS"]


def test_o3_actor_of_an_endpoint_with_a_ui_caller_is_a_person():
    from api.services.wiki.understanding.model import Edge
    u = _world()
    rules, _ = merge_rules(u, build_skeleton(u))
    assert build_use_cases(u, build_skeleton(u), rules)[0].actors == ["External client"]
    u.facts.append(Fact(kind="contract.http.consumes", key="c", path="ui/api.ts", start=1, end=1,
                        attrs={"method": "POST", "path": "/api/tasks"}))
    uc = build_use_cases(u, build_skeleton(u), rules)[0]
    assert uc.actors == ["User (not determined)"]
    u2 = _world()
    u2.edges.append(Edge(src="ui/api.ts::call", dst=H, line=1, kind="link", conf="exact"))
    assert build_use_cases(u2, build_skeleton(u2), rules)[0].actors == ["User (not determined)"]


def test_o3_a_getter_dependency_is_not_an_access_check():
    assert _perm_name("get_auth_redis") == ""
    assert _perm_name("require_workspace_write") == "workspace write"
    assert _perm_name("authenticate") == "authenticate"
    assert _perm_name("get_current_user") == "get current user"
    assert _perm_name("get_session", frozenset({"get_session"})) == "get session"   # it raises 401 itself


def test_o6_label_does_not_cross_classes_and_values_do_not_join():
    from api.services.wiki.understanding.model import Entry
    ui = Fact(kind="ui.field", key="f", path="ui/goal.tsx", start=1, end=1,
              attrs={"name": "milestone.title", "screen": "GoalForm", "label": "Milestone title"})
    task = _val("TaskCreate.title", "max_length", 500, path="tasks/schemas.py")
    ms = _val("milestone.title", "max_length", 500, layer="ui", path="ui/goal.tsx")
    u = Understanding(root=".", facts=[ui, task, ms])
    from api.services.wiki.understanding.labels import compute_labels
    u.labels = compute_labels(u)
    assert field_label(u, "title", [task.id]) == "Task title"          # not "Milestone title"
    assert field_label(u, "title", [ms.id]) == "Milestone title"       # the fact's own declaration
    login = [_val("LoginRequest.password", "min_length", 1, path="a/s.py"),
             _val("LoginRequest.password", "max_length", 128, path="a/s.py"),
             _val("SetupRequest.password", "min_length", 12, path="a/t.py"),
             _val("SetupRequest.password", "max_length", 128, path="a/t.py")]
    u = Understanding(root=".", facts=login)
    rules, _ = merge_rules(u, build_skeleton(u))
    asyncio.run(phrase_rules(Run.create(FakeLLM(echo=True)), rules, u, "en"))
    got = {r.owner: r.statement for r in rules if r.constraint == "min_length"}
    assert got == {"LoginRequest": "Login password must be between 1 and 128 characters long",
                   "SetupRequest": "Setup password must be between 12 and 128 characters long"}


def test_o6_same_bound_in_every_layer_is_not_an_inconsistency():
    facts = [_val("Goal.progress", "range", "0..100.0", layer="api"), _val("Goal.progress", "range", "0-100", layer="ui"),
             _val("Goal.progress", "range", [0, 100], layer="db"), _val("note", "max_length", 5, layer="ui")]
    u = Understanding(root=".", facts=facts)
    rules, unknowns = merge_rules(u, build_skeleton(u))
    assert not any(r.inconsistency for r in rules) and not unknowns
    facts[1].attrs["value"] = "0-90"
    rules, unknowns = merge_rules(Understanding(root=".", facts=facts), build_skeleton(u))
    assert any(r.inconsistency for r in rules)


def test_o4_guard_in_a_branch_carries_its_condition(tmp_path):
    (tmp_path / "m.py").write_text(
        "def f(key, x):\n    if key is not None:\n        if x > 1 or not key:\n            raise ValueError('bad')\n"
        "    if x:\n        pass\n", encoding="utf-8")
    assert branch_when(str(tmp_path), "m.py", 3, 1, "x > 1 or not key") == "key is not None"
    assert branch_when(str(tmp_path), "m.py", 4, 1, "x > 1 or not key") == "key is not None"
    assert branch_when(str(tmp_path), "m.py", 5, 1, "x") == ""
    ex = UCException(id="E1", kind="guard", outcome="bad", no_data_change=True, when="key is not None")
    assert template_sentence(ex, {"outcome": "bad", "when": "key is not None"}, "en").endswith(
        '(only when `key is not None`)')


def test_o2_a_step_never_prints_code():
    check = Step(id="S1", type="check", slots={"kind": "condition"})
    assert template_sentence(check, {"kind": "condition", "rule": ""}, "en") == \
        "The system checks a condition that the request must meet."
    tr = Step(id="S2", type="transition")
    assert "datetime" not in template_sentence(tr, {"entity": "Task", "from": "", "to": "datetime.now(UTC)"}, "en")
    assert code_like("task.revision != expected_revision") and not code_like('shows "due_at is wrong"')
    assert not code_like("Rejected: due_date and due_at are mutually exclusive",
                         {"Rejected: due_date and due_at are mutually exclusive"})
