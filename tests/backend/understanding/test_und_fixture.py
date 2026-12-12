import json
from pathlib import Path
from api.services.wiki.understanding.files import read_repo_files

ROOT = Path(__file__).parents[2] / "fixtures"

def test_fixture_files_and_golden_parse():
    snap = read_repo_files(str(ROOT / "order_app"))
    golden = json.loads((ROOT / "order_app.golden.json").read_text(encoding="utf-8"))
    assert len(snap) == golden["files"] == 21
    assert all(not f.skipped for f in snap.values())
    assert all(len(f.lines) >= 10 for f in snap.values() if f.kind == "code" and not f.is_test)
    comps = sorted({f.component for f in snap.values() if f.kind in ("code", "config", "i18n") and not f.is_test})
    assert comps == golden["components"]
    assert "Duyệt đơn" in snap["ui/src/assets/i18n/vi.json"].text
