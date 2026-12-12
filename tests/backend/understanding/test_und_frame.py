from api.services.wiki.understanding.frame import (
    OUTLINES,
    budget,
    build_frame,
    rank_components,
    slot_key,
)
from api.services.wiki.understanding.model import Component, Entry, FileMeta, Function, Understanding


def _u(specs, entries=True):
    """specs: (key, unit, n_files, loc, fan_in, fact_count). One FileMeta per file, LOC split evenly."""
    files, comps = {}, {}
    for key, unit, n, loc, fin, facts in specs:
        paths = [f"{key}/f{i}.py" for i in range(n)]
        for p in paths:
            files[p] = FileMeta(lines=max(1, loc // n), sha256="0" * 64, kind="code", component=key, is_test=False)
        comps[key] = Component(key=key, unit=unit, files=paths, loc=loc, fan_in=fin, fact_count=facts)
    ents = [Entry(id="ui_action:x", kind="ui_action", fact="ui.action:x", handler="api/f0.py::x")] if entries else []
    return Understanding(root="/repo", files=files, components=comps, entries=ents)


def worked_example_u():
    # components api (12 files, loc 1200, fan_in 30, facts 8), domain (20 files, loc 2400, fan_in 40, facts 4),
    # infra (9 files, loc 600, fan_in 5, facts 1); one ui_action entry -> key_flows present
    return _u([("api", "api", 12, 1200, 30, 8), ("domain", "domain", 20, 2400, 40, 4),
               ("infra", "infra", 9, 600, 5, 1)])


def test_ranking_and_budget():
    u = worked_example_u()
    assert rank_components(u) == ["domain", "api", "infra"]
    assert (budget("concise", 3), budget("comprehensive", 3)) == (6, 15)
    assert (budget("concise", 30), budget("comprehensive", 40)) == (12, 60)


def test_worked_example_concise():                       # GA §12
    keys = [s.key for s in build_frame(worked_example_u(), "concise")]
    assert keys == ["overview", "architecture", "component--domain", "component--api", "key_flows"]


def test_worked_example_comprehensive():
    keys = [s.key for s in build_frame(worked_example_u(), "comprehensive")]
    assert keys == ["overview", "architecture", "component--domain", "component--api", "component--infra",
                    "key_flows", "configuration"]


def test_other_components_grouping():
    # 70 components backend/c00 ... backend/c69 (unit "backend"), LOC 1000 - i -> budget 60, core 5, k = 55
    u70 = _u([(f"backend/c{i:02d}", "backend", 1, 1000 - i, 0, 0) for i in range(70)])
    slots = build_frame(u70, "comprehensive")
    assert len([s for s in slots if s.doc_type == "component"]) == 55
    other = [s for s in slots if s.doc_type == "other"]
    assert [s.key for s in other] == ["other--backend--backend"] and len(other[0].scope.split(",")) == 15


def test_outline_limits():
    for (doc, depth), secs in OUTLINES.items():
        assert len(secs) <= (4 if depth == "concise" else 6) and secs[0].title == "Purpose and Scope"


def test_no_entries_drops_key_flows():
    u = _u([("api", "api", 12, 1200, 30, 8), ("domain", "domain", 20, 2400, 40, 4),
            ("infra", "infra", 9, 600, 5, 1)], entries=False)
    assert "key_flows" not in [s.key for s in build_frame(u, "concise")]


def test_cand_lists_capped():
    # one component with 70 files and 100 functions; the first 40 files are the large ones and hold all functions
    paths = [f"big/f{i}.py" for i in range(70)]
    files = {p: FileMeta(lines=100 if i < 40 else 10, sha256="0" * 64, kind="code", component="big", is_test=False)
             for i, p in enumerate(paths)}
    comp = Component(key="big", unit="big", files=paths, loc=sum(m.lines for m in files.values()))
    functions = {}
    for i in range(100):
        path = f"big/f{i % 40}.py"
        f = Function(id=f"{path}::fn{i}", name=f"fn{i}", qualified=f"fn{i}", path=path, start=1, end=2)
        functions[f.id] = f
    u = Understanding(root="/repo", files=files, components={"big": comp}, functions=functions, entries=[])
    s = next(s for s in build_frame(u, "concise") if s.key == "component--big")
    assert len(s.cand_files) == 40 and len(s.cand_symbols) == 60


def test_slot_key_sanitizes():
    assert slot_key("component", "backend/c00") == "component--backend-c00"
