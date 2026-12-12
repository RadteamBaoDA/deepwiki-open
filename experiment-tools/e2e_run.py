"""Submit one wiki task to the running deepwiki container, wait, and save evidence.

Usage: e2e_run.py --owner O --repo R --label slice-design --variant design|functional --out DIR
       [--dirs a,b] [--language en] [--model claude-haiku-5-5]
Stdlib only. The model is read from the service (GET /models/config), never from files.
"""
import argparse
import json
import re
import shutil
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

BASE = "http://localhost:8001"
CACHE_DIR = Path.home() / ".adalflow" / "wikicache"


def http(method: str, path: str, body: dict | None = None, timeout: int = 60):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(BASE + path, data=data, method=method,
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))


def default_model(model: str) -> tuple[str, str, dict]:
    cfg = http("GET", "/models/config")
    provider = cfg.get("defaultProvider")
    entry = next(p for p in cfg["providers"] if p["id"] == provider)
    # The API lists models but not the default one: send the model explicitly so no other one is picked.
    if model not in [m["id"] for m in entry.get("models", [])]:
        model = ""
    return provider, model, cfg


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--owner", required=True)
    ap.add_argument("--repo", required=True)
    ap.add_argument("--model", default="claude-haiku-5-5")
    ap.add_argument("--label", required=True)
    ap.add_argument("--variant", choices=["v1", "design", "concise", "functional"], required=True)
    ap.add_argument("--dirs", default="")
    ap.add_argument("--language", default="en")
    ap.add_argument("--out", required=True)
    ap.add_argument("--poll", type=int, default=20)
    a = ap.parse_args()
    global OWNER, REPO, REPO_URL
    OWNER, REPO = a.owner, a.repo
    REPO_URL = f"https://github.com/{OWNER}/{REPO}"

    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    log = (out / f"{a.label}_timeline.log").open("a", encoding="utf-8")

    def say(msg: str) -> None:
        line = f"{time.strftime('%Y-%m-%d %H:%M:%S')} {msg}"
        print(line, flush=True)
        log.write(line + "\n")
        log.flush()

    provider, model, cfg = default_model(a.model)
    (out / "models-config.json").write_text(json.dumps(cfg, indent=2), encoding="utf-8")
    say(f"service default: provider={provider} model={model}")
    if not model:
        say(f"STOP: the service does not offer model {a.model}; nothing submitted")
        return 2

    # One wiki per repository (wave I): engine v1 writes the code part of the default file, the functional run
    # merges its pages into the same file; the engine v2 developer wiki keeps its own file (experiment only).
    prefix = "deepwiki_v2cache_" if a.variant in ("design", "concise") else "deepwiki_cache_"
    cache = CACHE_DIR / f"{prefix}github_{OWNER}_{REPO}_{a.language}.json"
    if cache.exists():
        keep = out / f"_previous-cache-before-{a.label}.json"
        if a.variant == "functional":
            shutil.copy2(cache, keep)
            say(f"copied existing wiki cache to {keep.name}; removing only its functional part")
            q = f"/api/wiki_cache?owner={OWNER}&repo={REPO}&repo_type=github&language={a.language}&wiki_type=functional"
            try:
                say(f"strip functional: {json.dumps(http('DELETE', q))}")
            except Exception as e:  # noqa: BLE001
                say(f"strip functional failed: {e}")
        else:
            shutil.move(str(cache), str(keep))
            say(f"moved existing wiki cache to {keep.name}")

    body = {
        "repo_url": REPO_URL, "type": "github", "owner": OWNER, "repo": REPO,
        "provider": provider, "model": model, "language": a.language,
    }
    if a.variant != "v1":   # v1 = the original engine: the request carries no experiment field at all
        body["engine"] = "v2"
        body["wiki_type"] = {"design": "comprehensive", "concise": "concise", "functional": "functional"}[a.variant]
    if a.dirs:
        body["included_dirs"] = [d for d in a.dirs.split(",") if d]
    (out / f"{a.label}_request.json").write_text(json.dumps(body, indent=2), encoding="utf-8")
    sub = http("POST", "/wiki/tasks", body)
    say(f"submitted: {json.dumps(sub)}")
    if sub.get("from_cache"):
        say("STOP: service answered from_cache")
        return 3
    task_id = sub["task_id"]

    t0 = time.time()
    last = None
    status: dict = {}
    while True:
        time.sleep(a.poll)
        try:
            status = http("GET", f"/wiki/tasks/{task_id}")
        except urllib.error.HTTPError as e:
            if e.code == 404:
                say("task gone (404); checking the cache")
                break
            say(f"poll error {e.code}")
            continue
        except Exception as e:  # service restart, timeout
            say(f"poll error {type(e).__name__}: {e}")
            continue
        key = (status.get("status"), status.get("pages_done"), status.get("pages_total"))
        if key != last:
            say(f"status={key[0]} pages={key[1]}/{key[2]} elapsed={int(time.time() - t0)}s")
            last = key
        if status.get("status") in ("completed", "failed"):
            break

    (out / f"{a.label}_final-status.json").write_text(json.dumps(status, indent=2, default=str), encoding="utf-8")
    say(f"finished in {int(time.time() - t0)}s with status={status.get('status')} error={status.get('error')}")
    if not cache.exists():
        say("no wiki cache file was written")
        return 1
    wiki_path = out / f"{a.label}_wiki.json"
    shutil.copy2(cache, wiki_path)
    wiki = json.loads(wiki_path.read_text(encoding="utf-8"))
    (out / f"{a.label}_run_report.json").write_text(
        json.dumps(wiki.get("run_report"), indent=2, ensure_ascii=False), encoding="utf-8")
    pages_dir = out / f"{a.label}_pages"
    pages_dir.mkdir(exist_ok=True)
    for pid, page in (wiki.get("generated_pages") or {}).items():
        name = re.sub(r"[^A-Za-z0-9._-]+", "_", pid)[:120]
        (pages_dir / f"{name}.md").write_text(
            f"# {page.get('title', pid)}\n\n{page.get('content', '')}", encoding="utf-8")
    say(f"saved {len(wiki.get('generated_pages') or {})} pages; engine={wiki.get('engine')} "
        f"wiki_type={wiki.get('wiki_type')} provider={wiki.get('provider')} model={wiki.get('model')}")
    rr = wiki.get("run_report") or {}
    rr = rr.get("functional", rr)
    t = rr.get("totals") or {}
    if t:
        say(f"tokens: calls={t.get('calls')} in={t.get('in_total')} out={t.get('out_total')} "
            f"total={(t.get('in_total') or 0) + (t.get('out_total') or 0)}")
        for step, m in sorted((rr.get("meter") or {}).items(), key=lambda kv: -kv[1].get("in_total", 0)):
            say(f"  {step}: calls={m.get('calls')} in={m.get('in_total')} out={m.get('out_total')} max_in={m.get('max_in')}")
    return 0 if status.get("status") == "completed" else 1


if __name__ == "__main__":
    sys.exit(main())
