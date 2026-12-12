"""Fix wave G: namespaced locale catalogs (G1-G5) and capability grouping on versioned APIs (G6)."""
import json
import re
from types import SimpleNamespace

import pytest
from fixture_llm import fixture_fake

from api.services.wiki.understanding.brief import _route_prefix
from api.services.wiki.understanding.files import SourceFile, _kind
from api.services.wiki.understanding.labels import text_for_key
from api.services.wiki.understanding.llm import Run, Settings
from api.services.wiki.understanding.model import Entry, Fact, Understanding
from api.services.wiki.understanding.parsers import parse_i18n
from api.services.wiki.understanding.understand import understand

pytestmark = pytest.mark.asyncio


def sf(path, text=""):
    lines = text.splitlines() or ["x"]
    return SourceFile(path, text, lines, "0" * 64, "i18n", path, False, None)


def ui(key, text, lang, path="locales/x.json"):
    return Fact(kind="ui.text", key=f"{path}:{key}", attrs={"key": key, "text": text, "lang": lang},
                path=path, start=1, end=1)


# ---- G1: file classification -------------------------------------------------

def test_g1_locale_file_with_one_directory_is_i18n():
    assert _kind("apps/web/locales/en-us/taskGoal.json") == "i18n"
    assert _kind("i18n/en.json") == "i18n"
    assert _kind("src/data/en-us/x.json") != "i18n"


# ---- G2: catalog facts ---------------------------------------------------------

def test_g2_namespaced_catalog_fact_key_and_ns():
    text = '{\n  "delete": {\n    "task": "Delete task"\n  }\n}'
    facts = parse_i18n(sf("apps/web/locales/en-us/taskGoal.json", text))
    assert len(facts) == 1
    assert facts[0].attrs == {"text": "Delete task", "lang": "en-us", "key": "taskGoal.delete.task",
                              "ns": "taskGoal", "role": "label"}
    assert facts[0].key == "apps/web/locales/en-us/taskGoal.json:delete.task"


def test_g2_plain_i18n_catalog_unchanged():
    text = '{\n  "delete": {\n    "task": "Delete task"\n  }\n}'
    facts = parse_i18n(sf("i18n/en.json", text))
    assert len(facts) == 1
    assert facts[0].attrs == {"text": "Delete task", "lang": "en", "key": "delete.task", "role": "label"}


# ---- G3-G5: key lookup -----------------------------------------------------------

def test_g5_exact_key_wins_over_namespace():
    u = Understanding(root="r", facts=[ui("delete.task", "Exact", "en"),
                                       ui("taskGoal.delete.task", "Namespaced", "en")],
                      i18n_ns={"src/a.tsx": ["taskGoal"]})
    assert text_for_key(u, "delete.task", "en", "src/a.tsx")[0] == "Exact"


def test_g5_path_namespace_resolves_key():
    u = Understanding(root="r", facts=[ui("taskGoal.delete.task", "Delete task", "en-us")],
                      i18n_ns={"src/a.tsx": ["taskGoal"]})
    assert text_for_key(u, "delete.task", "en", "src/a.tsx")[0] == "Delete task"


def test_g5_ambiguous_suffix_without_path_is_none():
    u = Understanding(root="r", facts=[ui("taskGoal.delete.task", "Delete task", "en"),
                                       ui("other.delete.task", "Remove", "en")])
    assert text_for_key(u, "delete.task", "en") is None


def test_g5_single_suffix_candidate_resolves():
    u = Understanding(root="r", facts=[ui("taskGoal.delete.task", "Delete task", "en"),
                                       ui("taskGoal.delete.task", "Delete task", "vi")])
    assert text_for_key(u, "delete.task", "en")[0] == "Delete task"


def test_g3_en_us_catalog_satisfies_wiki_en():
    u = Understanding(root="r", facts=[ui("k", "Delete", "en-us")])
    assert text_for_key(u, "k", "en")[0] == "Delete"


def test_g3_wiki_language_picks_within_primary_subtag():
    u = Understanding(root="r", facts=[ui("k", "Xoa", "vi-vi"), ui("k", "Delete", "en-us")])
    assert text_for_key(u, "k", "vi")[0] == "Xoa"
    assert text_for_key(u, "k", "fr")[0] == "Delete"


# ---- G4: namespaces used by a source file -----------------------------------------

def _responder_for(prompt: str) -> str:
    m = re.search(r'<file path="([^"]*)" lines="(\d+)-(\d+)"', prompt)
    if not m or m.group(1) != "src/Goals.tsx":
        return json.dumps({"purpose": None, "functions": [], "facts": []})
    return json.dumps({
        "purpose": "Goals page", "key_symbols": [], "side_effects": [], "notes": "",
        "functions": [{"name": "Goals", "qualified": "Goals", "start": 2, "end": 5, "calls": []}],
        "facts": [{"kind": "ui.action", "key": "Goals.delete", "attrs": {"label_key": "delete.task",
                   "screen": "Goals"}, "start": 4, "end": 4, "quote": "t('delete.task')"}],
    })


async def test_g4_understand_fills_namespaces_and_labels_action(tmp_path):
    for rel, body in {
        "src/Goals.tsx": ("import { useTranslations } from 'next-intl';\n"
                          "export function Goals() {\n"
                          "  const t = useTranslations('taskGoal');\n"
                          "  return <button>{t('delete.task')}</button>;\n"
                          "}\n"),
        "apps/web/locales/en-us/taskGoal.json": '{\n  "delete": {\n    "task": "Delete task"\n  }\n}\n',
    }.items():
        p = tmp_path / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(body, encoding="utf-8")
    run = Run.create(fixture_fake(extract=_responder_for), Settings(language="en"))
    u, _ = await understand(str(tmp_path), run)
    assert u.i18n_ns == {"src/Goals.tsx": ["taskGoal"]}
    action = u.facts_of("ui.action")[0]
    assert "Delete task" in [lb.text for lb in u.labels.get(action.id, [])]


# ---- G6: route prefix on versioned APIs -----------------------------------------------

def _prefix(path):
    fact = Fact(kind="contract.http.provides", key="GET " + path, attrs={"path": path}, path="r.py",
                start=1, end=1)
    ctx = SimpleNamespace(facts={"x": fact})
    return _route_prefix(ctx, Entry(id="e", kind="endpoint", fact="x", handler="h"))


def test_g6_unversioned_prefix_unchanged():
    assert _prefix("/api/orders/{}") == "/api/orders"
    assert _prefix("/orders/{}/items") == "/orders/{}"


def test_g6_versioned_prefix_keeps_version_segment():
    assert _prefix("/api/v1/tasks/{}") == "/api/v1/tasks"
