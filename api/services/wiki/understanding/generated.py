"""A8 code-generated parts: component diagram, function, guard and endpoint tables, page insertion.

Pure code, no model call. The same input gives byte-identical text.
"""
import re
from collections import Counter, defaultdict
from html import escape

from api.services.wiki.understanding.context import _test_only
from api.services.wiki.understanding.files import Snapshot, component_dir
from api.services.wiki.understanding.model import Fact, Understanding, label
from api.services.wiki.understanding.page_checks import _guard_exit, import_pairs, resolved_calls

GENERATED_DESC = {
    "component_diagram": "diagram of components and the calls between them",
    "table:http_endpoints": "table of HTTP endpoints with handlers",
}
MAX_NODES = 30
MAX_EDGES = 60
_MARKER_RE = re.compile(r"<!-- gen:[^\n]*? -->\n?")
_H2_RE = re.compile(r"^## (.+?)[ \t]*$", re.M)


def _top_edges(pairs: list[tuple[str, str, int]]) -> list[tuple[str, str, int]]:
    # ponytail: edge cap is applied after grouping; a hub-heavy repo loses its tail edges silently.
    top = sorted(pairs, key=lambda e: (-e[2], e[0], e[1]))[:MAX_EDGES]
    return sorted(top, key=lambda e: (e[0], e[1]))


def _component_counts(u: Understanding, snap: Snapshot) -> dict[tuple[str, str], int]:
    """Component pairs that a real import or a resolved call joins, counted per link (fix wave R). A call
    counts when it is exact or lands in the caller's file or an imported file (see resolved_calls)."""
    out: Counter = Counter()
    for a, b in import_pairs(snap):
        if a in snap and b in snap and snap[a].component != snap[b].component:
            out[(snap[a].component, snap[b].component)] += 1
    for src, dst in sorted(resolved_calls(u, snap)):
        fa, fb = u.functions.get(src), u.functions.get(dst)
        if fa is None or fb is None or fa.path not in snap or fb.path not in snap:
            continue
        ca, cb = snap[fa.path].component, snap[fb.path].component
        if ca != cb:
            out[(ca, cb)] += 1
    return dict(out)


def component_diagram(u: Understanding, snap: Snapshot) -> str:
    comps = sorted(u.components.values(), key=lambda c: c.key)
    if not comps:
        return ""
    units = sorted({c.unit for c in comps})
    counts = _component_counts(u, snap)
    lines = ["graph TD"]
    if len(comps) <= MAX_NODES:
        node = {c.key: f"c{i}" for i, c in enumerate(comps)}
        for ui, unit in enumerate(units):
            lines.append(f'  subgraph u{ui}["{unit}"]')
            lines.extend(f'    {node[c.key]}["{component_dir(c.files, c.key)}"]' for c in comps if c.unit == unit)
            lines.append("  end")
        pairs = [(node[a], node[b], n) for (a, b), n in counts.items() if a in node and b in node]
    else:
        unit_of = {c.key: c.unit for c in comps}
        node = {unit: f"n{ui}" for ui, unit in enumerate(units)}
        lines.extend(f'  {node[unit]}["{unit}"]' for unit in units)
        agg: Counter = Counter()
        for (a, b), n in counts.items():
            ua, ub = unit_of.get(a), unit_of.get(b)
            if ua and ub and ua != ub:
                agg[(ua, ub)] += n
        pairs = [(node[a], node[b], n) for (a, b), n in agg.items()]
    lines.extend(f"  {src} -->|{n}| {dst}" for src, dst, n in _top_edges(pairs))
    return "```mermaid\n" + "\n".join(lines) + "\n```"


def _cell(value: object, *, code: bool = False) -> str:
    text = " ".join(str(value or "").splitlines()).strip()
    if not text:
        return "\u2014"
    text = text.replace("|", r"\|")
    if code:
        fence = "`" * (1 + max((len(m) for m in re.findall(r"`+", text)), default=0))
        pad = " " if text.startswith("`") or text.endswith("`") else ""
        return f"{fence}{pad}{text}{pad}{fence}"
    return escape(text, quote=False).replace("[", r"\[").replace("`", r"\`")


def _owner(f: Fact, u: Understanding) -> str | None:
    if f.fn in u.functions:
        return f.fn
    if f.kind == "contract.http.provides":
        # Route decorators can precede the function's range.
        name = f.attrs.get("handler")
        matches = [g.id for g in u.functions.values() if g.path == f.path and name in (g.name, g.qualified)]
        if len(matches) == 1:
            return matches[0]
    return None


def function_table(ids: list[str], u: Understanding, snap: Snapshot, *, whole_repo: bool = True) -> str:
    fns = [u.functions[i] for i in sorted(set(ids)) if i in u.functions]
    if not fns:
        return ""
    callers = Counter(dst for src, dst in resolved_calls(u, snap) if src != dst)
    kinds = defaultdict(set)
    paths = {fn.path for fn in fns}
    for f in u.facts:
        if f.path not in paths:
            continue
        if f.kind == "contract.http.provides":
            kinds[_owner(f, u)].add("route")
        elif f.kind == "rule.guard":
            kinds[f.fn].add("guard")
        elif f.kind == "data.effect":
            op = f.attrs.get("op")
            if op in ("read", "create", "update", "delete", "write"):
                kinds[f.fn].add("read" if op == "read" else "write")
    rows = ["| Name | Kind | Callers | Source |", "|---|---|---|---|"]
    memo = {}
    for fn in fns:
        kind = next((k for k in ("route", "guard", "write", "read") if k in kinds[fn.id]), "helper")
        count = str(callers[fn.id] or "no callers found")
        if whole_repo and _test_only(fn, u, snap, memo):
            count += " (used only by tests)"
        rows.append(f"| {_cell(fn.qualified or fn.name, code=True)} | {kind} | {count} | "
                    f"[{label(fn.path, fn.start, fn.end)}]() |")
    return "\n".join(rows)


def guard_table(facts: list[Fact], snap: Snapshot) -> str:
    if not facts:
        return ""
    rows = ["| Condition | Exit | Message | Source |", "|---|---|---|---|"]
    for f in sorted(facts, key=lambda x: (x.path, x.start, x.end, x.id)):
        outcome = f.attrs.get("outcome")
        direct = _guard_exit(f, snap)
        exit_kind = {"throw": "raise", "raise": "raise", "return_error": "return", "return": "return",
                     "redirect": "redirect"}.get(str(outcome))
        if direct and outcome != "redirect":
            exit_kind = direct[0]
        cond = _cell(f.attrs.get("condition_text"), code=True)
        rows.append(f"| {cond} | {_cell(exit_kind)} | {_cell(f.attrs.get('message'))} | [{f.label}]() |")
    return "\n".join(rows)


def endpoint_table(u: Understanding, files: set[str] | None = None) -> str:
    facts = sorted((f for f in u.facts_of("contract.http.provides") if files is None or f.path in files),
                   key=lambda f: (f.key, f.label))
    if not facts:
        return ""
    guards = defaultdict(set)
    for g in u.facts_of("rule.guard"):
        if g.fn:
            guards[g.fn].add(g.id)
    ids = [sorted(guards.get(_owner(f, u), ())) for f in facts]
    show_ids = files is not None or any(ids)
    rows = (["| Method | Path | Handler | Guard IDs | Source |", "|---|---|---|---|---|"] if show_ids else
            ["| Method | Path | Handler | Source |", "|---|---|---|---|"])
    for f, linked in zip(facts, ids):
        extra = f"{_cell(', '.join(linked))} | " if show_ids else ""
        rows.append(f"| {_cell(f.attrs.get('method')).upper()} | {_cell(f.attrs.get('path'))} | "
                    f"{_cell(f.attrs.get('handler'))} | {extra}[{f.label}]() |")
    return "\n".join(rows)


def render_parts(ids: list[str], u: Understanding, snap: Snapshot) -> dict[str, str]:
    out: dict[str, str] = {}
    for pid in ids:
        if pid == "component_diagram":
            text = component_diagram(u, snap)
        elif pid == "table:http_endpoints":
            text = endpoint_table(u)
        else:
            continue
        if text:
            out[pid] = text
    return out


def _append_to_section(md: str, part: str, title: str) -> str:
    heads = list(_H2_RE.finditer(md))
    if not heads:
        return md.rstrip() + "\n\n" + part + "\n"
    target = next((i for i, m in enumerate(heads) if title and m.group(1).strip().lower() == title.lower()), 0)
    s = heads[target].start()
    e = heads[target + 1].start() if target + 1 < len(heads) else len(md)
    body = md[s:e].rstrip()
    tail = md[e:]
    if tail:
        return md[:s] + body + "\n\n" + part + "\n\n" + tail
    return md[:s] + body + "\n\n" + part + "\n"


def insert(md: str, parts: dict[str, str], assigned: dict[str, str]) -> str:
    for pid in sorted(parts):
        marker = f"<!-- gen:{pid} -->"
        if marker in md:
            md = md.replace(marker, parts[pid])
        else:
            md = _append_to_section(md, parts[pid], assigned.get(pid, ""))
    return _MARKER_RE.sub("", md)
