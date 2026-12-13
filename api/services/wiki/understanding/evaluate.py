"""Experiment runner (Task 25, PC-28, PC-32): runs engine v2, the functional engine and v1 on the fixture app and on
this clone, measures G1-G4 and H1-H3, and writes report.json, report.md and one cache dump per run.

Manual run with the configured model (from the clone root):
  .venv/Scripts/python -m api.services.wiki.understanding.evaluate --targets fixture,self --engines v1,v2,functional --language en
"""
import argparse
import asyncio
import json
import re
import sys
import time
from collections.abc import Callable, Coroutine
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import api.services.research as research_mod
import api.services.wiki.tasks as wt
from api.config import configs
from api.schemas.repo import RepoInfo
from api.schemas.wiki import WikiCacheData, WikiPage
from api.services.wiki.content import RepoUrlContext
from api.services.wiki.understanding.engine_functional import generate_functional
from api.services.wiki.understanding.engine_v2 import PLACEHOLDER, generate_v2
from api.services.wiki.understanding.files import component_dir, read_repo_files
from api.services.wiki.understanding.frame import build_frame
from api.services.wiki.understanding.llm import LLM, GeneratorLLM, Meter, Run, Settings, tok
from api.services.wiki.understanding.validate import check, parse_citations
from api.utils import deepwiki_root

# ponytail: paths are fixed to this clone layout (api/services/wiki/understanding -> clone root).
CLONE = Path(__file__).resolve().parents[4]
FIXTURE = CLONE / "tests" / "fixtures" / "order_app"
GOLDEN_FILE = CLONE / "tests" / "fixtures" / "order_app.golden.json"
PLACEHOLDER_PREFIX = PLACEHOLDER.split("{", 1)[0]  # "Error generating content: "
MIN_CONTEXT = 16384
PREFLIGHT_TIMEOUT = 60
ENGINES = ("v1", "v2", "functional")
TARGETS = ("fixture", "self")
# (run name, depth, writer budget override or None, readme)
V2_RUNS = (
    ("v2_concise", "concise", None, True),
    ("v2_comprehensive", "comprehensive", None, True),
    ("v2_g3", "comprehensive", 10000, True),
    ("v2_no_readme", "comprehensive", None, False),
)


@dataclass
class _Target:
    name: str
    root: str
    repo_name: str
    filters: dict
    golden: dict | None


@dataclass
class _Ctx:
    target: _Target
    settings: Settings
    factory: Callable[[], LLM]
    out: Path
    provider: str | None
    model: str | None


def _target(name: str) -> _Target:
    if name == "fixture":
        golden = json.loads(GOLDEN_FILE.read_text(encoding="utf-8"))
        return _Target("fixture", str(FIXTURE), "order_app", {}, golden)
    return _Target("self", str(CLONE), CLONE.name, {"excluded_dirs": ["fixtures"]}, None)


# --- measures ---------------------------------------------------------------------------------------------

def _share(a: int, b: int) -> float | None:
    return round(a / b, 4) if b else None


def _ratio(a: int, b: int) -> float | None:
    return round(a / b, 3) if b else None


def _endpoint_group(key: str) -> str | None:
    """'POST /api/orders/{id}/approve' -> '/api/orders' (first two path segments)."""
    path = key.split(" ", 1)[-1]
    segs = [s for s in path.split("/") if s][:2]
    return "/" + "/".join(segs) if segs else None


def _cites(d: dict) -> dict[str, int]:
    return {"valid": d.get("valid", 0), "grounded": d.get("grounded", 0), "total": d.get("total", 0)}


def _calls(meter: Meter, step: str) -> int:
    return meter.summary().get(step, {}).get("calls", 0)


def _largest(meter: Meter) -> dict[str, dict[str, int]]:
    return {s: {"max_in": v["max_in"], "max_out": v["max_out"]} for s, v in meter.summary().items()}


def _structure_metrics(structure, pages: dict[str, WikiPage], depth: str, component_pages: int | None) -> dict:
    contents = [p.content for p in pages.values()]
    return {
        "depth": depth,
        "pages": len(pages),
        "sections": len(structure.sections or []),
        "component_pages": component_pages,
        "h2_per_page_max": max((len(re.findall(r"^## ", c, re.M)) for c in contents), default=0),
        "diagrams_per_page_max": max((c.count("```mermaid") for c in contents), default=0),
    }


def measure_v2(res, depth: str, meter: Meter) -> dict:
    u = res.understanding
    content = "\n".join(p.content for p in res.pages.values())
    # I-13: a component counts as covered only through a page that was really published (not the error
    # placeholder): the page's slot has it in scope, the page lists one of its files, or its diagram shows it
    ok = {k: p for k, p in res.pages.items() if not p.content.startswith(PLACEHOLDER_PREFIX)}
    slot_scope = {s.key: set(s.scope.split(",")) for s in build_frame(u, depth) if s.scope}
    scoped = {c for k in ok for c in slot_scope.get(k, ())}
    for p in ok.values():
        files = set(p.filePaths or [])
        scoped |= {k for k, comp in u.components.items() if files & set(comp.files)}
    ok_content = "\n".join(p.content for p in ok.values())
    diagram = {k for k, c in u.components.items()      # Y12-1: the diagram label is the real directory
               if f'["{k}"]' in ok_content or f'["{component_dir(c.files, k)}"]' in ok_content}
    comps = set(u.components)
    groups = {g for g in (_endpoint_group(f.key) for f in u.facts if f.kind == "contract.http.provides") if g}
    rep = res.report
    return {
        "G1": {
            "components": len(comps),
            "components_covered": _share(len(comps & (scoped | diagram)), len(comps)),
            "endpoint_groups": len(groups),
            "endpoint_groups_covered": _share(sum(g in content for g in groups), len(groups)),
        },
        "G2": {"citations_raw": _cites(rep["citations_raw"]), "citations_final": _cites(rep["citations_final"])},
        "G3": {
            "largest_prompt": {s: v["max_in"] for s, v in meter.summary().items()},
            "pages_planned": rep["pages"],
            "pages_completed": rep["pages"] - len(rep["failed"]),
            "failed": rep["failed"],
        },
        # component pages actually published (a resources-only component has a slot but no page)
        "G4": _structure_metrics(res.structure, res.pages, depth,
                                 sum(1 for k in res.pages if k.startswith("component--"))),
        "H3": {
            "largest_per_step": _largest(meter),
            "calls_per_file": _ratio(_calls(meter, "extract"), len(u.file_summaries)),
            "calls_per_use_case": None,
        },
    }


def _h1(caps: list, golden: dict) -> dict:
    gold = [c["primary_entity"] for c in golden["capabilities"]]
    model = [c.primary_entity for c in caps]
    return {
        "precision": _share(sum(e in gold for e in model), len(model)),
        "recall": _share(sum(g in model for g in gold), len(gold)),
        "model_capabilities": len(model),
        "golden_capabilities": len(gold),
    }


def _rule_key(r: dict) -> tuple:
    """Id-free identity of a rule (I-15): what it checks, not its number."""
    if r.get("source") == "guard":
        return ("guard", r.get("message"))
    if r.get("source") == "transition":
        return ("transition", r.get("entity"), r.get("field"), r.get("to"))
    return (r.get("source"), r.get("target"), r.get("constraint"))


def _canon(value: Any, ids: dict[str, tuple]) -> Any:
    """Rule ids (a string, an `a, b` string or a list) replaced by rule keys; other values unchanged."""
    if isinstance(value, list):
        return [_canon(v, ids) for v in value]
    if isinstance(value, str) and value and all(p in ids for p in value.split(", ")):
        return [ids[p] for p in value.split(", ")] if ", " in value else ids[value]
    return value


def _step_match(g: dict, m: dict, gids: dict | None = None, mids: dict | None = None) -> bool:
    gids, mids = gids or {}, mids or {}
    ms = m.get("slots", {})
    return m.get("type") == g.get("type") and all(
        _canon(ms.get(k), mids) == _canon(v, gids) if k in ("rule", "rules") else ms.get(k) == v
        for k, v in g.items() if k != "type")


def _exc_match(g: dict, m: dict) -> bool:
    """`rule` is compared only when the golden exception has no outcome (the outcome is the stable identity)."""
    return m.get("kind") == g.get("kind") and all(
        m.get(k) == v for k, v in g.items() if k != "kind" and not (k == "rule" and "outcome" in g))


def _in_order(golden_items: list[dict], model_items: list[dict], match: Callable[[dict, dict], bool]) -> int:
    """Golden items found in the model in the same order (greedy subsequence)."""
    found = j = 0
    for g in golden_items:
        k = next((i for i in range(j, len(model_items)) if match(g, model_items[i])), None)
        if k is not None:
            found += 1
            j = k + 1
    return found


def _find_use_case(g: dict, ucs: list[dict]) -> dict:
    """Golden use case -> model use case by handler (commands) or by screen (queries), never by id (I-15)."""
    if g.get("handler"):
        return next((uc for uc in ucs if uc.get("handler") == g["handler"]), {})
    return next((uc for uc in ucs if uc.get("kind") == g.get("kind") and uc.get("screen") == g.get("screen")), {})


def _h2(ucs: list[dict], golden: dict, rep: dict, model_rules: list[dict] | None = None) -> dict:
    gids = {r["id"]: _rule_key(r) for r in golden.get("rules", [])}
    mids = {r["id"]: _rule_key(r) for r in model_rules or []}
    s_gold = s_found = e_gold = e_found = 0
    for g in golden["use_cases"]:
        m = _find_use_case(g, ucs)
        gs, ge = g.get("steps", []), g.get("exceptions", [])
        s_gold += len(gs)
        s_found += _in_order(gs, m.get("steps", []), lambda a, b: _step_match(a, b, gids, mids))
        e_gold += len(ge)
        e_found += _in_order(ge, m.get("exceptions", []), _exc_match)
    items = sum(len(uc["steps"]) + len(uc["exceptions"]) for uc in ucs)
    return {
        "step_accuracy": _share(s_found, s_gold),
        "exception_accuracy": _share(e_found, e_gold),
        "steps_golden": s_gold,
        "steps_found": s_found,
        "exceptions_golden": e_gold,
        "exceptions_found": e_found,
        "template_share": _share(rep["templates_used"], items),
    }


def measure_functional(res, depth: str, meter: Meter, golden: dict | None) -> dict:
    u = res.understanding
    rep = res.report
    out: dict[str, Any] = {
        "G4": _structure_metrics(res.structure, res.pages, depth, None),
        "H3": {
            "largest_per_step": _largest(meter),
            "calls_per_file": _ratio(_calls(meter, "extract"), len(u.file_summaries)),
            "calls_per_use_case": _ratio(_calls(meter, "uc.phrase"), rep["use_cases"]),
        },
        "failed": rep["failed"],
    }
    if golden is not None:
        out["H1"] = {**_h1(u.brief.capabilities if u.brief else [], golden),
                     # I-14: sentences removed by Brief verification (AC-71); page sentences without a ref are a
                     # different counter
                     "removed_sentences": ((u.brief.stats if u.brief else None) or {}).get("removed_sentences", 0),
                     "page_sentences_removed": rep["removed_sentences"]}
        out["H2"] = _h2(res.functional_model["use_cases"], golden, rep, res.functional_model["rules"])
    return out


# --- runs -------------------------------------------------------------------------------------------------

def _dump(ctx: _Ctx, run_name: str, *, structure, pages, engine: str | None, wiki_type: str | None,
          brief: dict | None, functional_model: dict | None, report: dict | None) -> None:
    cache = WikiCacheData(
        wiki_structure=structure,
        generated_pages=pages,
        repo=RepoInfo(owner="eval", repo=ctx.target.repo_name, type="local", token=None,
                      repoUrl=ctx.target.root),
        provider=ctx.provider,
        model=ctx.model,
        engine=engine,
        wiki_type=wiki_type,
        brief=brief,
        functional_model=functional_model,
        run_report=report,
    )
    path = ctx.out / f"{ctx.target.name}_{run_name}.json"
    path.write_text(json.dumps(cache.model_dump(mode="json"), ensure_ascii=False, indent=2, default=str),
                    encoding="utf-8")


async def _run_v2(ctx: _Ctx, run_name: str, depth: str, budget: int | None, readme: bool) -> dict:
    t = ctx.target
    settings = ctx.settings if budget is None else ctx.settings.with_budget("writer", budget)
    run = Run.create(ctx.factory(), settings)
    url = RepoUrlContext(type="local", repo_url=t.root, default_branch="main")
    t0 = time.perf_counter()
    res = await generate_v2(run, t.root, depth=depth, repo_name=t.repo_name, url_ctx=url, filters=t.filters,
                            readme=readme)
    metrics = measure_v2(res, depth, run.meter)
    metrics["totals"] = run.meter.totals()
    metrics["wall_seconds"] = round(time.perf_counter() - t0, 2)
    brief = res.understanding.brief
    _dump(ctx, run_name, structure=res.structure, pages=res.pages, engine="v2", wiki_type=depth,
          brief=brief.model_dump(mode="json") if brief else None, functional_model=None, report=res.report)
    return metrics


async def _run_functional(ctx: _Ctx) -> dict:
    t = ctx.target
    run = Run.create(ctx.factory(), ctx.settings)
    url = RepoUrlContext(type="local", repo_url=t.root, default_branch="main")
    t0 = time.perf_counter()
    res = await generate_functional(run, t.root, depth="comprehensive", repo_name=t.repo_name, url_ctx=url,
                                    filters=t.filters, readme=True)
    metrics = measure_functional(res, "comprehensive", run.meter, t.golden)
    metrics["totals"] = run.meter.totals()
    metrics["wall_seconds"] = round(time.perf_counter() - t0, 2)
    brief = res.understanding.brief
    _dump(ctx, "functional", structure=res.structure, pages=res.pages, engine="functional",
          wiki_type="functional", brief=brief.model_dump(mode="json") if brief else None,
          functional_model=res.functional_model, report=res.report)
    return metrics


async def _run_v1(ctx: _Ctx) -> dict:
    """PC-32: unchanged generate_repo_wiki; _save, prompt_builder and research_chat are patched for this run only."""
    t = ctx.target
    captured: dict[str, Any] = {}
    prompts: list[int] = []
    outputs: list[int] = []
    saved = (wt._save, research_mod.prompt_builder, wt.research_chat)

    async def save(task, pages):
        captured["pages"] = pages
        captured["structure"] = task.wiki_structure

    def build_prompt(*args, **kwargs):
        prompt = saved[1](*args, **kwargs)
        prompts.append(tok(prompt))
        return prompt

    async def chat(request):
        stream = await saved[2](request)

        async def recorded():
            parts: list[str] = []
            async for chunk in stream:
                parts.append(chunk)
                yield chunk
            outputs.append(tok("".join(parts)))

        return recorded()

    wt._save, research_mod.prompt_builder, wt.research_chat = save, build_prompt, chat
    t0 = time.perf_counter()
    try:
        req = wt.WikiTaskRequest(repo_url=t.root, type="local", owner="eval", repo=t.repo_name,
                                 comprehensive=True, language=ctx.settings.language,
                                 provider=ctx.provider or configs["default_provider"], model=ctx.model)
        task = wt.WikiTask.from_wiki_request(req)
        task.default_branch = "main"
        await wt.generate_repo_wiki(task)
    finally:
        wt._save, research_mod.prompt_builder, wt.research_chat = saved

    pages: dict[str, WikiPage] = captured.get("pages") or {}
    if not pages:
        raise RuntimeError(task.error or "no pages were saved")
    structure = captured["structure"]
    snap = read_repo_files(t.root, **t.filters)
    cites = [c for p in pages.values() for c in parse_citations(p.content)]
    metrics = {
        "G2": {"valid": sum(check(c, snap, set())[0] for c in cites), "total": len(cites)},
        "G4": _structure_metrics(structure, pages, "comprehensive", None),
        "H3": {"largest_prompt": max(prompts, default=0), "largest_output": max(outputs, default=0)},
        "totals": {"calls": len(outputs), "in_total": sum(prompts), "out_total": sum(outputs)},
        "wall_seconds": round(time.perf_counter() - t0, 2),
    }
    _dump(ctx, "v1", structure=structure, pages=pages, engine=None, wiki_type=None, brief=None,
          functional_model=None, report=None)
    return metrics


async def _safe(coro: Coroutine[Any, Any, dict]) -> dict:
    try:
        return await coro
    except Exception as e:  # noqa: BLE001 - one failed run is reported, the evaluation continues
        return {"error": f"{type(e).__name__}: {str(e)[:300]}"}


async def _run_target(ctx: _Ctx, engines: list[str]) -> dict[str, dict]:
    runs: dict[str, dict] = {}
    if "v1" in engines:
        runs["v1"] = await _safe(_run_v1(ctx))
    if "v2" in engines:
        for name, depth, budget, readme in V2_RUNS:
            runs[name] = await _safe(_run_v2(ctx, name, depth, budget, readme))
    if "functional" in engines:
        runs["functional"] = await _safe(_run_functional(ctx))
    return runs


# --- report -----------------------------------------------------------------------------------------------

def _flatten(d: dict, prefix: str = "") -> dict[str, Any]:
    out: dict[str, Any] = {}
    for k, v in d.items():
        key = f"{prefix}{k}"
        if isinstance(v, dict):
            out.update(_flatten(v, key + "."))
        elif isinstance(v, list):
            out[key] = json.dumps(v, ensure_ascii=False)
        else:
            out[key] = v
    return out


def _cell(v: Any) -> str:
    if v is None:
        return "n/a"
    return str(v).replace("|", "\\|").replace("\n", " ")


def _table(headers: list[str], rows: list[list[str]]) -> list[str]:
    lines = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    lines += ["| " + " | ".join(r) + " |" for r in rows]
    return lines


def _markdown(report: dict, out: Path) -> str:
    meta = report["_meta"]
    lines = ["# Understanding experiment", "", f"- Output: `{out}`", f"- Language: {meta['language']}",
             f"- Context window: {meta['context_window']}", ""]
    for target, runs in report.items():
        if target == "_meta":
            continue
        flat = {run: _flatten(m) for run, m in runs.items()}
        keys = list(dict.fromkeys(k for f in flat.values() for k in f))
        totals = [k for k in keys if k.startswith(("totals.", "wall_seconds", "error"))]
        hyp = [k for k in keys if k not in totals]
        headers = ["Metric", *flat]
        lines += [f"## {target}", "", "### Run totals", ""]
        lines += _table(headers, [[k, *(_cell(flat[r].get(k)) for r in flat)] for k in totals])
        lines += ["", "### Hypotheses (G1-G4, H1-H3)", ""]
        lines += _table(headers, [[k, *(_cell(flat[r].get(k)) for r in flat)] for k in hyp])
        lines.append("")
    return "\n".join(lines)


# --- entry point ------------------------------------------------------------------------------------------

def _parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="evaluate", description="Understanding engines experiment (Task 25)")
    p.add_argument("--targets", default="fixture,self")
    p.add_argument("--engines", default="v1,v2,functional")
    p.add_argument("--provider", default=None)
    p.add_argument("--model", default=None)
    p.add_argument("--context-window", type=int, default=32768)
    p.add_argument("--language", default="en")
    p.add_argument("--no-code-first", action="store_true")
    p.add_argument("--verify-pass", action="store_true")
    p.add_argument("--out", default=None)
    return p


async def _preflight(factory: Callable[[], LLM], settings: Settings) -> str | None:
    """None when the model answers; otherwise the reason (exception class or EmptyAnswer)."""
    try:
        run = Run.create(factory(), settings)
        answer = await asyncio.wait_for(run.call("Reply with the word OK.", step="preflight"), PREFLIGHT_TIMEOUT)
    except Exception as e:  # noqa: BLE001 - any failure means the model is not reachable
        return type(e).__name__
    return None if answer.strip() else "EmptyAnswer"


async def main(argv: list[str] | None = None, *, llm_factory: Callable[[], LLM] | None = None) -> int:
    p = _parser()
    args = p.parse_args(argv)
    if args.context_window < MIN_CONTEXT:
        print("context_too_small", file=sys.stderr)
        return 2
    targets = [t for t in args.targets.split(",") if t]
    engines = [e for e in args.engines.split(",") if e]
    if not set(targets) <= set(TARGETS) or not set(engines) <= set(ENGINES):
        p.error("unknown --targets or --engines value")

    factory = llm_factory or (lambda: GeneratorLLM(args.provider, args.model))
    settings = Settings(context_window=args.context_window, language=args.language,
                        code_first=not args.no_code_first, verify_pass=args.verify_pass)
    reason = await _preflight(factory, settings)
    if reason:
        print(f"model not reachable ({reason})", file=sys.stderr)
        return 2

    out = Path(args.out) if args.out else Path(deepwiki_root()) / "wikicache" / "experiment" / time.strftime(
        "%Y%m%d-%H%M%S")
    out.mkdir(parents=True, exist_ok=True)
    report: dict[str, Any] = {"_meta": {"context_window": args.context_window, "language": args.language,
                                  "code_first": settings.code_first, "verify_pass": settings.verify_pass}}
    for name in targets:
        ctx = _Ctx(_target(name), settings, factory, out, args.provider, args.model)
        report[name] = await _run_target(ctx, engines)

    (out / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    (out / "report.md").write_text(_markdown(report, out), encoding="utf-8")
    print(str(out))
    return 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
