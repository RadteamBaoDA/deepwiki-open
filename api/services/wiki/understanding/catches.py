"""W3: what a rejection becomes on its way from its guard to the entry of a use case.

A function between the entry and the guard may catch the guard's exception type (`except X`, a tuple, a base class the
code shows) and then re-raise something else, return, or carry on. The result a person gets is then the catcher's, not
the guard's. Pure code (stdlib `ast`), Python only. For one guard the paths up to the entry are followed over the call
edges of the walk; a call sits in the `try` body (also: passed to a wrapper such as `await _call(op(...))` whose own
`try` awaits that argument). The verdict is given only when every path says the same:

- every path ends in a handler that returns or carries on: `Swallow` (the guard cannot be the result of the use case);
- every path ends in a handler that raises `HTTPException(status, detail)`: `Remap(status, message)`; the message is the
  literal of the handler, or the guard's own message when the handler writes `str(exc)`;
- any path that reaches the entry unchanged, or a handler that is not understood: no verdict (the guard stays as it is).

ponytail: Python only; a handler body is read statement by statement (`if exc.status_code != N: raise` is the one
condition understood); a message held in a constant, a validator order and an uncaught type give no verdict.
"""
import ast
import re
from dataclasses import dataclass

from api.services.wiki.understanding.branches import _lines
from api.services.wiki.understanding.model import Edge, Fact, Understanding
from api.services.wiki.understanding.reach import Reach

OWN = "<own>"   # the handler writes `str(exc)`: the guard's own message goes on
MAX_PATHS = 200
_CLASS = re.compile(r"^\s*class\s+(\w+)\s*(?:\(([^)]*)\))?\s*:", re.M)
_BUILTIN_BASE = {"ValidationError": ["ValueError"], "KeyError": ["LookupError"], "IndexError": ["LookupError"],
                 "LookupError": ["Exception"], "HTTPException": ["Exception"], "CancelledError": ["BaseException"]}
_UNKNOWN = object()
_SKIP_DIRS = frozenset({"node_modules", "venv", "env", "__pycache__", "dist", "build", "tests", "test", "site-packages"})
_WIRING = re.compile(r"exception_handler|FastAPI\(|Starlette\(|call_next")


@dataclass(frozen=True)
class Remap:
    status: int
    message: str
    sites: tuple[str, ...]   # `path:line` of each handler that changed the result


@dataclass(frozen=True)
class Swallow:
    why: str
    redirect: str = ""   # X2/13: the location the handler's literal 3xx response sends the person to ("" = none or not literal)


class _Why(str):
    """The reason text of a swallowing handler; `redirect` carries what that handler returns (X2/13)."""
    redirect = ""


def _redirect_call(v: ast.AST) -> str | None:
    """`Response(status_code=303, headers={"location": "/x"})`, `RedirectResponse("/x")`, `redirect("/x")`: the literal
    location of a response with a literal 3xx status."""
    if not isinstance(v, ast.Call):
        return None
    name = _last(v)
    kw = {k.arg: k.value for k in v.keywords}
    code = kw.get("status_code")
    status = code.value if isinstance(code, ast.Constant) and isinstance(code.value, int) else (
        307 if name == "RedirectResponse" and code is None else 302 if name == "redirect" and code is None else None)
    if status is None or not 300 <= status < 400:
        return None
    first = kw.get("url") or (v.args[0] if v.args and name in ("RedirectResponse", "redirect") else None)
    if isinstance(first, ast.Constant) and isinstance(first.value, str):
        return first.value
    headers = kw.get("headers")
    if isinstance(headers, ast.Dict):
        for k, val in zip(headers.keys, headers.values):
            if isinstance(k, ast.Constant) and isinstance(k.value, str) and k.value.lower() == "location"                     and isinstance(val, ast.Constant) and isinstance(val.value, str):
                return val.value
    return None


def _literals(v: ast.AST) -> list[str] | None:
    """The string literals an expression can be: a literal, or `a if c else b` of such."""
    if isinstance(v, ast.Constant) and isinstance(v.value, str):
        return [v.value]
    if isinstance(v, ast.IfExp):
        a, b = _literals(v.body), _literals(v.orelse)
        return a + b if a is not None and b is not None else None
    return None


def _handler_redirect(reach: Reach, owner: str, h: ast.ExceptHandler) -> str:
    """X2/13: the literal location every `return` of the handler redirects to ("" when any is not a literal redirect).
    A returned local name is read from its bindings in the owner function and from `name.headers["location"] = "lit"`."""
    info = reach.fn_ast(owner)
    rets = [x for st in h.body for x in ast.walk(st) if isinstance(x, ast.Return)]
    if info is None or not rets:
        return ""
    where: list[str] = []
    for r in rets:
        v = r.value
        if isinstance(v, ast.Name):
            from api.services.wiki.understanding.reach import _binds, _own_nodes
            binds = _binds(info, v.id)
            locs = [_redirect_call(b) if b is not None else None for b in binds]
            if not locs or None in locs:
                return ""
            for n in _own_nodes(info.node):   # `response.headers["location"] = "/other"`
                if isinstance(n, ast.Assign):
                    for t in n.targets:
                        if isinstance(t, ast.Subscript) and isinstance(t.value, ast.Attribute) and t.value.attr == "headers"                                 and isinstance(t.value.value, ast.Name) and t.value.value.id == v.id                                 and isinstance(t.slice, ast.Constant) and str(t.slice.value).lower() == "location":
                            got = _literals(n.value)
                            if got is None:
                                return ""
                            locs += got
            where += [x for x in locs if x]
        else:
            got = _redirect_call(v) if v is not None else None
            if got is None:
                return ""
            where.append(got)
    return " or ".join(dict.fromkeys(where))


@dataclass(frozen=True)
class _State:
    etype: str
    status: int | None
    message: str | None   # None = not known, OWN = the guard's own
    changed: bool
    sites: tuple[str, ...]


def _last(node: ast.AST | None) -> str:
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        return node.attr
    if isinstance(node, ast.Call):
        return _last(node.func)
    return ""


def _names(node: ast.AST | None) -> set[str]:
    if node is None:
        return {"BaseException"}
    if isinstance(node, ast.Tuple):
        return {_last(x) for x in node.elts}
    return {_last(node)}


def _is_exc_str(node: ast.AST, exc: str | None) -> bool:
    """`str(exc)` or `exc` itself."""
    if isinstance(node, ast.Name):
        return node.id == exc
    return isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "str" \
        and len(node.args) == 1 and _is_exc_str(node.args[0], exc)


def _text(node: ast.AST | None, exc: str | None) -> str | None:
    """The message a `detail=` / content expression writes: a literal, `str(exc)` (OWN), a dict with a "message"."""
    if node is None:
        return None
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    if _is_exc_str(node, exc):
        return OWN
    if isinstance(node, ast.Dict):
        for k, v in zip(node.keys, node.values):
            if isinstance(k, ast.Constant) and k.value == "message":
                return _text(v, exc)
        for v in node.values:   # X1: `{"error": {"message": ...}}`, one level down
            if isinstance(v, ast.Dict) and (got := _text(v, exc)) is not None:
                return got
    return None


def _loud(stmts: list[ast.stmt]) -> bool:
    """A statement that does more than drop the error: anything but `pass` and a logging call."""
    for st in stmts:
        if isinstance(st, ast.Pass):
            continue
        if isinstance(st, ast.Expr) and isinstance(st.value, ast.Call):
            root = st.value.func
            while isinstance(root, (ast.Attribute, ast.Call)):
                root = root.value if isinstance(root, ast.Attribute) else root.func
            if isinstance(root, ast.Name) and root.id.lower() in ("logger", "log", "logging", "warnings"):
                continue
        return True
    return False


def _drops(v: ast.AST | None) -> bool:
    """`return`, `return None/False/0/""` or an empty collection: nothing is handed back."""
    if v is None:
        return True
    if isinstance(v, ast.Constant):
        return v.value in (None, False, 0, "")
    return isinstance(v, (ast.List, ast.Tuple, ast.Set, ast.Dict)) and not (getattr(v, "elts", None) or getattr(v, "keys", None))


_ERROR_RESPONSES = frozenset({"JSONResponse", "Response", "PlainTextResponse", "HTMLResponse", "HTTPException"})


def _error_call(v: ast.AST | None) -> bool:
    """A call that builds an error response (status 400 or more, or one that is not a literal)."""
    if not isinstance(v, ast.Call) or _last(v) not in _ERROR_RESPONSES:
        return False
    code = next((kw.value for kw in v.keywords if kw.arg == "status_code"), v.args[0] if v.args else None)
    return not (isinstance(code, ast.Constant) and isinstance(code.value, int) and code.value < 400)


def _does_not_pass_on(h: ast.ExceptHandler) -> bool:
    """X1/B5: a handler that raises nothing and never reads the exception variable cannot hand the guard's message to
    the caller, whatever it returns; unless what it returns is an error response of its own (kept as "unknown")."""
    nodes = [x for st in h.body for x in ast.walk(st)]
    if any(isinstance(x, ast.Raise) for x in nodes):
        return False
    if h.name and any(isinstance(x, ast.Name) and x.id == h.name for x in nodes):
        return False
    bound = {t.id: a.value for a in nodes if isinstance(a, ast.Assign) for t in a.targets if isinstance(t, ast.Name)}
    for r in (x for x in nodes if isinstance(x, ast.Return)):
        v = bound.get(r.value.id) if isinstance(r.value, ast.Name) else r.value
        if _error_call(v):
            return False
    return True


def _status_cond(test: ast.AST, exc: str | None, status: int | None) -> bool | None:
    """`exc.status_code != N` / `== N` against the status the guard carries; None when not decided."""
    if status is None or not isinstance(test, ast.Compare) or len(test.ops) != 1:
        return None
    left, right = test.left, test.comparators[0]
    if not (isinstance(left, ast.Attribute) and left.attr in ("status_code", "status") and isinstance(left.value, ast.Name)
            and left.value.id == exc and isinstance(right, ast.Constant) and isinstance(right.value, int)):
        return None
    if isinstance(test.ops[0], ast.NotEq):
        return status != right.value
    if isinstance(test.ops[0], ast.Eq):
        return status == right.value
    return None


class Catches:
    """Catch analysis over the facts and call edges of one understanding (class bases are read once)."""

    def __init__(self, u: Understanding):
        self.u = u
        self._bases: dict[str, set[str]] | None = None
        self._ordered: dict[str, list[str]] = {}
        self._trees: list[tuple[str, ast.Module]] | None = None
        self._apps: tuple[dict[str, dict[str, tuple[str, ast.AST]]], set[str]] | None = None
        self._middleware: bool | None = None

    # ---- exception types ----
    def bases(self) -> dict[str, set[str]]:
        if self._bases is None:
            out: dict[str, set[str]] = {k: set(v) for k, v in _BUILTIN_BASE.items()}
            self._ordered = {k: list(v) for k, v in _BUILTIN_BASE.items()}
            for path in self.u.files:
                if not path.endswith(".py"):
                    continue
                text = "\n".join(_lines(self.u.root, path))
                for m in _CLASS.finditer(text):
                    bases = [b.strip().split(".")[-1] for b in (m.group(2) or "").split(",") if b.strip() and "=" not in b]
                    out.setdefault(m.group(1), set()).update(bases)
                    self._ordered.setdefault(m.group(1), bases)
            self._bases = out
        return self._bases

    def family(self, etype: str) -> set[str]:
        """The type, every base the code shows, and `Exception` / `BaseException` for an error type."""
        seen, todo = {etype}, [etype]
        bases = self.bases()
        while todo:
            for b in bases.get(todo.pop(), ()):
                if b not in seen:
                    seen.add(b)
                    todo.append(b)
        if etype.endswith(("Error", "Exception", "Conflict", "Missing")) or len(seen) > 1:
            seen.add("Exception")
        seen.add("BaseException")
        return seen

    # ---- X1/B4: the application's own exception handlers, where the exception leaves the route ----
    def trees(self) -> list[tuple[str, ast.Module]]:
        if self._trees is None:
            self._trees = []
            for path in sorted(p for p in self.u.files if p.endswith(".py")):
                try:
                    self._trees.append((path, ast.parse("\n".join(_lines(self.u.root, path)))))
                except (SyntaxError, ValueError):
                    continue
            for path, text in self._app_wiring_files():
                try:
                    self._trees.append((path, ast.parse(text)))
                except (SyntaxError, ValueError):
                    continue
        return self._trees

    def _app_wiring_files(self) -> list[tuple[str, str]]:
        """X3/3c: files of the repository outside the analysed directories that register exception handlers, build the
        application or write a middleware: they decide what a request answers whatever slice is read."""
        import os
        known, out = set(self.u.files), []
        for dirpath, dirs, files in os.walk(self.u.root):
            dirs[:] = [d for d in dirs if d not in _SKIP_DIRS and not d.startswith(".")]
            for name in files:
                full = os.path.join(dirpath, name)
                rel = os.path.relpath(full, self.u.root).replace(os.sep, "/")
                if not name.endswith(".py") or rel in known or os.path.getsize(full) > 400_000:
                    continue
                try:
                    with open(full, encoding="utf-8") as fh:
                        text = fh.read()
                except (OSError, UnicodeDecodeError):
                    continue
                if _WIRING.search(text):
                    out.append((rel, text))
        return out

    def mro(self, etype: str) -> list[str]:
        """The type, then its bases left to right (depth first), then `Exception` and `BaseException`."""
        self.bases()
        out: list[str] = []

        def visit(name: str) -> None:
            if name in out:
                return
            out.append(name)
            for b in self._ordered.get(name, []):
                visit(b)
        visit(etype)
        return [*out, *(x for x in ("Exception", "BaseException") if x not in out)]

    def _app_handlers(self) -> tuple[dict[str, dict[str, tuple[str, ast.AST]]], set[str]]:
        """app variable -> exception type -> (path, handler function), from `@app.exception_handler(T)` and
        `app.add_exception_handler(T, fn)`; plus the names bound to `FastAPI(..)` / `Starlette(..)`."""
        if self._apps is None:
            apps: dict[str, dict[str, tuple[str, ast.AST]]] = {}
            names: set[str] = set()
            fns = {n.name: (path, n) for path, tree in self.trees() for n in ast.walk(tree)
                   if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))}
            for path, tree in self.trees():
                for n in ast.walk(tree):
                    if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
                        for d in n.decorator_list:
                            if isinstance(d, ast.Call) and _last(d.func) == "exception_handler" and d.args \
                                    and isinstance(d.func, ast.Attribute):
                                apps.setdefault(_last(d.func.value), {})[_last(d.args[0])] = (path, n)
                    elif isinstance(n, ast.Call) and _last(n.func) == "add_exception_handler" and len(n.args) >= 2 \
                            and isinstance(n.func, ast.Attribute) and _last(n.args[1]) in fns:
                        apps.setdefault(_last(n.func.value), {})[_last(n.args[0])] = fns[_last(n.args[1])]
                    elif isinstance(n, ast.Assign) and isinstance(n.value, ast.Call) and _last(n.value.func) in ("FastAPI", "Starlette"):
                        names.update(t.id for t in n.targets if isinstance(t, ast.Name))
            self._apps = (apps, names)
        return self._apps

    def _middleware_catches(self) -> bool:
        """A `try` around `call_next(..)` in some middleware answers before the application's handlers do."""
        if self._middleware is None:
            self._middleware = any(isinstance(t, ast.Try) and t.handlers and any(isinstance(c, ast.Call) and _last(c.func) == "call_next"
                                                                  for st in t.body for c in ast.walk(st))
                                   for _, tree in self.trees() for t in ast.walk(tree))
        return self._middleware

    def _asgi(self, path: str) -> bool:
        return bool(re.search(r"^\s*(?:from|import)\s+(?:fastapi|starlette)\b", "\n".join(_lines(self.u.root, path)), re.M))

    def _handler_answer(self, found: tuple[str, ast.AST]) -> tuple[int, str, str] | None:
        """(status, message, `path:line`) of a handler that returns one `JSONResponse(status_code=N, content={..})`."""
        path, fdef = found
        exc = fdef.args.args[1].arg if len(fdef.args.args) > 1 else None   # type: ignore[attr-defined]
        rets = [n for n in ast.walk(fdef) if isinstance(n, ast.Return)]
        if len(rets) != 1 or not isinstance(rets[0].value, ast.Call) or _last(rets[0].value) != "JSONResponse":
            return None
        args = {kw.arg: kw.value for kw in rets[0].value.keywords}
        code = args.get("status_code")
        msg = _text(args.get("content"), exc)
        if not (isinstance(code, ast.Constant) and isinstance(code.value, int)) or not msg or msg == OWN:
            return None
        return code.value, msg, f"{path}:{fdef.lineno}"

    @staticmethod
    def _handler_status(fdef: ast.AST) -> int | None:
        """The literal `status_code` of the one `JSONResponse(..)` a handler returns."""
        rets = [n for n in ast.walk(fdef) if isinstance(n, ast.Return)]
        if len(rets) != 1 or not isinstance(rets[0].value, ast.Call) or _last(rets[0].value) != "JSONResponse":
            return None
        code = next((kw.value for kw in rets[0].value.keywords if kw.arg == "status_code"), None)
        return code.value if isinstance(code, ast.Constant) and isinstance(code.value, int) else None

    def validation_status(self) -> int | None:
        """X2/9: the status the framework answers with when a request body fails validation: the application's own
        handler of `RequestValidationError` (a plain `JSONResponse`), else 422 for FastAPI/Starlette; None = unknown."""
        if not any(self._asgi(p) for p, _ in self.trees()) or self._middleware_catches():
            return None
        apps, names = self._app_handlers()
        answers: set[int | None] = set()
        for app in sorted({*names, *apps}):
            hit = apps.get(app, {}).get("RequestValidationError")
            answers.add(self._handler_status(hit[1]) if hit else 422)
        return next(iter(answers)) if len(answers) == 1 else (None if answers else 422)

    def validation_message(self) -> str | None:
        """X3/7: the literal `message` the application's handler of `RequestValidationError` answers with (the validator
        text is then only a detail); None when there is no such handler, apps disagree, or the text echoes the error."""
        if not any(self._asgi(p) for p, _ in self.trees()) or self._middleware_catches():
            return None
        apps, names = self._app_handlers()
        answers = set()
        for app in sorted({*names, *apps}):
            hit = apps.get(app, {}).get("RequestValidationError")
            answers.add(self._handler_answer(hit)[1] if hit and self._handler_answer(hit) else None)
        return next(iter(answers)) if len(answers) == 1 else None

    def _boundary(self, fid: str, state: "_State") -> "_State":
        """What the framework answers when the exception leaves the route handler unchanged: the application's handler
        of the nearest type (MRO order), else the framework default (500). No verdict (the state stays) when apps
        disagree, a middleware catches, the handler is not a plain `JSONResponse`, or the type has a default handler."""
        fn = self.u.functions.get(fid)
        if state.changed or not state.etype or fn is None or not self._asgi(fn.path) or self._middleware_catches():
            return state
        chain = self.mro(state.etype)
        if set(chain) & {"HTTPException", "StarletteHTTPException", "RequestValidationError", "WebSocketRequestValidationError"}:
            return state
        apps, names = self._app_handlers()
        answers: set[tuple[int, str, str] | None] = set()
        for app in sorted({*names, *apps}):
            hit = next((apps[app][t] for t in chain if t in apps.get(app, {})), None)
            answers.add(self._handler_answer(hit) if hit else (500, "Internal Server Error", "framework default"))
        if len(answers) != 1 or None in answers:
            return state
        status, message, site = next(iter(answers))   # type: ignore[misc]
        return _State("HTTPException", status, message, True, (*state.sites, site))

    # ---- enclosing try blocks ----
    def _parent_map(self, reach: Reach, fid: str) -> dict[ast.AST, ast.AST]:
        info = reach.fn_ast(fid)
        if info is None:
            return {}
        if not hasattr(info, "parents"):   # kept with the parsed function: a new walk parses (and owns) new nodes
            info.parents = {child: node for node in ast.walk(info.node) for child in ast.iter_child_nodes(node)}   # type: ignore[attr-defined]
        return info.parents   # type: ignore[attr-defined]

    def _wrapper_try(self, reach: Reach, fid: str, outer: ast.Call, arg: ast.AST) -> tuple[ast.Try, str] | None:
        """`await wrapper(operation(...))`: the `try` of the wrapper that awaits the parameter `arg` is passed to."""
        info = reach.fn_ast(fid)
        fn = self.u.functions.get(fid)
        if info is None or fn is None:
            return None
        name = _last(outer.func)
        lo, hi = outer.lineno + info.offset, (outer.end_lineno or outer.lineno) + info.offset
        dst = {e.dst for e in reach.out.get(fid, []) if lo <= e.line <= hi
               and (t := self.u.functions.get(e.dst)) is not None and t.name == name}
        wid = next(iter(dst)) if len(dst) == 1 else f"{fn.path}::{name}"
        wrap = reach.fn_ast(wid)
        pos = outer.args.index(arg)
        if wrap is None or pos >= len(wrap.positional):
            return None
        param = wrap.positional[pos]
        for node in ast.walk(wrap.node):
            if isinstance(node, ast.Try) and any(isinstance(x, ast.Name) and x.id == param
                                                 for stmt in node.body for x in ast.walk(stmt)):
                return node, wid
        return None

    def _trys_around(self, reach: Reach, fid: str, node: ast.AST) -> list[tuple[ast.Try, str]]:
        """The `try` blocks whose body holds `node` (a call), innermost first, each with the function it is written in;
        the `try` of a wrapper that awaits the call as its argument counts, at the place of the wrapper call."""
        parents = self._parent_map(reach, fid)
        out: list[tuple[ast.Try, str]] = []
        child: ast.AST = node
        while child in parents:
            parent, arg = parents[child], child
            if isinstance(parent, ast.Await):   # `wrapper(await op())`
                arg, parent = parent, parents.get(parent)
                if parent is None:
                    break
            if isinstance(parent, ast.Call) and arg in parent.args:
                wrapper = self._wrapper_try(reach, fid, parent, arg)
                if wrapper is not None:
                    out.append(wrapper)
            if isinstance(parent, ast.Try) and any(arg is st for st in parent.body):
                out.append((parent, fid))
            child = parent
        return out

    # ---- handlers ----
    def _handler(self, h: ast.ExceptHandler, state: _State) -> tuple[str, object]:
        """What a matching handler does: ("pass",) re-raise, ("swallow",), ("http", (status, message)),
        ("other", (type, passthrough)) or ("unknown",)."""
        kind = self._run(h.body, h, state, False) or (("unknown", None) if _loud(h.body) else ("swallow", None))
        return ("swallow", None) if kind[0] == "unknown" and _does_not_pass_on(h) else kind

    def _run(self, stmts: list[ast.stmt], h: ast.ExceptHandler, state: _State, loud: bool
             ) -> tuple[str, object] | None:
        """The first statement that ends the handler (None: the statements fall through). A handler that only drops
        the error (`return None`, `pass`, a log line) swallows it; one that does anything else first (writes, builds a
        response, redirects) is a result of its own that this analysis does not describe: "unknown"."""
        for i, st in enumerate(stmts):
            loud = loud or _loud(stmts[:i])
            if isinstance(st, ast.If):   # only `exc.status_code ==/!= N` against the guard's status is decided
                verdict = _status_cond(st.test, h.name, state.status)
                if verdict is None:
                    return "unknown", None
                end = self._run(st.body if verdict else st.orelse, h, state, loud)
                if end is not None:
                    return end
                continue
            if isinstance(st, ast.Raise):
                exc = st.exc
                if exc is None or (isinstance(exc, ast.Name) and exc.id == h.name):
                    return "pass", None
                name = _last(exc)
                if name == "HTTPException" and isinstance(exc, ast.Call):
                    args = {kw.arg: kw.value for kw in exc.keywords}
                    code = args.get("status_code", exc.args[0] if exc.args else None)
                    detail = args.get("detail", exc.args[1] if len(exc.args) > 1 else None)
                    if isinstance(code, ast.Constant) and isinstance(code.value, int):
                        return "http", (code.value, _text(detail, h.name))
                    return "unknown", None
                if isinstance(exc, ast.Call):
                    through = any(_is_exc_str(x, h.name) or (isinstance(x, ast.Attribute) and _is_exc_str(x.value, h.name))
                                  for a in (*exc.args, *(k.value for k in exc.keywords)) for x in ast.walk(a))
                    return "other", (name, through)
                return "unknown", None
            if isinstance(st, ast.Return):
                v = st.value
                if isinstance(v, ast.Call) and _last(v) == "JSONResponse":
                    args = {kw.arg: kw.value for kw in v.keywords}
                    code = args.get("status_code")
                    if isinstance(code, ast.Constant) and isinstance(code.value, int) and code.value >= 400:
                        return "http", (code.value, _text(args.get("content"), h.name))
                    return "unknown", None
                return ("swallow", None) if not loud and _drops(v) else ("unknown", None)
            if isinstance(st, (ast.Continue, ast.Break)):
                return ("unknown", None) if loud else ("swallow", None)
        return None

    def _apply(self, reach: Reach, trys: list[tuple[ast.Try, str]], state: _State) -> tuple[_State | None, str]:
        """Pass the state through the `try` blocks: (new state, "") ; (None, why) when swallowed; (None, "") unknown."""
        family = self.family(state.etype)
        for node, owner in trys:
            fn = self.u.functions.get(owner)
            info = reach.fn_ast(owner)
            for h in node.handlers:
                if not _names(h.type) & family:
                    continue
                kind, data = self._handler(h, state)
                site = f"{fn.path}:{h.lineno + info.offset}" if fn is not None and info is not None else ""
                if kind == "pass":
                    break
                if kind == "swallow":
                    why = _Why(f"caught by `except {', '.join(sorted(_names(h.type)))}` ({site}), which does not raise: "
                               "the error is not the result of the use case")
                    why.redirect = _handler_redirect(reach, owner, h)
                    return None, why
                if kind == "http":
                    status, msg = data   # type: ignore[misc]
                    state = _State("HTTPException", status, msg, True, (*state.sites, site))
                    family = self.family("HTTPException")
                elif kind == "other":
                    name, through = data   # type: ignore[misc]
                    state = _State(name, None, state.message if through else None, True,
                                   (*state.sites, site))
                    family = self.family(name)
                else:
                    return None, ""
                break
        return state, ""

    # ---- paths ----
    def _end_states(self, reach: Reach, fid: str, state: _State, seen: tuple[str, ...], budget: list[int]
                    ) -> list[_State | str | None]:
        """Terminal results of the exception leaving function `fid`: states that reached an entry, `str` = swallowed
        (the reason), None = not decided."""
        edges = [e for e in reach.into.get(fid, []) if not reach.dead_edge(e)]
        if fid in reach.entry_fns or fid in reach.route_fns:   # X3/3c: a route reached from a screen is an entry for the framework
            return [self._boundary(fid, state)]
        if not edges:
            return [state]
        out: list[_State | str | None] = []
        for e in edges:
            budget[0] -= 1
            if budget[0] < 0 or e.src in seen:
                out.append(None)
                continue
            node = reach.call_node(e)
            if node is None:
                out.append(None)
                continue
            new, why = self._apply(reach, self._trys_around(reach, e.src, node), state)
            if new is None:
                out.append(why or None)
            else:
                out += self._end_states(reach, e.src, new, (*seen, fid), budget)
        return out

    def verdict(self, reach: Reach, fid: str, ev: Fact) -> Remap | Swallow | None:
        """The catch verdict for a guard event emitted in function `fid` (the guard's own function, or the function
        that names the type whose validator is the guard)."""
        if ev.attrs.get("outcome") != "throw":
            return None
        etype = str(ev.attrs.get("exception_type") or "").split(".")[-1]
        status = ev.attrs.get("status")
        start = _State(etype, int(status) if isinstance(status, int) else None, OWN, False, ())
        if ev.fn and ev.fn != fid:   # a validator of a type the function names (pydantic): ValidationError at the use site
            cls = (self.u.functions[ev.fn].qualified.split("::")[-1].split(".")[0]) if ev.fn in self.u.functions else ""
            info = reach.fn_ast(fid)
            if not cls or info is None:
                return None
            uses = [n for n in ast.walk(info.node) if isinstance(n, ast.Call) and _last(n.func) == cls]
            if not uses:
                return None
            ends: list[_State | str | None] = []
            for use in uses:
                new, why = self._apply(reach, self._trys_around(reach, fid, use), _State("ValidationError", None, OWN, False, ()))
                ends += [why or None] if new is None else self._end_states(reach, fid, new, (), [MAX_PATHS])
        elif not etype:
            return None
        else:
            ends = self._end_states(reach, fid, start, (), [MAX_PATHS])
        if not ends or any(x is None for x in ends):
            return None
        reasons = [x for x in ends if isinstance(x, str)]
        states = [x for x in ends if isinstance(x, _State)]
        if not states:
            return Swallow(str(reasons[0]), getattr(reasons[0], "redirect", ""))
        if any(not s.changed for s in states):
            return None
        keys = {(s.status, s.message) for s in states}
        if len(keys) != 1:
            return None
        status_, message = next(iter(keys))
        if status_ is None or message is None:
            return None
        return Remap(status_, "" if message == OWN else message,   # "" = the guard's own message goes on
                     tuple(dict.fromkeys(x for s in states for x in s.sites)))
