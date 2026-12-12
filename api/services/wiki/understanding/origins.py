"""G: the from-states of a state assignment, decided by dominance in the same function (stdlib `ast`).

`<o>.<f> = "to"` runs only when the tests that dominate it hold: it sits in the branch of `if T` (`else` of `T` is not T),
or it follows `if T: return/raise/continue/break` (so not T). `T` forms on `<o>.<f>`: `== lit`, `!= lit`, `in {..}`,
`not in {..}`, joined by `and`/`or`/`not`; any other operand is ignored (it constrains nothing we can name). A test is
dropped when `<o>`/`<o>.<f>` is written or a `commit/refresh/get/...` call lies between the test and the assignment (the row
may have changed). With no constraining test: when `<o>` is a parameter, the same rule applied at every call site of the
walk that passes a plain name (union over callers; a caller without a test: no origin). Else no origin (None).

ponytail: the field's own enumeration is the universe for `!=` / `not in`; without one only `==` / `in` give a set."""
import ast
import re

from api.services.wiki.understanding.model import Fact
from api.services.wiki.understanding.textutil import ident_words
from api.services.wiki.understanding.reach import Reach, _FnAst, _own_nodes, _parents

_EXITS = (ast.Return, ast.Raise, ast.Continue, ast.Break)
_REFRESH = {"commit", "refresh", "get", "rollback", "expire", "flush", "execute", "scalar", "scalars"}
Cons = tuple[str, frozenset] | None   # ("in", S): the field is one of S; ("out", S): none of S; None: unconstrained


def _and(a: Cons, b: Cons) -> Cons:
    if a is None or b is None:
        return a or b
    if a[0] == "in" and b[0] == "in":
        return ("in", a[1] & b[1])
    if a[0] == "out" and b[0] == "out":
        return ("out", a[1] | b[1])
    keep, drop = (a, b) if a[0] == "in" else (b, a)
    return ("in", keep[1] - drop[1])


def _neg(a: Cons) -> Cons:
    return None if a is None else (("out" if a[0] == "in" else "in"), a[1])


def _or(a: Cons, b: Cons) -> Cons:
    if a is None or b is None:
        return None
    return _neg(_and(_neg(a), _neg(b)))


def _lits(node: ast.AST) -> frozenset | None:
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return frozenset({node.value})
    if isinstance(node, (ast.Set, ast.List, ast.Tuple)) and node.elts \
            and all(isinstance(e, ast.Constant) and isinstance(e.value, str) for e in node.elts):
        return frozenset(e.value for e in node.elts)   # type: ignore[attr-defined]
    return None


def _is_field(node: ast.AST, obj: str, field: str) -> bool:
    return isinstance(node, ast.Attribute) and node.attr == field and isinstance(node.value, ast.Name) and node.value.id == obj


def constraint(test: ast.AST, obj: str, field: str, truth: bool = True) -> Cons:
    """What `obj.field` is when the test is `truth` (an operand that says nothing about the field is unconstrained)."""
    if isinstance(test, ast.UnaryOp) and isinstance(test.op, ast.Not):
        return constraint(test.operand, obj, field, not truth)
    if isinstance(test, ast.BoolOp):
        parts = [constraint(v, obj, field, truth) for v in test.values]
        conj = isinstance(test.op, ast.And) == truth   # and-true and or-false join with "and"
        out = parts[0]
        for p in parts[1:]:
            out = _and(out, p) if conj else _or(out, p)
        return out
    if isinstance(test, ast.Compare) and len(test.ops) == 1 and _is_field(test.left, obj, field):
        vals = _lits(test.comparators[0])
        op = type(test.ops[0])
        if vals is None:
            return None
        if op in (ast.Eq, ast.In):
            return ("in", vals) if truth else ("out", vals)
        if op in (ast.NotEq, ast.NotIn):
            return ("out", vals) if truth else ("in", vals)
    return None


def _exits(body: list[ast.stmt]) -> bool:
    return bool(body) and isinstance(body[-1], _EXITS)


def _changed_between(info: _FnAst, lo: int, hi: int, obj: str, field: str, own: ast.AST) -> bool:
    for n in _own_nodes(info.node):
        ln = getattr(n, "lineno", None)
        if ln is None or not lo < ln < hi or n is own:
            continue
        if isinstance(n, (ast.Assign, ast.AugAssign, ast.AnnAssign)):
            targets = n.targets if isinstance(n, ast.Assign) else [n.target]
            if any((isinstance(t, ast.Name) and t.id == obj) or _is_field(t, obj, field) for t in targets):
                return True
        elif isinstance(n, ast.Call):
            f = n.func
            if (f.attr if isinstance(f, ast.Attribute) else getattr(f, "id", "")) in _REFRESH:
                return True
    return False


def dominating(info: _FnAst, node: ast.AST, obj: str, field: str) -> Cons:
    """The conjunction of the dominating tests of `node` that say something about `obj.field`."""
    parents = _parents(info)
    stmt = node
    while stmt in parents and not isinstance(stmt, ast.stmt):
        stmt = parents[stmt]
    at = getattr(stmt, "lineno", 0)
    out: Cons = None

    def take(test: ast.AST, c: Cons) -> None:
        nonlocal out
        if c is not None and not _changed_between(info, test.end_lineno or test.lineno, at, obj, field, node):   # type: ignore[attr-defined]
            out = _and(out, c)

    cur: ast.AST = stmt
    while cur in parents and cur is not info.node:
        par = parents[cur]
        if isinstance(par, ast.If):
            if cur in par.body:
                take(par.test, constraint(par.test, obj, field, True))
            elif cur in par.orelse:
                take(par.test, constraint(par.test, obj, field, False))
        for lst in (getattr(par, a, None) for a in ("body", "orelse", "finalbody")):
            if isinstance(lst, list) and cur in lst:
                for sib in lst[:lst.index(cur)]:
                    if isinstance(sib, ast.If) and _exits(sib.body) and not sib.orelse:
                        take(sib.test, constraint(sib.test, obj, field, False))
        cur = par
    return out


def _assign_at(info: _FnAst, line: int, field: str) -> tuple[ast.AST, str] | None:
    for n in _own_nodes(info.node):
        if isinstance(n, (ast.Assign, ast.AnnAssign)) and n.lineno + info.offset <= line <= (n.end_lineno or n.lineno) + info.offset:
            for t in (n.targets if isinstance(n, ast.Assign) else [n.target]):
                if isinstance(t, ast.Attribute) and t.attr == field and isinstance(t.value, ast.Name):
                    return n, t.value.id
    return None


def _resolve(c: Cons, universe: list[str]) -> list[str] | None:
    if c is None:
        return None
    if c[0] == "in":
        return [s for s in sorted(c[1])] if not universe else [s for s in universe if s in c[1]] or sorted(c[1])
    return [s for s in universe if s not in c[1]] if universe else None


def _owner(reach: Reach, f: Fact) -> str | None:
    if f.fn and f.fn in reach.u.functions:
        return f.fn
    hit = [fn for fn in reach.u.functions.values() if fn.path == f.path and fn.start <= f.start <= fn.end]
    return min(hit, key=lambda fn: fn.end - fn.start).id if hit else None


def _arg_name(call: ast.Call, callee: _FnAst, param: str) -> str | None:
    for kw in call.keywords:
        if kw.arg == param:
            return kw.value.id if isinstance(kw.value, ast.Name) else None
    k = callee.positional.index(param) if param in callee.positional else -1
    if callee.positional[:1] in (["self"], ["cls"]) and isinstance(call.func, ast.Attribute):
        k -= 1
    return call.args[k].id if 0 <= k < len(call.args) and isinstance(call.args[k], ast.Name) else None


def transition_from(reach: Reach, f: Fact, universe: list[str]) -> list[str]:
    """The states the assignment of fact `f` can start from; [] when the code does not say."""
    fid = _owner(reach, f)
    info = reach.fn_ast(fid) if fid else None
    field, to = str(f.attrs.get("field", "")), str(f.attrs.get("to", ""))
    hit = _assign_at(info, f.start, field) if info else None
    if info is None or hit is None or fid is None:
        return []
    node, obj = hit
    cons = dominating(info, node, obj, field)
    if cons is None and obj in info.params and obj not in ("self", "cls") and fid not in reach.entry_fns:
        callers = [e for e in reach.into.get(fid, []) if not reach.dead_edge(e)]
        acc: list[Cons] = []
        for e in callers:
            call, caller = reach.call_node(e), reach.fn_ast(e.src)
            name = _arg_name(call, info, obj) if call is not None else None
            c = dominating(caller, call, name, field) if caller is not None and name else None
            acc.append(c)
        if acc and all(c is not None for c in acc):
            cons = acc[0]
            for c in acc[1:]:
                cons = _or(cons, c)
    states = _resolve(cons, universe)
    return [s for s in (states or []) if s != to]


# ---- X6/4: where the value of a guard operand comes from ----

_BUILTINS = frozenset({"None", "True", "False", "self", "cls", "len", "set", "sorted", "list", "dict", "tuple", "any", "all", "str", "int",
                       "float", "bool", "getattr", "isinstance", "sum", "min", "max", "abs", "range", "frozenset", "type"})
_DB_ROOTS = frozenset({"session", "db", "conn", "connection", "cursor", "tx", "repo", "store", "uow"})
_DB_CALL = re.compile(r"(?i)^_?(?:get|load|read|fetch|find|query|select|lookup|lock|scalar|scalars|first|one|count|exists)(?:_|$|[A-Z])|(?:locator|lookup)$")
_REQUEST_NAMES = frozenset({"payload", "body", "request", "req", "data", "params", "query", "form", "patch"})
_REQUEST_TYPES = re.compile(r"(?:Create|Update|Patch|Request|Payload|Body|Input|In|Params|Query|Filter)$")
Origin = tuple[str, bool]   # ("payload" | "db" | "other", read under a row lock)
OTHER: Origin = ("other", False)


def _root(e: ast.AST) -> str | None:
    while isinstance(e, (ast.Attribute, ast.Subscript)):
        e = e.value
    return e.id if isinstance(e, ast.Name) else None


def _join_origins(found: list[Origin]) -> Origin:
    tags = {t for t, _ in found}
    return (found[0][0], any(lk for _, lk in found)) if found and len(tags) == 1 else OTHER


def _call_origin(call: ast.Call) -> Origin:
    f = call.func
    name = f.attr if isinstance(f, ast.Attribute) else (f.id if isinstance(f, ast.Name) else "")
    args = [_root(a) for a in (*call.args, *(k.value for k in call.keywords))]
    if _root(f) in _DB_ROOTS or _DB_CALL.search(name) or any(a in _DB_ROOTS for a in args):   # a helper that is given the session reads
        text = ast.unparse(call)
        return ("db", "for_update" in text or "lock" in name.lower())
    return OTHER


def _is_request_param(info: _FnAst, name: str) -> bool:
    arg = next((a for a in (*info.node.args.posonlyargs, *info.node.args.args, *info.node.args.kwonlyargs) if a.arg == name), None)
    note = arg.annotation if arg is not None else None
    typed = (note.id if isinstance(note, ast.Name) else note.attr if isinstance(note, ast.Attribute) else "") if note is not None else ""
    return name in _REQUEST_NAMES or bool(typed and _REQUEST_TYPES.search(typed))


def _arg_expr(call: ast.Call, callee: _FnAst, param: str) -> ast.expr | None:
    for kw in call.keywords:
        if kw.arg == param:
            return kw.value
    k = callee.positional.index(param) if param in callee.positional else -1
    if callee.positional[:1] in (["self"], ["cls"]) and isinstance(call.func, ast.Attribute):
        k -= 1
    return call.args[k] if 0 <= k < len(call.args) else None


def _expr_origin(reach: Reach, fid: str, e: ast.AST, hops: int, seen: frozenset) -> Origin:
    while isinstance(e, ast.Await):
        e = e.value
    if isinstance(e, ast.Call):
        return _call_origin(e)
    if isinstance(e, ast.IfExp):
        return _join_origins([_expr_origin(reach, fid, e.body, hops, seen), _expr_origin(reach, fid, e.orelse, hops, seen)])
    root = _root(e)
    return _name_origin(reach, fid, root, hops, seen) if root else OTHER


def _name_origin(reach: Reach, fid: str, name: str, hops: int, seen: frozenset) -> Origin:
    """`name` in function `fid`: what it is assigned from, or (a parameter) what the callers pass, one call hop."""
    info = reach.fn_ast(fid)
    if info is None or (fid, name) in seen:
        return OTHER
    seen = seen | {(fid, name)}
    sites = [n.value for n in _own_nodes(info.node) if isinstance(n, (ast.Assign, ast.AnnAssign)) and n.value is not None
             and any(isinstance(t, ast.Name) and t.id == name for t in (n.targets if isinstance(n, ast.Assign) else [n.target]))]
    if sites:
        return _join_origins([_expr_origin(reach, fid, v, hops, seen) for v in sites])
    if name not in info.params:
        return OTHER
    if fid in {f.fn for f in reach.u.facts_of("contract.http.provides")} or _is_request_param(info, name):
        return ("payload", False)   # a parameter of a route handler, or a request model
    if hops >= 1:
        return OTHER
    found: list[Origin] = []
    for e in reach.into.get(fid, []):
        call, caller = reach.call_node(e), reach.fn_ast(e.src)
        arg = _arg_expr(call, info, name) if call is not None and caller is not None else None
        found.append(_expr_origin(reach, e.src, arg, hops + 1, seen) if arg is not None else OTHER)
    return _join_origins(found)


def guard_operands(reach: Reach, f: Fact) -> dict[str, Origin]:
    """X6/4: each operand of the guard fact's condition (a name or a dotted chain, Python) resolved one hop and tagged:
    `payload` (a request body, query or path parameter), `db` (the result of a read, query, load or get call; True when
    read under a row lock) or `other`. {} when the condition is not Python or the function is unknown.

    ponytail: a call counts as a read by its name or by the session passed to it; a helper that reads under another
    name is `other` (the check that uses the tag then stays silent)."""
    try:
        tree = ast.parse(str(f.attrs.get("condition_text") or "").strip(), mode="eval")
    except SyntaxError:
        return {}
    fid = f.fn or ""
    if not fid or reach.fn_ast(fid) is None:
        return {}
    inner = {id(n.value) for n in ast.walk(tree) if isinstance(n, ast.Attribute)}   # a chain is taken once, from its outermost node
    out: dict[str, Origin] = {}
    for n in ast.walk(tree):
        if not isinstance(n, (ast.Attribute, ast.Name)) or id(n) in inner or (isinstance(n, ast.Name) and n.id in _BUILTINS):
            continue
        root = _root(n)
        if root and root not in _BUILTINS:
            out.setdefault(ast.unparse(n), _name_origin(reach, fid, root, 0, frozenset()))
    return out


# ---- X7/3: `x is None` / `not x` on a local that a read call assigned ----

_VERB = re.compile(r"(?i)^_?(?:get|load|read|fetch|find|query|select|lookup|lock)_?|(?:_for_update|_by_id|_row|_or_none|_for_\w+)$")


def _read_entity(call: ast.AST) -> str:
    """The entity a read call names: `select(Goal)` / `session.get(Goal, ..)` -> goal, else the callee's name without its
    verb (`get_goal` -> goal); "" when neither says."""
    for n in ast.walk(call):
        if isinstance(n, ast.Call) and n.args and (f := n.func) and (f.attr if isinstance(f, ast.Attribute) else getattr(f, "id", "")) in ("select", "get"):
            a = n.args[0]
            if isinstance(a, ast.Attribute):   # Q-FA-14: select(Model.col) is a lookup only by the primary key (select(Goal.id))
                if a.attr != "id":
                    continue   # a nullable column (select(Task.goal_id)) is a value that may be None without a missing entity
                a = a.value
            if isinstance(a, ast.Name) and a.id[:1].isupper():
                return " ".join(ident_words(a.id))
    while isinstance(call, ast.Await):
        call = call.value
    if isinstance(call, ast.Call):
        f = call.func
        name = f.attr if isinstance(f, ast.Attribute) else getattr(f, "id", "")
        words = " ".join(ident_words(_VERB.sub("", _VERB.sub("", name))))
        if _DB_CALL.search(name) and words and words != " ".join(ident_words(name)):
            return words
    return ""


def _reads_store(e: ast.AST) -> bool:
    """A call in `e` is made on the session / store, or is given it (a name alone, `get_secret_value`, does not make a read)."""
    return any(isinstance(n, ast.Call) and (_root(n.func) in _DB_ROOTS or any(_root(a) in _DB_ROOTS for a in (*n.args, *(k.value for k in n.keywords))))
               for n in ast.walk(e))


def _bare_local(tree: ast.AST) -> str:
    """The name of `x is None` / `not x`, else ""."""
    if isinstance(tree, ast.UnaryOp) and isinstance(tree.op, ast.Not) and isinstance(tree.operand, ast.Name):
        return tree.operand.id
    if (isinstance(tree, ast.Compare) and len(tree.ops) == 1 and isinstance(tree.ops[0], ast.Is) and isinstance(tree.left, ast.Name)
            and isinstance(tree.comparators[0], ast.Constant) and tree.comparators[0].value is None):
        return tree.left.id
    return ""


def _read_of(reach: Reach, f: Fact, name: str) -> str:
    """The entity the call that assigned local `name` (in the fact's function) reads; "" when not a read of the store."""
    info = reach.fn_ast(f.fn) if f.fn and name else None
    if info is None:
        return ""
    sites = [n.value for n in _own_nodes(info.node) if isinstance(n, (ast.Assign, ast.AnnAssign)) and n.value is not None
             and any(isinstance(t, ast.Name) and t.id == name for t in (n.targets if isinstance(n, ast.Assign) else [n.target]))]
    ents = {_read_entity(v) if _reads_store(v) else "" for v in sites}
    return next(iter(ents)) if len(ents) == 1 else ""


def _condition_tree(f: Fact) -> tuple[str, ast.AST | None]:
    src = str(f.attrs.get("condition_text") or "").strip()
    try:
        return src, ast.parse(src, mode="eval").body
    except SyntaxError:
        return src, None


def missing_entity(reach: Reach, f: Fact) -> str:
    """X7/3: "" unless the guard condition is `x is None` or `not x` on a plain local assigned, in the same function, from a
    read / get / load / query call; then the entity that call names (`select(Goal)`, `get(Goal, ..)`, `get_goal`), "" if it names none."""
    _, tree = _condition_tree(f)
    return _read_of(reach, f, _bare_local(tree)) if tree is not None else ""


def missing_parts(reach: Reach, f: Fact) -> tuple[str, list[tuple[str, str]]]:
    """X8/4: a condition `a or b` / `a and b`: ("or" | "and", [(source of each part, the entity it says is not found or "")]);
    ("", []) when it is no such condition or no part reads a missing entity."""
    src, tree = _condition_tree(f)
    if not isinstance(tree, ast.BoolOp):
        return "", []
    parts = [(ast.get_source_segment(src, v) or "", _read_of(reach, f, _bare_local(v))) for v in tree.values]
    return ("or" if isinstance(tree.op, ast.Or) else "and", parts) if any(e for _, e in parts) and all(p for p, _ in parts) else ("", [])
