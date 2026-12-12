"""Stage-1 orchestrator: reads the repo and builds the Understanding and the System Brief. No engine code here."""
import posixpath
import re


from api.services.wiki.understanding.brief_naming import build_brief
from api.services.wiki.understanding.extract import assign_functions, extract_all
from api.services.wiki.understanding.files import Snapshot, read_repo_files, scope_hints
from api.services.wiki.understanding.graph import (
    bind_templates,
    build_components,
    complete_provider_paths,
    compute_type_uses,
    fan_in,
    find_entries,
    link_http,
    norm_http_path,
    resolve_calls,
    resolve_test_targets,
)
from api.services.wiki.understanding.imports import parse_imports
from api.services.wiki.understanding.labels import compute_labels
from api.services.wiki.understanding.llm import Run
from api.services.wiki.understanding.model import Edge, FileMeta, Fact, Function, Understanding
from api.services.wiki.understanding.parsers import (
    resolve_message_constants, run_parsers, sniff_assigns, sniff_controls, sniff_enums, sniff_guards, sniff_navigation, sniff_permissions, sniff_writes)
from api.services.wiki.understanding.ranges import repair_function_ranges
from api.services.wiki.understanding.rollup import summarize_components, summarize_repo


_T_CALL_RE = re.compile(r"\b(?:useTranslations?|getTranslations)\(\s*['\"]([\w.-]+)['\"]")
_T_EXTS = (".ts", ".tsx", ".js", ".jsx", ".vue", ".svelte")


def unique_fact_keys(facts: list[Fact]) -> None:
    """X10b/1, Z2/1: a rule is identified by `kind:key`, so two rules of one key in other files would share an id and
    every rule would cite the first one. A validation fact of a shared key gets `Fact.dup = n`; a guard fact of a shared
    key gets it when the guards differ (condition or message, the grouping of `_guard_rules`; equal ones are one rule).
    The suffix is in the id, not the key. Other kinds keep their id: one entity declared in two files is one entity (Z1-1)."""
    by_key: dict[tuple[str, str], list[Fact]] = {}
    for f in facts:
        if f.kind in ("rule.validation", "rule.guard"):
            by_key.setdefault((f.kind, f.key), []).append(f)
    for (kind, _), fs in by_key.items():
        if len(fs) < 2:
            continue
        if kind == "rule.validation":
            for n, f in enumerate(fs, 1):
                f.dup = n
            continue
        shape = lambda f: (str(f.attrs.get("condition_text") or ""), str(f.attrs.get("message") or ""))   # noqa: E731
        shapes = list(dict.fromkeys(shape(f) for f in fs))
        if len(shapes) > 1:
            for f in fs:
                f.dup = shapes.index(shape(f)) + 1


def _i18n_namespaces(snap) -> dict[str, list[str]]:
    """File path -> translation namespaces it asks for (useTranslations('ns')), in order of first use."""
    out: dict[str, list[str]] = {}
    for path, f in snap.items():
        if path.endswith(_T_EXTS):
            names = list(dict.fromkeys(_T_CALL_RE.findall(f.text)))
            if names:
                out[path] = names
    return out


def _is_readme(path: str) -> bool:
    return posixpath.basename(path).upper().startswith("README")


def _endpoint_id(f: Fact) -> tuple[str, str, str]:
    return (str(f.attrs.get("method", "")).upper(), norm_http_path(str(f.attrs.get("path", ""))),
            str(f.attrs.get("handler", "")).split(".")[-1].split("#")[-1])


def _same_endpoint(fact: Fact, parsed: list[Fact]) -> bool:
    """I10: the model's endpoint is the parser's when method, normalized path and handler agree
    (a path that only lacks the class-level prefix counts, in the same file)."""
    m, p, h = _endpoint_id(fact)
    for q in parsed:
        qm, qp, qh = _endpoint_id(q)
        if (qm, qh) != (m, h):
            continue
        if qp == p or (q.path == fact.path and (qp.endswith(p) or p.endswith(qp))):
            return True
    return False


async def understand(root: str, run: Run, *, filters: dict | None = None,
                     readme: bool = True) -> tuple[Understanding, Snapshot]:
    snap = read_repo_files(root, **(filters or {}))
    if not readme:
        snap = {p: f for p, f in snap.items() if not _is_readme(p)}

    parsed = run_parsers(snap)
    extractions = await extract_all(run, snap)

    complete_provider_paths(list(parsed) + [f for ex in extractions for f in ex.facts], snap)
    parser_provides = [f for f in parsed if f.kind == "contract.http.provides"]
    facts: list[Fact] = list(parsed)
    functions: dict[str, Function] = {}
    file_summaries = {}
    stats: dict[str, int] = {}
    for ex in extractions:
        file_summaries[ex.path] = ex.summary
        for fn in ex.functions:
            functions[fn.id] = fn
        for fact in ex.facts:
            if fact.kind == "contract.http.provides" and _same_endpoint(fact, parser_provides):
                continue
            facts.append(fact)
        for k, v in ex.stats.items():
            stats[k] = stats.get(k, 0) + v

    imports = {p: parse_imports(p, f.text) for p, f in snap.items() if not f.skipped}   # K1
    for k, v in repair_function_ranges(functions, snap, imports).items():   # O0: ranges cut short lose calls
        stats[k] = stats.get(k, 0) + v
    assign_functions(facts, functions)
    facts.extend(sniff_writes(snap, functions, facts))   # K6: writes the extraction missed
    facts.extend(sniff_permissions(snap, functions, facts))   # M8: FastAPI dependency guards
    facts.extend(sniff_enums(snap, facts))   # N2: enumerations by code
    facts.extend(sniff_assigns(snap, functions, facts))   # N4: free state assignment
    sniffed = sniff_guards(snap, functions, facts)   # S1: guards the extraction missed
    facts.extend(sniffed)
    stats["guards_sniffed"] = len(sniffed)
    stats["message_constants"] = resolve_message_constants(snap, facts)   # N: a guard message that names a constant
    nav = sniff_navigation(snap, functions, facts)   # M-a: links, router calls, redirects
    facts.extend(nav)
    stats["navigation_sniffed"] = len(nav)
    stats["controls_sniffed"] = sniff_controls(snap, facts)   # T1: form control of a field
    unique_fact_keys(facts)   # X10b/1: a fact id is kind:key; a key shared across files must not merge citations
    bind_templates(facts, snap)
    paths = set(snap)
    call_edges, call_stats = resolve_calls(functions, imports, paths)
    for k, v in call_stats.items():
        stats[k] = stats.get(k, 0) + v
    edges: list[Edge] = call_edges + link_http(facts, functions)
    resolve_test_targets(facts, functions)
    fanin = fan_in(edges)
    entries = find_entries(facts, functions, edges, max_depth=run.settings.flows_max_depth)

    u = Understanding(root=root)
    u.files = {p: FileMeta(lines=len(f.lines), sha256=f.sha256, kind=f.kind, component=f.component,
                           is_test=f.is_test, skipped=f.skipped) for p, f in snap.items()}
    u.functions = functions
    u.scope_hints = scope_hints(root, snap, filters)   # Z3-5
    u.edges = edges
    u.facts = facts
    u.type_uses = compute_type_uses(functions, facts, snap, imports, paths)   # K3
    u.components = build_components(snap, functions, facts, fanin)
    u.file_summaries = file_summaries
    u.entries = entries
    u.component_summaries = await summarize_components(run, u)

    readme_paths = sorted(p for p in snap if "/" not in p and _is_readme(p))
    readme_text = snap[readme_paths[0]].text if readme_paths else ""
    u.repo_summary = await summarize_repo(run, u, readme_text)

    u.i18n_ns = _i18n_namespaces(snap)
    u.labels = compute_labels(u, language=run.settings.language)
    u.brief = await build_brief(run, u, snap)

    for k, v in u.brief.stats.items():
        stats.setdefault(k, v)
    stats.update({"files": len(snap), "functions": len(functions), "facts": len(facts),
                  "edges": len(edges), "entries": len(entries)})
    stats.update({f"failed_{step}": n for step, n in run.failures.items()})
    u.stats = stats
    return u, snap
