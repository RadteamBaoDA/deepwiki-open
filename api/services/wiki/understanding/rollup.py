"""Roll-up summaries: reduce file summaries into component and repository summaries (GA A2)."""
import asyncio
import fnmatch
import json
import posixpath
from collections import Counter
from typing import TypeVar

from pydantic import BaseModel

from api.logger import get_logger
from api.services.wiki.understanding.files import component_dir
from api.services.wiki.understanding.graph import component_edges, fan_in
from api.services.wiki.understanding.llm import Run, role_of, tok
from api.services.wiki.understanding.model import (
    ComponentSummary,
    MainFlow,
    RepoSummary,
    Understanding,
)

logger = get_logger(__name__)
T = TypeVar("T", bound=BaseModel)

COMPONENT_SYSTEM = (
    "SYSTEM You summarize one component of a repository for a code wiki. Use only the given text. "
    "JSON only: purpose, responsibilities, key_files (≤ 10, {path, role}), interfaces ({name, kind, role}), "
    "depends_on (component keys), notes."
)
REPO_SYSTEM = (
    "SYSTEM You summarize a repository for a code wiki. Use only the given text. "
    "JSON only: purpose, domain, architecture_style, main_flows (≤ 8, {name, components}), notes."
)
COMPONENT_SKELETON = (
    'Answer with exactly this JSON shape: {"purpose": "string", "responsibilities": ["string"], '
    '"key_files": [{"path": "string", "role": "string"}] (at most 10), '
    '"interfaces": [{"name": "string", "kind": "string", "role": "string"}], '
    '"depends_on": ["component key"], "notes": "string"}'
)
REPO_SKELETON = (
    'Answer with exactly this JSON shape: {"purpose": "string", "domain": "string", '
    '"architecture_style": "string", "main_flows": [{"name": "string", "components": ["component key"]}] '
    '(at most 8), "notes": "string"}'
)
BUILD_FILE_PATTERNS = (
    "package.json", "pom.xml", "build.gradle", "build.gradle.kts", "pyproject.toml", "go.mod",
    "Cargo.toml", "*.csproj", "Dockerfile", "docker-compose*.yml",
)
README_TOKENS = 2000
MERGE_LEVEL = 4
ROLLUP_PROMPT_TOKENS = 8000   # Q2-E: a roll-up prompt stays under min(B, this)


def _prompt(head: str, items: list[str], tail: str = "") -> str:
    return "\n".join([head, *items, tail] if tail else [head, *items])


def _item_key(item) -> str:
    return item.model_dump_json() if isinstance(item, BaseModel) else json.dumps(item, sort_keys=True)


def merge_by_code(partials: list[T]) -> T:
    """Merge partial answers without the model: first non-empty scalar, ordered union for lists, joined notes."""
    schema = type(partials[0])
    data: dict = {}
    for name in schema.model_fields:
        values = [getattr(p, name) for p in partials]
        if name == "notes":
            data[name] = " ".join(v for v in values if v)
        elif isinstance(values[0], list):
            seen: set[str] = set()
            merged: list = []
            for v in values:
                for item in v:
                    k = _item_key(item)
                    if k not in seen:
                        seen.add(k)
                        merged.append(item)
            data[name] = merged
        else:
            data[name] = next((v for v in values if v), values[0])
    return schema(**data)


def _fit(item: str, room: int) -> str:
    """An item larger than the room of a prompt is cut to it (Q2-E: no prompt over the budget)."""
    return item if tok(item) + 1 <= room else _cut(item, max(room - 1, 1))


def pack(items: list[str], room: int) -> list[list[str]]:
    """Q2-E: consecutive items, in the given order, into groups whose total stays within `room` tokens."""
    groups: list[list[str]] = []
    cur: list[str] = []
    cost = 0
    for item in items:
        item = _fit(item, room)
        c = tok(item) + 1
        if cur and cost + c > room:
            groups.append(cur)
            cur, cost = [], 0
        cur.append(item)
        cost += c
    if cur:
        groups.append(cur)
    return groups


async def reduce(run: Run, head: str, items: list[str], schema: type[T], *, step: str,
                 level: int = 1, tail: str = "", part_step: str | None = None) -> T | None:
    """One call when the items fit; else groups (`part_step` calls, default `step`), then a call over the parts."""
    budget = min(run.settings.B(role_of(step)), ROLLUP_PROMPT_TOKENS)
    prompt = _prompt(head, items, tail)
    if tok(prompt) <= budget:
        return await run.call_json(prompt, schema, step=step)
    room = budget - tok(head) - tok(tail)
    groups = pack(items, room)
    results = await run.gather(part_step or step,
                               (run.call_json(_prompt(head, g, tail), schema, step=part_step or step) for g in groups))
    partials = [r for r in results if r is not None]
    if not partials:
        return None
    if level == MERGE_LEVEL:
        return merge_by_code(partials)
    return await reduce(run, head, [p.model_dump_json() for p in partials], schema, step=step, level=level + 1,
                        tail=tail, part_step=part_step)


def _shown_names(u: Understanding) -> tuple[dict[str, str], dict[str, str]]:
    """Z1-2: the prompts name a component by its real directory (Y12 showed it to the writer), not by its id.
    Returns (key -> shown name, shown name -> key). A key with no files keeps its key as name.
    ponytail: two components sharing one directory would share one name; not handled."""
    shown = {k: component_dir(c.files, k) for k, c in u.components.items()}
    return shown, {v: k for k, v in shown.items()}


def _file_fan_in(u: Understanding) -> Counter:
    per_file: Counter = Counter()
    for fid, n in fan_in(u.edges).items():
        if fid in u.functions:
            per_file[u.functions[fid].path] += n
    return per_file


def _code_component(u: Understanding, key: str) -> ComponentSummary:
    """Built by code when the model failed for the whole component: degraded, sources from its files."""
    sources: list[str] = []
    for p in u.components[key].files:
        for src in (u.file_summaries[p].sources if p in u.file_summaries else []):
            if src not in sources:
                sources.append(src)
    return ComponentSummary(key=key, degraded=True, sources=sources[:20])


async def summarize_components(run: Run, u: Understanding) -> dict[str, ComponentSummary]:
    file_fan = _file_fan_in(u)
    edges = component_edges(u.edges, u.functions, u.files)
    shown, back = _shown_names(u)
    scope = ["<scope>", *u.scope_hints, "</scope>"] if u.scope_hints else []   # Z3-5

    async def one(key: str) -> ComponentSummary:
        comp = u.components[key]
        paths = set(comp.files)
        kids = [u.file_summaries[p] for p in comp.files if p in u.file_summaries]
        kids.sort(key=lambda s: (-file_fan[s.path], s.path))
        items = [
            f'<item path="{s.path}" fan_in="{file_fan[s.path]}">'
            f'{s.purpose or ""}; symbols: {", ".join(k.name for k in s.key_symbols)}</item>'
            for s in kids
        ]
        kinds = Counter(f.kind for f in u.facts if f.path in paths)
        edge_lines = [f"edge: {shown.get(a, a)} -> {shown.get(b, b)} ({n})" for (a, b), n in
                      sorted(edges.items(), key=lambda kv: (-kv[1], kv[0])) if key in (a, b)][:10]
        head = "\n".join([
            COMPONENT_SYSTEM,
            f'USER <component dir="{shown[key]}" files="{len(comp.files)}" loc="{comp.loc}">',
            "facts: " + ", ".join(f"{k}={v}" for k, v in sorted(kinds.items())),
            *edge_lines,
            *scope,
        ])
        try:
            raw = await reduce(run, head, items, ComponentSummary, step="rollup.component",
                               tail=COMPONENT_SKELETON, part_step="rollup.component.part")
        except Exception as e:  # noqa: BLE001 - a failed component gets a code-built summary
            logger.warning("rollup.component failed for %s: %s", key, type(e).__name__)
            run.failures["rollup.component"] += 1
            raw = None
        named = {kf.path for kf in raw.key_files} if raw else set()
        ranked = sorted(kids, key=lambda s: (s.path not in named, -file_fan[s.path], s.path))
        sources: list[str] = []
        for s in ranked:
            for src in s.sources:
                if src not in sources:
                    sources.append(src)
        sources = sources[:20]
        if raw is None:
            return ComponentSummary(key=key, degraded=True, sources=sources)
        return raw.model_copy(update={
            "key": key,
            "key_files": [kf for kf in raw.key_files if kf.path in {s.path for s in kids}][:10],
            "depends_on": [d for d in (back.get(x, x) for x in raw.depends_on) if d in u.components],
            "sources": sources,
        })

    keys = sorted(u.components)
    results = await run.gather("rollup.component", [one(k) for k in keys])
    return {k: r if r is not None else _code_component(u, k) for k, r in zip(keys, results)}


def _cut(text: str, max_tokens: int) -> str:
    # ponytail: shrinks by 10% steps until it fits; exact token cut if README size matters
    text = text[: max_tokens * 8]
    while tok(text) > max_tokens:
        text = text[: int(len(text) * 0.9)]
    return text


def _group_line(i: int, rec: RepoSummary | None, lines: list[str]) -> str:
    """The next level's line for a group: its record, or (the model failed) the group's own first words."""
    if rec is None:
        return f"group {i}: " + " | ".join(ln[:120] for ln in lines)[:600]
    flows = "; ".join(f"{f.name} ({', '.join(f.components)})" for f in rec.main_flows)
    parts = [rec.purpose, f"domain: {rec.domain}" if rec.domain else "", f"style: {rec.architecture_style}"
             if rec.architecture_style else "", f"flows: {flows}" if flows else "", rec.notes]
    return f"group {i}: " + "; ".join(x for x in parts if x)


async def _group_levels(run: Run, comp_lines: list[str], fixed: int, budget: int) -> list[str]:
    """Q2-E2: while the component lines do not fit the repo prompt, one `rollup.group` call per group of lines
    (deterministic packing, order kept) gives a record of the group; the records are the next level's lines."""
    skeleton = "\n".join([REPO_SYSTEM, "<components>", "</components>", REPO_SKELETON])
    room = budget - tok(skeleton)
    level = 0
    while fixed + sum(tok(x) + 1 for x in comp_lines) > budget and level < 2 * MERGE_LEVEL:
        groups = pack(comp_lines, room)
        if len(groups) == 1 and len(comp_lines) == 1:
            break
        results = await run.gather("rollup.group", (run.call_json(
            "\n".join([REPO_SYSTEM, "<components>", *g, "</components>", REPO_SKELETON]), RepoSummary,
            step="rollup.group") for g in groups))
        comp_lines = [_group_line(i, r, g) for i, (r, g) in enumerate(zip(results, groups), 1)]
        level += 1
    return comp_lines


async def summarize_repo(run: Run, u: Understanding, readme_text: str) -> RepoSummary:
    builds = sorted(p for p in u.files
                    if any(fnmatch.fnmatchcase(posixpath.basename(p), pat) for pat in BUILD_FILE_PATTERNS))
    kinds = Counter(e.kind for e in u.entries)
    shown, back = _shown_names(u)
    comp_lines = []
    for key in sorted(u.components):
        cs = u.component_summaries.get(key)
        purpose = cs.purpose if cs else ""
        resp = "; ".join(cs.responsibilities) if cs else ""
        comp_lines.append(f"{shown[key]}: {purpose}; {resp}")

    def build(lines: list[str]) -> str:
        return "\n".join([
            REPO_SYSTEM,
            "USER <build_files>" + "\n".join(builds) + "</build_files>",
            "<entries>" + ", ".join(f"{k}={n}" for k, n in sorted(kinds.items())) + "</entries>",
            *(["<scope>", *u.scope_hints, "</scope>"] if u.scope_hints else []),
            "<components>", *lines, "</components>",
            "<readme>" + _cut(readme_text, README_TOKENS) + "</readme>",
            REPO_SKELETON,
        ])

    budget = min(run.settings.B(role_of("rollup.repo")), ROLLUP_PROMPT_TOKENS)
    try:
        comp_lines = await _group_levels(run, comp_lines, tok(build([])), budget)
        prompt = build(comp_lines)
        if tok(prompt) > budget:   # the last level still leaves too little room: its lines are cut to what is left
            comp_lines = [_fit(x, max((budget - tok(build([]))) // max(len(comp_lines), 1), 8)) for x in comp_lines]
            prompt = build(comp_lines)
        raw = await run.call_json(prompt, RepoSummary, step="rollup.repo")
    except Exception as e:  # noqa: BLE001
        logger.warning("rollup.repo failed: %s", type(e).__name__)
        run.failures["rollup.repo"] += 1
        raw = None
    if raw is None:
        return RepoSummary()
    names = set(u.components)
    flows = [MainFlow(name=f.name, components=[c for c in (back.get(x, x) for x in f.components) if c in names])
             for f in raw.main_flows[:8]]
    return raw.model_copy(update={"main_flows": flows})
