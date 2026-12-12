from api.services.wiki.understanding.files import SourceFile
from api.services.wiki.understanding.graph import (
    bind_templates,
    build_components,
    component_edges,
    fan_in,
    find_entries,
    link_http,
    norm_http_path,
    reach,
    resolve_calls,
    resolve_test_targets,
)
from api.services.wiki.understanding.model import Call, Edge, Fact, Function


def fn(path, q, start, end, calls=()):
    return Function(id=f"{path}::{q}", name=q.split(".")[-1], qualified=q, path=path, start=start, end=end,
                    calls=[Call(name=n, line=l) for n, l in calls])


def F(kind, key, file, start=1, end=1, fn=None, **attrs):
    return Fact(kind=kind, key=key, attrs=attrs, path=file, start=start, end=end, fn=fn)


def sf(path, kind="code", component="", lines=None, is_test=False, skipped=None):
    lines = lines or ["x"]
    return SourceFile(path, "\n".join(lines), lines, "0" * 64, kind, component or path, is_test, skipped)


def test_resolve_calls_duplicate_names():
    fs = {f.id: f for f in [
        fn("a/A.java", "A.save", 1, 5), fn("b/B.java", "B.save", 1, 5), fn("u/U.java", "U.helper", 1, 3),
        fn("c/C.java", "C.run", 1, 9, [("save", 2), ("bRepo.save", 3), ("B.save", 4), ("helper", 5), ("nothere", 6)]),
        fn("a/A.java", "A.go", 6, 9, [("save", 7)]),
        fn("b/B.java", "B.go", 6, 9, [("this.save", 7)])]}
    fs["c/C.java::C.run"].calls.append(Call(name="b.save", line=8))
    edges, st = resolve_calls(fs)
    got = sorted((e.src.split("::")[1], e.dst.split("::")[1], e.conf) for e in edges)
    assert got == [("A.go", "A.save", "inferred"), ("B.go", "B.save", "exact"),
                   ("C.run", "B.save", "exact"), ("C.run", "B.save", "exact"), ("C.run", "U.helper", "inferred")]
    assert st["calls_ambiguous"] == 2 and st["calls_unknown"] == 1   # "save", "bRepo.save"; "nothere"


def test_link_http():
    fns = {f.id: f for f in [
        fn("ui/api.ts", "Api.approve", 1, 4),
        fn("ui/api.ts", "Api.list", 5, 8),
        fn("backend/Ctl.java", "Ctl.approve", 10, 20),
        fn("backend/Ctl.java", "Ctl.list", 21, 30),
    ]}
    facts = [
        F("contract.http.consumes", "POST /api/orders/${id}/approve", "ui/api.ts", 2, 2, "ui/api.ts::Api.approve",
          method="POST", path="/api/orders/${id}/approve"),
        F("contract.http.consumes", "GET ${env.api}/api/orders?x=1", "ui/api.ts", 6, 6, "ui/api.ts::Api.list",
          method="GET", path="${env.api}/api/orders?x=1"),
        F("contract.http.provides", "POST /api/orders/{id}/approve", "backend/Ctl.java", 12, 12,
          method="POST", path="/api/orders/{id}/approve", handler="Ctl.approve"),
        F("contract.http.provides", "GET /api/orders", "backend/Ctl.java", 22, 22,
          method="GET", path="/api/orders", handler="Ctl.list"),
        F("contract.http.provides", "PUT /api/orders", "backend/Ctl.java", 23, 23,
          method="PUT", path="/api/orders", handler="Ctl.list"),
    ]
    links = link_http(facts, fns)
    assert sorted((e.dst.split("::")[1], e.conf) for e in links) == [("Ctl.approve", "exact"), ("Ctl.list", "inferred")]
    assert norm_http_path("https://h:8080/api/orders/:id/?q=1") == "/api/orders/{}"


def test_reach_depth_and_truncation():
    chain = [fn("x.py", f"f{i}", i * 10, i * 10 + 5, [(f"f{i+1}", i * 10 + 1)] if i < 8 else []) for i in range(9)]
    fs = {f.id: f for f in chain}
    edges, _ = resolve_calls(fs)
    r, trunc = reach("x.py::f0", edges, 6)
    assert len(r) == 7 and r[0] == "x.py::f0" and trunc


def test_entries_and_effects():
    fns = {f.id: f for f in [
        fn("ui/s.ts", "S.go", 1, 5, [("Api.go", 2)]),
        fn("ui/api.ts", "Api.go", 1, 5),
        fn("backend/Ctl.java", "Ctl.post", 1, 10, [("Svc.do", 3)]),
        fn("backend/Ctl.java", "Ctl.health", 11, 13),
        fn("backend/Svc.java", "Svc.do", 1, 10),
        fn("backend/Svc.java", "Svc.tick", 11, 15),
    ]}
    facts = [
        F("ui.action", "S#go", "ui/s.html", 1, 1, handler="go"),
        F("contract.http.consumes", "POST /x", "ui/api.ts", 2, 2, "ui/api.ts::Api.go", method="POST", path="/x"),
        F("contract.http.provides", "POST /x", "backend/Ctl.java", 2, 2, method="POST", path="/x", handler="Ctl.post"),
        F("contract.http.provides", "GET /health", "backend/Ctl.java", 12, 12, method="GET", path="/health",
          handler="Ctl.health"),
        F("job.scheduled", "nightly", "backend/Svc.java", 12, 12, "backend/Svc.java::Svc.tick", handler="Svc.tick"),
        F("data.effect", "Svc.do:Order:update", "backend/Svc.java", 2, 2, "backend/Svc.java::Svc.do",
          entity="Order", op="update"),
        F("data.effect", "Svc.do:Customer:read", "backend/Svc.java", 3, 3, "backend/Svc.java::Svc.do",
          entity="Customer", op="read"),
    ]
    edges, _ = resolve_calls(fns)
    entries = find_entries(facts, fns, edges + link_http(facts, fns))
    assert [e.id for e in entries] == ["endpoint:GET /health", "job:nightly", "ui_action:S#go"]
    ui = entries[-1]
    assert ui.write and ui.entities == {"Order": 2, "Customer": 1} and ui.screen == "S"


def test_bind_templates_rewrites_keys():
    ts = "ui/src/app/orders/order-detail.component.ts"
    html = "ui/src/app/orders/order-detail.component.html"
    snap = {html: sf(html), ts: sf(ts)}
    facts = [
        F("ui.screen", "OrderDetailComponent", ts, template="./order-detail.component.html"),
        F("ui.action", "x#approve", html, 3, 3, handler="approve"),
        F("auth.permission", "perm1", html, 4, 4, layer="ui", object="approve"),
        F("ui.enable_condition", "c1", html, 5, 5, action="approve"),
        F("ui.field", "x", html, 6, 6, name="total"),
        F("ui.text", "t1", html, 1, 1, role="title"),
    ]
    bind_templates(facts, snap)
    action = next(f for f in facts if f.kind == "ui.action")
    perm = next(f for f in facts if f.kind == "auth.permission")
    assert action.key == "OrderDetailComponent#approve" and perm.attrs["object"] == "OrderDetailComponent#approve"
    cond = next(f for f in facts if f.kind == "ui.enable_condition")
    field = next(f for f in facts if f.kind == "ui.field")
    assert cond.attrs["action"] == "OrderDetailComponent#approve"
    assert field.key == "OrderDetailComponent.total"
    assert all(f.attrs.get("screen") == "OrderDetailComponent" for f in facts)


def test_test_targets():
    fs = {f.id: f for f in [
        fn("backend/src/main/OrderService.java", "OrderService.approve", 1, 5),
        fn("backend/src/main/OrderController.java", "OrderController.approve", 1, 5),
    ]}
    t = F("test.case", "approves order", "backend/src/test/OrderServiceTest.java",
          calls=[["orderService", "approve"], ["Map", "of"]])
    resolve_test_targets([t], fs)
    assert t.attrs["targets"] == ["backend/src/main/OrderService.java::OrderService.approve"]


def test_components_exclude_tests_and_docs():
    snap = {
        "README.md": sf("README.md", kind="doc"),
        "a/x.py": sf("a/x.py", component="a", lines=["x"] * 10),
        "a/y.py": sf("a/y.py", component="a", lines=["x"] * 5),
        "tests/test_x.py": sf("tests/test_x.py", component="tests", is_test=True),
    }
    comps = build_components(snap, {}, [], {})
    assert list(comps) == ["a"] and comps["a"].loc == 15


def test_fan_in_and_component_edges():
    fns = {f.id: f for f in [fn("a/A.py", "A.run", 1, 5), fn("b/B.py", "B.go", 1, 5)]}
    edges = [Edge(src="a/A.py::A.run", dst="b/B.py::B.go", line=2, kind="call", conf="inferred"),
             Edge(src="a/A.py::A.run", dst="b/B.py::B.go", line=3, kind="call", conf="inferred"),
             Edge(src="b/B.py::B.go", dst="b/B.py::B.go", line=4, kind="link", conf="exact")]
    assert fan_in(edges) == {"b/B.py::B.go": 1}
    snap = {"a/A.py": sf("a/A.py", component="a"), "b/B.py": sf("b/B.py", component="b")}
    assert component_edges(edges, fns, snap) == {("a", "b"): 2}
