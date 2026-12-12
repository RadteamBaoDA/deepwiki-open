"""A8 code-generated parts: component diagram, HTTP endpoint table, insert into a page.

Pure code, no model call. The same input gives byte-identical text.
"""
import re
from collections import Counter

from api.services.wiki.understanding.files import Snapshot, component_dir
from api.services.wiki.understanding.model import Understanding
from api.services.wiki.understanding.page_checks import import_pairs, resolved_calls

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


def endpoint_table(u: Understanding, files: set[str] | None = None) -> str:
    facts = sorted((f for f in u.facts_of("contract.http.provides") if files is None or f.path in files),
                   key=lambda f: f.key)
    if not facts:
        return ""
    rows = ["| Method | Path | Handler | Source |", "|---|---|---|---|"]
    for f in facts:
        rows.append(f"| {f.attrs.get('method', '').upper()} | {f.attrs.get('path', '')} | "
                    f"{f.attrs.get('handler', '')} | [{f.label}]() |")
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
