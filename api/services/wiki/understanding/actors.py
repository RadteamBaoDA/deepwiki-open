"""Q1-B: who performs a use case, read from the handler chain. Pure code, no model.

A role from a permission fact comes first (done by the caller). Otherwise the first match of:
  an access guard in the chain (a `require_*` dependency, an "authentication required" rejection)
      -> "Signed-in user", or "User with <words> access" when the dependency names more than sign-in;
  a browser-style check (cookie, session token, CSRF, Origin) on a UI-driven endpoint or in a repository with screens
      -> "Visitor" (not signed in: login, setup, recovery);
  an endpoint no screen calls and no browser check       -> "External client";
  a UI entry with nothing on the handler side             -> "User (not determined)".
The actor name is a fact about the use case, not a word for its title or goal.
"""
import re
from collections import defaultdict

from api.services.wiki.understanding.branches import _lines
from api.services.wiki.understanding.graph import norm_http_path
from api.services.wiki.understanding.model import Entry, Fact, Understanding

SIGNED_IN = "Signed-in user"
VISITOR = "Visitor"
EXTERNAL_CLIENT = "External client"
UNKNOWN_USER = "User (not determined)"
GENERIC_ACTORS = frozenset({SIGNED_IN, VISITOR, EXTERNAL_CLIENT, UNKNOWN_USER, "User", "Any authenticated user"})

_SIGN_IN_WORDS = frozenset({"account", "auth", "authenticate", "authenticated", "user", "session", "login", "signin",
                            "sign", "in", "current", "require", "required", "get", "check"})
_AUTH_REQUIRED = re.compile(r"(?i)authenticat\w*\s+required|unauthori[sz]ed|not\s+(?:signed|logged)\s+in|"
                            r"(?:sign|log)\s?-?in\s+required|forbidden|permission denied")
_BROWSER = re.compile(r"(?i)cookie|csrf|\borigin\b|session[_ ]?(?:token|id|cookie|hash)|auth_session")
_IDENTIFIER = re.compile(r"[A-Za-z0-9]+(?:[_.][A-Za-z0-9]+)+|[a-z]+[A-Z]\w*")


def is_role_subject(subject: str) -> bool:
    """A permission subject that names a role (`ADMIN`, `non-admin viewer`), not a dependency (`require_account_write`)."""
    s = str(subject).strip()
    return bool(s) and not _IDENTIFIER.fullmatch(s)


def _words(text: str) -> list[str]:
    return [w.lower() for w in re.findall(r"[A-Za-z][a-z]*|[A-Z]+(?![a-z])", text.replace("_", " "))]


class ActorClassifier:
    def __init__(self, u: Understanding):
        self.u = u
        self.perms: dict[str, list[str]] = defaultdict(list)   # function -> actions of its access dependencies
        for f in u.facts_of("auth.permission"):
            if f.fn and not f.attrs.get("subject") and f.attrs.get("action"):
                self.perms[f.fn].append(str(f.attrs["action"]))
        self.guard_text: dict[str, list[str]] = defaultdict(list)
        for f in u.facts_of("rule.guard"):
            if f.fn:
                self.guard_text[f.fn].append(" ".join(
                    [str(f.attrs.get("message") or ""), str(f.attrs.get("condition_text") or ""),
                     " ".join(str(s) for s in f.attrs.get("subjects") or [])]))
        self.screens = bool(u.facts_of("ui.screen"))
        self.linked = {e.dst for e in u.edges if e.kind == "link"}
        self.routes = {(str(f.attrs.get("method") or "").upper(), norm_http_path(str(f.attrs.get("path") or "")))
                       for f in u.facts_of("contract.http.consumes")}
        self.handlers = {str(f.attrs["handler"]) for f in u.facts_of("contract.http.provides") if f.attrs.get("handler")}
        self.fact_by_id = {f.id: f for f in u.facts}

    def _source(self, fid: str) -> str:
        fn = self.u.functions.get(fid)
        return "\n".join(_lines(self.u.root, fn.path)[fn.start - 1:fn.end]) if fn else ""

    def ui_driven(self, e: Entry) -> bool:
        """An endpoint a screen calls: a link edge into its handler, or a client call fact on the same route."""
        fact: Fact | None = self.fact_by_id.get(e.fact)
        route = (str(fact.attrs.get("method") or "").upper(), norm_http_path(str(fact.attrs.get("path") or ""))) if fact else None
        return e.handler in self.linked or route in self.routes

    def of(self, entries: list[Entry], reach: set[str]) -> str:
        first = entries[0]
        actions = sorted({a for fid in reach for a in self.perms.get(fid, [])})
        texts = [t for fid in reach for t in self.guard_text.get(fid, [])]
        if actions or any(_AUTH_REQUIRED.search(t) for t in texts):
            extra = [a for a in actions if set(_words(a)) - _SIGN_IN_WORDS]
            return f"User with {' and '.join(extra)} access" if extra else SIGNED_IN
        ui = first.kind == "ui_action" or self.ui_driven(first)
        sources = " ".join(self._source(fid) for fid in sorted(reach) if self.u.functions.get(fid)
                           and self.u.functions[fid].qualified in self.handlers)
        if (ui or self.screens) and _BROWSER.search(" ".join(texts) + " " + sources):
            return VISITOR
        return UNKNOWN_USER if ui else EXTERNAL_CLIENT


_GENERIC_WORDS = re.compile(
    r"(?i)\b(?:signed[\s-]*in\s+user|visitor|external\s+client|user\s*\(not determined\)|any\s+authenticated\s+user"
    r"|user\s+with\s+[\w\s-]+?\s+access)\b")


def is_generic_actor(name: str) -> bool:
    """A name `of()` gives when no permission fact names a role: not a word for a title or a goal."""
    return name in GENERIC_ACTORS or bool(re.fullmatch(r"User with .+ access", name))


def mentions_generic_actor(text: str) -> bool:
    return _GENERIC_WORDS.search(text) is not None


_ARTICLE_GENERIC = re.compile(r"(?i)\b(?:(?:an?|the)\s+)?(" + _GENERIC_WORDS.pattern[len(r"(?i)\b(?:"):-len(r")\b")] + r")\b")


def neutral_actor(text: str) -> str:
    """X12-2: a generic actor name in a sentence ("A user with write access", "Visitor", "external client") becomes "the user" / "the client"."""
    def sub(m: re.Match) -> str:
        word = "the client" if re.match(r"(?i)external\s+client", m.group(1)) else "the user"
        return word.capitalize() if m.start() == 0 or text[:m.start()].rstrip().endswith((".", "!", "?")) else word
    return _ARTICLE_GENERIC.sub(sub, text)
