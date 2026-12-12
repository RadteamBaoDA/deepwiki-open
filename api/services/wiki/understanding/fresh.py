"""X3/1: fresh identity. A value an id generator produced in this call (`uuid4()`, `ULID()`, `nanoid()`, a column default
of such a call ...) and carried by assignment, constructor keyword, attribute access and return to a comparison cannot be
equal to, or contained in, a value loaded from storage: the comparison is false for the use case. A statement behind a
flag that only such comparisons set (or a stored-data consistency test) does not run for it.

Pure code (stdlib `ast`), Python only. Methods are attached to `Reach` (imported at the end of reach.py).

ponytail: the loaded operand is followed through assignments, loops, attributes and call arguments; an in-place store into
it is ignored. A carry that is not proven on every path (a caller or return that differs) means "not fresh".
"""
import ast
import re

from api.services.wiki.understanding.reach import (UNKNOWN, Reach, _binds, _classes, _db_load, _own_nodes, _parents, _tail, _Env, _STORED, _bound)
from api.services.wiki.understanding.model import Fact

_GEN = re.compile(r"^(?:uuid\d?|ulid|nanoid|cuid2?|token_(?:hex|urlsafe|bytes)|ObjectId)$", re.I)
_WRAP = frozenset({"str", "UUID", "int", "hex"})
_PROJECT = frozenset({"model_validate", "from_orm", "model_construct", "model_copy", "copy"})
_LEAVE = (ast.Return, ast.Raise, ast.Continue, ast.Break)
_MAX = 30


def _unwrap(n: ast.AST | None) -> ast.AST | None:
    return n.value if isinstance(n, ast.Await) else n


def _is_gen(n: ast.AST | None) -> bool:
    """`uuid4`, `lambda: uuid4()`, `uuid.uuid4()` as a column default."""
    if isinstance(n, ast.Lambda):
        n = n.body
    if isinstance(n, ast.Call):
        n = n.func
    return bool(_GEN.match(_tail(n)))


def _callee(self: Reach, fid: str, call: ast.Call) -> str | None:
    """The one function a call expression of `fid` resolves to (walk edges first, then every edge of the repository)."""
    info = self.fn_ast(fid)
    name = _tail(call.func)
    if info is None or not name:
        return None
    lo, hi = call.lineno + info.offset, (call.end_lineno or call.lineno) + info.offset
    for edges in (self.out.get(fid, []), [e for e in self.u.edges if e.kind == "call" and e.src == fid]):
        dst = {e.dst for e in edges if lo <= e.line <= hi and (t := self.u.functions.get(e.dst)) is not None and t.name == name}
        if len(dst) == 1:
            return next(iter(dst))
    return None


def _ret_exprs(self: Reach, fid: str) -> list[ast.AST] | None:
    info = self.fn_ast(fid)
    vals = [n.value for n in _own_nodes(info.node) if isinstance(n, ast.Return)] if info is not None else []
    return None if not vals or any(v is None for v in vals) else vals   # type: ignore[return-value]


def _callers(self: Reach, fid: str, name: str) -> list[tuple[ast.AST, str]] | None:
    """(argument expression, caller) of `name` for every live call on the walk; None when one is not decided."""
    info = self.fn_ast(fid)
    edges = [e for e in self.into.get(fid, []) if not self.dead_edge(e)]
    if info is None or fid in self.entry_fns or not edges:
        return None
    got = []
    for e in edges:
        expr, _, dflt = self._arg_expr(e, info, name)
        if expr is None or dflt:
            return None
        got.append((expr, e.src))
    return got


def _built(self: Reach, expr: ast.AST | None, fid: str, depth: int = 0) -> list[tuple[str, ast.Call]] | None:
    """The constructor calls (function, call) an object expression is built by, over every path; None when one is not proven."""
    expr = _unwrap(expr)
    key = ("built", fid, id(expr))
    if expr is None or depth > _MAX or key in self._busy_shape:
        return None
    self._busy_shape.add(key)
    try:
        if isinstance(expr, ast.IfExp):
            parts = [self._built(expr.body, fid, depth + 1), self._built(expr.orelse, fid, depth + 1)]
            return None if any(p is None for p in parts) else [x for p in parts for x in p]   # type: ignore[union-attr]
        if isinstance(expr, ast.Call):
            t = _tail(expr.func)
            if t in _PROJECT and expr.args:
                return self._built(expr.args[0], fid, depth + 1)   # the projection of a row: same attributes
            if t[:1].isupper():
                return [(fid, expr)]
            callee = self._callee(fid, expr)
            rets = self._ret_exprs(callee) if callee else None
            if not rets:
                return None
            parts = [self._built(r, callee, depth + 1) for r in rets]
            return None if any(p is None for p in parts) else [x for p in parts for x in p]   # type: ignore[union-attr]
        if isinstance(expr, ast.Name):
            info = self.fn_ast(fid)
            if info is None:
                return None
            binds = _binds(info, expr.id)
            if expr.id in info.params and not binds:
                got = self._callers(fid, expr.id)
                parts = [self._built(a, c, depth + 1) for a, c in got] if got else [None]
            elif binds and all(b is not None for b in binds):
                parts = [self._built(b, fid, depth + 1) for b in binds]
            else:
                return None
            return None if any(p is None for p in parts) else [x for p in parts for x in p]   # type: ignore[union-attr]
        return None
    finally:
        self._busy_shape.discard(key)


def _class_default(self: Reach, cname: str, attr: str) -> bool:
    """The class declares `attr = Column(.., default=<generator>)` / `Field(default_factory=<generator>)`."""
    found = _classes(self.u).get(cname, [])
    if len(found) != 1:
        return False
    for st in found[0][1].body:
        target = st.target if isinstance(st, ast.AnnAssign) else (st.targets[0] if isinstance(st, ast.Assign) and len(st.targets) == 1 else None)
        if isinstance(target, ast.Name) and target.id == attr and isinstance(st.value, ast.Call):
            return any(k.arg in ("default", "default_factory") and _is_gen(k.value) for k in st.value.keywords)
    return False


def _fresh(self: Reach, expr: ast.AST | None, fid: str, depth: int = 0) -> frozenset[str] | None:
    """The classes the generated id was carried through (empty when none), or None when the value is not proven fresh."""
    expr = _unwrap(expr)
    key = ("fresh", fid, id(expr))
    if expr is None or depth > _MAX or key in self._busy_shape:
        return None
    self._busy_shape.add(key)
    try:
        if isinstance(expr, ast.Call):
            t = _tail(expr.func)
            if _GEN.match(t):
                return frozenset()
            if t in _WRAP and len(expr.args) == 1:
                return self._fresh(expr.args[0], fid, depth + 1)
            callee = self._callee(fid, expr)
            rets = self._ret_exprs(callee) if callee else None
            return self._join_fresh([self._fresh(r, callee, depth + 1) for r in rets]) if rets else None
        if isinstance(expr, ast.IfExp):
            return self._join_fresh([self._fresh(expr.body, fid, depth + 1), self._fresh(expr.orelse, fid, depth + 1)])
        if isinstance(expr, ast.Name):
            info = self.fn_ast(fid)
            if info is None:
                return None
            binds = _binds(info, expr.id)
            if expr.id in info.params and not binds:
                got = self._callers(fid, expr.id)
                return self._join_fresh([self._fresh(a, c, depth + 1) for a, c in got]) if got else None
            return self._join_fresh([self._fresh(b, fid, depth + 1) for b in binds]) if binds and all(b is not None for b in binds) else None
        if isinstance(expr, ast.Attribute):
            objs = self._built(expr.value, fid, depth + 1)
            if not objs:
                return None
            parts = []
            for bfid, call in objs:
                kw = next((k.value for k in call.keywords if k.arg == expr.attr), None)
                if kw is not None:
                    got = self._fresh(kw, bfid, depth + 1)
                    parts.append(None if got is None else got | {_tail(call.func)})
                elif not any(k.arg is None for k in call.keywords) and self._class_default(_tail(call.func), expr.attr):
                    parts.append(frozenset({_tail(call.func)}))
                else:
                    return None
            return self._join_fresh(parts)
        return None
    finally:
        self._busy_shape.discard(key)


def _join_fresh(parts: list) -> frozenset[str] | None:
    return None if not parts or any(p is None for p in parts) else frozenset().union(*parts)


def _from_storage(self: Reach, expr: ast.AST | None, fid: str, depth: int = 0) -> frozenset[str] | None:
    """The entities (capitalised names of the load) when every data name in `expr` derives from rows loaded from storage,
    None when one does not (or nothing does). Constants add nothing."""
    expr = _unwrap(expr)
    if expr is None or depth > _MAX:
        return None
    leaves: list[ast.AST] = []
    local: set[str] = set()   # comprehension variables: they take their values from the iterables collected below

    def collect(n: ast.AST) -> None:
        if isinstance(n, (ast.ListComp, ast.SetComp, ast.GeneratorExp, ast.DictComp)):
            for g in n.generators:
                local.update(_bound(g.target))
        if isinstance(n, (ast.ListComp, ast.SetComp, ast.GeneratorExp, ast.DictComp)):   # a filter picks elements, it adds no data
            for part in ([n.key, n.value] if isinstance(n, ast.DictComp) else [n.elt]):
                collect(part)
            for g in n.generators:
                collect(g.iter)
        elif isinstance(n, ast.Name):
            leaves.append(n)
        elif isinstance(n, ast.Call):
            if isinstance(n.func, ast.Attribute):
                collect(n.func.value)
            for a in (*n.args, *(k.value for k in n.keywords)):
                collect(a)
        elif not isinstance(n, (ast.Constant, ast.operator, ast.expr_context)):
            for c in ast.iter_child_nodes(n):
                collect(c)
    collect(expr)
    leaves = [x for x in leaves if x.id not in local]   # type: ignore[attr-defined]
    if not leaves:
        return None
    ents: set[str] = set()
    for leaf in leaves:
        got = self._name_storage(leaf.id, fid, depth + 1)   # type: ignore[attr-defined]
        if got is None:
            return None
        ents |= got
    return frozenset(ents)


def _name_storage(self: Reach, name: str, fid: str, depth: int) -> frozenset[str] | None:
    info = self.fn_ast(fid)
    key = ("storage", fid, name)
    if info is None or key in self._busy_shape:
        return None
    self._busy_shape.add(key)
    try:
        sources: list[ast.AST] = []
        for n in _own_nodes(info.node):
            if isinstance(n, ast.Assign) and any(name in _bound(t) for t in n.targets):
                sources.append(n.value)
            elif isinstance(n, ast.AnnAssign) and isinstance(n.target, ast.Name) and n.target.id == name and n.value is not None:
                sources.append(n.value)
            elif isinstance(n, (ast.For, ast.AsyncFor)) and name in _bound(n.target):
                sources.append(n.iter)
        if not sources:
            if name in info.params:
                got = self._callers(fid, name)
                parts = [self._from_storage(a, c, depth + 1) for a, c in got] if got else [None]
                return None if any(p is None for p in parts) else frozenset().union(*parts)
            return None
        ents: set[str] = set()
        for s in sources:
            if _db_load(s):
                ents |= {x.id for x in ast.walk(s) if isinstance(x, ast.Name) and x.id[:1].isupper()}
                continue
            call = _unwrap(s)
            callee = self._callee(fid, call) if isinstance(call, ast.Call) else None
            rets = self._ret_exprs(callee) if callee else None   # a helper that returns a row it loaded
            if rets:
                parts = [frozenset({x.id for x in ast.walk(r) if isinstance(x, ast.Name) and x.id[:1].isupper()}) if _db_load(r)
                         else self._from_storage(r, callee, depth + 1) for r in rets]
                if all(p is not None for p in parts):
                    ents |= frozenset().union(*parts)
                    continue
            got = self._from_storage(s, fid, depth + 1)
            if got is None:
                return None
            ents |= got
        return frozenset(ents)
    finally:
        self._busy_shape.discard(key)


def _fresh_compare(self: Reach, node: ast.Compare, fid: str) -> object:
    """False for `fresh == stored` / `fresh in stored`, True for `!=` / `not in`; UNKNOWN when not proven."""
    if len(node.ops) != 1 or not isinstance(node.ops[0], (ast.Eq, ast.In, ast.NotEq, ast.NotIn)):
        return UNKNOWN
    memo = self.__dict__.setdefault("_fresh_memo", {})
    key = (fid, ast.dump(node))
    if key not in memo:
        memo[key] = UNKNOWN
        sides = [(node.left, node.comparators[0])]
        if isinstance(node.ops[0], (ast.Eq, ast.NotEq)):
            sides.append((node.comparators[0], node.left))
        for new, old in sides:
            made = self._fresh(new, fid)
            if made is None:
                continue
            ents = self._from_storage(old, fid)
            if ents is not None and not (ents & made):   # a row of the entity the id was written into might hold it
                memo[key] = False if isinstance(node.ops[0], (ast.Eq, ast.In)) else True
                break
    return memo[key]


def _stmt_dead(self: Reach, stmt: ast.AST, fid: str) -> bool:
    """The statement sits in a branch whose test is false (or in the `else` of one that is true) for this walk."""
    info = self.fn_ast(fid)
    if info is None:
        return False
    parents = _parents(info)
    child = stmt
    while child in parents and child is not info.node:
        parent = parents[child]
        if isinstance(parent, ast.If):
            t = self.truth(parent.test, _Env(self, fid))
            if (any(child is s for s in parent.body) and t is False) or (any(child is s for s in parent.orelse) and t is True):
                return True
        child = parent
    return False


def _flag_never_set(self: Reach, name: str, fid: str) -> bool:
    """A local flag whose every `True` is set in a branch that cannot run, or from a comparison of stored data with
    stored data (consistency); at least one of them is a fresh-identity branch."""
    info = self.fn_ast(fid)
    if info is None or name in info.params:
        return False
    dead = False
    found = False
    for n in _own_nodes(info.node):
        if isinstance(n, (ast.NamedExpr, ast.For, ast.AsyncFor)) and name in _bound(n.target):
            return False
        if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == name for t in n.targets):
            rhs, ops = n.value, None
        elif isinstance(n, ast.AugAssign) and isinstance(n.target, ast.Name) and n.target.id == name:
            rhs, ops = n.value, ([n.value] if isinstance(n.op, ast.BitOr) else None)
        elif isinstance(n, ast.AnnAssign) and isinstance(n.target, ast.Name) and n.target.id == name and n.value is not None:
            rhs, ops = n.value, None
        else:
            continue
        found = True
        if isinstance(rhs, ast.Constant) and not rhs.value:
            continue
        if self._stmt_dead(n, fid):
            dead = True
            continue
        if ops is None:
            ops = [v for v in rhs.values if not (isinstance(v, ast.Name) and v.id == name)] if isinstance(rhs, ast.BoolOp) \
                and isinstance(rhs.op, ast.Or) else [rhs]
        if not all(self._from_storage(x, fid) is not None for x in ops):
            return False
    return found and dead


def _gate_false(self: Reach, g: ast.AST, fid: str) -> bool:
    if isinstance(g, ast.BoolOp):
        parts = [self._gate_false(v, fid) for v in g.values]
        return any(parts) if isinstance(g.op, ast.And) else all(parts)
    if isinstance(g, ast.Name):
        return self._flag_never_set(g.id, fid)
    return self.truth(g, _Env(self, fid)) is False


def _fresh_gated(self: Reach, f: Fact) -> str:
    """Why the fact cannot run: a gate in front of it (`if not changed: continue`, `if changed:`) is only ever opened by
    fresh-identity branches. '' when not proven."""
    info = self.fn_ast(f.fn) if f.fn else None
    if info is None:
        return ""
    rel = f.start - info.offset
    best: ast.stmt | None = None
    for n in _own_nodes(info.node):
        if isinstance(n, ast.stmt) and n.lineno <= rel <= (n.end_lineno or n.lineno) \
                and (best is None or (n.end_lineno or n.lineno) - n.lineno <= (best.end_lineno or best.lineno) - best.lineno):
            best = n
    if best is None:
        return ""
    parents = _parents(info)
    child: ast.AST = best
    while child in parents and child is not info.node:
        parent = parents[child]
        for fld in ("body", "orelse", "finalbody"):
            block = getattr(parent, fld, None)
            if not (isinstance(block, list) and any(child is s for s in block)):
                continue
            gates = [parent.test] if isinstance(parent, ast.If) and fld == "body" else []
            for sib in block[:next(i for i, s in enumerate(block) if s is child)]:
                if isinstance(sib, ast.If) and not sib.orelse and sib.body and isinstance(sib.body[-1], _LEAVE):
                    t = sib.test
                    gates.append(t.operand if isinstance(t, ast.UnaryOp) and isinstance(t.op, ast.Not) else ast.UnaryOp(op=ast.Not(), operand=t))
            for g in gates:
                if self._gate_false(g, f.fn):
                    return f"`{ast.unparse(g)}` is only set by a comparison of an id generated in this call with stored data"
        child = parent
    return ""


for _name, _fn in {"_callee": _callee, "_ret_exprs": _ret_exprs, "_callers": _callers, "_built": _built, "_class_default": _class_default,
                   "_fresh": _fresh, "_join_fresh": staticmethod(_join_fresh), "_from_storage": _from_storage,
                   "_name_storage": _name_storage, "fresh_compare": _fresh_compare, "_stmt_dead": _stmt_dead,
                   "_flag_never_set": _flag_never_set, "_gate_false": _gate_false, "fresh_gated": _fresh_gated}.items():
    setattr(Reach, _name, _fn)
