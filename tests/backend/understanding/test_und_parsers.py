from pathlib import Path

from api.services.wiki.understanding.files import SourceFile, _kind, is_test_path
from api.services.wiki.understanding.parsers import (
    parse_angular_routes, parse_doc, parse_fastapi_routes, parse_i18n, parse_next_routes,
    parse_spring_routes, parse_tests)

FIXTURES = Path(__file__).resolve().parents[2] / "fixtures" / "order_app"
FIXTURE_CONTROLLER = (FIXTURES / "backend/src/main/java/com/acme/order/api/OrderController.java").read_text(encoding="utf-8")
FIXTURE_ROUTES = (FIXTURES / "ui/src/app/app.routes.ts").read_text(encoding="utf-8")


def sf(path: str, text: str) -> SourceFile:
    return SourceFile(path, text, text.splitlines(), "x", _kind(path), "c", is_test_path(path))


def test_i18n_json():
    facts = parse_i18n(sf("ui/src/assets/i18n/vi.json",
        '{\n  "ORDER": {\n    "SEARCH": "Tìm kiếm",\n    "APPROVE": "Duyệt đơn"\n  }\n}\n'))
    f = {x.attrs["key"]: x for x in facts}["ORDER.APPROVE"]
    assert (f.kind, f.key, f.attrs["text"], f.attrs["lang"], f.start) == (
        "ui.text", "ui/src/assets/i18n/vi.json:ORDER.APPROVE", "Duyệt đơn", "vi", 4)
    assert f.quote == '"APPROVE": "Duyệt đơn"'


def test_properties():
    f = parse_i18n(sf("src/main/resources/messages_en.properties", "order.approve=Approve\n"))[0]
    assert (f.attrs["key"], f.attrs["text"], f.attrs["lang"]) == ("order.approve", "Approve", "en")


JUNIT = """class OrderServiceTest {
    @Test
    void shouldRejectWhenStockEmpty() {
        assertThrows(IllegalStateException.class, () -> orderService.approve(1L));
    }
}
"""


def test_junit():
    f = parse_tests(sf("backend/src/test/java/a/OrderServiceTest.java", JUNIT))[0]
    assert f.attrs["name"] == "shouldRejectWhenStockEmpty" and f.attrs["suite"] == "OrderServiceTest"
    assert f.attrs["words"] == ["should", "reject", "when", "stock", "empty"]
    assert ["orderService", "approve"] in f.attrs["calls"] and f.attrs["kind"] == "unit"


def test_jest_and_pytest():
    j = parse_tests(sf("ui/src/a.spec.ts", "describe('OrderService', () => {\n  it('rejects when stock is empty', () => {});\n});\n"))[0]
    assert (j.attrs["name"], j.attrs["suite"]) == ("rejects when stock is empty", "OrderService")
    p = parse_tests(sf("tests/test_o.py", "class TestOrders:\n    def test_approve_pending_order(self):\n        pass\n"))[0]
    assert (p.attrs["name"], p.attrs["suite"]) == ("test_approve_pending_order", "TestOrders")


def test_spring_routes():
    facts = parse_spring_routes(sf("backend/src/main/java/com/acme/order/api/OrderController.java", FIXTURE_CONTROLLER))
    assert [(f.key, f.attrs["handler"]) for f in facts] == [
        ("GET /api/orders", "OrderController.list"), ("POST /api/orders", "OrderController.create"),
        ("POST /api/orders/{id}/approve", "OrderController.approve")]


def test_fastapi_routes():
    text = 'router = APIRouter(prefix="/wiki")\n\n@router.post("/tasks")\nasync def submit_wiki_task(r):\n    pass\n@router.get("/api/wiki_cache", response_model=X)\nasync def read_wiki():\n    pass\n'
    assert [(f.key, f.attrs["handler"]) for f in parse_fastapi_routes(sf("api/routers/wiki.py", text))] == [
        ("POST /wiki/tasks", "submit_wiki_task"), ("GET /wiki/api/wiki_cache", "read_wiki")]


def test_angular_and_next_routes():
    a = parse_angular_routes(sf("ui/src/app/app.routes.ts", FIXTURE_ROUTES))
    assert [(f.key, f.attrs.get("component"), f.attrs.get("redirect_to")) for f in a] == [
        ("/", None, "/orders"), ("/orders", "OrderListComponent", None),
        ("/orders/new", "OrderCreateComponent", None), ("/orders/:id", "OrderDetailComponent", None)]
    assert parse_next_routes(sf("src/app/[owner]/[repo]/page.tsx", "'use client';\n"))[0].key == "/[owner]/[repo]"
    assert parse_next_routes(sf("src/app/page.tsx", "x\n"))[0].key == "/"


def test_doc():
    f = parse_doc(sf("README.md", "# Order App\n\ntext\n\n## Modules\n\n## Build\n"))[0]
    assert (f.attrs["kind"], f.attrs["title"], f.attrs["headings"]) == ("readme", "Order App", ["Order App", "Modules", "Build"])
