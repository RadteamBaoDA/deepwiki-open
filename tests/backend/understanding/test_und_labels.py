from api.services.wiki.understanding.labels import compute_labels, top_business_label, text_for_key
from api.services.wiki.understanding.model import Edge, Entry, Fact, Function, Label, Understanding

ORDER_VI = "Duyệt đơn"
ORDER_JSON = "src/i18n/messages_vi.json"
CMP = "src/order/list.ts:ListCmp.approve"
API = "src/api/order.ts:OrderApi.approve"
CTL = "api/ctl/order_controller.py:OrderController.approve"
SVC = "api/svc/order_service.py:OrderService.approve"
REPO = "api/repo/order_repo.py:OrderRepo.mark"
GUARD = "rule.guard:api/svc/order_service.py:12"


def fn(fid: str, name: str, qualified: str, path: str) -> Function:
    return Function(id=fid, name=name, qualified=qualified, path=path, start=1, end=20)


def i18n(key: str, text: str, lang: str = "vi") -> Fact:
    return Fact(kind="ui.text", key=f"{ORDER_JSON}:{key}", path=ORDER_JSON, start=1, end=1,
                attrs={"text": text, "lang": lang, "key": key, "role": "label"})


def action(key: str, handler: str, label_key: str, path: str) -> Fact:
    return Fact(kind="ui.action", key=key, path=path, start=1, end=1,
                attrs={"label_key": label_key, "handler": handler})


def call(src: str, dst: str, kind: str = "call", conf: str = "exact") -> Edge:
    return Edge(src=src, dst=dst, line=3, kind=kind, conf=conf)


def approve_chain() -> Understanding:
    functions = {f.id: f for f in [
        fn(CMP, "approve", "ListCmp.approve", "src/order/list.ts"),
        fn(API, "approve", "OrderApi.approve", "src/api/order.ts"),
        fn(CTL, "approve", "OrderController.approve", "api/ctl/order_controller.py"),
        fn(SVC, "approve", "OrderService.approve", "api/svc/order_service.py"),
        fn(REPO, "mark", "OrderRepo.mark", "api/repo/order_repo.py"),
    ]}
    edges = [call(CMP, API), call(API, CTL, kind="link"), call(CTL, SVC), call(SVC, REPO)]
    facts = [i18n("ORDER.APPROVE", ORDER_VI), action("order-list#approve", "approve", "ORDER.APPROVE",
                                                     "src/order/list.html")]
    return Understanding(root=".", functions=functions, edges=edges, facts=facts)


def test_operation_label_four_hops():
    u = approve_chain()
    lab = compute_labels(u, language="vi")
    svc = {l.text: l for l in lab[SVC]}
    assert svc[ORDER_VI].score == 0.2401 and svc[ORDER_VI].cls == "operation"
    assert ORDER_VI in {l.text for l in lab[CTL]}
    assert ORDER_VI not in {l.text for l in lab.get(REPO, [])}


def test_shared_helper_keeps_identifier_only():
    helper = "src/util/money.ts:Money.formatMoney"
    functions = {helper: fn(helper, "formatMoney", "Money.formatMoney", "src/util/money.ts")}
    facts, edges = [], []
    for i in range(1, 7):
        path = f"src/screen_{i}.html"
        handler = f"h{i}"
        hid = f"src/screen_{i}.ts:Screen{i}.{handler}"
        functions[hid] = fn(hid, handler, f"Screen{i}.{handler}", f"src/screen_{i}.ts")
        facts.append(Fact(kind="ui.action", key=f"screen-{i}#{handler}", path=path, start=1, end=1,
                          attrs={"label": f"Label {i}", "handler": handler}))
        edges.append(call(hid, helper, conf="inferred"))
    u = Understanding(root=".", functions=functions, edges=edges, facts=facts)
    lab = compute_labels(u, language="en")
    assert [l.text for l in lab[helper]] == ["format money"]


def test_paths_combine():
    s, m, n = "src/a.ts:A.s", "src/a.ts:A.m", "src/a.ts:A.n"
    functions = {x.id: x for x in [fn(s, "s", "A.s", "src/a.ts"), fn(m, "m", "A.m", "src/a.ts"),
                                   fn(n, "n", "A.n", "src/a.ts")]}
    edges = [call(s, n), call(s, m), call(m, n)]  # S->N is 2 hops from the action, S->M->N is 3
    facts = [i18n("ORDER.APPROVE", ORDER_VI), action("order-list#s", "s", "ORDER.APPROVE", "src/order/list.html")]
    lab = compute_labels(Understanding(root=".", functions=functions, edges=edges, facts=facts), language="vi")
    assert {l.text: l.score for l in lab[n]}[ORDER_VI] == 0.6649


def test_thing_labels():
    entity = "data.entity:Order"
    facts = [
        Fact(kind="data.entity", key="Order", path="api/domain/order.py", start=1, end=1, attrs={"table": "orders"}),
        Fact(kind="data.table", key="orders", path="db/schema.sql", start=1, end=1, attrs={"comment": "Đơn hàng"}),
        Fact(kind="data.column", key="orders.customer_name", path="db/schema.sql", start=2, end=2,
             attrs={"comment": "Tên khách hàng", "type": "varchar"}),
        i18n("ORDER.CUSTOMER_NAME", "Tên khách hàng"),
        i18n("ORDER.TITLE", "Đơn đặt hàng"),
        Fact(kind="ui.field", key="order-form.customerName", path="src/order/form.html", start=3, end=3,
             attrs={"label_key": "ORDER.CUSTOMER_NAME", "name": "customerName"}),
        Fact(kind="ui.text", key="src/order/form.html:title", path="src/order/form.html", start=1, end=1,
             attrs={"key": "ORDER.TITLE", "role": "title", "screen": "order-form"}),
    ]
    entry = Entry(id="ui_action:order-form#approve", kind="ui_action", fact="ui.action:order-form#approve",
                  handler=SVC, screen="order-form", entities={"Order": 2})
    lab = compute_labels(Understanding(root=".", facts=facts, entries=[entry]), language="vi")
    assert ("Đơn hàng", 0.9) in {(l.text, l.score) for l in lab[entity]}
    assert ("Đơn đặt hàng", 0.7) in {(l.text, l.score) for l in lab[entity]}  # screen title -> entity
    col = {l.text: l.score for l in lab["data.column:orders.customer_name"]}
    assert col["Tên khách hàng"] == 0.949  # comment 0.9 and field label 1.0 x 0.49 -> 1 - 0.1 * 0.51


def test_test_and_guard_labels():
    functions = {SVC: fn(SVC, "approve", "OrderService.approve", "api/svc/order_service.py"),
                 REPO: fn(REPO, "mark", "OrderRepo.mark", "api/repo/order_repo.py")}
    edges = [call(SVC, REPO)]
    facts = [
        Fact(kind="test.case", key="tests/test_order.py:shouldRejectWhenStockEmpty", path="tests/test_order.py",
             start=1, end=5, attrs={"name": "shouldRejectWhenStockEmpty", "targets": [SVC]}),
        Fact(kind="rule.guard", key="api/svc/order_service.py:12", path="api/svc/order_service.py",
             start=12, end=12, fn=SVC, attrs={"message": "Insufficient stock", "outcome": "throw"}),
    ]
    lab = compute_labels(Understanding(root=".", functions=functions, edges=edges, facts=facts), language="en")
    assert ("should reject when stock empty", 0.6) in {(l.text, l.score) for l in lab[SVC]}
    assert "should reject when stock empty" not in {l.text for l in lab.get(REPO, [])}  # not propagated
    assert lab[GUARD][0].text == "Insufficient stock"
    assert "Insufficient stock" not in {l.text for l in lab[SVC]}


def test_top_business_label():
    labs = [Label(text="approve", cls="operation", score=0.3, origin=0.3, sources=[]),
            Label(text="should reject", cls="operation", score=0.6, origin=0.6, sources=[]),
            Label(text="Duyệt đơn", cls="operation", score=0.24, origin=1.0, sources=[])]
    assert top_business_label(labs).text == "Duyệt đơn"


def test_text_for_key_prefers_language_then_en():
    u = Understanding(root=".", facts=[i18n("K", "Xin chào", lang="vi"), i18n("K", "Hello", lang="en")])
    assert text_for_key(u, "K", "fr") == ("Hello", "en")
    assert text_for_key(u, "K", "vi") == ("Xin chào", "vi")
    assert text_for_key(u, "MISSING", "vi") is None
