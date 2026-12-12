"""Fix wave B2 (re-review B, R-1..R-6): one block of tests per finding."""
import re

import pytest
from fixture_llm import fixture_understanding

from api.services.wiki.content import RepoUrlContext, _citation_link
from api.services.wiki.understanding.brief import build_skeleton
from api.services.wiki.understanding.fake import FakeLLM
from api.services.wiki.understanding.fn_pages import FnPage, find_leaks, fix_leaks, llm_part, render_citations
from api.services.wiki.understanding.fn_phrase import _mentions, _vocab, allowed_tokens, slot_check
from api.services.wiki.understanding.fn_rules import merge_rules
from api.services.wiki.understanding.fn_usecases import build_use_cases
from api.services.wiki.understanding.graph import find_entries
from api.services.wiki.understanding.llm import Run
from api.services.wiki.understanding.model import Brief, Fact, Function, Understanding

pytestmark = pytest.mark.asyncio

C = "[backend/src/main/java/com/acme/order/service/OrderService.java:36-38]()"


def _page(md: str, key: str = "fn-uc--UC-ORD-02", section: str = "Use Cases") -> FnPage:
    return FnPage(key=key, title="t", section=section, importance="high", files=[], issues=[], md=md)


# ---------- R-6: citations with bracket and parenthesis segments are not leaks ----------

async def test_r6_bracket_and_paren_citation_is_not_a_leak():
    u, snap, _ = await fixture_understanding()
    p = "apps/web/src/app/(workspace)/tasks/[id]/page.tsx"
    snap = dict(snap)
    snap[p] = next(iter(snap.values()))
    cite = f"[{p}:3-5]()"
    md = f"## Main Flow\n\n1. The user opens the task page. {cite}\n\n## Traceability\n\n| a | b |\n"
    assert find_leaks(md, u, snap) == []
    out = await fix_leaks(Run.create(FakeLLM({"repair": "unused"})), _page(md), u, snap)
    assert cite in out.md and out.stats == {"fixed": 0, "replaced": 0}


# ---------- R-5: render_citations is the developer wiki's helper ----------

async def test_r5_render_citations_equals_developer_helper():
    gh = RepoUrlContext(type="github", repo_url="https://github.com/o/r", default_branch="main")
    gl = RepoUrlContext(type="gitlab", repo_url="https://gitlab.com/o/r", default_branch="main")
    assert render_citations("Text [src/a.py:1-2]().", gh) == \
        "Text " + _citation_link("src/a.py", "1", "2", gh) + "."
    assert render_citations("[src/a.py:7]()", gh) == _citation_link("src/a.py", "7", None, gh)
    assert render_citations("[src/a.py:1-2]()", gl) == _citation_link("src/a.py", "1", "2", gl)
    local = RepoUrlContext(type="local", repo_url=None, default_branch="main")
    assert render_citations("Text [src/a.py:1-2]().", local) == "Text [src/a.py:1-2]()."


# ---------- R-3: inflection and common words in the matcher ----------

def test_r3_inflected_forms_are_mentions():
    assert _mentions("Users create tasks", "user") is False           # stored lower-case: exact case only
    assert _mentions("users create tasks", "user")
    assert _mentions("Each user sees open tasks", "user")
    assert _mentions("The task is completed.", "COMPLETE")
    assert _mentions("Orders are canceled.", "CANCELED")
    assert not _mentions("superuser", "user")                          # word boundary still holds


def test_r3_common_words_match_only_in_stored_case():
    assert _mentions("status NEW", "NEW")
    assert not _mentions("a new task", "NEW")
    assert _mentions("a new task", "new")                              # stored as "new": exact case matches


async def test_r3_llm_part_keeps_paraphrases_of_records():
    records = [("TaskFlow lets teams manage tasks.", ["a.py:1-3"]),
               ("users create tasks, assign them and mark them complete.", ["b.py:1-3"])]
    answer = ("A user creates a new task [E2]. Each user sees open tasks [E2]. "
              "Completed tasks are archived [E2].")
    vocab = ({"COMPLETE"}, {"user", "admin"})
    text, removed = await llm_part(Run.create(FakeLLM({"fn.page": answer})), "x", "", records, "en", vocab)
    assert removed == 0
    assert "A user creates a new task." in text and "Completed tasks are archived." in text


# ---------- R-2: state vocabulary from status fields and transitions ----------

def _task_understanding() -> Understanding:
    facts = [
        Fact(kind="data.enum", key="UserRole", path="m.py", start=1, end=3, attrs={"values": ["user", "admin"]}),
        Fact(kind="data.enum", key="Priority", path="m.py", start=4, end=6, attrs={"values": ["low", "medium", "high"]}),
        Fact(kind="data.enum", key="TaskStatus", path="m.py", start=7, end=9,
             attrs={"values": ["todo", "in_progress", "done"]}),
        Fact(kind="data.entity", key="User", path="m.py", start=10, end=14,
             attrs={"fields": [{"name": "email", "type": "str"}, {"name": "role", "type": "UserRole"}]}),
        Fact(kind="data.entity", key="Task", path="m.py", start=15, end=20,
             attrs={"fields": [{"name": "priority", "type": "Priority"}, {"name": "status", "type": "TaskStatus"}]}),
        Fact(kind="rule.state_transition", key="Task.status:todo->blocked", path="m.py", start=21, end=21,
             attrs={"entity": "Task", "field": "status", "from": ["todo"], "to": "blocked"}),
    ]
    return Understanding(root=".", facts=facts)


def test_r2_vocab_states_are_status_values_and_transitions():
    u = _task_understanding()
    states, _ = _vocab(build_skeleton(u), u)
    assert {"todo", "in_progress", "done", "blocked"} <= states
    assert not {"high", "low", "medium", "user", "admin"} & states
    allowed = {"numbers": set(), "messages": set(), "states": set(), "roles": set()}
    assert not slot_check("The task is in progress.", allowed, all_states=states, all_roles=set())


# ---------- R-1: a repaired free-text section must keep every sentence cited ----------

async def test_r1_repair_with_uncited_sentences_is_rejected():
    u, snap, _ = await fixture_understanding()
    md = f"## Purpose and Scope\n\nManagers approve orders through OrderService.approve. {C}\n\n## Traceability\n\n| a | b |\n"
    rep = (f"## Purpose and Scope\n\nManagers approve orders. {C} Sales clerks can also delete any order at any time. "
           f"Administrators bypass the stock check.\n")
    out = await fix_leaks(Run.create(FakeLLM({"repair": rep})), _page(md, "fn-overview", "System"), u, snap)
    assert "Sales clerks" not in out.md and "Administrators bypass" not in out.md
    assert out.stats == {"fixed": 0, "replaced": 1}


async def test_r1_cited_repair_is_accepted():
    u, snap, _ = await fixture_understanding()
    md = f"## Purpose and Scope\n\nManagers approve orders through OrderService.approve. {C}\n\n## Traceability\n\n| a | b |\n"
    rep = f"## Purpose and Scope\n\nManagers approve orders through the order service. {C}\n"
    out = await fix_leaks(Run.create(FakeLLM({"repair": rep})), _page(md, "fn-overview", "System"), u, snap)
    assert "Managers approve orders through the order service." in out.md
    assert out.stats == {"fixed": 1, "replaced": 0}


# ---------- R-4: FastAPI request models linked through the handler's source ----------

def _fastapi_understanding(root: str) -> Understanding:
    h = "app/routers/tasks.py::create_task"
    facts = [
        Fact(kind="contract.http.provides", key="POST /tasks", path="app/routers/tasks.py", start=3, end=3, fn=h,
             attrs={"method": "POST", "path": "/tasks", "handler": "create_task"}),
        Fact(kind="rule.validation", key="api:TaskCreate.title.max_length", path="app/schemas.py", start=5, end=5,
             attrs={"target": "TaskCreate.title", "constraint": "max_length", "value": 100, "layer": "api",
                    "message": "Title is too long"}),
        Fact(kind="data.entity", key="Task", path="app/models.py", start=3, end=9,
             attrs={"fields": [{"name": "title", "type": "str"}]}),
        Fact(kind="data.effect", key="Task.create", path="app/routers/tasks.py", start=5, end=5, fn=h,
             attrs={"entity": "Task", "op": "create"}),
    ]
    functions = {h: Function(id=h, name="create_task", qualified="create_task", path="app/routers/tasks.py",
                             start=4, end=5)}
    return Understanding(root=root, facts=facts, functions=functions,
                         entries=find_entries(facts, functions, []))


async def test_r4_fastapi_body_model_gives_inputs_and_validation(tmp_path):
    (tmp_path / "app" / "routers").mkdir(parents=True)
    (tmp_path / "app" / "routers" / "tasks.py").write_text(
        "from fastapi import APIRouter\nrouter = APIRouter()\n@router.post('/tasks')\n"
        "def create_task(task: TaskCreate):\n    return save(task)\n", encoding="utf-8")
    u = _fastapi_understanding(str(tmp_path))
    rules, _ = merge_rules(u, Brief())
    uc = build_use_cases(u, build_skeleton(u), rules)[0]
    assert uc.inputs == ["title"]
    assert "validate_input" in [s.type for s in uc.steps]
    assert any(x.kind == "validation" and x.field == "title" for x in uc.exceptions)


async def test_r4_body_model_not_in_handler_source_is_not_an_input(tmp_path):
    (tmp_path / "app" / "routers").mkdir(parents=True)
    (tmp_path / "app" / "routers" / "tasks.py").write_text(
        "from fastapi import APIRouter\nrouter = APIRouter()\n@router.post('/tasks')\n"
        "def create_task(payload: dict):\n    return save(payload)\n", encoding="utf-8")
    u = _fastapi_understanding(str(tmp_path))
    rules, _ = merge_rules(u, Brief())
    uc = build_use_cases(u, build_skeleton(u), rules)[0]
    assert uc.inputs == []
