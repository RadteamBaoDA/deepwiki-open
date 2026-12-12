"""Q1-A: which guards, steps and effects a use case can reach, decided from the arguments of the calls on its walk.

A fact is dropped from a use case only when the source proves it cannot run for that entry: it sits in a branch
(`if p:` / `if p is not None:`), or is a guard whose own condition is false, for a parameter `p` whose argument at
every call site on the walk is omitted with a falsy default, a literal `None`/`False`/`0`/empty, or a one-element
list/tuple/set wrap that fails a size test. `f(p=p)` passes through to the caller's own binding. Anything else
(derived values, `*args`, framework-called handlers, TypeScript) is "not decided" and the fact stays.

W2: besides literal values the walk proves size and uniqueness bounds (`Shape`): a collection display of k elements has at
most k at the callee; `set(..)`, `sorted(set(..))`, `dict.fromkeys(..)`, a set/dict comprehension, or a function whose
every `return` is such a value has no duplicates; a comprehension over a bounded collection is bounded by it. Callers are
joined (largest bound, unique only if every caller is): one caller that can trigger the guard keeps it.

ponytail: Python only (stdlib `ast`), straight-line `if`/`elif` headers by indentation; `else` of a true test, early
returns and loops give no verdict.
"""
import ast
import re
from collections import defaultdict
from dataclasses import dataclass, field

from api.services.wiki.understanding.branches import _HEADER, _condition, _indent, _lines
from api.services.wiki.understanding.guards import guard_form
from api.services.wiki.understanding.model import Edge, Fact, Understanding

UNKNOWN = object()
MAX_PASS_DEPTH = 6


class _Opaque:
    """An element or value whose content is not known (only its existence counts)."""


def _lit(node: ast.AST) -> object:
    if isinstance(node, ast.Constant):
        return node.value
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub) and isinstance(node.operand, ast.Constant) \
            and isinstance(node.operand.value, (int, float)):
        return -node.operand.value
    return _Opaque()


def _key(v: object) -> object:
    if v is UNKNOWN:
        return UNKNOWN
    if isinstance(v, list):
        return ("list", tuple(x if not isinstance(x, _Opaque) else "?" for x in v))
    return ("v", repr(v))


@dataclass(frozen=True)
class Shape:
    """What the source proves about a collection value: at most `max_len` elements (None = no bound), and whether
    it holds no duplicates."""
    max_len: int | None
    unique: bool
    via: str = field(default="", compare=False)   # X1: where a bound of the request schema was read

    def text(self) -> str:
        parts = ([f"at most {self.max_len} item{'s' if self.max_len != 1 else ''}"] if self.max_len is not None else []) \
            + (["no duplicates"] if self.unique else [])
        return ", ".join(parts)


def _join(shapes: list["Shape | None"]) -> "Shape | None":
    if not shapes or any(x is None for x in shapes):
        return None
    lens = [x.max_len for x in shapes]   # type: ignore[union-attr]
    top = None if None in lens else max(lens)   # type: ignore[type-var]
    unique = all(x.unique for x in shapes)   # type: ignore[union-attr]
    via = next((x.via for x in shapes if x and x.via and x.max_len == top), "")
    return Shape(top, unique, via) if top is not None or unique else None


class _LenRange:
    """`len(x)` or `len(set(x))` of a value with a known `Shape`: between 0 and `hi`."""

    def __init__(self, hi: int | None, ident: str, is_set: bool, unique: bool):
        self.hi, self.ident, self.is_set, self.unique = hi, ident, is_set, unique


_MUTATORS = frozenset({"append", "extend", "insert", "add", "update", "remove", "discard", "pop", "popitem", "clear",
                       "setdefault", "sort", "reverse", "__setitem__", "__delitem__", "__iadd__"})
_MIRROR = {ast.Gt: ast.Lt, ast.Lt: ast.Gt, ast.GtE: ast.LtE, ast.LtE: ast.GtE, ast.Eq: ast.Eq, ast.NotEq: ast.NotEq}


def _range_cmp(op: ast.cmpop, a: object, b: object) -> object:
    """True / False / UNKNOWN for a comparison in which a side is a `_LenRange`."""
    if isinstance(a, _LenRange) and isinstance(b, _LenRange):
        if a.ident != b.ident or a.is_set == b.is_set:
            return UNKNOWN
        sets_first = a.is_set   # len(set(x)) is never larger than len(x)
        if a.unique:   # no duplicates: both lengths are equal
            return isinstance(op, (ast.Eq, ast.LtE, ast.GtE))
        if isinstance(op, ast.Gt) and sets_first or isinstance(op, ast.Lt) and not sets_first:
            return False
        return UNKNOWN
    rng, num, o = (a, b, type(op)) if isinstance(a, _LenRange) else (b, a, _MIRROR.get(type(op), type(None)))
    if isinstance(num, bool) or not isinstance(num, (int, float)) or rng.hi is None:  # type: ignore[union-attr]
        return UNKNOWN
    hi = rng.hi   # type: ignore[union-attr]
    if (o is ast.Gt and hi <= num) or (o is ast.GtE and hi < num) or (o is ast.Eq and (hi < num or num < 0)) \
            or (o is ast.Lt and num <= 0) or (o is ast.LtE and num < 0):
        return False
    return UNKNOWN


def _own_nodes(fn: ast.AST):
    """The nodes of a function body without the bodies of nested functions and classes."""
    stack = list(ast.iter_child_nodes(fn))
    while stack:
        n = stack.pop()
        yield n
        if not isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Lambda)):
            stack.extend(ast.iter_child_nodes(n))


class _FnAst:
    def __init__(self, node: ast.FunctionDef | ast.AsyncFunctionDef, offset: int):
        self.node, self.offset = node, offset   # absolute line = node line + offset
        a = node.args
        self.positional = [x.arg for x in (*a.posonlyargs, *a.args)]
        self.kwonly = [x.arg for x in a.kwonlyargs]
        self.defaults: dict[str, ast.AST] = {}
        for name, d in zip(reversed(self.positional), reversed(a.defaults)):
            self.defaults[name] = d
        for name, d in zip(self.kwonly, a.kw_defaults):
            if d is not None:
                self.defaults[name] = d
        self.params = set(self.positional) | set(self.kwonly)


def _parents(info: "_FnAst") -> dict[ast.AST, ast.AST]:
    if not hasattr(info, "parents"):   # kept with the parsed function (catches.py reads the same map)
        info.parents = {child: node for node in ast.walk(info.node) for child in ast.iter_child_nodes(node)}   # type: ignore[attr-defined]
    return info.parents   # type: ignore[attr-defined]


def _atoms(test: ast.AST, join: str) -> list[tuple[str, bool]]:
    """X5/6: the truthiness atoms of a test: `x` -> (x, True); `not x` / `x is None` -> (x, False); `x is not None` -> (x, True);
    `a or b` (join "or") / `a and b` (join "and") -> one atom per operand. [] when any operand is anything else."""
    if isinstance(test, ast.BoolOp) and type(test.op).__name__.lower() == join:
        parts = [_atoms(v, join) for v in test.values]
        return [a for p in parts for a in p] if all(parts) else []
    if isinstance(test, ast.UnaryOp) and isinstance(test.op, ast.Not):
        return [(n, not t) for n, t in _atoms(test.operand, join)] if len(_atoms(test.operand, join)) == 1 else []
    if isinstance(test, ast.Compare) and len(test.ops) == 1 and isinstance(test.ops[0], (ast.Is, ast.IsNot))             and isinstance(test.comparators[0], ast.Constant) and test.comparators[0].value is None:
        name = _dotted(test.left)
        return [(name, isinstance(test.ops[0], ast.IsNot))] if name else []
    name = _dotted(test)
    return [(name, True)] if name else []


def _dotted(node: ast.AST) -> str:
    """`x` or `x.a.b` (names and attributes only), else ''."""
    parts = []
    while isinstance(node, ast.Attribute):
        parts.append(node.attr)
        node = node.value
    return ".".join([node.id, *reversed(parts)]) if isinstance(node, ast.Name) else ""


def _empty_list(node: ast.AST | None) -> bool:
    return (isinstance(node, ast.List) and not node.elts) or (
        isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "list" and not node.args)


def _binds(info: "_FnAst", name: str, appends: list[ast.Call] | None = None, rebinds: bool = False) -> list[ast.AST | None]:
    """Every binding of the local `name` in the function: its right-hand side, or None for a binding that is not a plain
    assignment (loop target, `+=`, a mutating call, item assignment). `x.append(e)` goes to `appends` when given.
    `rebinds` (X3/3b): only what rebinds the name; `session.add(..)` and `x[i] = v` leave its type alone."""
    binds: list[ast.AST | None] = []
    for n in _own_nodes(info.node):
        if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == name for t in n.targets):
            binds.append(n.value if len(n.targets) == 1 and isinstance(n.targets[0], ast.Name) else None)
        elif isinstance(n, ast.AnnAssign) and isinstance(n.target, ast.Name) and n.target.id == name:
            binds.append(n.value)
        elif isinstance(n, (ast.AugAssign, ast.NamedExpr)) and isinstance(n.target, ast.Name) and n.target.id == name:
            binds.append(None)
        elif isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr in _MUTATORS \
                and isinstance(n.func.value, ast.Name) and n.func.value.id == name:
            if rebinds:
                continue
            if appends is not None and n.func.attr == "append" and len(n.args) == 1 and not n.keywords:
                appends.append(n)
            else:
                binds.append(None)   # `x.extend(..)`: the size is no longer that of the assignment
        elif isinstance(n, ast.Subscript) and isinstance(n.ctx, (ast.Store, ast.Del)) \
                and isinstance(n.value, ast.Name) and n.value.id == name:
            if not rebinds:
                binds.append(None)
        elif isinstance(n, (ast.For, ast.AsyncFor)) and any(isinstance(t, ast.Name) and t.id == name for t in ast.walk(n.target)):
            binds.append(None)
        elif isinstance(n, (ast.Assign, ast.With, ast.AsyncWith, ast.ExceptHandler)) and name in {
                t.id for x in ast.walk(n) if isinstance(x, (ast.Tuple, ast.List)) for t in ast.walk(x) if isinstance(t, ast.Name)
                and isinstance(t.ctx, ast.Store)}:
            binds.append(None)
    return binds


_PROBES = frozenset({"hasattr", "getattr", "isinstance", "callable"})


def _unconditional(node: ast.AST, parents: dict[ast.AST, ast.AST], root: ast.AST) -> bool:
    """`node` is not guarded by a `hasattr`/`getattr`/`isinstance` test or an `except AttributeError`."""
    child = node
    while child is not root and child in parents:
        parent = parents[child]
        if isinstance(parent, (ast.If, ast.IfExp, ast.While)) and child is not parent.test and any(
                isinstance(x, ast.Name) and x.id in _PROBES for x in ast.walk(parent.test)):
            return False
        if isinstance(parent, ast.Try) and any(child is st for st in parent.body) and any(
                h.type is None or any(isinstance(x, ast.Name) and x.id in ("AttributeError", "Exception", "BaseException")
                                      for x in ast.walk(h.type)) for h in parent.handlers):
            return False
        child = parent
    return True


def _declares(cls: ast.ClassDef, name: str, classes: dict, seen: frozenset[str] = frozenset()) -> bool:
    for st in cls.body:
        if isinstance(st, (ast.FunctionDef, ast.AsyncFunctionDef)) and st.name == name:
            return True
        if isinstance(st, ast.AnnAssign) and isinstance(st.target, ast.Name) and st.target.id == name:
            return True
        if isinstance(st, ast.Assign) and any(isinstance(t, ast.Name) and t.id == name for t in st.targets):
            return True
    return any(len(classes.get(_tail(b), [])) == 1 and _tail(b) not in seen
               and _declares(classes[_tail(b)][0][1], name, classes, seen | {cls.name}) for b in cls.bases)


# ---- X1: the request models of the repository (classes by name) ----
_CLASS_CACHE: list[tuple[Understanding, dict[str, list[tuple[str, ast.ClassDef]]]]] = []


def _classes(u: Understanding) -> dict[str, list[tuple[str, ast.ClassDef]]]:
    """Class name -> [(path, definition)] over the Python files of the repository (parsed once per understanding)."""
    for known, index in _CLASS_CACHE:
        if known is u:
            return index
    out: dict[str, list[tuple[str, ast.ClassDef]]] = defaultdict(list)
    paths = {*u.files, *(f.path for f in u.functions.values()), *(f.path for f in u.facts)}
    for path in sorted(p for p in paths if p.endswith(".py")):
        try:
            tree = ast.parse("\n".join(_lines(u.root, path)))
        except (SyntaxError, ValueError):
            continue
        for n in ast.walk(tree):
            if isinstance(n, ast.ClassDef):
                out[n.name].append((path, n))
    _CLASS_CACHE.append((u, out))
    del _CLASS_CACHE[:-4]
    return out


def _tail(node: ast.AST | None) -> str:
    return node.id if isinstance(node, ast.Name) else (node.attr if isinstance(node, ast.Attribute) else "")


def _ann_class(ann: ast.AST | None) -> str | None:
    """The one class an annotation names (`X`, `X | None`, `Optional[X]`, `Annotated[X, ..]`), else None."""
    if isinstance(ann, ast.Constant) and isinstance(ann.value, str):
        try:
            ann = ast.parse(ann.value, mode="eval").body
        except SyntaxError:
            return None
    if isinstance(ann, (ast.Name, ast.Attribute)):
        return _tail(ann)
    if isinstance(ann, ast.BinOp) and isinstance(ann.op, ast.BitOr):
        sides = [x for x in (ann.left, ann.right) if not (isinstance(x, ast.Constant) and x.value is None)]
        return _ann_class(sides[0]) if len(sides) == 1 else None
    if isinstance(ann, ast.Subscript) and _tail(ann.value) in ("Optional", "Annotated", "Union"):
        elts = ann.slice.elts if isinstance(ann.slice, ast.Tuple) else [ann.slice]
        elts = [x for x in elts if not (isinstance(x, ast.Constant) and x.value is None)]
        return _ann_class(elts[0]) if elts and (_tail(ann.value) == "Annotated" or len(elts) == 1) else None
    return None


def _validating(cls: ast.ClassDef, classes: dict, seen: frozenset[str] = frozenset()) -> bool:
    """The class is a pydantic model: `BaseModel`, or a repository class that derives from one."""
    for b in cls.bases:
        name = _tail(b)
        if name == "BaseModel":
            return True
        if name and name not in seen and len(classes.get(name, [])) == 1 \
                and _validating(classes[name][0][1], classes, seen | {cls.name}):
            return True
    return False


def _kw_limit(call: ast.AST) -> int | None:
    if isinstance(call, ast.Call) and _tail(call.func) in ("Field", "conlist", "constr", "StringConstraints"):
        for kw in call.keywords:
            if kw.arg in ("max_length", "max_items") and isinstance(kw.value, ast.Constant) and type(kw.value.value) is int:
                return kw.value.value
    return None


def _ann_limit(ann: ast.AST | None) -> int | None:
    """`max_length` of the annotation itself: `conlist(..)`, or `Annotated[list[..], Field(max_length=N)]`; the
    constraint of a nested element type does not bound the collection."""
    if isinstance(ann, ast.BinOp):
        return _ann_limit(ann.left) or _ann_limit(ann.right)
    if isinstance(ann, ast.Subscript) and _tail(ann.value) in ("Optional", "Union", "Annotated"):
        elts = ann.slice.elts if isinstance(ann.slice, ast.Tuple) else [ann.slice]
        found = [_kw_limit(x) for x in elts[1:]] if _tail(ann.value) == "Annotated" else []
        return next((x for x in found if x is not None), None) or _ann_limit(elts[0] if _tail(ann.value) == "Annotated"
                                                                             else next(iter(elts), None))
    return _kw_limit(ann) if ann is not None else None


def _field_limit(cls: ast.ClassDef, name: str, classes: dict, seen: frozenset[str] = frozenset()) -> tuple[int, int] | None:
    """(max items, line) the class (or a repository base) declares for field `name`."""
    for st in cls.body:
        if isinstance(st, ast.AnnAssign) and isinstance(st.target, ast.Name) and st.target.id == name:
            n = _kw_limit(st.value) or _ann_limit(st.annotation)
            return (n, st.lineno) if n is not None else None
    for b in cls.bases:
        hit = classes.get(_tail(b), [])
        if len(hit) == 1 and _tail(b) not in seen:
            found = _field_limit(hit[0][1], name, classes, seen | {cls.name})
            if found:
                return found
    return None


class Reach:
    """Reachability of the facts and calls of one walk. `edges` are the call edges the walk followed; `entry_fns`
    are the handlers of the use case's entries (called by a framework or a screen: their parameters are unknown)."""

    def __init__(self, u: Understanding, entry_fns: set[str], edges: list[Edge]):
        self.u = u
        self.entry_fns = entry_fns
        self._edges = edges
        self.into: dict[str, list[Edge]] = {}
        for e in edges:
            if e.kind == "call":
                self.into.setdefault(e.dst, []).append(e)
        self.out: dict[str, list[Edge]] = {}
        for e in edges:
            if e.kind == "call":
                self.out.setdefault(e.src, []).append(e)
        self._shapes: dict[tuple[str, str], Shape | None] = {}
        self._returns: dict[str, Shape | None] = {}
        self._busy_shape: set[object] = set()
        self._asts: dict[str, _FnAst | None] = {}
        self._bound: dict[tuple[str, str], object] = {}
        self._busy: set[tuple[str, str]] = set()
        self._dead_edge: dict[tuple[str, str, int], str] = {}
        self.proof: dict[tuple[str, str], str] = {}   # (function, parameter) -> "value at path:line"
        self.route_fns: set[str] = set()   # X3/3c: HTTP route handlers the walk reaches from a screen (the framework calls them)

    # ---- parsing ----
    def fn_ast(self, fid: str) -> _FnAst | None:
        if fid not in self._asts:
            self._asts[fid] = self._parse(fid)
        return self._asts[fid]

    def _parse(self, fid: str) -> _FnAst | None:
        fn = self.u.functions.get(fid)
        if fn is None or not fn.path.endswith(".py"):
            return None
        lines = _lines(self.u.root, fn.path)[fn.start - 1:fn.end]
        if not lines:
            return None
        src = "\n".join(lines)
        src = re.sub(r"^(\s*(?:async\s+)?def\s+\w+)\[[^\]\n]*\]", r"\1", src, count=1)   # `def f[T](..)` is 3.12 syntax
        wrapped = bool(lines[0][:1].isspace())
        try:
            tree = ast.parse("if 1:\n" + src if wrapped else src)
        except SyntaxError:
            return None
        node = tree.body[0].body[0] if wrapped and tree.body and isinstance(tree.body[0], ast.If) else (tree.body[0] if tree.body else None)
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            return None
        return _FnAst(node, fn.start - 1 - (1 if wrapped else 0))

    # ---- bindings ----
    def bind(self, fid: str, param: str, depth: int = 0) -> object:
        """The value every call site on the walk gives `param` of `fid`; UNKNOWN when they differ or are not literal."""
        key = (fid, param)
        if key in self._bound:
            return self._bound[key]
        info = self.fn_ast(fid)
        if info is None or param not in info.params or param in ("self", "cls") or fid in self.entry_fns \
                or key in self._busy or depth > MAX_PASS_DEPTH:
            return UNKNOWN
        self._busy.add(key)
        try:
            found: list[object] = []
            for e in self.into.get(fid, []):
                if self.dead_edge(e):
                    continue
                v, site = self._arg_at(e, info, param, depth)
                found.append(v)
                if v is not UNKNOWN:
                    self.proof.setdefault(key, f"{site}")
            keys = {_key(v) for v in found}
            value = found[0] if found and len(keys) == 1 and UNKNOWN not in keys else UNKNOWN
        finally:
            self._busy.discard(key)
        self._bound[key] = value
        return value

    def call_node(self, e: Edge) -> ast.Call | None:
        """The call expression of the edge `e` in its caller (the innermost call of that name that spans the line)."""
        caller = self.fn_ast(e.src)
        target = self.u.functions.get(e.dst)
        if caller is None or target is None:
            return None
        want = e.line - caller.offset
        best: ast.Call | None = None
        for node in ast.walk(caller.node):
            if not isinstance(node, ast.Call):
                continue
            f = node.func
            name = f.id if isinstance(f, ast.Name) else (f.attr if isinstance(f, ast.Attribute) else "")
            if name != target.name or not node.lineno <= want <= (node.end_lineno or node.lineno):
                continue
            if best is None or (node.end_lineno - node.lineno, -node.lineno) < (best.end_lineno - best.lineno, -best.lineno):
                best = node
        return best

    def _arg_expr(self, e: Edge, callee: _FnAst, param: str) -> tuple[ast.AST | None, str, bool]:
        """(expression the call at `e` gives `param`, its site, whether it is the default); None when not decided."""
        caller = self.fn_ast(e.src)
        fn = self.u.functions.get(e.src)
        best = self.call_node(e)
        if caller is None or fn is None or best is None:
            return None, "", False
        site = f"{fn.path}:{best.lineno + caller.offset}"
        names = [x for x in callee.positional]
        if isinstance(best.func, ast.Attribute) and names and names[0] in ("self", "cls"):
            names = names[1:]
        expr: ast.AST | None = None
        if param in names:
            pos = names.index(param)
            if any(isinstance(a, ast.Starred) for a in best.args[:pos + 1]):
                return None, "", False
            if pos < len(best.args):
                expr = best.args[pos]
        for kw in best.keywords:
            if kw.arg == param:
                expr = kw.value
            elif kw.arg is None and expr is None:
                return None, "", False
        if expr is None:
            d = callee.defaults.get(param)
            return (d, f"{site} (omitted, default)", True) if d is not None else (None, "", False)
        return expr, site, False

    def _arg_at(self, e: Edge, callee: _FnAst, param: str, depth: int) -> tuple[object, str]:
        expr, site, dflt = self._arg_expr(e, callee, param)
        if expr is None:
            return UNKNOWN, ""
        return self._value(expr, None if dflt else e.src, depth), site

    def _value(self, node: ast.AST, caller: str | None, depth: int) -> object:
        if isinstance(node, (ast.List, ast.Tuple, ast.Set)):
            return [_lit(x) for x in node.elts]
        if isinstance(node, ast.Dict):
            return {} if not node.keys else [_Opaque() for _ in node.keys]
        if isinstance(node, ast.Name) and caller is not None:
            return self.bind(caller, node.id, depth + 1)
        v = _lit(node)
        return UNKNOWN if isinstance(v, _Opaque) else v

    # ---- W2: size and uniqueness bounds ----
    def shape_of(self, node: ast.AST, fid: str, depth: int = 0) -> Shape | None:
        """The `Shape` the source proves for the value of `node` evaluated in function `fid`, or None."""
        if depth > 2 * MAX_PASS_DEPTH:
            return None
        if isinstance(node, ast.Await):
            node = node.value
        if isinstance(node, (ast.List, ast.Tuple, ast.Set)):
            if any(isinstance(x, ast.Starred) for x in node.elts):
                return None
            n = len(node.elts)
            return Shape(n, isinstance(node, ast.Set) or n <= 1)
        if isinstance(node, ast.Dict):
            return None if any(k is None for k in node.keys) else Shape(len(node.keys), True)
        if isinstance(node, (ast.ListComp, ast.SetComp, ast.GeneratorExp, ast.DictComp)):
            if len(node.generators) != 1:
                return None
            base = self.shape_of(node.generators[0].iter, fid, depth + 1)
            top = base.max_len if base is not None else None
            unique = isinstance(node, (ast.SetComp, ast.DictComp)) or (top is not None and top <= 1)
            return Shape(top, unique, base.via if base is not None else "") if top is not None or unique else None
        if isinstance(node, ast.Name):
            return self._name_shape(node.id, fid, depth)
        if isinstance(node, ast.Call):
            return self._call_shape(node, fid, depth)
        if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name):
            return self._attr_shape(node.value.id, node.attr, fid, depth) or self._stored_bound(node, fid, depth)   # type: ignore[attr-defined]
        if isinstance(node, (ast.Attribute, ast.Subscript)):
            return self._stored_bound(node, fid, depth)   # type: ignore[attr-defined]
        if isinstance(node, ast.BoolOp):   # `x or []`: the value is one of the operands
            return _join([self.shape_of(v, fid, depth + 1) for v in node.values])
        if isinstance(node, ast.IfExp):
            return _join([self.shape_of(node.body, fid, depth + 1), self.shape_of(node.orelse, fid, depth + 1)])
        return None

    # ---- X1: a size bound declared on the request schema ----
    def _attr_shape(self, name: str, attr: str, fid: str, depth: int) -> Shape | None:
        """`p.f` for a parameter `p`: at the framework boundary the `Field(max_length=N)` of the request model; below it
        the join over the callers of the same attribute of their argument."""
        info = self.fn_ast(fid)
        key = ("attr", fid, name, attr)
        if info is None or name not in info.params or name in ("self", "cls") or _binds(info, name)                 or key in self._busy_shape or depth > 2 * MAX_PASS_DEPTH:
            return None
        edges = [e for e in self.into.get(fid, []) if not self.dead_edge(e)]
        if fid in self.entry_fns or not self.into.get(fid):
            return self._schema_shape(fid, name, attr)
        self._busy_shape.add(key)
        try:
            found: list[Shape | None] = []
            for e in edges:
                expr, _, dflt = self._arg_expr(e, info, name)
                if expr is None or dflt:
                    found.append(None)
                    continue
                found.append(self.shape_of(ast.Attribute(value=expr, attr=attr, ctx=ast.Load()), e.src, depth + 1))
            return _join(found)
        finally:
            self._busy_shape.discard(key)

    def _schema_shape(self, fid: str, param: str, attr: str) -> Shape | None:
        info = self.fn_ast(fid)
        arg = next((a for a in (*info.node.args.posonlyargs, *info.node.args.args, *info.node.args.kwonlyargs)
                    if a.arg == param), None) if info is not None else None
        cname = _ann_class(arg.annotation) if arg is not None and arg.annotation is not None else None
        classes = _classes(self.u).get(cname or "", [])
        if len(classes) != 1 or not _validating(classes[0][1], _classes(self.u)) or self._builds_unvalidated(cname or ""):
            return None
        hit = _field_limit(classes[0][1], attr, _classes(self.u))
        if hit is None:
            return None
        limit, line = hit
        return Shape(limit, False, f"{classes[0][0]}:{line}: {cname}.{attr} allows at most {limit} items "
                                   "(checked by the framework before the handler runs)")

    def _builds_unvalidated(self, cname: str) -> bool:
        """The model is built without validation (`C.model_construct(..)`, any `.model_copy(..)`) on the walk."""
        for fid in {*self.into, *self.out, *self.entry_fns}:
            info = self.fn_ast(fid)
            if info is not None and any(isinstance(n, ast.Attribute) and (n.attr == "model_copy" or (
                    n.attr in ("model_construct", "construct") and isinstance(n.value, ast.Name) and n.value.id == cname))
                    for n in ast.walk(info.node)):
                return True
        return False

    def _call_shape(self, node: ast.Call, fid: str, depth: int) -> Shape | None:
        f = node.func
        if (stored := self._stored_bound(node, fid, depth)) is not None:   # type: ignore[attr-defined]  # X3/4
            return stored
        if isinstance(f, ast.Attribute) and f.attr == "fromkeys" and isinstance(f.value, ast.Name) \
                and f.value.id == "dict" and node.args:
            base = self.shape_of(node.args[0], fid, depth + 1)
            return Shape(base.max_len if base is not None else None, True, base.via if base is not None else "")
        if isinstance(f, ast.Name) and f.id in ("set", "frozenset"):
            if not node.args:
                return Shape(0, True)
            base = self.shape_of(node.args[0], fid, depth + 1) if len(node.args) == 1 else None
            return Shape(base.max_len if base is not None else None, True, base.via if base is not None else "")
        if isinstance(f, ast.Name) and f.id in ("sorted", "list", "tuple", "reversed", "enumerate") and node.args:
            return self.shape_of(node.args[0], fid, depth + 1)
        caller = self.fn_ast(fid)
        name = f.id if isinstance(f, ast.Name) else (f.attr if isinstance(f, ast.Attribute) else "")
        if caller is None or not name:
            return None
        lo, hi = node.lineno + caller.offset, (node.end_lineno or node.lineno) + caller.offset
        dst = {e.dst for e in self.out.get(fid, []) if lo <= e.line <= hi
               and (t := self.u.functions.get(e.dst)) is not None and t.name == name}
        return self.return_shape(next(iter(dst)), depth + 1) if len(dst) == 1 else None

    def return_shape(self, fid: str, depth: int = 0) -> Shape | None:
        """The join of the `Shape` of every `return` of `fid` (None when one of them is not decided)."""
        if fid in self._returns:
            return self._returns[fid]
        info = self.fn_ast(fid)
        key = ("ret", fid)
        if info is None or key in self._busy_shape:
            return None
        self._busy_shape.add(key)
        try:
            rets = [n for n in _own_nodes(info.node) if isinstance(n, ast.Return)]
            shapes = [self.shape_of(n.value, fid, depth) if n.value is not None else None for n in rets]
            out = _join(shapes)
        finally:
            self._busy_shape.discard(key)
        self._returns[fid] = out
        return out

    def _name_shape(self, name: str, fid: str, depth: int) -> Shape | None:
        info = self.fn_ast(fid)
        if info is None or name in ("self", "cls"):
            return None
        appends: list[ast.Call] = []
        binds = _binds(info, name, appends)   # right-hand sides; None = a binding that is not a plain assignment
        if binds == [None] and not appends and name not in info.params:   # X3/4: `a, b = f(..)`
            return self._unpacked_shape(name, fid, depth)   # type: ignore[attr-defined]
        if name in info.params:
            return None if binds or appends else self.bind_shape(fid, name, depth)
        if appends and len(binds) == 1 and _empty_list(binds[0]):
            return self._appended_shape(info, fid, name, appends, depth)
        if appends or len(binds) != 1 or binds[0] is None:
            return None
        key = ("local", fid, name)
        if key in self._busy_shape:
            return None
        self._busy_shape.add(key)
        try:
            out = self.shape_of(binds[0], fid, depth + 1)
        finally:
            self._busy_shape.discard(key)
        fn = self.u.functions.get(fid)
        if out is not None and fn is not None:
            self.proof.setdefault((fid, name), f"{fn.path}:{binds[0].lineno + info.offset} ({out.text()})")
        return out

    def _appended_shape(self, info: _FnAst, fid: str, name: str, appends: list[ast.Call], depth: int) -> Shape | None:
        """X1: `x = []` whose only other bindings are `x.append(..)` calls, each in the body of exactly one `for` loop
        of this function: at most one element per iteration of each loop."""
        parents = _parents(info)
        total = 0
        for call in appends:
            loops: list[ast.AST] = []
            node: ast.AST = call
            while node is not info.node and node in parents:
                node = parents[node]
                if isinstance(node, (ast.For, ast.AsyncFor, ast.While)):
                    loops.append(node)
            if len(loops) != 1 or not isinstance(loops[0], (ast.For, ast.AsyncFor)) or call in ast.walk(loops[0].iter):
                return None
            base = self.shape_of(loops[0].iter, fid, depth + 1)
            if base is None or base.max_len is None:
                return None
            total += base.max_len
        out = Shape(total, total <= 1)
        fn = self.u.functions.get(fid)
        if fn is not None:
            self.proof.setdefault((fid, name), f"{fn.path}:{appends[0].lineno + info.offset} ({out.text()})")
        return out

    def bind_shape(self, fid: str, param: str, depth: int = 0) -> Shape | None:
        """The join of the `Shape` every call site on the walk gives `param` of `fid`."""
        key = (fid, param)
        if key in self._shapes:
            return self._shapes[key]
        info = self.fn_ast(fid)
        if info is None or param not in info.params or param in ("self", "cls") or fid in self.entry_fns                 or ("param", fid, param) in self._busy_shape or depth > 2 * MAX_PASS_DEPTH:
            return None
        self._busy_shape.add(("param", fid, param))
        try:
            found: list[Shape | None] = []
            sites: list[str] = []
            for e in self.into.get(fid, []):
                if self.dead_edge(e):
                    continue
                expr, site, dflt = self._arg_expr(e, info, param)
                found.append(self.shape_of(expr, None if dflt else e.src, depth + 1) if expr is not None else None)
                sites.append(site)
            out = _join(found)
        finally:
            self._busy_shape.discard(("param", fid, param))
        self._shapes[key] = out
        if out is not None and sites:
            self.proof.setdefault(key, f"{sites[0]} ({out.text()}{'; ' + out.via if out.via else ''})")
        return out

    def _len_range(self, node: ast.Call, env: "_Env") -> object:
        """`len(x)` / `len(set(x))` of a value with a proven `Shape`, else UNKNOWN."""
        inner = node.args[0]
        is_set = isinstance(inner, ast.Call) and isinstance(inner.func, ast.Name) and inner.func.id == "set"             and len(inner.args) == 1 and not inner.keywords
        container = inner.args[0] if is_set else inner   # type: ignore[union-attr]
        shape = self.shape_of(inner, env.fid)
        base = self.shape_of(container, env.fid)
        if shape is None or base is None:
            return UNKNOWN
        return _LenRange(shape.max_len, ast.dump(container), is_set, base.unique)

    def param_classes(self, fid: str) -> set[str] | None:
        """Classes the parameters of `fid` are annotated with; None when the function is not Python source."""
        info = self.fn_ast(fid)
        if info is None:
            return None
        a = info.node.args
        return {c for x in (*a.posonlyargs, *a.args, *a.kwonlyargs) if x.annotation is not None
                and (c := _ann_class(x.annotation))}

    def input_closure(self, names: set[str]) -> set[str]:
        """X2/9: the classes plus every repository class their fields are annotated with (nested request types) and
        every base class (a validator of a base applies to its subclasses)."""
        classes = _classes(self.u)
        out: set[str] = set()
        todo = list(names)
        while todo:
            n = todo.pop()
            if n in out:
                continue
            out.add(n)
            for _, c in classes.get(n, []):
                todo += [b for x in c.bases if (b := _tail(x))]
                for st in c.body:
                    if isinstance(st, ast.AnnAssign):
                        ann = st.annotation
                        for sub in ast.walk(ann):
                            if isinstance(sub, ast.Constant) and isinstance(sub.value, str):
                                todo += re.findall(r"[A-Za-z_]\w*", sub.value)
                        todo += [_tail(s) for s in ast.walk(ann) if isinstance(s, (ast.Name, ast.Attribute))]
        return {x for x in out if x}

    # ---- X1/B2: `hasattr(p, "m")` ----
    def _param_class(self, fid: str, p: str, depth: int = 0) -> str | None:
        """The class a parameter is annotated with (or every caller on the walk passes on a parameter of that class)."""
        info = self.fn_ast(fid)
        if info is None or p not in info.params or _binds(info, p, rebinds=True) or depth > MAX_PASS_DEPTH:
            return None
        arg = next((a for a in (*info.node.args.posonlyargs, *info.node.args.args, *info.node.args.kwonlyargs) if a.arg == p), None)
        if arg is not None and arg.annotation is not None:
            return _ann_class(arg.annotation)
        if fid in self.entry_fns:
            return None
        found: set[str | None] = set()
        for e in self.into.get(fid, []):
            if self.dead_edge(e):
                continue
            expr, _, dflt = self._arg_expr(e, info, p)
            found.add(self._param_class(e.src, expr.id, depth + 1) if isinstance(expr, ast.Name) and not dflt else None)
        return next(iter(found)) if len(found) == 1 and None not in found else None

    def _has_attr(self, fid: str, p: str, m: str) -> bool:
        """True when parameter `p` has the attribute `m`: its class (a repository class) declares it, or a function on
        the walk uses `<q>.m` on a parameter of the same class on its main path (not under a `hasattr`/`getattr`/
        `isinstance` test or a `try` that catches AttributeError). `Any`, `object`, unions and protocols never count."""
        cname = self._param_class(fid, p)
        if not cname or cname in ("Any", "object"):
            return False
        classes = _classes(self.u).get(cname, [])
        if len(classes) == 1 and not any(_tail(b) == "Protocol" for b in classes[0][1].bases) \
                and _declares(classes[0][1], m, _classes(self.u)):
            return True
        for gid in sorted({*self.into, *self.out, *self.entry_fns, fid}):
            info = self.fn_ast(gid)
            if info is None:
                continue
            names = {a.arg for a in (*info.node.args.posonlyargs, *info.node.args.args, *info.node.args.kwonlyargs)
                     if a.annotation is not None and _ann_class(a.annotation) == cname and not _binds(info, a.arg, rebinds=True)}
            parents = _parents(info)
            for n in ast.walk(info.node):
                if isinstance(n, ast.Attribute) and n.attr == m and isinstance(n.value, ast.Name) and n.value.id in names \
                        and _unconditional(n, parents, info.node):
                    return True
        return False

    # ---- three-valued condition ----
    def _val(self, node: ast.AST, env: "_Env") -> object:
        if isinstance(node, ast.Name):
            return env.get(node.id)
        v = _lit(node)
        if not isinstance(v, _Opaque):
            return v
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "hasattr" \
                and len(node.args) == 2 and isinstance(node.args[0], ast.Name) and isinstance(node.args[1], ast.Constant) \
                and isinstance(node.args[1].value, str):
            return True if self._has_attr(env.fid, node.args[0].id, node.args[1].value) else UNKNOWN
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and len(node.args) == 1 and not node.keywords:
            arg = self._val(node.args[0], env)
            if arg is UNKNOWN:
                return self._len_range(node, env) if node.func.id == "len" else UNKNOWN
            if node.func.id == "len" and hasattr(arg, "__len__"):
                return len(arg)
            if node.func.id == "set" and isinstance(arg, list):
                if len(arg) <= 1 or not any(isinstance(x, _Opaque) for x in arg):
                    return set(arg)
        return UNKNOWN

    def truth(self, node: ast.AST, env: "_Env") -> object:
        """True / False / UNKNOWN."""
        if isinstance(node, ast.BoolOp):
            vals = [self.truth(x, env) for x in node.values]
            stop = isinstance(node.op, ast.Or)   # `or` stops at a true operand, `and` at a false one
            if any(v is stop for v in vals):
                return stop
            return UNKNOWN if any(v is UNKNOWN for v in vals) else (not stop)
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Not):
            v = self.truth(node.operand, env)
            return UNKNOWN if v is UNKNOWN else (not v)
        if isinstance(node, ast.Compare):
            return self._compare(node, env)
        v = self._val(node, env)
        if v is UNKNOWN or isinstance(v, _LenRange):
            return UNKNOWN
        return True if isinstance(v, _Opaque) else bool(v)

    def _compare(self, node: ast.Compare, env: "_Env") -> object:
        if (fresh := self.fresh_compare(node, env.fid)) is not UNKNOWN:   # type: ignore[attr-defined]  # X3/1: a generated id is not stored
            return fresh
        left, out = self._val(node.left, env), []
        for op, right_node in zip(node.ops, node.comparators):
            right = self._val(right_node, env)
            res: object = UNKNOWN
            if left is not UNKNOWN and right is not UNKNOWN:
                if isinstance(left, _LenRange) or isinstance(right, _LenRange):
                    res = _range_cmp(op, left, right)
                elif isinstance(op, (ast.Is, ast.IsNot)):
                    same = left is right or (left == right and not isinstance(left, (_Opaque, list, set, dict)) and not isinstance(right, _Opaque))
                    res = same if isinstance(op, ast.Is) else not same
                elif not any(isinstance(x, _Opaque) or (isinstance(x, list) and any(isinstance(y, _Opaque) for y in x))
                             for x in (left, right)):
                    try:
                        res = {ast.Eq: lambda a, b: a == b, ast.NotEq: lambda a, b: a != b, ast.Lt: lambda a, b: a < b,
                               ast.LtE: lambda a, b: a <= b, ast.Gt: lambda a, b: a > b,
                               ast.GtE: lambda a, b: a >= b}[type(op)](left, right)
                    except (KeyError, TypeError):
                        res = UNKNOWN
            out.append(res)
            left = right
        if any(r is False for r in out):
            return False
        return UNKNOWN if any(r is UNKNOWN for r in out) else True

    def _cond_truth(self, fid: str, cond: str) -> object:
        info = self.fn_ast(fid)
        if info is None or not cond:
            return UNKNOWN
        try:
            tree = ast.parse(cond.strip(), mode="eval")
        except SyntaxError:
            return UNKNOWN
        return self.truth(tree.body, _Env(self, fid))

    # ---- verdicts ----
    def _branch_false(self, fid: str, path: str, line: int, with_own_line: bool) -> str:
        """The condition (text) of an enclosing `if`/`elif` header that is false for this walk, else ''."""
        fn = self.u.functions.get(fid)
        if fn is None or self.fn_ast(fid) is None:
            return ""
        lines = _lines(self.u.root, path)
        if not lines or not 1 <= line <= len(lines):
            return ""
        cur = _indent(lines[line - 1])
        first = line - 1 if with_own_line and _HEADER.match(lines[line - 1]) else line - 2
        if first == line - 1:
            cur += 1   # the header on the fact's own line counts as enclosing it
        for i in range(first, max(fn.start - 1, 0), -1):
            text = lines[i]
            if not text.strip() or _indent(text) >= cur:
                continue
            cur = _indent(text)
            cond = _condition(lines, i)
            if cond and self._cond_truth(fid, cond) is False:
                return cond
        return self._ast_dead(fid, line, with_own_line)

    def _ast_dead(self, fid: str, line: int, with_own_line: bool) -> str:
        """X1: what the header lines above cannot say. The statement at `line` sits in the `else` of an `if` whose test
        is true, or follows (in its own block or an enclosing one) an `if c:` whose body always leaves (return, raise,
        continue, break) while `c` is true: it cannot run. Returns the condition that decides it, else ''."""
        info = self.fn_ast(fid)
        if info is None:
            return ""
        rel = line - info.offset
        best: ast.stmt | None = None
        for n in _own_nodes(info.node):
            if isinstance(n, ast.stmt) and n.lineno <= rel <= (n.end_lineno or n.lineno) \
                    and (best is None or (n.end_lineno or n.lineno) - n.lineno <= (best.end_lineno or best.lineno) - best.lineno):
                best = n
        if best is None:
            return ""
        parents = _parents(info)
        child: ast.AST = best
        while child is not info.node and child in parents:
            parent = parents[child]
            if isinstance(parent, ast.If) and any(child is st for st in parent.orelse):
                if self.truth(parent.test, _Env(self, fid)) is True:
                    return f"not ({ast.unparse(parent.test)})"
            for fld in ("body", "orelse", "finalbody"):
                block = getattr(parent, fld, None)
                if isinstance(block, list) and any(child is st for st in block):
                    for sib in block[:next(i for i, st in enumerate(block) if st is child)]:
                        if isinstance(sib, ast.If) and not sib.orelse and sib.body \
                                and isinstance(sib.body[-1], (ast.Return, ast.Raise, ast.Continue, ast.Break)) \
                                and self.truth(sib.test, _Env(self, fid)) is True:
                            return f"not ({ast.unparse(sib.test)})"
            child = parent
        return ""

    def _covered_by_earlier_exit(self, f: Fact, cond: str) -> str:
        """X5/6: an earlier exit of the same function (an `if c: return/raise` before the guard, in its own block or an
        enclosing one) already handles the same condition, so this raise cannot fire. Same-name truthiness only: the
        exit's test and the guard's test are on the same variable or attribute (`x`, `not x`, `x is None`,
        `x is not None`); `V = A if c else None` makes a truthy `V` imply `c`. No other invariant is proved.
        ponytail: `x is None` is read as "x is falsy"; an empty value is the one place that reading is loose."""
        info = self.fn_ast(f.fn or "")
        if info is None:
            return ""
        try:
            late = _atoms(ast.parse(cond.strip(), mode="eval").body, "or")
        except SyntaxError:
            return ""
        if not late:
            return ""
        rel = f.start - info.offset
        best: ast.stmt | None = None
        for n in _own_nodes(info.node):
            if isinstance(n, ast.stmt) and n.lineno <= rel <= (n.end_lineno or n.lineno)                     and (best is None or (n.end_lineno or n.lineno) - n.lineno <= (best.end_lineno or best.lineno) - best.lineno):
                best = n
        if best is None:
            return ""
        known: set[tuple[str, bool]] = set()
        parents = _parents(info)
        child: ast.AST = best
        while child is not info.node and child in parents:
            parent = parents[child]
            for fld in ("body", "orelse", "finalbody"):
                block = getattr(parent, fld, None)
                if isinstance(block, list) and any(child is st for st in block):
                    for sib in block[:next(i for i, st in enumerate(block) if st is child)]:
                        if isinstance(sib, ast.If) and not sib.orelse and sib.body                                 and isinstance(sib.body[-1], (ast.Return, ast.Raise)):
                            known |= {(n, not t) for n, t in _atoms(sib.test, "or")}   # `if a or b: exit`: neither a nor b after it
            child = parent
        if not known:
            return ""
        for n in _own_nodes(info.node):   # `V = A if c else None`: a truthy V means c was truthy
            if isinstance(n, ast.Assign) and n.lineno < rel and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name)                     and isinstance(n.value, ast.IfExp) and isinstance(n.value.orelse, ast.Constant) and n.value.orelse.value is None                     and (tests := _atoms(n.value.test, "and")) and (n.targets[0].id, True) in known:
                known |= set(tests)
        if all((name, not truthy) in known for name, truthy in late):
            return f"{cond} (handled by an earlier exit on the same variable)"
        return ""

    def dead_edge(self, e: Edge) -> str:
        key = (e.src, e.dst, e.line)
        if key not in self._dead_edge:
            self._dead_edge[key] = ""   # guards a cycle through bind -> dead_edge -> bind
            fn = self.u.functions.get(e.src)
            self._dead_edge[key] = self._branch_false(e.src, fn.path, e.line, False) if fn else ""
        return self._dead_edge[key]

    def dead_fn(self, fid: str) -> bool:
        """A function every followed call into which is itself dead (it is not an entry handler)."""
        edges = self.into.get(fid, [])
        return fid not in self.entry_fns and bool(edges) and all(self.dead_edge(e) for e in edges)

    def dead_fact(self, f: Fact) -> str:
        """Why a fact cannot run for this walk (a short text), or ''."""
        if not f.fn or self.fn_ast(f.fn) is None:
            return ""
        if f.kind == "rule.guard":
            form, cond = guard_form(self.u.root, f.path, f.start, f.end)
            if form and (self._cond_truth(f.fn, cond) is (form == "hold")):
                return cond
            if form == "reject" and (covered := self._covered_by_earlier_exit(f, cond)):   # X5/6
                return covered
        return self._branch_false(f.fn, f.path, f.start, True) or self.fresh_gated(f)   # type: ignore[attr-defined]

    def why(self, fid: str, cond: str) -> str:
        """`<cond>` is false: p = value at path:line, ... (the parameters named in the condition)."""
        names = [n for n in re.findall(r"[A-Za-z_]\w*", cond) if (fid, n) in self.proof]
        return f"`{cond}` cannot hold: " + ", ".join(f"{n} = {self.proof[(fid, n)]}" for n in dict.fromkeys(names)) if names else cond


class _Env:
    def __init__(self, reach: Reach, fid: str):
        self.reach, self.fid = reach, fid

    def get(self, name: str) -> object:
        return self.reach.bind(self.fid, name)


# ---- X1: checks on stored data ----
_LOADERS = frozenset({"get", "scalar", "scalars", "execute", "scalar_one", "scalar_one_or_none", "one", "one_or_none", "first",
                      "all", "fetchone", "fetchall", "fetchval", "fetch", "refresh", "mappings", "unique"})
_STORAGE = re.compile(r"session|(?:^|_)db$|^db|conn|cursor|uow|(?:^|_)tx$|repo", re.I)
_CLOCKS = frozenset({"now", "utcnow", "today", "time", "monotonic", "perf_counter", "random", "randint", "choice", "uuid1",
                     "uuid3", "uuid4", "uuid5", "uuid7", "token_hex", "token_urlsafe", "urandom", "sample", "shuffle",
                     "getrandbits", "randrange", "uniform", "default_factory"})
_PURE = frozenset({"len", "set", "frozenset", "list", "tuple", "dict", "sorted", "reversed", "str", "int", "float", "bool", "min",
                   "max", "sum", "any", "all", "abs", "round", "enumerate", "zip", "range", "isinstance", "next", "iter"})
_CLOCK_CALL = re.compile(r"\b(?:now|utcnow|today|time|monotonic|uuid\d?|random\w*|randint|choice|token_\w+|urandom)\s*\(")
MAX_STORED_DEPTH = 48   # the chain of values (call, return, loop, argument) is long; busy keys stop cycles
_NO, _CONST, _STORED, _ROW = 0, 1, 2, 3   # what a value is derived from: nothing known, constants, stored attributes, a loaded row


def _db_load(node: ast.AST) -> bool:
    """`await session.scalar(..)`, `(await session.execute(..)).scalars().all()`: a value read from storage."""
    if isinstance(node, ast.Await):
        node = node.value
    if not isinstance(node, ast.Call) or not isinstance(node.func, ast.Attribute):
        return False
    recv = node.func.value
    if isinstance(recv, ast.Await):
        recv = recv.value
    if node.func.attr in _LOADERS:
        root = recv
        while isinstance(root, (ast.Attribute, ast.Call, ast.Await)):
            root = root.func if isinstance(root, ast.Call) else root.value
        if isinstance(root, ast.Name) and _STORAGE.search(root.id):
            return True
    return _db_load(recv)


def _combine(parts: list[int]) -> int:
    """A value computed from operands: known only when every operand is a constant or a stored attribute."""
    return _NO if any(p in (_NO, _ROW) for p in parts) else max(parts, default=_CONST)


def _bound(t: ast.AST) -> set[str]:
    """The names a target binds (`a`, `a, b`), not those it merely reads (`a[0]`, `a.b`)."""
    if isinstance(t, ast.Name):
        return {t.id}
    if isinstance(t, (ast.Tuple, ast.List)):
        return {x for e in t.elts for x in _bound(e)}
    return _bound(t.value) if isinstance(t, ast.Starred) else set()


def _paired(n: ast.Assign, name: str) -> ast.AST:
    """The element of a tuple value that a tuple target binds to `name` (the whole value otherwise)."""
    for t in n.targets:
        if isinstance(t, ast.Tuple) and isinstance(n.value, ast.Tuple) and len(t.elts) == len(n.value.elts)                 and not any(isinstance(x, ast.Starred) for x in (*t.elts, *n.value.elts)):
            for tgt, val in zip(t.elts, n.value.elts):
                if isinstance(tgt, ast.Name) and tgt.id == name:
                    return val
    return n.value


def _stored_name(self: "Reach", name: str, fid: str, depth: int, env: frozenset[str]) -> int:
    if name in env:
        return _STORED
    info = self.fn_ast(fid)
    key = ("stored", fid, name)
    if info is None or key in self._busy_shape or depth > MAX_STORED_DEPTH:
        return _NO
    if name in info.params and not _binds(info, name):
        if fid in self.entry_fns or not self.into.get(fid):
            return _NO   # a request value
        self._busy_shape.add(key)
        try:
            found = []
            for e in self.into.get(fid, []):
                if self.dead_edge(e):
                    continue
                expr, _, dflt = self._arg_expr(e, info, name)
                found.append(_CONST if dflt else (self._stored(expr, e.src, depth + 1, frozenset()) if expr is not None else _NO))
            return _NO if not found or any(p == _NO for p in found) else max(found)
        finally:
            self._busy_shape.discard(key)
    sources: list[ast.AST | None] = []
    for n in _own_nodes(info.node):
        if isinstance(n, ast.Assign) and any(name in {x.id for x in ast.walk(t) if isinstance(x, ast.Name)} for t in n.targets):
            sources.append(_paired(n, name))   # X2/11: `a, b = x, y` binds each name to its own element
        elif isinstance(n, ast.AnnAssign) and isinstance(n.target, ast.Name) and n.target.id == name:
            sources.append(n.value)
        elif isinstance(n, ast.AugAssign) and isinstance(n.target, ast.Name) and n.target.id == name:
            sources.append(n.value)
        elif isinstance(n, ast.NamedExpr) and n.target.id == name:
            sources.append(n.value)
        elif isinstance(n, (ast.For, ast.AsyncFor)) and name in {x.id for x in ast.walk(n.target) if isinstance(x, ast.Name)}:
            sources.append(n.iter)
        elif isinstance(n, (ast.With, ast.AsyncWith, ast.ExceptHandler)) and (
                isinstance(n, ast.ExceptHandler) and n.name == name
                or isinstance(n, (ast.With, ast.AsyncWith)) and any(i.optional_vars is not None and name in {
                    x.id for x in ast.walk(i.optional_vars) if isinstance(x, ast.Name)} for i in n.items)):
            return _NO
        elif isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and isinstance(n.func.value, ast.Name) \
                and n.func.value.id == name and n.func.attr in ("append", "add", "extend", "update", "insert", "setdefault"):
            sources.extend(n.args)
        elif isinstance(n, ast.Subscript) and isinstance(n.ctx, ast.Store) and isinstance(n.value, ast.Name) and n.value.id == name:
            sources.append(None)   # an item assignment: its value is not tracked
    if not sources:
        return _CONST if name.isupper() else _NO
    if any(x is None for x in sources):
        return _NO
    again = [x for x in sources if _restricts(x, name)]   # X2/11: `rows = rows[:n]`, `rows = list(rows)`
    sources = [x for x in sources if x not in again]
    self._busy_shape.add(key)
    try:
        parts = []
        for src in sources:
            is_loop = any(isinstance(n, (ast.For, ast.AsyncFor)) and n.iter is src for n in _own_nodes(info.node))
            v = self._stored(src, fid, depth + 1, env)
            parts.append(v if not is_loop or v != _STORED else _STORED)
        if again and parts and all(p == _ROW for p in parts):
            return _ROW   # the same rows, fewer of them: still a collection of loaded rows
        if again:
            return _NO
        return _NO if any(p == _NO for p in parts) else (_ROW if _ROW in parts else max(parts))
    finally:
        self._busy_shape.discard(key)


def _restricts(x: ast.AST, name: str) -> bool:
    """`name[a:b]`, `list(name)`, `sorted(name)`: a value that only narrows or repackages `name` itself."""
    if isinstance(x, ast.Subscript):
        return isinstance(x.slice, ast.Slice) and isinstance(x.value, ast.Name) and x.value.id == name
    return isinstance(x, ast.Call) and _tail(x.func) in ("list", "tuple", "set", "sorted", "reversed") and len(x.args) == 1         and isinstance(x.args[0], ast.Name) and x.args[0].id == name


def _stored_value(self: "Reach", node: ast.AST | None, fid: str, depth: int = 0, env: frozenset[str] = frozenset()) -> int:
    if depth > MAX_STORED_DEPTH:
        return _NO
    if node is None or isinstance(node, ast.Constant):
        return _CONST
    if isinstance(node, ast.Await):
        return self._stored(node.value, fid, depth, env)
    if isinstance(node, (ast.List, ast.Tuple, ast.Set, ast.JoinedStr, ast.FormattedValue)):
        kids = node.elts if hasattr(node, "elts") else node.values if isinstance(node, ast.JoinedStr) else [node.value]
        return _combine([self._stored(k, fid, depth + 1, env) for k in kids])
    if isinstance(node, ast.Dict):
        return _NO if any(k is None for k in node.keys) else _combine([self._stored(k, fid, depth + 1, env) for k in (*node.keys, *node.values)])
    if isinstance(node, ast.Name):
        if node.id in env:
            return _STORED
        if node.id[:1].isupper() and not self.fn_ast(fid) is None and node.id not in self.fn_ast(fid).params \
                and not _binds(self.fn_ast(fid), node.id):
            return _CONST   # a constant or a class
        return _stored_name(self, node.id, fid, depth, env)
    if isinstance(node, ast.Attribute):
        base = self._stored(node.value, fid, depth + 1, env)
        return _STORED if base in (_STORED, _ROW) else (_CONST if base == _CONST else _NO)
    if isinstance(node, ast.Subscript):
        base = self._stored(node.value, fid, depth + 1, env)
        if isinstance(node.slice, ast.Slice) and base == _ROW:
            return _ROW   # X2/11: part of a list of loaded rows is still a list of rows (its size is not stored)
        sl = self._stored(node.slice, fid, depth + 1, env)
        return _STORED if base in (_STORED, _ROW) and sl in (_CONST, _STORED) else _NO
    if isinstance(node, (ast.BoolOp, ast.BinOp, ast.UnaryOp, ast.Compare, ast.IfExp, ast.Starred)):
        return _combine([self._stored(k, fid, depth + 1, env) for k in ast.iter_child_nodes(node)
                         if not isinstance(k, (ast.operator, ast.boolop, ast.unaryop, ast.cmpop, ast.expr_context))])
    if isinstance(node, (ast.ListComp, ast.SetComp, ast.GeneratorExp, ast.DictComp)):
        inner = env
        for g in node.generators:
            if self._stored(g.iter, fid, depth + 1, inner) not in (_STORED, _ROW):
                return _NO
            inner = inner | {x.id for x in ast.walk(g.target) if isinstance(x, ast.Name)}
            if any(self._stored(c, fid, depth + 1, inner) == _NO for c in g.ifs):
                return _NO
        elts = [node.key, node.value] if isinstance(node, ast.DictComp) else [node.elt]
        return _combine([self._stored(k, fid, depth + 1, inner) for k in elts])
    if isinstance(node, ast.Call):
        return _stored_call(self, node, fid, depth, env)
    return _NO


def _stored_call(self: "Reach", node: ast.Call, fid: str, depth: int, env: frozenset[str]) -> int:
    name = _tail(node.func)
    if name in _CLOCKS:
        return _NO
    if _db_load(node):
        return _ROW   # the row itself: that it exists depends on the key the request gave
    args = [*node.args, *(k.value for k in node.keywords)]
    if isinstance(node.func, ast.Attribute) and isinstance(node.func.value, ast.Name) and node.func.value.id in _PURE:
        return _combine([self._stored(a, fid, depth + 1, env) for a in args])   # `dict.fromkeys(..)`
    if isinstance(node.func, ast.Attribute):
        base = self._stored(node.func.value, fid, depth + 1, env)
        if base in (_STORED, _ROW):
            return _combine([self._stored(a, fid, depth + 1, env) for a in args]) and _STORED
        return _NO
    if name in ("list", "tuple", "set", "sorted", "reversed", "iter") and len(args) == 1 and self._stored(args[0], fid, depth + 1, env) == _ROW:
        return _ROW   # X2/11: the same rows in another container
    if name in _PURE or name in ("deepcopy", "copy") or name[:1].isupper():
        return _combine([self._stored(a, fid, depth + 1, env) for a in args])
    caller = self.fn_ast(fid)
    if caller is None:
        return _NO
    lo, hi = node.lineno + caller.offset, (node.end_lineno or node.lineno) + caller.offset
    dst = {e.dst for e in self.out.get(fid, []) if lo <= e.line <= hi and (t := self.u.functions.get(e.dst)) is not None and t.name == name}
    return _stored_return(self, next(iter(dst)), depth + 1) if len(dst) == 1 else _NO


def _stored_return(self: "Reach", fid: str, depth: int) -> int:
    info = self.fn_ast(fid)
    fn = self.u.functions.get(fid)
    key = ("sret", fid)
    if info is None or fn is None or key in self._busy_shape:
        return _NO
    if _CLOCK_CALL.search("\n".join(_lines(self.u.root, fn.path)[fn.start - 1:fn.end])):
        return _NO
    self._busy_shape.add(key)
    try:
        rets = [n.value for n in _own_nodes(info.node) if isinstance(n, ast.Return)]
        parts = [self._stored(v, fid, depth + 1, frozenset()) if v is not None else _CONST for v in rets]
    finally:
        self._busy_shape.discard(key)
    return _NO if not parts or any(p == _NO for p in parts) else (_ROW if _ROW in parts else max(parts))


Reach._stored = _stored_value   # type: ignore[attr-defined]


def _stored_only(self: "Reach", f: Fact) -> str:
    """X1: why a guard is a consistency check on stored data, or ''. Every value its condition tests derives only
    from attributes (or items) of rows loaded from storage on this walk, or from constants: no request value, no
    clock or random source, and not the existence of a row (that depends on the key the request gave)."""
    if f.kind != "rule.guard" or not f.fn or self.fn_ast(f.fn) is None:
        return ""
    _, cond = guard_form(self.u.root, f.path, f.start, f.end)
    if not cond:
        return ""
    try:
        tree = ast.parse(cond.strip(), mode="eval")
    except SyntaxError:
        return ""
    got = self._stored(tree.body, f.fn, 0, frozenset())   # type: ignore[attr-defined]
    return f"`{cond}` tests only data read from storage" if got == _STORED else ""


Reach.stored_only = _stored_only   # type: ignore[attr-defined]


# ---- X1/A3: a later "not found" guard that the status guard before it normally pre-empts ----
def _origin(self: "Reach", expr: ast.AST, fid: str, depth: int = 0) -> tuple[str, ast.AST] | None:
    """(function, expression) a value comes from: a parameter goes to the argument every caller gives it, a field of a
    model built locally goes to the keyword it was given; a local bound to a call stops there. None when callers differ."""
    info = self.fn_ast(fid)
    if info is None or depth > 3 * MAX_PASS_DEPTH:
        return None
    if isinstance(expr, ast.Await):
        expr = expr.value
    if isinstance(expr, ast.Name):
        binds = _binds(info, expr.id)
        if expr.id in info.params and not binds:
            if fid in self.entry_fns or not self.into.get(fid):
                return fid, expr
            found = []
            for e in self.into.get(fid, []):
                if self.dead_edge(e):
                    continue
                arg, _, dflt = self._arg_expr(e, info, expr.id)
                found.append(None if arg is None or dflt else self._origin(arg, e.src, depth + 1))   # type: ignore[attr-defined]
            keys = {(o[0], ast.dump(o[1])) for o in found if o is not None}
            return next(o for o in found if o is not None) if len(keys) == 1 and None not in found else None
        if len(binds) == 1 and isinstance(binds[0], ast.Call) and _tail(binds[0].func)[:1].isupper():
            return fid, binds[0]   # a model built here: its keywords are the fields
        return fid, expr
    if isinstance(expr, ast.Attribute):
        base = self._origin(expr.value, fid, depth + 1)   # type: ignore[attr-defined]
        if base is None:
            return None
        if isinstance(base[1], ast.Call):
            kw = next((k.value for k in base[1].keywords if k.arg == expr.attr), None)
            return self._origin(kw, base[0], depth + 1) if kw is not None else None   # type: ignore[attr-defined]
        return base[0], ast.Attribute(value=base[1], attr=expr.attr, ctx=ast.Load())
    return fid, expr


def _preempted(self: "Reach", early: Fact, late: Fact) -> bool:
    """`early` rejects `<row>.f != 'v'` (or `not in {..}`) and `late` rejects `x is None` for a row selected with
    `Model.f == 'v'` and `Model.id == <param>` where `<param>` is `<row>.id`: the row `late` looks for is the one `early`
    already loaded, so `late` normally never fires after `early` has not. Matching is on field, literal and row id."""
    if not early.fn or not late.fn or early.fn == late.fn and early.start >= late.start:
        return False
    try:
        e_cond = ast.parse(guard_form(self.u.root, early.path, early.start, early.end)[1].strip(), mode="eval").body
        l_cond = ast.parse(guard_form(self.u.root, late.path, late.start, late.end)[1].strip(), mode="eval").body
    except SyntaxError:
        return False
    if not (isinstance(e_cond, ast.Compare) and len(e_cond.ops) == 1 and isinstance(e_cond.left, ast.Attribute)
            and isinstance(e_cond.left.value, ast.Name)):
        return False
    comp = e_cond.comparators[0]
    if isinstance(e_cond.ops[0], ast.NotEq) and isinstance(comp, ast.Constant):
        values = {comp.value}
    elif isinstance(e_cond.ops[0], ast.NotIn) and isinstance(comp, (ast.Set, ast.Tuple, ast.List)) \
            and all(isinstance(x, ast.Constant) for x in comp.elts):
        values = {x.value for x in comp.elts}   # type: ignore[attr-defined]
    else:
        return False
    if not (isinstance(l_cond, ast.Compare) and len(l_cond.ops) == 1 and isinstance(l_cond.ops[0], ast.Is)
            and isinstance(l_cond.left, ast.Name) and isinstance(l_cond.comparators[0], ast.Constant)
            and l_cond.comparators[0].value is None):
        return False
    info = self.fn_ast(late.fn)
    binds = _binds(info, l_cond.left.id) if info is not None else []
    if len(binds) != 1 or binds[0] is None:
        return False
    eqs = [(c.left.attr, c.comparators[0]) for c in ast.walk(binds[0]) if isinstance(c, ast.Compare) and len(c.ops) == 1
           and isinstance(c.ops[0], ast.Eq) and isinstance(c.left, ast.Attribute) and isinstance(c.left.value, ast.Name)]
    same_state = any(a == e_cond.left.attr and isinstance(v, ast.Constant) and v.value in values for a, v in eqs)
    by_id = next((v for a, v in eqs if a == "id" and isinstance(v, ast.Name)), None)
    if not same_state or by_id is None:
        return False
    row = self._origin(e_cond.left.value, early.fn)   # type: ignore[attr-defined]
    got = self._origin(by_id, late.fn)   # type: ignore[attr-defined]
    return bool(row and got and row[0] == got[0] and isinstance(row[1], ast.Name) and isinstance(got[1], ast.Attribute)
                and got[1].attr == "id" and isinstance(got[1].value, ast.Name) and got[1].value.id == row[1].id)


Reach._origin = _origin   # type: ignore[attr-defined]
Reach.preempted = _preempted   # type: ignore[attr-defined]


# ---- X1/D-29: an action that only runs on the failure path of its callers ----
def _in_handler(self: "Reach", e: Edge) -> bool:
    """The call `e` sits in an `except` body or a `finally` of its caller whose `try` body holds a raise or a followed call:
    code that uses exceptions for control flow (`except StopIteration`) has no such try body and is not a failure path."""
    return self._handler_try(e) is not None   # type: ignore[attr-defined]


def _handler_try(self: "Reach", e: Edge) -> ast.Try | None:
    """The `try` whose handler holds the call `e` (see `_in_handler`), else None."""
    info = self.fn_ast(e.src)
    node = self.call_node(e)
    if info is None or node is None:
        return None
    parents = _parents(info)
    followed = {x.line - info.offset for x in self.out.get(e.src, [])}
    child: ast.AST = node
    while child in parents and child is not info.node:
        parent = parents[child]
        if isinstance(parent, ast.Try):
            in_handler = any(child is h for h in parent.handlers) or any(child is st for st in parent.finalbody)
            if in_handler and any(isinstance(n, ast.Raise) or isinstance(n, ast.Call) and n.lineno in followed
                                  for st in parent.body for n in ast.walk(st)):
                return parent
        child = parent
    return None


def _failure_edge(self: "Reach", e: Edge, depth: int = 0) -> bool:
    if self._in_handler(e):   # type: ignore[attr-defined]
        return True
    if depth > MAX_PASS_DEPTH or e.src in self.entry_fns:
        return False
    up = [x for x in self.into.get(e.src, []) if not self.dead_edge(x)]
    return bool(up) and all(self._failure_edge(x, depth + 1) for x in up)   # type: ignore[attr-defined]


def _failure_path(self: "Reach", f: Fact) -> str:
    """Why `f` is part of the failure path, else ''. With several live calls into its function, each is judged with the
    parameters it binds (a call that passes `success=True` cannot reach code after `if success: return`); the fact is a
    main-flow action when some call that can run it is not inside a handler of its caller."""
    if not f.fn or f.fn in self.entry_fns or self.fn_ast(f.fn) is None:
        return ""
    edges = [e for e in self.into.get(f.fn, []) if not self.dead_edge(e)]
    if not edges:
        return ""
    live = []
    for e in edges:
        if len(edges) > 1 and Reach(self.u, self.entry_fns, [x for x in self._edges if x.dst != f.fn or x is e]).dead_fact(f):
            continue
        live.append(e)
    if not live or not all(self._failure_edge(e) for e in live):   # type: ignore[attr-defined]
        return ""
    site = live[0]
    return f"it only runs after a failure: its caller reaches it from an `except` handler at {self.u.functions[site.src].path}:{site.line}"


def _failure_site(self: "Reach", f: Fact) -> tuple[str, ast.Try, int | None] | None:
    """X2/12: (function that owns the `try`, the `try`, status) of the handler that runs the failure-path fact `f`;
    status is N when the call sits under `if <exc>.status_code == N` in that handler (only rejections with it count)."""
    edges = [e for e in self.into.get(f.fn or "", []) if not self.dead_edge(e)]
    found = {(e.src, id(t)): (e, t) for e in edges if (t := self._handler_try(e)) is not None}   # type: ignore[attr-defined]
    if len(found) != 1:
        return None
    e, tr = next(iter(found.values()))
    info, node = self.fn_ast(e.src), self.call_node(e)
    parents, status = _parents(info), None
    child = node
    while child in parents and not isinstance(child, ast.ExceptHandler):
        parent = parents[child]
        if isinstance(parent, ast.If) and any(child is st for st in parent.body) and isinstance(parent.test, ast.Compare)                 and len(parent.test.ops) == 1 and isinstance(parent.test.ops[0], ast.Eq)                 and isinstance(parent.test.left, ast.Attribute) and parent.test.left.attr in ("status_code", "status")                 and isinstance(parent.test.comparators[0], ast.Constant) and isinstance(parent.test.comparators[0].value, int):
            status = parent.test.comparators[0].value
        child = parent
    return e.src, tr, status


def _serves(self: "Reach", g: Fact, owner: str, tr: ast.Try, *_: object) -> bool:
    """X2/12: the guard `g` raises inside the body of `tr` (in `owner`, or in a function that body calls)."""
    info = self.fn_ast(owner)
    if info is None or not g.fn:
        return False
    body = {id(n) for st in tr.body for n in ast.walk(st)}
    if g.fn == owner:
        return any(st.lineno <= g.start - info.offset <= (st.end_lineno or st.lineno) for st in tr.body)
    seen, todo = set(), [g.fn]
    while todo:
        fid = todo.pop()
        if fid in seen or len(seen) > 200:
            continue
        seen.add(fid)
        for e in self.into.get(fid, []):
            if self.dead_edge(e):
                continue
            if e.src == owner:
                node = self.call_node(e)
                if node is not None and id(node) in body:
                    return True
            else:
                todo.append(e.src)
    return False


Reach._handler_try = _handler_try   # type: ignore[attr-defined]
Reach.failure_site = _failure_site   # type: ignore[attr-defined]
Reach.serves = _serves   # type: ignore[attr-defined]
Reach._in_handler = _in_handler   # type: ignore[attr-defined]
Reach._failure_edge = _failure_edge   # type: ignore[attr-defined]
Reach.failure_path = _failure_path   # type: ignore[attr-defined]


from api.services.wiki.understanding import fresh as _fresh_module  # noqa: E402,F401  (attaches the X3/1 methods)
from api.services.wiki.understanding import provenance as _provenance_module  # noqa: E402,F401  (attaches the X3/4 methods)
