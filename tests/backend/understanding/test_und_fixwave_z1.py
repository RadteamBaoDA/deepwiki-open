"""Fix wave Z1 (live slice24 / slice14): (1) a `#n` suffix is given only to colliding validation rules and never reaches
page text; an entity declared in two files stays one entity. (2) The rollup and repo-summary prompts name a component
by its real directory (Y12 left them on the id); the id and slug stay as they are. No model is called for real."""
import pytest

from api.services.wiki.understanding.fn_pages import PageBuilder
from api.services.wiki.understanding.llm import Run, Settings
from api.services.wiki.understanding.model import Component, Fact, Understanding
from api.services.wiki.understanding.rollup import summarize_components, summarize_repo
from api.services.wiki.understanding.understand import unique_fact_keys

# ---------- 1: suffix only for colliding validation rules; never in page text ----------

def _validation(path, message, key="owner_kind_limit"):
    return Fact(kind="rule.validation", key=key, path=path, start=173, end=174, fn=None,
                attrs={"target": "export_page.owner_kind_limit", "constraint": "custom", "layer": "api",
                       "message": message})


def test_z1_1_entity_declared_in_ts_and_py_stays_one_entity():
    ts = Fact(kind="data.entity", key="Task", path="apps/web/src/modules/tasks/types.ts", start=3, end=9)
    py = Fact(kind="data.entity", key="Task", path="modules/tasks/models.py", start=10, end=30)
    unique_fact_keys([ts, py])
    assert (ts.key, py.key) == ("Task", "Task")
    assert ts.id == py.id == "data.entity:Task"


def test_z1_1_other_kinds_with_a_shared_key_keep_their_id():
    a = Fact(kind="rule.guard", key="check_owner", path="modules/goals/public.py", start=1, end=2)
    b = Fact(kind="rule.guard", key="check_owner", path="modules/tasks/public.py", start=5, end=6)
    unique_fact_keys([a, b])
    assert a.id == b.id == "rule.guard:check_owner"


def test_z1_1_colliding_validations_get_distinct_ids_and_no_suffix_in_page_text():
    facts = [_validation("modules/goals/public.py", "Goal export owner is invalid"),
             _validation("modules/tasks/public.py", "Task export owner is invalid")]
    unique_fact_keys(facts)
    assert facts[0].id != facts[1].id
    for f in facts:
        assert "#" not in f.key
        code = PageBuilder._fact_code(f)
        assert code == "export_page.owner_kind_limit (custom)"
        assert "#" not in code


# ---------- 2: rollup and repo-summary prompts name the component by its real directory ----------

GOAL_FILES = ["apps/web/src/modules/goals/proposal-review.tsx", "apps/web/src/modules/goals/api.ts",
              "apps/web/src/modules/goals/hooks/use-goal.ts"]
TASK_FILES = ["apps/web/src/modules/tasks/api.ts"]
GOALS_KEY = "apps/web/modules/goals"
TASKS_KEY = "apps/web/modules/tasks"


def _world():
    comps = {GOALS_KEY: Component(key=GOALS_KEY, unit="apps/web", files=GOAL_FILES),
             TASKS_KEY: Component(key=TASKS_KEY, unit="apps/web", files=TASK_FILES)}
    return Understanding(root="/repo", components=comps, files={}, functions={}, edges=[], facts=[], entries=[])


class Capture:
    def __init__(self, answer="{}"):
        self.prompts: list[str] = []
        self.answer = answer

    async def __call__(self, prompt, *, step, temperature=None, max_tokens=None):
        self.prompts.append(prompt)
        return self.answer


@pytest.mark.asyncio
async def test_z1_2_component_rollup_prompt_names_real_directory():
    cap = Capture()
    await summarize_components(Run.create(cap, Settings()), _world())
    text = "\n".join(cap.prompts)
    assert "apps/web/src/modules/goals" in text
    assert "apps/web/modules/goals" not in text
    assert "apps/web/src/modules/tasks" in text
    assert "apps/web/modules/tasks" not in text


@pytest.mark.asyncio
async def test_z1_2_component_rollup_keeps_id_and_maps_depends_on_back_to_id():
    cap = Capture('{"depends_on": ["apps/web/src/modules/tasks"]}')
    out = await summarize_components(Run.create(cap, Settings()), _world())
    assert set(out) == {GOALS_KEY, TASKS_KEY}
    assert out[GOALS_KEY].key == GOALS_KEY
    assert out[GOALS_KEY].depends_on == [TASKS_KEY]


@pytest.mark.asyncio
async def test_z1_2_repo_summary_prompt_names_real_directory():
    cap = Capture()
    await summarize_repo(Run.create(cap, Settings()), _world(), readme_text="")
    text = "\n".join(cap.prompts)
    assert "apps/web/src/modules/goals" in text
    assert "apps/web/modules/goals" not in text
