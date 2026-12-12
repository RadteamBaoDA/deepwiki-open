"""Fix wave N: one machine per (entity, field), states from an enumeration found by code, free assignment."""
import sys

import pytest

from api.services.wiki.understanding.files import SourceFile
from api.services.wiki.understanding.fn_rules import (
    Rule,
    StateMachine,
    build_state_machines,
    label_transitions,
    merge_rules,
)
from api.services.wiki.understanding.model import Brief, Call, Fact, Function, Understanding
from api.services.wiki.understanding.parsers import sniff_assigns, sniff_enums


def sf(path, text):
    return SourceFile(path, text, text.split("\n"), "0" * 64, "code", path, False, None)


def fn(path, q, start, end):
    return Function(id=f"{path}::{q}", name=q, qualified=q, path=path, start=start, end=end, calls=[Call(name="x", line=start)])


def ent(key, path, fields, table=None):
    return Fact(kind="data.entity", key=key, path=path, start=1, end=9, attrs={"fields": fields, **({"table": table} if table else {})})


def enum(key, path, values):
    return Fact(kind="data.enum", key=key, path=path, start=1, end=1, attrs={"values": values})


# ---------- N2a: enum sniffer ----------

PY = '''from typing import Literal
from enum import Enum, StrEnum

TaskStatus = Literal["inbox", "todo",
                     "done"]
Mode = Literal["a"]


class Color(str, Enum):
    RED = "red"
    BLUE = 'blue'
    SIZE = 3


class Kind(StrEnum):
    ONE = "one"
    TWO = "two"

class Other:
    X = "x"
'''
TS = '''export type Phase =
  | 'open'
  | 'closed'; // trailing
type Mixed = 'a' | number;
export enum Level { Low = 'low', High = "high" }
type Alias = string;
'''


def test_n2a_python_and_ts_enums():
    snap = {"m.py": sf("m.py", PY), "t.ts": sf("t.ts", TS)}
    got = {f.key: (f.attrs["values"], f.start, f.end, f.conf, f.kind) for f in sniff_enums(snap, [])}
    assert got["TaskStatus"] == (["inbox", "todo", "done"], 4, 5, "inferred", "data.enum")
    assert got["Color"][0] == ["red", "blue"] and got["Kind"][0] == ["one", "two"]
    assert got["Phase"][0] == ["open", "closed"] and (got["Phase"][1], got["Phase"][2]) == (1, 3)
    assert got["Level"][0] == ["low", "high"]
    assert not {"Mode", "Mixed", "Alias", "Other"} & set(got)   # one value, mixed, plain alias, plain class


def test_n2a_extracted_enum_wins():
    snap = {"m.py": sf("m.py", PY)}
    known = [enum("TaskStatus", "x.ts", ["inbox"])]
    assert "TaskStatus" not in {f.key for f in sniff_enums(snap, known)}


# ---------- N4: free assignment ----------

SRC = '''def patch(task, payload):
    task.status = payload.status
    task.title = payload.title
    if task.status == "x":
        pass


def finish(task):
    task.status = "done"
    goal_row.status = "paused"


def make(session, payload):
    session.add(Task(title="a", status=payload.status))
    session.add(Task(title="b", status="inbox"))
    session.add(TaskCreate(status=payload.status))


def bulk(session, ids):
    stmt = (
        update(Task)
        .where(Task.id.in_(ids))
        .values(status="cancelled")
    )
    session.execute(stmt)
'''
TSRC = '''function save(x) {
  return prisma.task.update({
    where: { id: 1 },
    data: { status: x.next, title: 'a' },
  });
}
'''


def _assigns(extra=()):
    facts = [ent("Task", "m.py", [{"name": "status"}]), *extra]
    snap = {"m.py": sf("m.py", SRC), "s.ts": sf("s.ts", TSRC)}
    fns = {f.id: f for f in [fn("m.py", "patch", 1, 6), fn("m.py", "finish", 9, 11), fn("m.py", "make", 14, 17),
                             fn("m.py", "bulk", 20, 26), fn("s.ts", "save", 1, 6)]}
    return sniff_assigns(snap, fns, facts), facts


def test_n4_idioms_and_unresolved():
    out, _ = _assigns()
    got = sorted((f.fn.split("::")[1], f.kind, f.attrs.get("to"), f.attrs.get("on_create")) for f in out)
    assert got == [("bulk", "rule.state_transition", "cancelled", None),
                   ("finish", "rule.state_transition", "done", None),
                   ("make", "state.assign", None, True),
                   ("patch", "state.assign", None, False),
                   ("save", "state.assign", None, False)]   # `goal_row`, `TaskCreate` and constructor literals: no fact
    a = next(f for f in out if f.kind == "state.assign" and f.fn.endswith("patch"))
    assert a.attrs == {"entity": "Task", "field": "status", "function": "m.py::patch", "on_create": False}
    assert a.conf == "inferred" and a.key == "assign:m.py:2"
    t = next(f for f in out if f.kind == "rule.state_transition" and f.fn.endswith("finish"))
    assert t.attrs == {"entity": "Task", "field": "status", "to": "done"} and t.key == "transition:m.py:9"


def test_n4_extracted_transition_wins():
    known = Fact(kind="rule.state_transition", key="k", path="m.py", start=9, end=9, fn="m.py::finish",
                 attrs={"entity": "Task", "field": "status", "to": "done"})
    out, _ = _assigns([known])
    assert "finish" not in {f.fn.split("::")[1] for f in out}


def test_n4_enum_member_value():
    src = "def f(task):\n    task.status = Status.DONE\n"
    facts = [ent("Task", "m.py", []), Fact(kind="data.enum", key="Status", path="e.py", start=1, end=3,
                                           attrs={"values": ["done", "open"], "members": {"DONE": "done"}})]
    out = sniff_assigns({"m.py": sf("m.py", src)}, {"m.py::f": fn("m.py", "f", 1, 2)}, facts)
    assert [(f.kind, f.attrs["to"]) for f in out] == [("rule.state_transition", "done")]


# ---------- N1 / N2b / N3: machines ----------

def _tr(entity, field, to, frm=None, rid="BR-X-01"):
    return Rule(id=rid, source="transition", merge_key=f"{entity}{field}{to}", entity=entity, field=field,
                from_=[frm] if frm else [], to=to, cls="state")


def test_n1_one_machine_per_entity_field_with_enum_order_and_initial():
    u = Understanding(root=".", facts=[
        ent("Task", "ui/types.ts", [{"name": "status", "type": "TaskStatus"}]),
        ent("Task", "orm/models.py", [{"name": "status", "type": "str", "default": "inbox"},
                                      {"name": "deleted_at", "type": "datetime | None"}], table="tasks"),
        enum("TaskStatus", "ui/types.ts", ["inbox", "todo", "in_progress", "done"]),
    ])
    rules = [_tr("Task", "deleted_at", "datetime.now(UTC)", rid="BR-X-02"), _tr("Task", "status", "done", rid="BR-X-03")]
    ms = build_state_machines(u, rules)
    assert [(m.entity, m.field) for m in ms] == [("Task", "status")]
    assert ms[0].states == ["inbox", "todo", "in_progress", "done"] and ms[0].initial == "inbox"
    assert [t["to"] for t in ms[0].transitions] == ["done"]


def test_n2b_lookup_by_table_field_and_entity_field():
    u = Understanding(root=".", facts=[
        ent("Goal", "m.py", [{"name": "status", "type": "Mapped[str]"}], table="goals"),
        enum("goals.status", "m.py", ["active", "paused"]),
        ent("Order", "o.py", [{"name": "status", "type": "Optional[str]"}]),
        enum("OrderStatus", "o.py", ["new", "paid"]),
        ent("Cart", "c.py", [{"name": "state", "type": "CartState | None"}]),
        enum("CartState", "c.py", ["open", "closed"]),
    ])
    got = {m.entity: m.states for m in build_state_machines(u, [])}
    assert got == {"Goal": ["active", "paused"], "Order": ["new", "paid"], "Cart": ["open", "closed"]}


def test_n3_not_a_lifecycle():
    u = Understanding(root=".", facts=[
        ent("Task", "m.py", [{"name": "deleted_at", "type": "str"}, {"name": "status", "type": "str"}]),
        ent("User", "u.py", [{"name": "role", "type": "Role"}]), enum("Role", "u.py", ["a", "b"]),
    ])
    rules = [_tr("Task", "deleted_at", "None"), _tr("Task", "deleted_at", "datetime.now(UTC)", rid="BR-X-02")]
    assert build_state_machines(u, rules) == []   # `status` has no states, no transition and no initial value
    u.facts.append(enum("TaskDeleted", "m.py", []))
    r = [_tr("User", "role", "a", rid="BR-X-03")]
    assert [(m.entity, m.field) for m in build_state_machines(u, r)] == [("User", "role")]   # enum + a transition


def test_n4_free_in_from_use_case_walk():
    u = Understanding(root=".", facts=[
        ent("Task", "m.py", [{"name": "status", "type": "str", "default": "inbox"}]),
        Fact(kind="state.assign", key="assign:m.py:2", path="m.py", start=2, end=2, fn="m.py::patch",
             attrs={"entity": "Task", "field": "status", "function": "m.py::patch", "on_create": False}),
        Fact(kind="state.assign", key="assign:m.py:9", path="m.py", start=9, end=9, fn="m.py::make",
             attrs={"entity": "Task", "field": "status", "function": "m.py::make", "on_create": True}),
    ])
    ms = build_state_machines(u, [])

    class UC:
        def __init__(self, i, reach):
            self.id, self.reach, self.rules = i, reach, []

    label_transitions(ms, [UC("UC-1", ["m.py::patch"]), UC("UC-2", ["m.py::make"])])
    assert ms[0].free_in == ["UC-1"] and ms[0].assign_fns == ["m.py::patch"]
    assert ms[0].evidence == ["state.assign:assign:m.py:2"]


# ---------- N5 / N6: the page ----------

@pytest.mark.asyncio
async def test_n5_n6_lifecycle_page_parts():
    sys.path.insert(0, "tests/backend/understanding")
    from test_und_fn_pages import _builder
    b, ucs = await _builder([])
    b.uc_by_id["UC-ORD-02"] = ucs[1]
    free = StateMachine(entity="Order", field="status", states=["PENDING", "APPROVED"], initial="PENDING",
                        free_in=["UC-ORD-02"], assign_fns=["f"])
    md = await b.lifecycle_page(free)
    assert "- PENDING (initial)" in md and "- APPROVED" in md
    assert "The server accepts any of the states above when the status is changed in:" in md and "A screen may offer fewer values." in md and "The analysed code sets no order between the states." in md
    assert "## Diagram" not in md and "## Traceability" not in md and "### " not in md   # no transition: none of them
    guard = Rule(id="BR-ORD-99", source="guard", merge_key="g", cls="state", entity="Order",
                 condition_text='order.status != "APPROVED"', statement="Only approved orders ship")
    b.rules = [guard]
    md = await b.lifecycle_page(free)
    assert "## Rules That Depend on the State" in md and "- BR-ORD-99: Only approved orders ship" in md
    assert "Restrictions are listed under Rules That Depend on the State." in md
    assert "no order between" not in md
    b.rules = []
    empty = StateMachine(entity="Order", field="status", states=["A"])
    md = await b.lifecycle_page(empty)
    assert "## Changes of State" not in md and "## Rules That Depend" not in md and "## Diagram" not in md


@pytest.mark.asyncio
async def test_n1_page_ids():
    sys.path.insert(0, "tests/backend/understanding")
    from test_und_fn_pages import _builder
    b, _ = await _builder([])
    b.machines = [StateMachine(entity="A", field="status", states=["x"]), StateMachine(entity="B", field="status", states=["x"]),
                  StateMachine(entity="B", field="phase", states=["y"])]
    assert [s.key for s in b.shells() if s.section == "Lifecycles"] == [
        "fn-lifecycle--A", "fn-lifecycle--B-status", "fn-lifecycle--B-phase"]
