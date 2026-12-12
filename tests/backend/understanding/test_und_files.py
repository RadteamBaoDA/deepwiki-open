from api.services.wiki.understanding.files import (component_of, java_package_prefixes,
    is_test_path, read_repo_files)

PATHS = ["backend/src/main/java/com/acme/order/api/OrderController.java",
         "backend/src/main/java/com/acme/order/service/OrderService.java",
         "backend/src/test/java/com/acme/order/service/OrderServiceTest.java",
         "backend/src/main/resources/db/migration/V1__orders.sql",
         "ui/src/app/orders/order-list.component.ts", "ui/src/app/app.routes.ts",
         "ui/src/assets/i18n/vi.json", "README.md",
         "api/services/wiki/tasks.py", "src/app/[owner]/[repo]/page.tsx"]

def test_component_of_paths():
    pre = java_package_prefixes(PATHS)
    assert pre == {"backend": ("com", "acme", "order")}
    assert [component_of(p, pre) for p in PATHS] == [
        "backend/api", "backend/service", "backend/service", "backend/db/migration",
        "ui/app/orders", "ui/app", "ui/assets/i18n", "(root)", "api/services", "app/[owner]"]

def test_is_test_path():
    assert is_test_path("backend/src/test/java/a/BTest.java")
    assert is_test_path("ui/src/app/x.spec.ts") and is_test_path("tests/test_a.py")
    assert not is_test_path("api/services/wiki/tasks.py")

def test_read_repo_files_edge_files(tmp_path):
    (tmp_path / "a.py").write_text("x = 1\n", encoding="utf-8")
    (tmp_path / "gbk.py").write_bytes("s = '你好'\n".encode("gbk"))
    (tmp_path / "bin.py").write_bytes(b"\x00\x01\x02abc")
    (tmp_path / "big.py").write_text("x = 1\n" * 50_000, encoding="utf-8")
    (tmp_path / ".env").write_text("SECRET=1\n", encoding="utf-8")
    (tmp_path / "package-lock.json").write_text("{}", encoding="utf-8")
    (tmp_path / "schema.sql").write_text("CREATE TABLE t (id INT);\n", encoding="utf-8")
    snap = read_repo_files(str(tmp_path))
    assert ".env" not in snap                      # never even listed
    assert "你好" in snap["gbk.py"].text
    assert snap["bin.py"].skipped == "binary" and snap["bin.py"].text == ""
    assert snap["big.py"].skipped == "too_large"
    assert snap["package-lock.json"].skipped == "lock"
    assert snap["schema.sql"].kind == "code"
    assert snap["a.py"].kind == "code" and snap["a.py"].component == "(root)"

def test_read_repo_files_crlf_and_posix(tmp_path):
    d = tmp_path / "pkg" / "sub"; d.mkdir(parents=True)
    (d / "m.py").write_bytes(b"a = 1\r\nb = 2\r\n")
    snap = read_repo_files(str(tmp_path))
    f = snap["pkg/sub/m.py"]
    assert f.lines == ["a = 1", "b = 2"] and f.component == "pkg/sub"
    assert len(f.sha256) == 64


def test_read_repo_files_skips_symlinks_leaving_the_repo(tmp_path):
    import pytest
    outside = tmp_path / "outside"; outside.mkdir()
    (outside / "secret.py").write_text("TOKEN = 'x'\n", encoding="utf-8")
    repo = tmp_path / "repo"; repo.mkdir()
    (repo / "a.py").write_text("x = 1\n", encoding="utf-8")
    try:
        (repo / "link.py").symlink_to(outside / "secret.py")
        (repo / "linkdir").symlink_to(outside, target_is_directory=True)
    except OSError:                      # Windows without the symlink privilege: a junction needs none
        import sys
        if sys.platform != "win32":
            pytest.skip("symlinks not permitted on this machine")
        import _winapi
        _winapi.CreateJunction(str(outside), str(repo / "linkdir"))
    assert list(read_repo_files(str(repo))) == ["a.py"]
