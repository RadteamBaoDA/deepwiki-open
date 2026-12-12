import pytest
from fixture_llm import fixture_understanding, GOLDEN, q
pytestmark = pytest.mark.asyncio

async def test_stage1_golden():
    u, snap, run = await fixture_understanding()
    assert sorted(u.components) == GOLDEN["components"]
    assert sorted(f.key for f in u.facts_of("contract.http.provides")) == GOLDEN["endpoints"]
    assert sorted([q(u, e.src), q(u, e.dst)] for e in u.edges if e.kind == "link") == GOLDEN["links"]
    assert [{"id": e.id, "write": e.write, "entities": e.entities} for e in u.entries] == GOLDEN["entries"]
    for qual, text in GOLDEN["labels_in_top3"]:                                  # AC-70
        assert text in [l.text for l in u.labels[u.fn_by_qualified(qual).id]], (qual, text)
    t = u.facts_of("test.case")[0]
    assert [q(u, x) for x in t.attrs["targets"]] == GOLDEN["test_targets"]["shouldRejectWhenStockEmpty"]
    b = u.brief
    assert [[a.name, a.kind] for a in b.actors] == GOLDEN["actors"]
    assert [{"id": c.id, "code": c.code, "primary_entity": c.primary_entity, "entries": sorted(c.entries)}
            for c in b.capabilities] == GOLDEN["capabilities"]
    assert [{"name": e.name, "states": e.states} for e in b.entities] == GOLDEN["entities"]
    assert [[x.name, x.kind] for x in b.external_systems] == GOLDEN["external_systems"]
    assert [[k.kind, k.subject] for k in b.unknowns] == GOLDEN["brief_unknowns"]
    assert u.stats["facts_dropped_ungrounded"] == 0 and u.stats["facts_dropped_short_quote"] == 0

async def test_stage1_top_thing_label():
    u, _, _ = await fixture_understanding()
    thing = [l for l in u.labels["data.entity:Order"] if l.cls == "thing"]
    assert thing[0].text == GOLDEN["top_thing_label"]["Order"]

async def test_stage1_without_readme():
    u, snap, _ = await fixture_understanding(readme=False)
    assert "README.md" not in snap and sorted(u.components) == GOLDEN["components"]

async def test_stage1_prompt_sizes():
    _, _, run = await fixture_understanding()
    assert run.meter.summary()["extract"]["max_in"] <= 8000                     # FA App. A: largest prompt ≤ 8K
