"""Graph stage: template binding, call resolution, HTTP links, fan-in, entries, reach, components.

Pure code, no model call.
"""
import posixpath
import re
from collections import Counter, defaultdict
from collections.abc import Callable, Sequence
from typing import NamedTuple

from api.services.wiki.understanding.files import Snapshot
from api.services.wiki.understanding.imports import REEXPORT, resolve_module
from api.services.wiki.understanding.model import Component, Edge, Entry, Fact, Function

CALL_STATS = ("calls_exact", "calls_inferred", "calls_ambiguous", "calls_unknown")
ENTRY_KIND = {"ui.action": "ui_action", "contract.http.provides": "endpoint",
              "job.scheduled": "job", "messaging.consumer": "consumer"}
EFFECT_KINDS = ("data.effect", "notify.send", "messaging.producer")
WRITE_OPS = ("create", "update", "delete")
_TPL_RE = re.compile(r"\$?\{[^{}]*\}|<[^<>/]+>")
_PARAM_RE = re.compile(r"(?<=/):[A-Za-z_]\w*")
_SCHEME_HOST_RE = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*://[^/]*")


def _own_class(f: Function) -> str | None:
    return f.qualified.split(".")[-2] if "." in f.qualified else None


class _Index(NamedTuple):
    by_name: dict[str, list[str]]
    by_file_name: dict[tuple[str, str], list[str]]
    by_cls: dict[str, dict[str, list[str]]]  # method name -> class name -> function ids


def _index(functions: dict[str, Function]) -> _Index:
    by_name: dict[str, list[str]] = defaultdict(list)
    by_file_name: dict[tuple[str, str], list[str]] = defaultdict(list)
    by_cls: dict[str, dict[str, list[str]]] = defaultdict(lambda: defaultdict(list))
    for f in functions.values():
        by_name[f.name].append(f.id)
        by_file_name[(f.path, f.name)].append(f.id)
        if "." in f.qualified:
            by_cls[f.name][f.qualified.split(".")[-2]].append(f.id)
    return _Index(by_name, by_file_name, by_cls)


def _recv_hits(recv: str, method: str, idx: _Index) -> list[str]:
    """Ids of `method` defined in a class whose lower-cased name equals `recv` (already lower-cased)."""
    return [i for cls, ids in idx.by_cls.get(method, {}).items() if cls.lower() == recv for i in ids]


class _Imports(NamedTuple):
    table: dict[str, dict[str, tuple[str, str | None]]]  # path -> local name -> (specifier, symbol)
    paths: set[str]
    cache: dict[tuple[str, str], str | None]


def _module_file(spec: str, from_path: str, imp: _Imports) -> str | None:
    key = (from_path, spec)
    if key not in imp.cache:
        imp.cache[key] = resolve_module(spec, from_path, imp.paths)
    return imp.cache[key]


def _join_spec(spec: str, name: str) -> str:
    return spec + name if spec.endswith(".") else f"{spec}.{name}"


def _follow(sym: str, local: str, path: str, imp: _Imports, idx: _Index, functions: dict[str, Function],
            hops: int = 3) -> str | None:
    """Module-level function `sym` of file `path`; when the file only re-exports it, follow (at most `hops`)."""
    for fid in idx.by_file_name.get((path, sym), []):
        if functions[fid].qualified == sym:
            return fid
    if sym == "default":
        for fid in idx.by_file_name.get((path, local), []):
            if functions[fid].qualified == local:
                return fid
    if hops <= 0:
        return None
    for key, (spec, orig) in imp.table.get(path, {}).items():
        if key.startswith(REEXPORT):
            exposed = key[len(REEXPORT):].rsplit(":", 1)[0]
            if exposed not in (sym, "*"):
                continue
            want = sym if exposed == "*" else (orig or sym)
        elif key == sym and orig is not None:
            want = orig
        else:
            continue
        nxt = _module_file(spec, path, imp)
        if nxt and nxt != path:
            hit = _follow(want, want, nxt, imp, idx, functions, hops - 1)
            if hit:
                return hit
    return None


def _resolve_import(parts: list[str], caller: Function, idx: _Index, functions: dict[str, Function],
                    imp: _Imports) -> tuple[str | None, bool] | None:
    """K2: (target id or None, the import names a snapshot file); None when the call is not through an import
    or the import does not resolve to a file of the snapshot."""
    table = imp.table.get(caller.path)
    if not table:
        return None
    py = caller.path.endswith(".py")
    if len(parts) == 1:
        spec, sym = table.get(parts[0], (None, None))
        if spec is None or sym is None:
            return None
        path = _module_file(spec, caller.path, imp)
        if path is None:
            return None
        return _follow(sym, parts[0], path, imp, idx, functions), True
    method = parts[-1]
    recv = ".".join(parts[:-1])
    if recv not in table:
        recv = parts[0]
    if recv not in table:
        return None
    spec, sym = table[recv]
    if sym is None:
        path = _module_file(spec, caller.path, imp)
    else:
        path = _module_file(_join_spec(spec, sym), caller.path, imp) if py else None
    if path is not None:  # the local name is a module
        in_file = idx.by_file_name.get((path, method), [])
        hit = [i for i in in_file if functions[i].qualified == method] or (in_file if len(in_file) == 1 else [])
        return (hit[0] if hit else None), True
    if sym is None:
        return None
    path = _module_file(spec, caller.path, imp)
    if path is None:
        return None
    hit = [i for i in idx.by_cls.get(method, {}).get(sym, []) if functions[i].path == path]
    return (hit[0] if len(hit) == 1 else None), True


def _resolve_call(name: str, caller: Function, idx: _Index, functions: dict[str, Function],
                  imp: _Imports | None = None) -> tuple[str | None, str]:
    """PC-5 for one call name. Returns (target id or None, exact|inferred|ambiguous|unknown)."""
    parts = name.split(".")
    method = parts[-1]
    qualified_call = len(parts) > 1 and parts[-2].lower() not in ("this", "self")
    if imp is not None:  # K2 rule 0: the receiver or the bare name is an import of the caller's file
        got = _resolve_import(parts, caller, idx, functions, imp)
        if got is not None and got[0]:
            return got[0], "exact"
        if got is not None:  # imports a snapshot file but names nothing in it: no same-file / repo-wide guess
            if len(parts) > 1:
                hits = _recv_hits(parts[-2].lower(), method, idx)
                if len(hits) == 1:
                    return hits[0], "exact"
            return None, "unknown"
    if len(parts) > 1:  # rule 1: receiver is a class (or this/self -> own class)
        recv = parts[-2].lower()
        if recv in ("this", "self"):
            own = _own_class(caller)
            hits = idx.by_cls.get(method, {}).get(own, []) if own else []
        else:
            hits = _recv_hits(recv, method, idx)
        if hits:
            if len(hits) == 1:
                return hits[0], "exact"
            same = [h for h in hits if functions[h].path == caller.path]
            return (same[0], "exact") if len(same) == 1 else (None, "ambiguous")
    # rule 2: same file; rule 3: only function of that name in the repo (a qualified call is never its caller)
    same = [h for h in idx.by_file_name.get((caller.path, method), []) if not (qualified_call and h == caller.id)]
    if len(same) == 1:
        return same[0], "inferred"
    if len(same) > 1:
        return None, "ambiguous"
    everywhere = [h for h in idx.by_name.get(method, []) if not (qualified_call and h == caller.id)]
    if len(everywhere) == 1:
        return everywhere[0], "inferred"
    return (None, "ambiguous") if everywhere else (None, "unknown")


def resolve_calls(functions: dict[str, Function], imports: dict[str, dict[str, tuple[str, str | None]]] | None = None,
                  paths: set[str] | None = None) -> tuple[list[Edge], dict[str, int]]:
    idx = _index(functions)
    imp = _Imports(imports, paths if paths is not None else {f.path for f in functions.values()}, {})         if imports else None
    edges: list[Edge] = []
    stats = dict.fromkeys(CALL_STATS, 0)
    for caller in functions.values():
        for call in caller.calls:
            target, status = _resolve_call(call.name, caller, idx, functions, imp)
            if target == caller.id:
                continue
            stats[f"calls_{status}"] += 1
            if target:
                edges.append(Edge(src=caller.id, dst=target, line=call.line, kind="call", conf=status))
    return edges, stats


TYPE_FACT_KINDS = ("rule.validation", "rule.guard")
_WORD_RE = re.compile(r"[A-Za-z_]\w*")
_DOTTED_RE = re.compile(r"\b([A-Za-z_]\w*)\.([A-Za-z_]\w*)\b")
_CLASS_RE = re.compile(r"[A-Z]\w*")


_VALIDATOR_DECORATOR = re.compile(r"^\s*@\s*(?:\w+\.)?(?:field_validator|model_validator|validator|root_validator)\b")


def validator_fns(functions: dict[str, Function], lines_of: Callable[[str], Sequence[str]]) -> set[str]:
    """X1/B1a: ids of the methods (`Class.method`) whose decorators name a pydantic validator. The decorators sit on
    the lines just above the `def` (or on its first line when the function range starts at the decorator)."""
    out: set[str] = set()
    for fid, fn in functions.items():
        if len(fn.qualified.split(".")) < 2 or not fn.path.endswith(".py"):
            continue
        lines = lines_of(fn.path)
        i = fn.start - 1
        while 0 < i <= len(lines) and (lines[i - 1].lstrip().startswith("@") or not lines[i - 1].strip()):
            i -= 1
        if any(_VALIDATOR_DECORATOR.match(ln) for ln in lines[i:fn.start + 1]):
            out.add(fid)
    return out


def fact_classes(f: Fact, validators: frozenset[str] | set[str] = frozenset()) -> list[str]:
    """K3: class names a rule fact belongs to: the owner of its `Class.field` target or key, and (validators only,
    ponytail: a guard inside a service method is not a property of the type) the class of its method. X1: a guard
    inside a validator method (`@field_validator`, `@model_validator`) is a property of its type by construction."""
    out: list[str] = []
    for v in (f.attrs.get("target"), f.key):
        head = str(v).split(".", 1)[0] if isinstance(v, str) and "." in v else ""
        if _CLASS_RE.fullmatch(head) and head not in out:
            out.append(head)
    if (f.kind == "rule.validation" or (f.kind == "rule.guard" and f.fn in validators)) and f.fn:
        tail = f.fn.rsplit("::", 1)[-1].split(".")
        if len(tail) == 2 and tail[0] not in out:
            out.append(tail[0])
    return out


def class_facts(facts: list[Fact], functions: dict[str, Function] | None = None,
                lines_of: Callable[[str], Sequence[str]] | None = None) -> dict[tuple[str, str], list[Fact]]:
    """K3: (path, ClassName) -> the validation and guard facts that belong to it."""
    validators = validator_fns(functions, lines_of) if functions and lines_of else frozenset()
    out: dict[tuple[str, str], list[Fact]] = defaultdict(list)
    for f in facts:
        if f.kind in TYPE_FACT_KINDS:
            for c in fact_classes(f, validators):
                out[(f.path, c)].append(f)
    return out


def compute_type_uses(functions: dict[str, Function], facts: list[Fact], snap: Snapshot,
                      imports: dict[str, dict[str, tuple[str, str | None]]] | None = None,
                      paths: set[str] | None = None) -> dict[str, list[list[str]]]:
    """K3: function id -> [[path, ClassName]] of the classes with rule facts that the function's own lines name
    (an imported symbol, `module.Class` through an imported module, or a class of the same file)."""
    cf = class_facts(facts, functions, lambda p: snap[p].lines if p in snap else ())
    if not cf:
        return {}
    imp = _Imports(imports or {}, paths if paths is not None else set(snap), {})
    own: dict[str, set[str]] = defaultdict(set)
    for path, cls in cf:
        own[path].add(cls)
    out: dict[str, list[list[str]]] = {}
    for fn in functions.values():
        sf = snap.get(fn.path)
        if sf is None:
            continue
        text = "\n".join(sf.lines[max(fn.start - 1, 0):fn.end])
        words = set(_WORD_RE.findall(text))
        found = {(fn.path, c) for c in own.get(fn.path, ()) if c in words}
        table = imp.table.get(fn.path, {})
        py = fn.path.endswith(".py")
        for local in words & table.keys():
            spec, sym = table[local]
            if sym is None:
                continue
            file = _module_file(spec, fn.path, imp)
            name = local if sym == "default" else sym
            if file and (file, name) in cf:
                found.add((file, name))
        for a, b in set(_DOTTED_RE.findall(text)):
            if a not in table:
                continue
            spec, sym = table[a]
            file = _module_file(spec if sym is None else _join_spec(spec, sym), fn.path, imp)                 if (sym is None or py) else None
            if file and (file, b) in cf:
                found.add((file, b))
        if found:
            out[fn.id] = [[p, c] for p, c in sorted(found)]
    return out


def bind_templates(facts: list[Fact], snap: Snapshot) -> None:
    screens = [f for f in facts if f.kind == "ui.screen"]
    own_ts = {s.path: s.key for s in screens}
    by_tpl: dict[str, str] = {}
    for s in screens:
        tpl = s.attrs.get("template")
        if tpl:
            path = posixpath.normpath(posixpath.join(posixpath.dirname(s.path), tpl))
            if path in snap:
                by_tpl[path] = s.key
    for f in facts:
        if f.path in own_ts:
            f.attrs["screen"] = own_ts[f.path]
        screen = by_tpl.get(f.path)
        if screen is None:
            continue
        f.attrs["screen"] = screen
        if f.kind == "ui.action":
            f.key = f"{screen}#{f.attrs.get('handler', f.key)}"
        elif f.kind == "ui.field":
            f.key = f"{screen}.{f.attrs.get('name', f.key)}"
        elif f.kind == "auth.permission" and f.attrs.get("layer") == "ui":
            _qualify(f.attrs, "object", screen)
        elif f.kind == "ui.enable_condition":
            _qualify(f.attrs, "action", screen)


def _qualify(attrs: dict, field: str, screen: str) -> None:
    value = attrs.get(field)
    if value and "#" not in value:
        attrs[field] = f"{screen}#{value}"


def norm_http_path(path: str) -> str:
    p = path.split("?", 1)[0].split("#", 1)[0]
    p = _SCHEME_HOST_RE.sub("", p)
    p = _PARAM_RE.sub("{}", _TPL_RE.sub("{}", p))
    return p.rstrip("/")


def _handler_fn(fact: Fact, functions: dict[str, Function]) -> str | None:
    """Handler of a provider fact: same-file function, exact qualified name first, else name + range."""
    handler = fact.attrs.get("handler", "")
    last = handler.split(".")[-1]
    in_file = [f for f in functions.values() if f.path == fact.path]
    exact = [f for f in in_file if f.qualified == handler]
    if exact:
        return exact[0].id
    near = [f for f in in_file if f.name == last and f.start <= fact.end <= f.end]
    return near[0].id if near else None


_PREFIX_RE = re.compile(r"""(?:url_)?prefix\s*=\s*["'](/[^"']+)["']""")


def _segs(path: str) -> list[str]:
    return [x for x in norm_http_path(path).split("/") if x]


def _literal_run(path: str) -> list[str]:
    run: list[str] = []
    for x in _segs(path):
        if "{" in x:
            break
        run.append(x)
    return run


def _file_prefix(provs: list[Fact], text: str) -> str | None:
    """D1.1: router prefix of a file: the first `prefix="/..."` of its text, else the common leading literal
    segments of its absolute provider paths (only when some path lacks them)."""
    m = _PREFIX_RE.search(text)
    if m:
        return "/" + "/".join(x for x in m.group(1).split("/") if x)
    paths = [str(f.attrs.get("path", "")) for f in provs]
    absolute = [_literal_run(p) for p in paths if len(_literal_run(p)) >= 2]
    if not absolute:
        return None
    firsts = {a[0] for a in absolute}
    others = [p for p in paths if _segs(p)[:1] and (_segs(p)[0].startswith("{") or _segs(p)[0] not in firsts)]
    if not others:
        return None
    common: list[str] = []
    for parts in zip(*absolute):
        if len(set(parts)) != 1:
            break
        common.append(parts[0])
    return "/" + "/".join(common) if common else None


def complete_provider_paths(facts: list[Fact], snap: Snapshot) -> None:
    """D1.1: complete provider paths with their file's router prefix; the original stays in attrs["path_raw"].
    Run before endpoint de-duplication and linking."""
    by_file: dict[str, list[Fact]] = defaultdict(list)
    for f in facts:
        if f.kind == "contract.http.provides":
            by_file[f.path].append(f)
    for path, provs in by_file.items():
        sf = snap.get(path)
        prefix = _file_prefix(provs, sf.text if sf else "")
        if not prefix:
            continue
        pseg = prefix.strip("/").split("/")
        for f in provs:
            raw = str(f.attrs.get("path", ""))
            segs = _segs(raw)
            if segs[: len(pseg)] == pseg or (segs and segs[0] == pseg[0] and not segs[0].startswith("{")):
                continue
            new = prefix.rstrip("/") + "/" + raw.lstrip("/") if raw.strip("/") else prefix
            f.attrs["path_raw"] = raw
            f.attrs["path"] = new.rstrip("/") if raw.strip("/") else new
            old_key = f"{str(f.attrs.get('method', '')).upper()} {raw}".strip()
            if f.key == old_key or f.key == f"{f.attrs.get('method', '')} {raw}".strip():
                f.key = f"{f.attrs.get('method', '')} {f.attrs['path']}".strip()


def link_http(facts: list[Fact], functions: dict[str, Function]) -> list[Edge]:
    """D1.2: equal normalized paths link (exact). Suffix match only for a provider path of two or more literal
    segments that the consumer path ends with, and only when exactly one provider matches that way.
    A provider path made only of parameter segments never links."""
    providers = [(f, norm_http_path(f.attrs.get("path", ""))) for f in facts if f.kind == "contract.http.provides"]
    providers = [(f, p) for f, p in providers if any("{" not in x for x in p.split("/") if x)]
    edges: list[Edge] = []
    for c in facts:
        if c.kind != "contract.http.consumes" or not c.fn:
            continue
        cpath = norm_http_path(c.attrs.get("path", ""))
        method = c.attrs.get("method", "").upper()
        same = [(p, pp) for p, pp in providers if p.attrs.get("method", "").upper() == method]
        hits = [(p, "exact") for p, pp in same if pp == cpath]
        if not hits:
            suffix = [p for p, pp in same if len(_literal_run(pp)) >= 2 and pp.startswith("/") and cpath.endswith(pp)]
            if len(suffix) == 1:
                hits = [(suffix[0], "inferred")]
        for p, conf in hits:
            handler = _handler_fn(p, functions)
            if handler:
                edges.append(Edge(src=c.fn, dst=handler, line=c.start, kind="link", conf=conf))
    return edges


def fan_in(edges: list[Edge]) -> dict[str, int]:
    callers: dict[str, set[str]] = defaultdict(set)
    for e in edges:
        if e.kind == "call":
            callers[e.dst].add(e.src)
    return {dst: len(srcs) for dst, srcs in callers.items()}


def resolve_test_targets(facts: list[Fact], functions: dict[str, Function]) -> None:
    """PC-5 rules (1) and (3) only: a test's calls are not in the test file's own scope."""
    idx = _index(functions)
    for f in facts:
        if f.kind != "test.case":
            continue
        targets: list[str] = []
        for item in f.attrs.get("calls", []):
            name = ".".join(item) if isinstance(item, (list, tuple)) else str(item)
            parts = name.split(".")
            method = parts[-1]
            hits = _recv_hits(parts[-2].lower(), method, idx) if len(parts) > 1 else []
            if hits:
                target = hits[0] if len(hits) == 1 else None
            else:
                everywhere = idx.by_name.get(method, [])
                target = everywhere[0] if len(everywhere) == 1 else None
            if target and target not in targets:
                targets.append(target)
        f.attrs["targets"] = targets


def resolve_action_handler(fact: Fact, functions: dict[str, Function]) -> str | None:
    """D2.1: same file only (a template's script file for `.html`). Inside the file a handler `a.b` also matches
    the one function whose qualified name ends with `.b`. A unique function elsewhere is accepted only for a
    template `.html` (class-based UI, the fixture rule)."""
    handler = fact.attrs.get("handler", fact.key.split("#")[-1])
    ts_path = re.sub(r"\.html$", ".ts", fact.path)
    in_file = [f for f in functions.values() if f.path == ts_path]
    same_file = [f for f in in_file if f.name == handler or f.qualified == handler]
    if same_file:
        return same_file[0].id
    if "." in handler:
        tail = "." + handler.rsplit(".", 1)[1]
        ends = [f for f in in_file if f.qualified.endswith(tail)]
        if len(ends) == 1:
            return ends[0].id
    if fact.path.endswith(".html"):
        anywhere = [f for f in functions.values() if f.name == handler]
        return anywhere[0].id if len(anywhere) == 1 else None
    return None


def reach(start: str, edges: list[Edge], max_depth: int = 6) -> tuple[list[str], bool]:
    out: dict[str, list[tuple[int, str]]] = defaultdict(list)
    for e in edges:
        out[e.src].append((e.line, e.dst))
    for targets in out.values():
        targets.sort()
    order = [start]
    seen = {start}
    frontier = [start]
    depth = 0
    while frontier and depth < max_depth:
        nxt: list[str] = []
        for node in frontier:
            for _, dst in out.get(node, []):
                if dst not in seen:
                    seen.add(dst)
                    order.append(dst)
                    nxt.append(dst)
        frontier = nxt
        depth += 1
    # frontier is now the nodes at max_depth: truncated if any of them leads outside the reach set
    truncated = any(dst not in seen for node in frontier for _, dst in out.get(node, []))
    return order, truncated


CALL_ENTRY_PREFIX = "ui_action:call:"


def is_call_entry(e: Entry) -> bool:
    """D2.3: a UI entry made from a client API function (not from a `ui.action` fact)."""
    return e.id.startswith(CALL_ENTRY_PREFIX)


def back_walk(fid: str, edges: list[Edge], max_depth: int = 6) -> dict[str, tuple[int, bool]]:
    """Callers of `fid` over call edges, backwards: function -> (distance, every edge on its path exact).
    `fid` itself is at distance 0. Deterministic: edges are visited in sorted order."""
    callers: dict[str, list[Edge]] = defaultdict(list)
    for e in edges:
        if e.kind == "call":
            callers[e.dst].append(e)
    seen: dict[str, tuple[int, bool]] = {fid: (0, True)}
    frontier = [fid]
    for depth in range(1, max_depth + 1):
        nxt: list[str] = []
        for node in frontier:
            for e in sorted(callers.get(node, []), key=lambda x: (x.src, x.line)):
                if e.src not in seen:
                    seen[e.src] = (depth, seen[node][1] and e.conf == "exact")
                    nxt.append(e.src)
        frontier = nxt
    return seen


def call_screen_fn(fid: str, facts: list[Fact], functions: dict[str, Function],
                   edges: list[Edge]) -> tuple[str | None, str | None]:
    """D2.3 screen of a client-call entry: the nearest caller in a file with a `ui.screen` fact (its key); else the
    nearest caller that has no caller of its own (its qualified name); no caller, no screen."""
    walk = back_walk(fid, edges)
    screens: dict[str, list[Fact]] = defaultdict(list)
    for f in facts:
        if f.kind == "ui.screen":
            screens[f.path].append(f)
    order = sorted((fn for fn in walk if fn != fid and fn in functions), key=lambda fn: (walk[fn][0], fn))
    for fn_id in order:
        fn = functions[fn_id]
        if fn.path in screens:
            cands = sorted(screens[fn.path], key=lambda f: f.key)
            pick = [f for f in cands if f.fn == fn_id] or [f for f in cands if f.key.split(":")[-1] == fn.name]                 or [f for f in cands if f.start <= fn.start <= f.end] or cands
            return pick[0].key, fn_id
    has_caller = {e.dst for e in edges if e.kind == "call"}
    for fn_id in order:
        if fn_id not in has_caller:
            return functions[fn_id].qualified, fn_id
    return None, None


def call_screen(fid: str, facts: list[Fact], functions: dict[str, Function], edges: list[Edge]) -> str | None:
    return call_screen_fn(fid, facts, functions, edges)[0]


def find_entries(facts: list[Fact], functions: dict[str, Function], edges: list[Edge],
                 max_depth: int = 6) -> list[Entry]:
    idx = _index(functions)
    link_dst = {e.dst for e in edges if e.kind == "link"}
    link_src = {e.src for e in edges if e.kind == "link"}
    link_src_line = {(e.src, e.line) for e in edges if e.kind == "link"}
    by_fn: dict[str, list[Fact]] = defaultdict(list)
    for g in facts:
        if g.fn:
            by_fn[g.fn].append(g)

    def summarize(ids: list[str]) -> tuple[list[str], bool, dict[str, int]]:
        effects: list[str] = []
        entities: dict[str, int] = {}
        write = False
        for fid in ids:
            for g in by_fn.get(fid, []):
                if g.kind in EFFECT_KINDS:
                    effects.append(g.id)
                    if g.kind == "data.effect":
                        op = g.attrs.get("op")
                        write = write or op in WRITE_OPS
                        weight = 2 if op in WRITE_OPS else 1
                        entity = g.attrs.get("entity")
                        if entity:
                            entities[entity] = max(entities.get(entity, 0), weight)
                    else:
                        write = True
                elif g.kind == "rule.state_transition":
                    write = True
                elif g.kind == "contract.http.consumes":
                    non_get = g.attrs.get("method", "GET").upper() != "GET"
                    if (g.fn, g.start) not in link_src_line:
                        effects.append(g.id)
                    write = write or non_get   # D2.4: a linked non-GET call counts as a command
        return effects, write, entities

    own_screen = {g.path: g.key for g in sorted(facts, key=lambda g: g.start, reverse=True) if g.kind == "ui.screen"}
    entries: list[Entry] = []
    for f in facts:
        if f.kind not in ENTRY_KIND:
            continue
        screen = None
        if f.kind == "ui.action":
            fid = resolve_action_handler(f, functions)
            screen = f.attrs.get("screen") or own_screen.get(f.path) or f.key.split("#")[0]   # O2: the file's screen
        elif f.kind == "contract.http.provides":
            fid = _handler_fn(f, functions)
            if fid in link_dst:
                continue
        elif f.kind == "job.scheduled":
            everywhere = idx.by_name.get(f.attrs.get("handler", "").split(".")[-1], [])
            fid = f.fn or (everywhere[0] if len(everywhere) == 1 else None)
        else:  # messaging.consumer
            fid = f.fn
        ids, truncated = reach(fid, edges, max_depth) if fid else ([], False)
        effects, write, entities = summarize(ids)
        if f.kind == "ui.action" and (not fid or not (effects or link_src & set(ids))):
            continue  # D2.2: unresolved handler, or nothing happens in its reach: a fact, not an entry
        entries.append(Entry(
            id=f"{ENTRY_KIND[f.kind]}:{f.key}", kind=ENTRY_KIND[f.kind], fact=f.id,
            handler=fid or f.attrs.get("handler", ""), screen=screen, reach=ids, truncated=truncated,
            effects=effects, write=write, entities=entities))

    # D2.3: client API functions that no kept UI entry reaches become UI entries of their own
    covered = {n for e in entries if e.kind == "ui_action" for n in e.reach}
    made: set[str] = set()
    for c in sorted((g for g in facts if g.kind == "contract.http.consumes" and g.fn and g.fn in functions),
                    key=lambda g: (g.path, g.start)):
        eid = f"{CALL_ENTRY_PREFIX}{str(c.attrs.get('method', '')).upper()} {norm_http_path(c.attrs.get('path', ''))}"
        if c.fn in covered or eid in made:
            continue
        made.add(eid)
        ids, truncated = reach(c.fn, edges, max_depth)
        effects, write, entities = summarize(ids)
        entries.append(Entry(id=eid, kind="ui_action", fact=c.id, handler=c.fn,
                             screen=call_screen(c.fn, facts, functions, edges), reach=ids, truncated=truncated,
                             effects=effects, write=write, entities=entities))
    return sorted(entries, key=lambda e: e.id)


def build_components(snap: Snapshot, functions: dict[str, Function], facts: list[Fact],
                     fanin: dict[str, int]) -> dict[str, Component]:
    files: dict[str, list[str]] = defaultdict(list)
    for sf in snap.values():
        if sf.kind in ("code", "config", "i18n") and not sf.is_test and not sf.skipped:
            files[sf.component].append(sf.path)
    fns_by_path: dict[str, list[Function]] = defaultdict(list)
    for f in functions.values():
        fns_by_path[f.path].append(f)
    facts_by_path: dict[str, int] = Counter(g.path for g in facts)
    comps: dict[str, Component] = {}
    for key in sorted(files):
        paths = sorted(files[key])
        comps[key] = Component(
            key=key, unit=key.split("/", 1)[0], files=paths,
            loc=sum(len(snap[p].lines) for p in paths),
            fan_in=sum(fanin.get(f.id, 0) for p in paths for f in fns_by_path[p]),
            fact_count=sum(facts_by_path[p] for p in paths))
    return comps


def component_edges(edges: list[Edge], functions: dict[str, Function],
                    snap: Snapshot) -> dict[tuple[str, str], int]:
    out: Counter = Counter()
    for e in edges:
        if e.kind != "call":
            continue
        a, b = functions.get(e.src), functions.get(e.dst)
        if a is None or b is None or a.path not in snap or b.path not in snap:
            continue
        ca, cb = snap[a.path].component, snap[b.path].component
        if ca != cb:
            out[(ca, cb)] += 1
    return dict(out)
