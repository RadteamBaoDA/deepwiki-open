"""Per-file extraction: one model call per file (or chunk), quote-grounded facts, file summary."""
import asyncio
import hashlib
import json
import os
import re
from collections.abc import Callable
from dataclasses import dataclass
from typing import Annotated, Any

from pydantic import BaseModel, BeforeValidator, Field

from api.services.wiki.understanding.files import SourceFile, Snapshot
from api.logger import get_logger
from api.services.wiki.understanding.llm import Run, parse_json_lenient, tok
from api.services.wiki.understanding.model import (
    Call, Fact, FileSummary, Function, KeySymbol, StrList, Text, label, obj_list)
from api.services.wiki.understanding.textutil import norm_ws

FACT_KINDS: dict[str, str] = {
    "ui.screen": "{template, title_key?}",
    "ui.action": "{handler, label_key? | label?, form?}",
    "ui.field": "{name, label_key? | label?, control}",
    "ui.text": "{key? , text?, role}",
    "ui.message": "{key? | text?, severity: error|warning|info|success}",
    "ui.navigation": "{to}",
    "ui.enable_condition": "{action, condition_text, kind: enabled|visible}",
    "rule.validation": "{target, constraint: required|min|max|min_length|max_length|pattern|range|email|unique|custom, "
                       "value?, message?, layer: ui|api|domain|db}",
    "rule.guard": "{condition_text, negated, outcome: throw|return_error|redirect|message, message?, "
                  "exception_type?, subjects[]}",
    "rule.state_transition": "{entity, field, from[]?, to}",
    "rule.calculation": "{target, expression_text}",
    "auth.role": "{source}",
    "auth.permission": "{subject, object, source: annotation|guard|config|template, layer: ui|api}",
    "auth.filter": "{}",
    "data.entity": "{table?, fields[{name, type, default?}], relations[{target, kind: composition|association}]}",
    "data.enum": "{values[]}",
    "data.table": "{comment}",
    "data.column": "{table, type, nullable, default?, comment?}",
    "data.effect": "{entity, op: create|read|update|delete, via}",
    "notify.send": "{channel: email|sms|push|webhook, template?}",
    "messaging.producer": "{topic, broker?}",
    "messaging.consumer": "{topic, broker?}",
    "job.scheduled": "{schedule, handler?}",
    "contract.http.consumes": "{method, path}",
    "contract.http.provides": "{method, path, handler}",
    "config.value": "{name, value?}",
}

STAT_KEYS = ("extract_calls", "chunked_files", "partial_files", "extract_degraded", "code_summaries",
             "facts_kept", "facts_dropped_ungrounded", "facts_dropped_short_quote", "facts_dropped_kind",
             "functions_kept", "functions_dropped", "extract_truncated", "extract_failed", "extract_empty",
             "extract_cache_hits")

logger = get_logger(__name__)
EXTRACT_PROMPT_VERSION = "1"        # bump when the prompt or the record shape changes: it keys the cache
MAX_SPLIT_LEVELS = 2
MIN_SPLIT_LINES = 40
ABORT_AFTER_FAILURES = 5
ABORT_AFTER_CONSECUTIVE_FAILURES = 20

# ponytail: fixed token budget per chunk, no tokenizer-aware line-number overhead; the prompt's
# "NNNN| " prefixes are not counted against the limit (brief rule), so a chunk can run over budget.
_PREFIX_RE = re.compile(r"(?m)^[ \t]*\d{1,6}\| ?")


class XFunction(BaseModel):
    name: str
    qualified: str = ""
    start: int
    end: int
    calls: list[Call] = Field(default_factory=list)


class XFact(BaseModel):
    kind: str
    key: str
    attrs: dict[str, Any] = Field(default_factory=dict)
    start: int
    end: int
    quote: str = ""


class Extraction(BaseModel):
    purpose: str | None = None
    key_symbols: Annotated[list[KeySymbol], BeforeValidator(obj_list("name"))] = Field(default_factory=list)
    side_effects: StrList = Field(default_factory=list)
    notes: Text = ""
    functions: list[XFunction] = Field(default_factory=list)
    facts: list[XFact] = Field(default_factory=list)


class SummaryOnly(BaseModel):
    purpose: str | None = None
    key_symbols: Annotated[list[KeySymbol], BeforeValidator(obj_list("name", 8))] = Field(default_factory=list)
    side_effects: StrList = Field(default_factory=list)
    notes: Text = ""


@dataclass
class FileExtraction:
    path: str
    summary: FileSummary
    functions: list[Function]
    facts: list[Fact]
    stats: dict[str, int]


def number_lines(lines: list[str], start: int) -> str:
    return "\n".join(f"{n:4d}| {text}" for n, text in enumerate(lines, start))


def clean_quote(quote: str) -> str:
    return _PREFIX_RE.sub("", quote)


def ground(quote: str, lines: list[str], start: int, end: int) -> bool:
    """True when the whitespace-normalized quote occurs within lines start-3 .. end+3 (1-based)."""
    q = norm_ws(clean_quote(quote))
    if not q:
        return False
    lo, hi = max(1, start - 3), min(len(lines), end + 3)
    return q in norm_ws("\n".join(lines[lo - 1:hi]))


def _indent(line: str) -> int:
    col = 0
    for ch in line:
        if ch == " ":
            col += 1
        elif ch == "\t":
            col += 4
        else:
            break
    return col


def _is_boundary(line: str, nxt: str | None) -> bool:
    """A shallow line that opens a block: the next non-empty line is indented deeper."""
    s = line.strip()
    return (bool(s) and _indent(line) <= 4 and not s.startswith(("}", ")", "]"))
            and nxt is not None and _indent(nxt) > _indent(line))


def _windows(a: int, b: int, limit: int, cost: Callable[[int, int], int]) -> list[tuple[int, int]]:
    out: list[tuple[int, int]] = []
    s = a
    while True:
        e = s
        while e < b and cost(s, e + 1) <= limit:
            e += 1
        out.append((s, e))
        if e >= b:
            return out
        s = e - min(20, (e - s + 1) // 4) + 1     # 20-line overlap, at most a quarter of the window


def split_chunks(lines: list[str], limit: int, tokf: Callable[[str], int] = tok) -> list[tuple[int, int]]:
    """1-based inclusive line ranges. Cuts at shallow lines; packs segments greedily up to `limit` tokens."""
    n = len(lines)
    if n == 0:
        return []
    pre = [0]
    for line in lines:
        pre.append(pre[-1] + tokf(line))

    def cost(a: int, b: int) -> int:
        return pre[b] - pre[a - 1]

    nxt: list[str | None] = [None] * (n + 1)              # nxt[i] = next non-empty line after line i (1-based)
    last = None
    for i in range(n, 0, -1):
        nxt[i] = last
        if lines[i - 1].strip():
            last = lines[i - 1]
    starts = [1] + [i for i in range(2, n + 1) if _is_boundary(lines[i - 1], nxt[i])]
    ends = [s - 1 for s in starts[1:]] + [n]
    chunks: list[tuple[int, int]] = []
    cur: tuple[int, int] | None = None
    for a, b in zip(starts, ends):
        if cost(a, b) > limit:
            if cur:
                chunks.append(cur)
                cur = None
            chunks.extend(_windows(a, b, limit, cost))
        elif cur and cost(cur[0], b) <= limit:
            cur = (cur[0], b)
        else:
            if cur:
                chunks.append(cur)
            cur = (a, b)
    if cur:
        chunks.append(cur)
    return chunks


def build_extract_prompt(f: SourceFile, a: int, b: int) -> str:
    kinds = "\n".join(f"        {k} {v}" for k, v in FACT_KINDS.items())
    return (
        "SYSTEM  You extract facts from one source file for a code wiki. Use only the given text. "
        "Output one JSON object only.\n"
        '        Lines are prefixed "NNNN| "; report original 1-based line numbers and never copy the prefixes into quotes.\n'
        "        functions: every function, method and constructor: name, qualified (\"Class.method\", or name for free "
        "functions),\n"
        "        start, end, calls [{name, line}]; write a call as \"Type.method\" when the receiver's type is declared in "
        "this file\n"
        "        (field, parameter, constructor injection), else as written.\n"
        "        facts: only these kinds:\n"
        f"{kinds}\n"
        "        Each fact: kind, key, attrs, start, end, and quote:\n"
        "        at least 8 characters copied verbatim from the cited lines; the quote is one line fragment of at "
        "most 80 characters.\n"
        "        Give an attribute only when it is listed for the fact kind; omit every other attribute.\n"
        "        purpose <= 2 sentences; <= 8 key_symbols, each a name from functions; side_effects: I/O, state, "
        "external calls.\n"
        '        JSON shape: {"purpose": "", "key_symbols": [{"name": "", "role": ""}], "side_effects": [], "notes": "",\n'
        '                     "functions": [...], "facts": [...]}\n'
        "USER    "
        f'<file path="{f.path}" lines="{a}-{b}" total="{len(f.lines)}">\n'
        "        <source>\n"
        f"{number_lines(f.lines[a - 1:b], a)}\n"
        "        </source>\n"
        "        </file>"
    )


def assign_functions(facts: list[Fact], functions: dict[str, Function]) -> None:
    for fact in facts:
        best: Function | None = None
        for fn in functions.values():
            if fn.path == fact.path and fn.start <= fact.start <= fn.end:
                if best is None or (fn.end - fn.start, -fn.start) < (best.end - best.start, -best.start):
                    best = fn
        fact.fn = best.id if best else None


def _summary_only_prompt(f: SourceFile, parts: list[tuple[int, int, Extraction]]) -> str:
    rows = "\n".join(
        f'        <part lines="{a}-{b}">{ex.purpose or ""}; {", ".join(k.name for k in ex.key_symbols)}</part>'
        for a, b, ex in parts)
    return (
        'SYSTEM  You merge partial summaries of one source file. JSON only: '
        '{"purpose","key_symbols","side_effects","notes"}, same limits.\n'
        f'USER    <file path="{f.path}" total="{len(f.lines)}">\n'
        f"{rows}\n"
        "        </file>"
    )


def salvage_truncated(text: str) -> Extraction | None:
    """Keep the complete items of the `functions` and `facts` arrays of a cut-off answer."""
    body = text.replace("```json", "").replace("```", "")
    dec = json.JSONDecoder()
    data: dict[str, Any] = {}
    m = re.search(r'"purpose"\s*:\s*("(?:[^"\\]|\\.)*")', body)
    if m:
        data["purpose"] = json.loads(m.group(1))
    for key in ("functions", "facts"):
        m = re.search(rf'"{key}"\s*:\s*\[', body)
        items: list = []
        pos = m.end() if m else -1
        while m and pos < len(body):
            while pos < len(body) and body[pos] in " \t\r\n,":
                pos += 1
            try:
                obj, pos = dec.raw_decode(body, pos)
            except ValueError:
                break
            items.append(obj)
        data[key] = items
    try:
        ex = Extraction.model_validate(data)
    except Exception:  # noqa: BLE001 - one bad item must not lose the others
        ex = Extraction(purpose=data.get("purpose") if isinstance(data.get("purpose"), str) else None)
        for key, model in (("functions", XFunction), ("facts", XFact)):
            for it in data.get(key, []):
                try:
                    getattr(ex, key).append(model.model_validate(it))
                except Exception:  # noqa: BLE001
                    pass
    return ex if (ex.functions or ex.facts or ex.purpose) else None


def _unbalanced(text: str) -> bool:
    """True when braces/brackets outside JSON strings do not balance, or a string is left open."""
    depth = 0
    in_str = esc = False
    for ch in text:
        if in_str:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
        elif ch == '"':
            in_str = True
        elif ch in "{[":
            depth += 1
        elif ch in "}]":
            depth -= 1
    return in_str or depth > 0


def _is_cut_off(text: str, out_tokens: int, max_tokens: int) -> bool:
    if out_tokens >= max_tokens - 16:
        return True
    if parse_json_lenient(text) is not None:
        return False
    stripped = text.rstrip()
    # an answer cut right after an item's "}" still ends in "}": the open outer array/object shows the cut
    return bool(stripped) and (_unbalanced(stripped) or not stripped.endswith("}"))


def _split_point(lines: list[str], a: int, b: int) -> int:
    """First line of the second half: the block boundary nearest the middle, else the middle line."""
    mid = (a + b) // 2
    cands = [i for i in range(a + 1, b + 1)
             if _is_boundary(lines[i - 1], lines[i] if i < len(lines) else None)]
    return min(cands, key=lambda i: abs(i - mid)) if cands else mid + 1


async def _extract_range(run: Run, f: SourceFile, a: int, b: int, level: int, stats: dict[str, int]
                         ) -> list[tuple[int, int, Extraction]]:
    """Extraction of one line range; a cut-off answer splits the range, then salvages. [] = no result."""
    out = run.settings.extract_max_out()
    stats["extract_calls"] += 1
    try:                                                 # the first call and its repair call share this try
        text = await run.call(build_extract_prompt(f, a, b), step="extract", max_tokens=out)
        cut = _is_cut_off(text, tok(text), out)
        ex = None if cut else await run.parse_json(text, Extraction, step="extract", max_tokens=out)
    except Exception as e:  # noqa: BLE001 - one range never fails the file
        logger.warning("extract failed for %s %d-%d: %s", f.path, a, b, type(e).__name__)
        stats["extract_failed"] += 1
        run.failures["extract"] += 1
        return []
    if cut:
        if b - a + 1 > MIN_SPLIT_LINES and level < MAX_SPLIT_LEVELS:
            mid = _split_point(f.lines, a, b)
            halves = await asyncio.gather(_extract_range(run, f, a, mid - 1, level + 1, stats),
                                          _extract_range(run, f, mid, b, level + 1, stats))
            return [r for h in halves for r in h]
        stats["extract_truncated"] += 1
        ex = salvage_truncated(text)
        if ex is None:
            stats["extract_empty"] += 1
        return [(a, b, ex)] if ex else []
    if ex is None:
        stats["extract_empty"] += 1
    return [(a, b, ex)] if ex else []


def _cache_path(run: Run, f: SourceFile, limit: int) -> str | None:
    d = run.settings.cache_dir
    if not d:
        return None
    key = hashlib.sha256("\n".join([
        EXTRACT_PROMPT_VERSION, str(getattr(run.llm, "model_id", "unknown")), f.path, f.sha256,
        str(run.settings.extract_max_out()), str(limit)]).encode("utf-8")).hexdigest()
    return os.path.join(d, key[:2], f"{key}.json")


def _cache_read(path: str | None) -> FileExtraction | None:
    if not path:
        return None
    try:
        with open(path, encoding="utf-8") as fh:
            d = json.load(fh)
        return FileExtraction(d["path"], FileSummary.model_validate(d["summary"]),
                              [Function.model_validate(x) for x in d["functions"]],
                              [Fact.model_validate(x) for x in d["facts"]], dict(d["stats"]))
    except Exception:  # noqa: BLE001 - unreadable or corrupt = miss
        return None


def _cache_write(path: str | None, ex: FileExtraction) -> None:
    # A record is kept out of the cache only when a range gave nothing (failed / empty) or the file is degraded:
    # asking again can help there. A file cut at max_chunks or with a salvaged truncated answer gives the same
    # result on the next run, and not caching it made every rerun pay for the largest files again (full-repo run).
    if not path or ex.summary.degraded or ex.stats.get("extract_failed") or ex.stats.get("extract_empty"):
        return
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        tmp = f"{path}.{os.getpid()}.tmp"
        with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
            json.dump({"path": ex.path, "summary": ex.summary.model_dump(),
                       "functions": [x.model_dump() for x in ex.functions],
                       "facts": [x.model_dump() for x in ex.facts], "stats": ex.stats}, fh)
        os.replace(tmp, path)
    except OSError as e:
        logger.warning("extraction cache write failed: %s", type(e).__name__)


async def extract_file(run: Run, f: SourceFile) -> FileExtraction:
    stats = dict.fromkeys(STAT_KEYS, 0)
    n = len(f.lines)
    if sum(1 for line in f.lines if line.strip()) < 3:
        stats["code_summaries"] = 1
        summary = FileSummary(path=f.path, sources=[label(f.path, 1, max(1, n))])
        return FileExtraction(f.path, summary, [], [], stats)

    s = run.settings
    limit = max(100, min(s.B("summarizer") - tok(build_extract_prompt(f, 1, 0)), s.extract_max_out() // 2))
    cpath = _cache_path(run, f, limit)
    if (hit := _cache_read(cpath)) is not None:
        hit.stats = {**dict.fromkeys(STAT_KEYS, 0), **hit.stats, "extract_calls": 0, "extract_cache_hits": 1}
        return hit
    ptok = lambda line: tok("0000| " + line)             # the prompt sends every line with its number prefix
    ranges = [(1, n)] if sum(map(ptok, f.lines)) <= limit else split_chunks(f.lines, limit, ptok)
    if len(ranges) > 1:
        stats["chunked_files"] = 1
    partial = len(ranges) > s.max_chunks
    if partial:
        stats["partial_files"] = 1
        ranges = ranges[:s.max_chunks]

    per_range = await asyncio.gather(*(_extract_range(run, f, a, b, 0, stats) for a, b in ranges))
    results = sorted((r for rs in per_range for r in rs), key=lambda r: (r[0], r[1]))
    if stats["extract_truncated"] or stats["extract_failed"] or stats["extract_empty"]:
        partial = True                                   # a range with no result: the file is incomplete
        stats["partial_files"] = 1

    if not results:
        stats["extract_degraded"] = 1
        summary = FileSummary(path=f.path, degraded=True, partial=partial, chunks=len(ranges),
                              sources=[label(f.path, 1, n)])
        return FileExtraction(f.path, summary, [], [], stats)

    raw_fns: list[XFunction] = []
    raw_facts: list[XFact] = []
    seen_fn: set[tuple[str, int]] = set()
    seen_fact: set[tuple[str, str, int]] = set()
    for _, _, ex in results:
        for x in ex.functions:
            if (x.qualified or x.name, x.start) not in seen_fn:
                seen_fn.add((x.qualified or x.name, x.start))
                raw_fns.append(x)
        for x in ex.facts:
            if (x.kind, x.key, x.start) not in seen_fact:
                seen_fact.add((x.kind, x.key, x.start))
                raw_facts.append(x)

    degraded = False
    if len(results) == 1:
        _, _, only = results[0]
        purpose, keys, side, notes = only.purpose, only.key_symbols, only.side_effects, only.notes
    else:
        try:
            red = await run.call_json(_summary_only_prompt(f, results), SummaryOnly, step="summarize.reduce")
        except Exception as e:  # noqa: BLE001
            logger.warning("reduce failed for %s: %s", f.path, type(e).__name__)
            run.failures["summarize.reduce"] += 1
            red = None
        if red is None:
            degraded = True
            purpose, side, notes = None, [], ""
            keys = [k for _, _, ex in results for k in ex.key_symbols]
        else:
            purpose, keys, side, notes = red.purpose, red.key_symbols, red.side_effects, red.notes
    keys = keys[:8]

    funcs: list[Function] = []
    for x in raw_fns:
        ok = (1 <= x.start <= x.end <= n and bool(x.name)
              and re.search(rf"(?<!\w){re.escape(x.name)}(?!\w)",
                            "\n".join(f.lines[x.start - 1:min(x.end, x.start + 5)])) is not None)
        if not ok:
            stats["functions_dropped"] += 1
            continue
        q = x.qualified or x.name
        calls = [Call(name=c.name, line=c.line) for c in x.calls if x.start <= c.line <= x.end]
        funcs.append(Function(id=f"{f.path}::{q}", name=x.name, qualified=q, path=f.path,
                              start=x.start, end=x.end, calls=calls))
        stats["functions_kept"] += 1

    facts: list[Fact] = []
    for x in raw_facts:
        if x.kind not in FACT_KINDS:
            stats["facts_dropped_kind"] += 1
            continue
        quote = clean_quote(x.quote)
        if len("".join(quote.split())) < 8:
            stats["facts_dropped_short_quote"] += 1
            continue
        if not 1 <= x.start <= n:
            stats["facts_dropped_ungrounded"] += 1
            continue
        end = min(max(x.end, x.start), n)
        if not ground(quote, f.lines, x.start, end):
            stats["facts_dropped_ungrounded"] += 1
            continue
        facts.append(Fact(kind=x.kind, key=x.key, attrs=x.attrs, path=f.path, start=x.start, end=end,
                          quote=quote, conf="exact"))
        stats["facts_kept"] += 1
    assign_functions(facts, {fn.id: fn for fn in funcs})

    sources = [label(f.path, 1, n)]
    for k in keys:
        for fn in funcs:
            if k.name in (fn.name, fn.qualified):
                lbl = label(f.path, fn.start, fn.end)
                if lbl not in sources:
                    sources.append(lbl)

    summary = FileSummary(path=f.path, purpose=purpose, key_symbols=keys, side_effects=side, notes=notes,
                          sources=sources, partial=partial, degraded=degraded, chunks=len(ranges))
    out = FileExtraction(f.path, summary, funcs, facts, stats)
    _cache_write(cpath, out)
    return out


async def extract_all(run: Run, snap: Snapshot) -> list[FileExtraction]:
    todo = [f for f in snap.values() if f.kind in ("code", "config") and not f.is_test and not f.skipped]
    ok = failed = streak = 0

    # Files in flight are bounded: with every file started at once the shared call limit serves them breadth-first,
    # so no file finishes (and nothing reaches the cache) until almost all calls are done; an interrupted run of a
    # large repository then keeps nothing. Measured on the full-repo run: 14 minutes of calls, 1 file cached.
    gate = asyncio.Semaphore(max(1, int(getattr(run.settings, "parallel_requests", 4) or 4)))

    async def one(f: SourceFile) -> FileExtraction:
        nonlocal ok, failed, streak
        async with gate:
            ex = await extract_file(run, f)
        calls, bad = ex.stats["extract_calls"], ex.stats["extract_failed"]
        failed += bad
        ok += calls - bad
        # a file with any success breaks the streak; files run concurrently, so a mixed file counts as a success
        streak = streak + bad if calls == bad else 0
        if ok == 0 and failed >= ABORT_AFTER_FAILURES:       # every call fails: the model is unreachable
            raise RuntimeError(f"extraction aborted: the first {failed} model calls all failed")
        if streak >= ABORT_AFTER_CONSECUTIVE_FAILURES:        # an outage after earlier successes
            raise RuntimeError(f"extraction aborted: {streak} model calls in a row failed")
        return ex

    tasks = [asyncio.ensure_future(one(f)) for f in todo]
    try:
        outs = await asyncio.gather(*tasks)
    except BaseException:
        for t in tasks:
            t.cancel()
        raise
    return sorted(outs, key=lambda e: e.path)
