"""X3/4: provenance of stored values. When every write site in the repository of a stored JSON key (a dict literal key,
`x["k"] = v`, `dict(k=v)`) or of a stored attribute (`row.a = v`, `Model(a=v)`) takes a value with a proven size bound
(request schema bound, a collection built one per element of such a value), the stored value is bounded by the largest of
them for every reader that reads it from storage. One unproven write site, or none found: no bound.

Python only (stdlib `ast`). Methods are attached to `Reach` (imported at the end of reach.py).
"""
import ast

from api.services.wiki.understanding.branches import _lines
from api.services.wiki.understanding.guards import guard_form
from api.services.wiki.understanding.reach import (Reach, Shape, _classes, _declares, _join, _own_nodes, _tail)


def _unpacked_shape(self: Reach, name: str, fid: str, depth: int) -> Shape | None:
    """`a, b, c = f(..)`: the shape of the element `name` binds is the join over `f`'s returns of that tuple element."""
    info = self.fn_ast(fid)
    if info is None:
        return None
    sites = [n for n in _own_nodes(info.node) if isinstance(n, ast.Assign) and len(n.targets) == 1
             and isinstance(n.targets[0], ast.Tuple) and any(isinstance(e, ast.Name) and e.id == name for e in n.targets[0].elts)]
    if len(sites) != 1 or any(isinstance(e, ast.Starred) for e in sites[0].targets[0].elts):   # type: ignore[attr-defined]
        return None
    pos = next(i for i, e in enumerate(sites[0].targets[0].elts) if isinstance(e, ast.Name) and e.id == name)   # type: ignore[attr-defined]
    call = sites[0].value.value if isinstance(sites[0].value, ast.Await) else sites[0].value
    callee = self._callee(fid, call) if isinstance(call, ast.Call) else None   # type: ignore[attr-defined]
    rets = self._ret_exprs(callee) if callee else None   # type: ignore[attr-defined]
    if not rets or any(not isinstance(r, ast.Tuple) or len(r.elts) != len(sites[0].targets[0].elts) for r in rets):   # type: ignore[attr-defined]
        return None
    key = ("unpack", fid, name)
    if key in self._busy_shape:
        return None
    self._busy_shape.add(key)
    try:
        return _join([self.shape_of(r.elts[pos], callee, depth + 1) for r in rets])   # type: ignore[attr-defined]
    finally:
        self._busy_shape.discard(key)


def _written_shape(self: Reach, kind: str, name: str, depth: int) -> Shape | None:
    """The join of the shapes of every value written under JSON key / attribute `name` in the repository."""
    cache = self.__dict__.setdefault("_written", {})
    key = (kind, name)
    if key in cache:
        return cache[key]
    if ("written", kind, name) in self._busy_shape or depth > 12:
        return None
    self._busy_shape.add(("written", kind, name))
    try:
        shapes: list[Shape | None] = []
        for fid, fn in sorted(self.u.functions.items()):
            meta = self.u.files.get(fn.path)
            if not fn.path.endswith(".py") or (meta is not None and meta.is_test):
                continue
            text = "\n".join(_lines(self.u.root, fn.path)[fn.start - 1:fn.end])
            if name not in text:
                continue
            info = self.fn_ast(fid)
            if info is None:
                return None
            for node, value in _write_sites(self, info, kind, name):
                shapes.append(self.shape_of(value, fid, depth + 1) if value is not None else None)
        out = _join(shapes)
        out = out if out is not None and out.max_len is not None else None
    finally:
        self._busy_shape.discard(("written", kind, name))
    cache[key] = out
    return out


def _write_sites(self: Reach, info, kind: str, name: str):
    """(node, value expression or None when the write is not a plain value) of every write of the key / attribute."""
    classes = _classes(self.u)
    for n in _own_nodes(info.node):
        if kind == "key":
            if isinstance(n, ast.Dict):
                for k, v in zip(n.keys, n.values):
                    if isinstance(k, ast.Constant) and k.value == name:
                        yield n, v
            elif isinstance(n, ast.Assign) and any(isinstance(t, ast.Subscript) and isinstance(t.slice, ast.Constant)
                                                   and t.slice.value == name for t in n.targets):
                yield n, n.value
            elif isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "dict":
                for kw in n.keywords:
                    if kw.arg == name:
                        yield n, kw.value
        else:
            if isinstance(n, ast.Assign):
                for t in n.targets:
                    if isinstance(t, ast.Attribute) and t.attr == name:
                        yield n, n.value
            elif isinstance(n, (ast.AugAssign, ast.AnnAssign)) and isinstance(n.target, ast.Attribute) and n.target.attr == name:
                yield n, (n.value if isinstance(n, ast.AnnAssign) else None)
            elif isinstance(n, ast.Call):
                if isinstance(n.func, ast.Attribute) and isinstance(n.func.value, ast.Attribute) and n.func.value.attr == name \
                        and n.func.attr in ("append", "extend", "insert", "add", "update", "setdefault"):
                    yield n, None   # a growing collection: not a plain write
                cname = _tail(n.func)
                if cname[:1].isupper() and len(classes.get(cname, [])) == 1 and _declares(classes[cname][0][1], name, classes):
                    for kw in n.keywords:
                        if kw.arg == name:
                            yield n, kw.value


def _stored_bound(self: Reach, node: ast.AST, fid: str, depth: int) -> Shape | None:
    """`row.get("k", d)`, `row["k"]` or `row.a` of a value read from storage: the shape its write sites prove."""
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "get" and node.args \
            and isinstance(node.args[0], ast.Constant) and isinstance(node.args[0].value, str):
        recv, kind, name = node.func.value, "key", node.args[0].value
        dflt = self.shape_of(node.args[1], fid, depth + 1) if len(node.args) > 1 else None   # type: ignore[attr-defined]
        if len(node.args) > 1 and dflt is None:
            return None
    elif isinstance(node, ast.Subscript) and isinstance(node.slice, ast.Constant) and isinstance(node.slice.value, str):
        recv, kind, name, dflt = node.value, "key", node.slice.value, None
    elif isinstance(node, ast.Attribute):
        recv, kind, name, dflt = node.value, "attr", node.attr, None
    else:
        return None
    if self._from_storage(recv, fid) is None:   # type: ignore[attr-defined]
        return None
    written = self._written_shape(kind, name, depth)   # type: ignore[attr-defined]
    return _join([written, dflt] if dflt is not None else [written])


def _request_built(self: Reach, fid: str) -> set[str]:
    """X3/5: repository classes a route function builds from its own parameters (directly or through a local name
    assigned from them): a model made of query, path, header or body values is request data, whatever its annotation."""
    info = self.fn_ast(fid)
    if info is None:
        return set()
    a = info.node.args
    tainted = {x.arg for x in (*a.posonlyargs, *a.args, *a.kwonlyargs)} - {"self", "cls"}
    nodes = list(_own_nodes(info.node))
    names = lambda e: {n.id for n in ast.walk(e) if isinstance(n, ast.Name)}
    for _ in range(3):
        for n in nodes:
            if isinstance(n, ast.Assign) and names(n.value) & tainted:
                tainted |= {t.id for tg in n.targets for t in ast.walk(tg) if isinstance(t, ast.Name)}
    known = _classes(self.u)
    out: set[str] = set()
    for n in nodes:
        if isinstance(n, ast.Call) and (c := _tail(n.func)) in known                 and any(names(v) & tainted for v in (*n.args, *(k.value for k in n.keywords))):
            out.add(c)
    return out


def _dead_clauses(self: Reach, f) -> list[str]:
    """X3/6: the operands of a rejecting guard's top-level `or` that test a de-duplicated collection for repeats and
    cannot hold on this walk (the dedupe is proven on the callers: `len(set(x)) != len(x)` is false). Source text."""
    if f.kind != "rule.guard" or not f.fn or self.fn_ast(f.fn) is None:
        return []
    form, cond = guard_form(self.u.root, f.path, f.start, f.end)
    if form == "hold" or not cond:
        return []
    try:
        tree = ast.parse(cond.strip(), mode="eval")
    except SyntaxError:
        return []
    if not isinstance(tree.body, ast.BoolOp) or not isinstance(tree.body.op, ast.Or):
        return []
    out = []
    for v in tree.body.values:
        seg = ast.get_source_segment(cond.strip(), v) or ""
        if seg and any(isinstance(n, ast.Call) and _tail(n.func) == "set" for n in ast.walk(v))                 and self._cond_truth(f.fn, seg) is False:   # type: ignore[attr-defined]
            out.append(seg)
    return out


for _name, _fn in {"_dead_clauses": _dead_clauses, "_request_built": _request_built, "_unpacked_shape": _unpacked_shape, "_written_shape": _written_shape, "_stored_bound": _stored_bound}.items():
    setattr(Reach, _name, _fn)
