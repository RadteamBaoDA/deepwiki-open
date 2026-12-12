"""Fix wave K: imports across files, types a function uses, no absence sentences, writes the extraction missed."""
import pytest

from api.services.wiki.understanding.brief import build_skeleton
from api.services.wiki.understanding.files import SourceFile
from api.services.wiki.understanding.fn_pages import COVERAGE_LINE, _all_cited, _sentences
from api.services.wiki.understanding.fn_rules import merge_rules
from api.services.wiki.understanding.fn_usecases import build_use_cases
from api.services.wiki.understanding.graph import compute_type_uses, find_entries, resolve_calls
from api.services.wiki.understanding.imports import REEXPORT, parse_imports, resolve_module
from api.services.wiki.understanding.model import Call, Fact, Function, Understanding
from api.services.wiki.understanding.parsers import sniff_writes


def fn(path, q, start, end, calls=()):
    return Function(id=f"{path}::{q}", name=q.split(".")[-1], qualified=q, path=path, start=start, end=end,
                    calls=[Call(name=n, line=l) for n, l in calls])


def sf(path, text):
    lines = text.split("\n")
    return SourceFile(path, text, lines, "0" * 64, "code", path, False, None)


# ---------- K1 ----------

def test_k1_python_imports():
    text = ("import os.path\nimport a.b as c\nfrom modules.tasks import public\nfrom x.y import (\n    one,\n"
            "    two as deux,\n)\nfrom . import sib\nfrom .mod import thing\n")
    t = parse_imports("m/f.py", text)
    assert t["os.path"] == ("os.path", None) and t["os"] == ("os", None)
    assert t["c"] == ("a.b", None) and t["public"] == ("modules.tasks", "public")
    assert t["one"] == ("x.y", "one") and t["deux"] == ("x.y", "two")
    assert t["sib"] == (".", "sib") and t["thing"] == (".mod", "thing")


def test_k1_ts_imports_and_reexports():
    text = ("import d from './d';\nimport { a, b as c } from '@/modules/tasks/api';\nimport * as ns from './ns';\n"
            "import e, { f } from './e';\nimport type { T } from './t';\nexport { g } from './g';\nexport * from './all';\n")
    t = parse_imports("src/x.ts", text)
    assert t["d"] == ("./d", "default") and t["a"] == ("@/modules/tasks/api", "a")
    assert t["c"] == ("@/modules/tasks/api", "b") and t["ns"] == ("./ns", None)
    assert t["e"] == ("./e", "default") and t["f"] == ("./e", "f") and t["T"] == ("./t", "T")
    assert t[f"{REEXPORT}g:./g"] == ("./g", "g") and f"{REEXPORT}*:./all" in t
    assert parse_imports("README.md", "import a from 'b'") == {}


def test_k1_resolve_module():
    paths = {"modules/tasks/public.py", "modules/tasks/__init__.py", "core/a/util.py", "other/a/util.py",
             "web/src/modules/tasks/api.ts", "web/src/lib/index.ts", "web/src/x.ts"}
    assert resolve_module("modules.tasks.public", "modules/tasks/routes.py", paths) == "modules/tasks/public.py"
    assert resolve_module("modules.tasks", "modules/tasks/routes.py", paths) == "modules/tasks/__init__.py"
    assert resolve_module("a.util", "x.py", paths) is None  # two matches
    assert resolve_module(".public", "modules/tasks/routes.py", paths) == "modules/tasks/public.py"
    assert resolve_module("fastapi", "modules/tasks/routes.py", paths) is None
    assert resolve_module("@/modules/tasks/api", "web/src/x.ts", paths) == "web/src/modules/tasks/api.ts"
    assert resolve_module("./lib", "web/src/x.ts", paths) == "web/src/lib/index.ts"
    assert resolve_module("react", "web/src/x.ts", paths) is None


# ---------- K2: the failing shape of the real repository ----------

ROUTES = ("from fastapi import APIRouter\nfrom modules.tasks import public\nfrom modules.tasks.schemas import TaskCreate\n"
          "router = APIRouter()\n@router.post('/tasks')\ndef create_task(body: TaskCreate):\n"
          "    return public.create_task(body)\n")
PUBLIC = ("def create_task(body):\n    if not body.title:\n        raise ValueError('no title')\n"
          "    return create_task_in_uow(body)\n\ndef create_task_in_uow(body):\n    session.add(Task(title=body.title))\n")
SCHEMAS = "class TaskCreate(BaseModel):\n    title: str = Field(min_length=1)\n"
HANDLER = "modules/tasks/routes.py::create_task"
SERVICE = "modules/tasks/public.py::create_task"


def _repo():
    snap = {p: sf(p, t) for p, t in {"modules/tasks/routes.py": ROUTES, "modules/tasks/public.py": PUBLIC,
                                     "modules/tasks/schemas.py": SCHEMAS}.items()}
    fns = {f.id: f for f in [
        fn("modules/tasks/routes.py", "create_task", 6, 7, [("public.create_task", 7)]),
        fn("modules/tasks/public.py", "create_task", 1, 4, [("create_task_in_uow", 4)]),
        fn("modules/tasks/public.py", "create_task_in_uow", 6, 7)]}
    return snap, fns


def _imports(snap):
    return {p: parse_imports(p, f.text) for p, f in snap.items()}


def test_k2_module_call_reaches_the_service_not_the_caller():
    snap, fns = _repo()
    edges, st = resolve_calls(fns, _imports(snap), set(snap))
    got = {(e.src, e.dst, e.conf) for e in edges}
    assert (HANDLER, SERVICE, "exact") in got
    assert st["calls_exact"] == 1
    # without the import table: never the caller itself, and a guess at best (a second same-name function breaks it)
    fns["x/other.py::create_task"] = fn("x/other.py", "create_task", 1, 2)
    old, ost = resolve_calls(fns)
    assert (HANDLER, HANDLER) not in {(e.src, e.dst) for e in old} and ost["calls_exact"] == 0
    assert (HANDLER, SERVICE) not in {(e.src, e.dst) for e in old}


def test_k2_symbol_import_and_unresolved_module():
    snap = {"a/x.py": sf("a/x.py", "from b.svc import OrderService, run\nimport requests\n"),
            "b/svc.py": sf("b/svc.py", "x\n")}
    fns = {f.id: f for f in [
        fn("a/x.py", "go", 1, 9, [("OrderService.save", 3), ("run", 4), ("requests.get", 5), ("missing.go", 6)]),
        fn("b/svc.py", "OrderService.save", 1, 3), fn("b/svc.py", "run", 4, 5), fn("c/o.py", "get", 1, 2)]}
    edges, st = resolve_calls(fns, _imports(snap), set(snap))
    got = {(e.dst.split("::")[1], e.conf) for e in edges}
    assert got == {("OrderService.save", "exact"), ("run", "exact"), ("get", "inferred")}  # package -> old rules


def test_k2_import_of_snapshot_file_without_target_is_unknown():
    snap = {"a/x.py": sf("a/x.py", "from pkg import util\n"), "pkg/util.py": sf("pkg/util.py", "x\n")}
    fns = {f.id: f for f in [fn("a/x.py", "util2", 1, 3, [("util.nothing", 2)]), fn("z/z.py", "nothing", 1, 2)]}
    edges, st = resolve_calls(fns, _imports(snap), set(snap))
    assert edges == [] and st["calls_unknown"] == 1


def test_k2_ts_reexport_is_followed():
    snap = {"web/api/index.ts": sf("web/api/index.ts", "export { createTask } from './tasks';\n"),
            "web/api/tasks.ts": sf("web/api/tasks.ts", "x\n"),
            "web/page.ts": sf("web/page.ts", "import { createTask } from './api';\n")}
    fns = {f.id: f for f in [fn("web/page.ts", "submit", 1, 4, [("createTask", 2)]),
                             fn("web/api/tasks.ts", "createTask", 1, 3)]}
    edges, _ = resolve_calls(fns, _imports(snap), set(snap))
    assert [(e.dst, e.conf) for e in edges] == [("web/api/tasks.ts::createTask", "exact")]


def test_k2_qualified_call_never_matches_its_caller():
    fns = {f.id: f for f in [fn("a/x.py", "save", 1, 3, [("repo.save", 2)])]}
    edges, st = resolve_calls(fns)
    assert edges == [] and st["calls_unknown"] + st["calls_ambiguous"] + st["calls_inferred"] == 1


# ---------- K3 / K4: types a function uses, walks of their own ----------

def _facts():
    return [
        Fact(kind="contract.http.provides", key="POST /api/v1/tasks", path="modules/tasks/routes.py", start=5, end=7,
             fn=HANDLER, attrs={"method": "POST", "path": "/api/v1/tasks", "handler": "create_task"}),
        Fact(kind="rule.validation", key="api:TaskCreate.title.min_length", path="modules/tasks/schemas.py", start=2,
             end=2, attrs={"target": "TaskCreate.title", "constraint": "min_length", "value": 1, "layer": "api",
                           "message": "Title is required"}),
        Fact(kind="rule.guard", key="guard:no-title", path="modules/tasks/public.py", start=2, end=3, fn=SERVICE,
             attrs={"condition_text": "title is empty", "message": "A title is needed"}),
        Fact(kind="data.effect", key="effect:modules/tasks/public.py:7", path="modules/tasks/public.py", start=7, end=7,
             fn="modules/tasks/public.py::create_task_in_uow", conf="inferred",
             attrs={"entity": "Task", "op": "create", "via": "session.add(Task("}),
    ]


def _understanding(extra_facts=(), extra_files=None, extra_fns=()):
    snap, fns = _repo()
    snap.update(extra_files or {})
    for f in extra_fns:
        fns[f.id] = f
    facts = _facts() + list(extra_facts)
    imports = _imports(snap)
    edges, _ = resolve_calls(fns, imports, set(snap))
    u = Understanding(root=".", facts=facts, functions=fns, edges=edges)
    u.type_uses = compute_type_uses(fns, facts, snap, imports, set(snap))
    u.entries = find_entries(facts, fns, edges)
    return u


def test_k3_type_uses_from_import_and_parameter_type():
    u = _understanding()
    assert u.type_uses == {HANDLER: [["modules/tasks/schemas.py", "TaskCreate"]]}


def test_k3_use_case_walk_has_type_checks_service_guard_and_write():
    u = _understanding()
    rules, _ = merge_rules(u, build_skeleton(u))
    uc = build_use_cases(u, build_skeleton(u), rules)[0]
    assert u.entries[0].reach == [HANDLER, SERVICE, "modules/tasks/public.py::create_task_in_uow"]
    checks = [s for s in uc.steps if s.type == "check"]
    assert any(f.startswith("rule.validation:api:TaskCreate.title") for s in checks for f in s.facts)
    assert any(f == "rule.guard:guard:no-title" for s in checks for f in s.facts)
    assert any(s.type == "write" and s.slots["entity"] == "Task" for s in uc.steps)
    assert [s.type for s in uc.steps].index("check") < [s.type for s in uc.steps].index("write")
    assert len(uc.rules) == 2


def test_k4_rule_of_another_class_is_not_attached_by_name():
    login = ("from core.auth.schemas import LoginRequest\n@router.post('/login')\ndef login(body: LoginRequest):\n"
             "    return 1\n")
    path = "core/auth/routes.py"
    h = f"{path}::login"
    extra = [
        Fact(kind="contract.http.provides", key="POST /api/v1/auth/login", path=path, start=2, end=4, fn=h,
             attrs={"method": "POST", "path": "/api/v1/auth/login", "handler": "login"}),
        Fact(kind="rule.validation", key="api:LoginRequest.password.max_length", path="core/auth/schemas.py", start=2,
             end=2, attrs={"target": "LoginRequest.password", "constraint": "max_length", "value": 128, "layer": "api",
                           "message": "At most 128"}),
        Fact(kind="rule.validation", key="api:ResetPassword.password.min_length", path="core/auth/recovery.py",
             start=2, end=2, attrs={"target": "ResetPassword.password", "constraint": "min_length", "value": 12,
                                    "layer": "api", "message": "At least 12"}),
    ]
    files = {path: sf(path, login), "core/auth/schemas.py": sf("core/auth/schemas.py", "x\ny\n"),
             "core/auth/recovery.py": sf("core/auth/recovery.py", "x\ny\n")}
    u = _understanding(extra, files, [fn(path, "login", 3, 4)])
    rules, _ = merge_rules(u, build_skeleton(u))
    uc = next(c for c in build_use_cases(u, build_skeleton(u), rules) if c.handler == "login")
    used = {f for r in rules if r.id in uc.rules for f in r.facts}
    assert "rule.validation:api:LoginRequest.password.max_length" in used
    assert not any("ResetPassword" in f for f in used)
    assert not any("At least 12" in str(x.outcome) for x in uc.exceptions)


def test_k3_rule_capability_by_type_use():
    from api.services.wiki.understanding.model import Brief, Capability
    u = _understanding()
    brief = Brief(capabilities=[Capability(id="cap-tasks", code="TSK", name="Tasks", entries=[u.entries[0].id])])
    rules, _ = merge_rules(u, brief)
    schema_rule = next(r for r in rules if r.source == "validation")
    assert schema_rule.cap == "TSK" and schema_rule.id.startswith("BR-TSK-")


# ---------- K5: no absence sentences ----------

def test_k5_coverage_line_is_not_a_sentence_to_cite():
    assert _sentences(COVERAGE_LINE) == [] and _all_cited(COVERAGE_LINE + "\n")


# ---------- K6 ----------

SRC = """class Repo:
    def make(self, session):
        session.add(Task(title="x"))
        obj = Note(text="y")
        session.add(obj)

    async def drop(self, db):
        row = (await db.execute(select(Task).where(Task.id == 1))).scalar_one()
        await db.delete(row)
        await db.execute(
            update(Project).values(a=1))
        Legacy.objects.create(a=1)
        prisma.user.delete({ where: 1 })
        session.add(unknown_var)
"""


def test_k6_sniff_writes_idiom_table():
    snap = {"app/repo.py": sf("app/repo.py", SRC)}
    fns = {f.id: f for f in [fn("app/repo.py", "Repo.make", 2, 5), fn("app/repo.py", "Repo.drop", 7, 14)]}
    got = sorted((f.fn.split("::")[1], f.attrs["op"], f.attrs["entity"]) for f in sniff_writes(snap, fns, []))
    assert got == [("Repo.drop", "create", "Legacy"), ("Repo.drop", "delete", "Task"), ("Repo.drop", "delete", "User"),
                   ("Repo.drop", "update", "Project"), ("Repo.make", "create", "Note"), ("Repo.make", "create", "Task")]
    f = sniff_writes(snap, fns, [])[0]
    assert f.kind == "data.effect" and f.conf == "inferred" and f.key.startswith("effect:") and "via" in f.attrs


def test_k6_extracted_effect_wins_and_only_code_files():
    snap = {"app/repo.py": sf("app/repo.py", SRC), "doc.md": sf("doc.md", SRC)}
    snap["doc.md"] = SourceFile("doc.md", SRC, SRC.split("\n"), "0" * 64, "doc", "doc", False, None)
    fns = {f.id: f for f in [fn("app/repo.py", "Repo.make", 2, 5), fn("doc.md", "x", 1, 14)]}
    known = [Fact(kind="data.effect", key="k", path="app/repo.py", start=3, end=3, fn="app/repo.py::Repo.make",
                  attrs={"entity": "task", "op": "create"})]
    got = {(f.path, f.attrs["entity"]) for f in sniff_writes(snap, fns, known)}
    assert got == {("app/repo.py", "Note")}


# ---------- K5 on pages ----------

async def _page_builder(update):
    import sys
    sys.path.insert(0, "tests/backend/understanding")
    from test_und_fn_pages import _builder
    b, ucs = await _builder([])
    return b, ucs[1].model_copy(update=update)


@pytest.mark.asyncio
async def test_k5_empty_subsections_are_not_printed_and_coverage_line_ends_the_body():
    b, uc = await _page_builder({"preconditions": [], "exceptions": [], "postconditions": [], "rules": [], "steps": [],
                                 "notes": ["trigger not found in code"]})
    md = b.uc_body(uc, "##", page=True)
    for head in ("Preconditions", "Alternative and Exception Flows", "Postconditions", "Business Rules"):
        assert f"## {head}" not in md
    assert "found in code" not in md and "None found" not in md
    assert md.rstrip().endswith(COVERAGE_LINE)


@pytest.mark.asyncio
async def test_k5_complete_use_case_has_no_coverage_line():
    b, uc = await _page_builder({})
    md = b.uc_body(uc, "##", page=True)
    assert len(uc.steps) >= 2 and COVERAGE_LINE not in md
    cap_page = await b.feature(next(iter(b.cap_by_code.values())))
    assert "found in code" not in cap_page


def test_k6_function_range_that_stops_short_still_owns_its_indented_tail():
    src = "async def make(session):\n    task = Task(a=1)\n\n    x = 1\n    session.add(task)\n\n@router.get('/')\ndef other():\n    pass\n"
    snap = {"app/m.py": sf("app/m.py", src)}
    fns = {f.id: f for f in [fn("app/m.py", "make", 1, 3), fn("app/m.py", "other", 8, 9)]}
    got = [(f.fn.split("::")[1], f.attrs["entity"]) for f in sniff_writes(snap, fns, [])]
    assert got == [("make", "Task")]
    src2 = src.replace("    x = 1\n", "x = 1\n")   # a module-level line in between: the function ended
    assert sniff_writes({"app/m.py": sf("app/m.py", src2)}, fns, []) == []
