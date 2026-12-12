"""Fixture fake LLM: canned per-file extraction for tests/fixtures/order_app, plus stage-1 helpers."""
import json
import re
from pathlib import Path

from api.services.wiki.understanding.fake import FakeLLM
from api.services.wiki.understanding.llm import Run, Settings
from api.services.wiki.understanding.understand import understand

FIXTURES = Path(__file__).parents[2] / "fixtures"
FIXTURE_ROOT = str(FIXTURES / "order_app")
GOLDEN = json.loads((FIXTURES / "order_app.golden.json").read_text(encoding="utf-8"))
CANNED = json.loads((FIXTURES / "order_app.extraction.json").read_text(encoding="utf-8"))
_FILE_TAG = re.compile(r'<file path="([^"]*)" lines="(\d+)-(\d+)"')


def _first(lines: list[str], needle: str, lo: int = 1, hi: int | None = None) -> int:
    hi = len(lines) if hi is None else hi
    for i in range(lo, hi + 1):
        if needle in lines[i - 1]:
            return i
    raise AssertionError(f"anchor not found: {needle}")


def materialize(entry: dict, lines: list[str]) -> dict:
    functions = []
    for fn in entry.get("functions", []):
        start = _first(lines, fn["from"])
        end = start + fn["len"] - 1
        calls = [{"name": name, "line": _first(lines, anchor, start, end)} for name, anchor in fn["calls"]]
        functions.append({"name": fn["q"].split(".")[-1], "qualified": fn["q"], "start": start, "end": end,
                          "calls": calls})
    facts = []
    for fact in entry.get("facts", []):
        start = _first(lines, fact["quote"])
        facts.append({"kind": fact["kind"], "key": fact["key"], "attrs": fact.get("attrs", {}),
                      "start": start, "end": start + fact.get("len", 1) - 1, "quote": fact["quote"]})
    return {"purpose": entry.get("purpose"), "key_symbols": entry.get("key_symbols", []),
            "side_effects": [], "notes": "", "functions": functions, "facts": facts}


def extract_responder(prompt: str) -> str:
    m = _FILE_TAG.search(prompt)
    path, a, b = m.group(1), int(m.group(2)), int(m.group(3))
    if path not in CANNED:
        return json.dumps({"purpose": None, "functions": [], "facts": []})
    lines = (Path(FIXTURE_ROOT) / path).read_text(encoding="utf-8").splitlines()
    out = materialize(CANNED[path], lines)
    out["functions"] = [x for x in out["functions"] if a <= x["start"] <= b]
    out["facts"] = [x for x in out["facts"] if a <= x["start"] <= b]
    return json.dumps(out)


def fixture_fake(**script) -> FakeLLM:
    return FakeLLM({"extract": extract_responder, **script}, echo=True)


async def fixture_understanding(settings: Settings | None = None, **kw):
    run = Run.create(fixture_fake(), settings or Settings(language="vi"))
    u, snap = await understand(FIXTURE_ROOT, run, **kw)
    return u, snap, run


def q(u, fid: str) -> str:
    return u.functions[fid].qualified
