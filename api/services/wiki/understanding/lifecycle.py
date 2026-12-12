"""X3/8: the states and the order of a lifecycle field read from the code that uses it (Python only, stdlib `ast`).

States: every string literal assigned to the field, compared with it (`==`, `!=`, `in`), or passed as an argument of a
call made inside a branch that tests the field (when the literal is assigned or compared elsewhere, so it is a state and
not a message or code). The field is reached as `<receiver>.<field>` where the receiver is named like the entity, or as
a local name assigned from it, or as a parameter that a caller fills with one of those (one hop).
Order: an edge a -> b where a branch guarded by `<field> == "a"` assigns "b" to the field or passes "b" in a call (X5/8: also
a call made by a function the branch calls, one hop; a `complete=True` there ends the machine in "complete").
"""
import ast
import re
from dataclasses import dataclass, field

_SKIP = {"self", "cls"}
_DONE_FLAGS = {"complete", "completed", "done", "finished"}


@dataclass
class Scan:
    states: dict[str, str] = field(default_factory=dict)   # literal -> `path:line` of its first use
    edges: list[tuple[str, str, str]] = field(default_factory=list)   # (a, b, `path:line`)


def _receivers(entity: str) -> set[str]:
    words = [w.lower() for w in re.findall(r"[A-Z][a-z0-9]*|[a-z0-9]+", entity)]
    if not words:
        return set()
    return {"".join(words), "_".join(words), words[-1], "_".join(words[-2:]), "".join(words[-2:])}


def _strs(node: ast.AST) -> list[str]:
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return [node.value]
    if isinstance(node, (ast.Tuple, ast.List, ast.Set)):
        return [e.value for e in node.elts if isinstance(e, ast.Constant) and isinstance(e.value, str)]
    return []


def _callee(call: ast.Call) -> str:
    f = call.func
    return f.id if isinstance(f, ast.Name) else f.attr if isinstance(f, ast.Attribute) else ""


def _functions(tree: ast.AST):
    return [n for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]


def scan_field(files: dict[str, str], entity: str, name: str) -> Scan:
    """`files`: relative path -> source text (Python). Only files that mention the field are parsed."""
    recv = _receivers(entity)
    trees: dict[str, ast.AST] = {}
    for path, text in files.items():
        if name in text:
            try:
                trees[path] = ast.parse(text)
            except SyntaxError:
                continue

    def is_attr(e: ast.AST) -> bool:
        return isinstance(e, ast.Attribute) and e.attr == name and isinstance(e.value, ast.Name) and e.value.id.lower() in recv

    def local_names(fn: ast.AST) -> set[str]:   # names assigned from `<receiver>.<field>` (also tuple-unpacked)
        out: set[str] = set()
        for n in ast.walk(fn):
            if not isinstance(n, ast.Assign):
                continue
            pairs = [(t, n.value) for t in n.targets]
            if len(n.targets) == 1 and isinstance(n.targets[0], ast.Tuple) and isinstance(n.value, ast.Tuple) \
                    and len(n.targets[0].elts) == len(n.value.elts):
                pairs = list(zip(n.targets[0].elts, n.value.elts))
            out |= {t.id for t, v in pairs if isinstance(t, ast.Name) and is_attr(v)}
        return out

    passed: dict[str, set[int]] = {}   # callee name -> positions that a caller fills with the field
    for tree in trees.values():
        for fn in _functions(tree):
            names = local_names(fn)
            for c in (n for n in ast.walk(fn) if isinstance(n, ast.Call)):
                for i, a in enumerate(c.args):
                    if is_attr(a) or (isinstance(a, ast.Name) and a.id in names):
                        passed.setdefault(_callee(c), set()).add(i)

    out = Scan()

    def note(lit: str, path: str, line: int) -> None:
        out.states.setdefault(lit, f"{path}:{line}")

    calls: list[tuple[set[str], str, str, int]] = []   # (guards, literal passed, path, line): resolved at the end
    done: list[tuple[set[str], str, str, int]] = []    # X5/8: (guards, `complete=True` flag, path, line)
    defs: dict[str, list[tuple[str, ast.AST]]] = {}
    for path, tree in trees.items():
        for fn in _functions(tree):
            defs.setdefault(fn.name, []).append((path, fn))
    for path, tree in trees.items():
        for fn in _functions(tree):
            args = [a.arg for a in fn.args.args]
            skip = 1 if args[:1] and args[0] in _SKIP else 0
            tracked = local_names(fn) | {args[skip + i] for i in passed.get(fn.name, ()) if skip + i < len(args)}
            on = lambda e: is_attr(e) or (isinstance(e, ast.Name) and e.id in tracked)
            for n in ast.walk(fn):
                if isinstance(n, ast.Compare) and on(n.left) and len(n.ops) == 1 and isinstance(n.ops[0], (ast.Eq, ast.NotEq, ast.In, ast.NotIn)):
                    for lit in _strs(n.comparators[0]):
                        note(lit, path, n.lineno)
                elif isinstance(n, ast.Assign) and any(on(t) for t in n.targets):
                    for lit in _strs(n.value):
                        note(lit, path, n.lineno)
            for n in ast.walk(fn):
                if not isinstance(n, ast.If) or not isinstance(n.test, ast.Compare) or len(n.test.ops) != 1 \
                        or not on(n.test.left) or not isinstance(n.test.ops[0], (ast.Eq, ast.In)):
                    continue
                guards = set(_strs(n.test.comparators[0]))
                for st in (x for s in n.body for x in ast.walk(s)):
                    if isinstance(st, ast.Assign) and any(on(t) for t in st.targets):
                        out.edges += [(a, b, f"{path}:{st.lineno}") for a in guards for b in _strs(st.value) if a != b]
                    elif isinstance(st, ast.Call):
                        lits = [x for v in (*st.args, *(k.value for k in st.keywords)) for x in _strs(v)]
                        calls += [(guards, b, path, st.lineno) for b in lits]
                        # X5/8: `if phase == "a": return await stage_a(..)`: what `stage_a` hands on is the next state of "a" (one hop)
                        hop = defs.get(_callee(st), [])
                        for hpath, hfn in hop if len(hop) == 1 else ():
                            for inner in (c for c in ast.walk(hfn) if isinstance(c, ast.Call)):
                                calls += [(guards, b, hpath, inner.lineno) for v in (*inner.args, *(k.value for k in inner.keywords))
                                          for b in _strs(v)]
                                done += [(guards, k.arg, hpath, inner.lineno) for k in inner.keywords
                                         if k.arg in _DONE_FLAGS and isinstance(k.value, ast.Constant) and k.value.value is True]
    for guards, b, path, line in calls:   # a literal handed to a call is a step only when it is a state elsewhere
        if b in out.states:
            out.edges += [(a, b, f"{path}:{line}") for a in guards if a != b]
    for guards, flag, path, line in done:   # a stage that reports `complete=True` ends the machine in the state of that name
        end = next((x for x in (flag, "complete", "completed") if x in out.states), None)
        out.edges += [(a, end, f"{path}:{line}") for a in guards if end and a != end]
    out.edges = list(dict.fromkeys(out.edges))
    return out
