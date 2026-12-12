from api.services.wiki.understanding.files import SourceFile
from api.services.wiki.understanding.generated import (
    GENERATED_DESC,
    component_diagram,
    endpoint_table,
    insert,
    render_parts,
)
from api.services.wiki.understanding.model import Component, Edge, Fact, Function, Understanding

def comp(key):
    return Component(key=key, unit=key.split("/")[0], files=[f"{key}/main.py"])


def fn_of(path, qualified, start=1, end=5):
    return Function(id=f"{path}::{qualified}", name=qualified.split(".")[-1], qualified=qualified,
                    path=path, start=start, end=end)


def snap_of(keys):
    return {f"{k}/main.py": SourceFile(f"{k}/main.py", "x", ["x"], "0" * 64, "code", k, False) for k in keys}


def make_u(keys, functions, edges=(), facts=()):
    return Understanding(root=".", components={k: comp(k) for k in keys},
                         functions={f.id: f for f in functions}, edges=list(edges), facts=list(facts))


def exact_case():
    keys = ["backend/api", "backend/service", "ui/app"]
    api, service, ui = fn_of("backend/api/main.py", "A.run"), fn_of("backend/service/main.py", "S.go"), \
        fn_of("ui/app/main.py", "U.show")
    edges = [Edge(src=api.id, dst=service.id, line=2, kind="call", conf="exact"),
             Edge(src=api.id, dst=service.id, line=3, kind="call", conf="inferred"),
             Edge(src=ui.id, dst=api.id, line=4, kind="link", conf="exact")]   # link only: not drawn
    return make_u(keys, [api, service, ui], edges), snap_of(keys)


def test_component_diagram_exact():
    u, snap = exact_case()
    assert component_diagram(u, snap) == (
        "```mermaid\ngraph TD\n"
        '  subgraph u0["backend"]\n    c0["backend/api"]\n    c1["backend/service"]\n  end\n'
        '  subgraph u1["ui"]\n    c2["ui/app"]\n  end\n'
        "  c0 -->|1| c1\n```")


def test_component_diagram_is_deterministic():  # AC-14
    u, snap = exact_case()
    shuffled = Understanding(root=".", components=dict(reversed(list(u.components.items()))),
                             functions=dict(reversed(list(u.functions.items()))),
                             edges=list(reversed(u.edges)))
    assert component_diagram(u, snap) == component_diagram(shuffled, snap)


def test_grouping_over_30_and_edge_cap():
    keys = [f"u{i // 10}/c{i:02d}" for i in range(40)]          # 40 components in 4 units
    fns = [fn_of(f"{k}/main.py", "M.run") for k in keys]
    pairs = [(i, (i + k) % 40) for k in (1, 2, 3) for i in range(40)][:100]
    edges = [Edge(src=fns[i].id, dst=fns[j].id, line=1, kind="call", conf="inferred") for i, j in pairs]
    d = component_diagram(make_u(keys, fns, edges), snap_of(keys))
    assert "subgraph" not in d and d.count('["') == 4 and d.count("-->") <= 60


def test_edge_cap_keeps_60_of_100():
    keys = [f"p{i:02d}/c" for i in range(40)]                   # 40 units: one node per unit
    fns = [fn_of(f"{k}/main.py", "M.run") for k in keys]
    pairs = [(i, (i + k) % 40) for k in (1, 2, 3) for i in range(40)][:100]
    edges = [Edge(src=fns[i].id, dst=fns[j].id, line=1, kind="call", conf="exact") for i, j in pairs]
    d = component_diagram(make_u(keys, fns, edges), snap_of(keys))
    assert d.count('["') == 40 and d.count("-->") == 60


def test_endpoint_table():
    fact = Fact(kind="contract.http.provides", key="GET /api/orders",
                path="backend/src/main/java/com/acme/order/api/OrderController.java", start=19, end=20,
                attrs={"method": "GET", "path": "/api/orders", "handler": "OrderController.list"})
    u = make_u([], [], facts=[fact])
    assert endpoint_table(u).splitlines()[2] == \
        "| GET | /api/orders | OrderController.list | [backend/src/main/java/com/acme/order/api/OrderController.java:19-20]() |"
    assert endpoint_table(u, files={"other.java"}) == ""
    assert endpoint_table(make_u([], [])) == ""


def test_render_parts_leaves_out_empty():
    u, snap = exact_case()
    parts = render_parts(["component_diagram", "table:http_endpoints"], u, snap)
    assert list(parts) == ["component_diagram"] and parts["component_diagram"].startswith("```mermaid")
    assert set(GENERATED_DESC) == {"component_diagram", "table:http_endpoints"}


def test_insert():
    md = "## Purpose and Scope\n\nA.\n\n## Components\n\nB.\n<!-- gen:component_diagram -->\n\n## Endpoints\n\nC.\n<!-- gen:unknown -->\n"
    out = insert(md, {"component_diagram": "D1", "table:http_endpoints": "T1"}, {"table:http_endpoints": "Endpoints"})
    assert "B.\nD1" in out and out.rstrip().endswith("C.\n\nT1") and "gen:" not in out
    assert insert("## A\n\nx\n\n## B\n\ny\n", {"p": "P"}, {}) == "## A\n\nx\n\nP\n\n## B\n\ny\n"
