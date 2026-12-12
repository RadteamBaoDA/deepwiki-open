import pytest

from api.services.wiki.understanding.brief import build_skeleton
from api.services.wiki.understanding.fn_rules import merge_rules
from api.services.wiki.understanding.fn_usecases import build_use_cases
from api.services.wiki.understanding.graph import find_entries
from api.services.wiki.understanding.model import Brief, Entry, Fact, Function, Understanding
from fixture_llm import GOLDEN, fixture_understanding

pytestmark = pytest.mark.asyncio


async def test_fixture_use_cases_golden():                              # AC-74
    u, _, _ = await fixture_understanding()
    rules, _ = merge_rules(u, u.brief)
    ucs = build_use_cases(u, u.brief, rules)
    for want, uc in zip(GOLDEN["use_cases"], ucs, strict=True):
        have = uc.model_dump()
        for k in ("id", "kind", "handler", "actors", "inputs", "preconditions", "postconditions", "screen", "entity", "entries"):
            if k in want:
                assert have[k] == want[k], (uc.id, k)
        if "steps" in want:
            assert [{"type": s.type, **{k: s.slots.get(k) for k in w if k != "type"}} for s, w in zip(uc.steps, want["steps"], strict=True)] == want["steps"]
            assert [{k: getattr(e, k) for k in w} for e, w in zip(uc.exceptions, want["exceptions"], strict=True)] == want["exceptions"]


def test_backend_only_use_cases():                                     # AC-81, Review Focus 7
    # endpoint POST /api/reports (handler ReportController.create -> data.effect create Report),
    # job.scheduled nightly in Cleaner.run (-> data.effect delete Report)
    ctrl = "app/ReportController.java::ReportController.create"
    cleaner = "app/Cleaner.java::Cleaner.run"
    facts = [
        Fact(kind="contract.http.provides", key="POST /api/reports", path="app/ReportController.java",
             start=5, end=8, attrs={"method": "POST", "path": "/api/reports", "handler": "ReportController.create"}),
        Fact(kind="data.effect", key="Report.create.save", path="app/ReportController.java", start=6, end=6,
             fn=ctrl, attrs={"entity": "Report", "op": "create"}),
        Fact(kind="job.scheduled", key="Cleaner.run:nightly", path="app/Cleaner.java", start=3, end=3,
             fn=cleaner, attrs={"handler": "Cleaner.run", "cron": "0 2 * * *"}),
        Fact(kind="data.effect", key="Report.delete.purge", path="app/Cleaner.java", start=5, end=5,
             fn=cleaner, attrs={"entity": "Report", "op": "delete"}),
    ]
    functions = {
        ctrl: _fn(ctrl, "ReportController.create", "app/ReportController.java", 5, 8),
        cleaner: _fn(cleaner, "Cleaner.run", "app/Cleaner.java", 2, 6),
    }
    u_backend = Understanding(root=".", facts=facts, functions=functions,
                              entries=find_entries(facts, functions, []))
    ucs = build_use_cases(u_backend, build_skeleton(u_backend), [])
    assert [(uc.kind, uc.actors, uc.steps[0].type) for uc in ucs] == [("command", ["External client"], "actor_action"),
                                                                       ("command", ["Timer"], "actor_action")]
    assert all(uc.inputs == [] and uc.screen is None for uc in ucs)


def test_check_steps_merge_over_12():
    # handler walking 14 distinct non-status guards and one write
    handler = "app/s.py::Svc.run"
    facts = [Fact(kind="rule.guard", key=f"Svc.run:g{i}", path="app/s.py", start=10 + i, end=10 + i, fn=handler,
                  attrs={"condition_text": f"x{i}", "message": f"Rule {i}", "subjects": [f"v{i}"]})
             for i in range(14)]
    facts.append(Fact(kind="data.effect", key="Order.create.save", path="app/s.py", start=30, end=30,
                      fn=handler, attrs={"entity": "Order", "op": "create"}))
    functions = {handler: _fn(handler, "Svc.run", "app/s.py", 9, 40)}
    u = Understanding(root=".", facts=facts, functions=functions,
                      entries=[_job_entry(handler)])
    rules, _ = merge_rules(u, Brief())
    uc = build_use_cases(u, Brief(), rules)[0]
    # L4: at most 3 guard checks stay main-flow steps; the other guards are exceptions and rules only
    assert len(uc.steps) <= 12 and sum(1 for s in uc.steps if s.type == "check") == 3
    assert len(uc.exceptions) == 14 and len(uc.rules) == 14


async def test_ids_stable_after_rename():                              # AC-83
    u, _, _ = await fixture_understanding()
    rules, _ = merge_rules(u, u.brief)
    a = [uc.id for uc in build_use_cases(u, u.brief, rules)]
    assert a == [uc.id for uc in build_use_cases(u, u.brief, rules)]
    # renaming OrderListComponent#search -> #find keeps the capability id (query use case id stays UC-ORD-03)
    text = (u.model_dump_json().replace("OrderListComponent#search", "OrderListComponent#find")
            .replace("OrderListComponent.search", "OrderListComponent.find").replace('"search"', '"find"'))
    u2 = Understanding.model_validate_json(text)
    rules2, _ = merge_rules(u2, build_skeleton(u2))
    ucs2 = build_use_cases(u2, build_skeleton(u2), rules2)
    assert [uc.id for uc in ucs2] == ["UC-ORD-01", "UC-ORD-02", "UC-ORD-03"]
    assert ucs2[2].entries == ["ui_action:OrderListComponent#find"]


def _fn(fid: str, qualified: str, path: str, start: int, end: int):
    return Function(id=fid, name=qualified.split(".")[-1], qualified=qualified, path=path, start=start, end=end)


def _job_entry(handler: str):
    return Entry(id="job:Svc.run:nightly", kind="job", fact="job.scheduled:Svc.run:nightly", handler=handler,
                 reach=[handler], write=True, entities={"Order": 2})


def _chain_model(n: int, last_effect_at: int):
    from api.services.wiki.understanding.model import Edge
    chain = [f"a.py::F{i}" for i in range(n)]
    functions = {c: _fn(c, f"Svc.F{i}", "a.py", i * 10 + 1, i * 10 + 9) for i, c in enumerate(chain)}
    edges = [Edge(src=chain[i], dst=chain[i + 1], line=i * 10 + 2, kind="call", conf="exact") for i in range(n - 1)]
    facts = [Fact(kind="contract.http.provides", key="POST /x", path="a.py", start=1, end=1,
                  attrs={"method": "POST", "path": "/x", "handler": "Svc.F0"}),
             Fact(kind="data.effect", key="Order.create.F1", path="a.py", start=13, end=13, fn=chain[1],
                  attrs={"entity": "Order", "op": "create"}),
             Fact(kind="data.effect", key="Audit.delete.deep", path="a.py", start=last_effect_at * 10 + 3,
                  end=last_effect_at * 10 + 3, fn=chain[last_effect_at], attrs={"entity": "Audit", "op": "delete"})]
    return Understanding(root=".", facts=facts, functions=functions, edges=edges,
                         entries=find_entries(facts, functions, edges))


def test_i2_use_case_walk_stops_at_entry_reach():                       # review I-2
    u = _chain_model(10, 8)
    assert len(u.entries[0].reach) == 7
    uc = build_use_cases(u, build_skeleton(u), [])[0]
    assert len(uc.reach) == 7
    assert [s.slots.get("entity") for s in uc.steps if s.type == "write"] == ["Order"]


def test_i5_text_success_message_without_key():                         # review I-5
    handler = "a.py::Svc.run"
    facts = [Fact(kind="contract.http.provides", key="POST /x", path="a.py", start=1, end=1,
                  attrs={"method": "POST", "path": "/x", "handler": "Svc.run"}),
             Fact(kind="data.effect", key="Order.create.s", path="a.py", start=3, end=3, fn=handler,
                  attrs={"entity": "Order", "op": "create"}),
             Fact(kind="ui.message", key="Saved", path="a.py", start=4, end=4, fn=handler,
                  attrs={"text": "Saved", "severity": "success"})]
    functions = {handler: _fn(handler, "Svc.run", "a.py", 2, 6)}
    u = Understanding(root=".", facts=facts, functions=functions, entries=find_entries(facts, functions, []))
    uc = build_use_cases(u, build_skeleton(u), [])[0]
    assert uc.steps[-1].type == "result" and uc.steps[-1].slots["message"] == "Saved"


def test_i6_endpoint_trigger_and_inputs():                               # review I-6
    ctrl = "app/C.java::C.create"
    facts = [Fact(kind="contract.http.provides", key="POST /api/reports", path="app/C.java", start=5, end=8,
                  attrs={"method": "POST", "path": "/api/reports", "handler": "C.create", "request_type": "ReportReq"}),
             Fact(kind="rule.validation", key="api:ReportReq.title.required", path="app/C.java", start=6, end=6, fn=ctrl,
                  attrs={"target": "ReportReq.title", "constraint": "required", "layer": "api", "message": "Title required"}),
             Fact(kind="rule.validation", key="api:ReportReq.owner.required", path="app/R.java", start=2, end=2,
                  attrs={"target": "ReportReq.owner", "constraint": "required", "layer": "api", "message": "Owner required"}),
             Fact(kind="rule.validation", key="api:Other.note.required", path="app/O.java", start=2, end=2,
                  attrs={"target": "Other.note", "constraint": "required", "layer": "api", "message": "Note required"}),
             Fact(kind="data.effect", key="Report.create.s", path="app/C.java", start=7, end=7, fn=ctrl,
                  attrs={"entity": "Report", "op": "create"})]
    functions = {ctrl: _fn(ctrl, "C.create", "app/C.java", 5, 8)}
    u = Understanding(root=".", facts=facts, functions=functions, entries=find_entries(facts, functions, []))
    rules, _ = merge_rules(u, Brief())
    uc = build_use_cases(u, build_skeleton(u), rules)[0]
    assert uc.trigger["label"] == "POST /api/reports"
    assert uc.inputs == ["title", "owner"] and uc.steps[0].slots["label"] == "POST /api/reports"
    assert [s.type for s in uc.steps][:2] == ["actor_action", "validate_input"]
    assert {x.field for x in uc.exceptions if x.kind == "validation"} == {"title", "owner"}


def test_i6_job_and_consumer_triggers():
    cleaner = "app/Cleaner.java::Cleaner.run"
    facts = [Fact(kind="job.scheduled", key="Cleaner.run:nightly", path="app/Cleaner.java", start=3, end=3, fn=cleaner,
                  attrs={"handler": "Cleaner.run", "schedule": "0 2 * * *"}),
             Fact(kind="data.effect", key="Report.delete.p", path="app/Cleaner.java", start=5, end=5, fn=cleaner,
                  attrs={"entity": "Report", "op": "delete"})]
    functions = {cleaner: _fn(cleaner, "Cleaner.run", "app/Cleaner.java", 2, 6)}
    u = Understanding(root=".", facts=facts, functions=functions, entries=find_entries(facts, functions, []))
    uc = build_use_cases(u, build_skeleton(u), [])[0]
    assert uc.trigger["label"] == "0 2 * * *" and uc.steps[0].slots["trigger_kind"] == "job"


def test_i3_use_case_ignores_same_named_field_of_other_entity():
    from api.services.wiki.understanding.fn_rules import Rule
    from api.services.wiki.understanding.fn_usecases import rules_for_inputs
    mk = lambda ent: Rule(source="validation", merge_key="name:max_length", target="name", constraint="max_length", entity=ent)
    a, b, loose = mk("Customer"), mk("Product"), mk(None)
    assert rules_for_inputs([a, b], {"name"}, "Customer") == [a]
    assert rules_for_inputs([a, b], {"name"}, "Order") == []
    assert rules_for_inputs([a], {"name"}, "Order") == [a]               # one rule only: no ambiguity
    assert rules_for_inputs([a, b, loose], {"name"}, "Customer") == [a, loose]
