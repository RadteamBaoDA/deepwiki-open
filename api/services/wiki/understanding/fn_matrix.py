"""Permission matrix (FA section 4.5) and test scenarios per use case (FA section 4.6, FA-TST-01/02, PC-23).

Pure code, no model call. Titles, "given" and "expected" texts come from the scenario templates of fn_phrase
(PC-25: en and vi, any other language uses en). Coverage uses `Scenario.words`, which are built from the model
data, never from the templates, so coverage does not depend on the language.
"""
from collections.abc import Iterable
from typing import Any, Literal

from pydantic import BaseModel, Field

from api.services.wiki.understanding.fn_phrase import _target_label, _tpl, trigger_label
from api.services.wiki.understanding.fn_rules import Rule, build_state_machines, norm_target
from api.services.wiki.understanding.fn_usecases import UseCase, rules_for_inputs
from api.services.wiki.understanding.model import Fact, Understanding
from api.services.wiki.understanding.textutil import STOPWORDS, ident_words, jaccard, overlap, stem, text_words

NO_ROLE_STATEMENT = "No role restriction found in code"
NEGATIVE_WORDS = ("reject", "fail", "throw", "invalid", "deny", "error", "not", "cannot", "without",
                  "forbidden", "unauthorized")
NEGATIVE_STEMS = frozenset(stem(w) for w in NEGATIVE_WORDS)
MAX_SCENARIOS = 30
MIN_OVERLAP = 0.5
SERVER_LAYERS = ("api", "domain", "db")  # PC-23: server-side value first; the ui value only when no server layer has one
LOWER_BOUNDS = ("min", "min_length")
UPPER_BOUNDS = ("max", "max_length")


class PermissionMatrix(BaseModel):
    roles: list[str] = Field(default_factory=list)
    use_cases: list[str] = Field(default_factory=list)
    allowed: list[list[str]] = Field(default_factory=list)
    ui_only: list[list[str]] = Field(default_factory=list)
    statement: str | None = None


class Scenario(BaseModel):
    id: str
    uc: str
    kind: Literal["main", "exception", "boundary", "role", "state"]
    title: str
    given: str
    expected: str
    field: str | None = None
    rows: list[list] = Field(default_factory=list)
    words: list[str] = Field(default_factory=list)
    covered_by: list[str] = Field(default_factory=list)


def _perm_actors(uc: UseCase) -> list[str]:
    for pre in uc.preconditions:
        if pre.get("kind") == "permission":
            return [str(r) for r in pre.get("roles") or []]
    return []


def _objects(u: Understanding, uc: UseCase) -> set[str]:
    """Objects a permission fact may name for this use case: same rule as fn_usecases._subjects."""
    entries = {e.id: e for e in u.entries}
    handlers = {str(f.attrs["handler"]) for f in u.facts_of("contract.http.provides") if f.attrs.get("handler")}
    objects: set[str] = set()
    for eid in uc.entries:
        e = entries.get(eid)
        if e is None:
            continue
        act = u.fact(e.fact)
        if e.kind == "ui_action" and act is not None:
            objects.add(act.key)
        if e.screen:
            objects.add(e.screen)
        for fid in e.reach:
            fn = u.functions.get(fid)
            if fn and fn.qualified in handlers:
                objects.add(fn.qualified)
                if "." in fn.qualified:
                    objects.add(fn.qualified.rsplit(".", 1)[0])
    return objects


def build_matrix(u: Understanding, ucs: list[UseCase]) -> PermissionMatrix:
    use_cases = [uc.id for uc in ucs]
    if not any(f.kind.startswith("auth.") and not (f.kind == "auth.permission" and not f.attrs.get("subject"))
               for f in u.facts):   # M8: a guard with no role named does not make a matrix
        return PermissionMatrix(use_cases=use_cases, statement=NO_ROLE_STATEMENT)
    perms = u.facts_of("auth.permission")
    roles = sorted({f.key for f in u.facts_of("auth.role")}
                   | {str(f.attrs["subject"]) for f in perms if f.attrs.get("subject")})
    allowed: list[list[str]] = []
    ui_only: list[list[str]] = []
    for role in roles:
        for uc in ucs:
            if role not in _perm_actors(uc):
                continue
            allowed.append([role, uc.id])
            objects = _objects(u, uc)
            granting = [f for f in perms if f.attrs.get("subject") == role and f.attrs.get("object") in objects]
            if granting and all(f.attrs.get("layer") == "ui" for f in granting):
                ui_only.append([role, uc.id])
    return PermissionMatrix(roles=roles, use_cases=use_cases, allowed=allowed, ui_only=ui_only)


def _server_value(rule: Rule) -> Any:
    for layer in SERVER_LAYERS:
        if layer in rule.values:
            return rule.values[layer]
    return rule.values.get("ui")


def _bound(rules: list[Rule], names: tuple[str, ...]) -> int | float | None:
    for r in rules:
        if r.constraint in names:
            value = _server_value(r)
            if isinstance(value, (int, float)) and not isinstance(value, bool):
                return value
    return None


def _main(uc: UseCase, language: str) -> Scenario:
    tpl = _tpl(language)
    success = next((str(s.slots["message"]) for s in uc.steps
                    if s.type == "result" and s.slots.get("message")), None)
    entities = sorted({str(p["entity"]) for p in uc.postconditions if p.get("entity")})
    words = [w for e in entities for w in ident_words(e)] + (text_words(success) if success else [])
    label = trigger_label(uc) or uc.title or uc.id
    return Scenario(id="", uc=uc.id, kind="main",
                    title=tpl["ts_title_main"].format(use_case=uc.title or uc.id),
                    given=tpl["ts_given_main"].format(actor=", ".join(uc.actors), label=label),
                    expected=success or tpl["ts_expect_main"], words=words)


def _exception(uc: UseCase, exc: Any, language: str) -> Scenario | None:
    tpl = _tpl(language)
    if exc.condition:
        given = tpl["ts_exception"].format(condition_text=exc.condition)
    elif exc.field:
        given = tpl["ts_given_field"].format(field=exc.field)
    else:
        given = tpl["ts_given_rule"]
    if getattr(exc, "when", ""):   # O4: the row says when the guard fires
        given = f"{given} {tpl['when_only'].format(when=exc.when)}"
    shown = (getattr(exc, "ui_text", "") or exc.outcome or "").strip()   # Q1-C: what the person sees, when the client says it
    if not shown and not getattr(exc, "status", 0):
        return None   # X4/4: no expected result known: the row is not written
    shown = shown or tpl["ts_rejected_http"].format(status=exc.status)
    if exc.no_data_change:
        shown = shown.rstrip(".")   # X4/2h: "...retrying.; no data changed"
    expected = tpl["ts_expect_exception" if exc.no_data_change else "ts_expect_outcome"].format(outcome=shown)
    return Scenario(id="", uc=uc.id, kind="exception",
                    title=(tpl["ts_title_exception"].format(id=exc.id, kind=exc.kind)
                           + (f" {tpl['when_only'].format(when=exc.when)}" if getattr(exc, "when", "") else "")),
                    given=given, expected=expected,
                    words=ident_words(exc.condition) + text_words(exc.outcome) + text_words(getattr(exc, "ui_text", "")))


def _boundaries(u: Understanding, uc: UseCase, rules: list[Rule], language: str) -> list[Scenario]:
    tpl = _tpl(language)
    out: list[Scenario] = []
    for field in dict.fromkeys(norm_target(i) for i in uc.inputs):
        field_rules = [r for r in rules_for_inputs(rules, {field}, uc.entity) if r.id in uc.rules]   # K4: own walk only
        lo = _bound(field_rules, LOWER_BOUNDS)
        hi = _bound(field_rules, UPPER_BOUNDS)
        rows: list[list] = []
        if lo is not None:
            rows += [[lo - 1, "rejected"], [lo, "accepted"]]
        if hi is not None:
            rows += [[hi, "accepted"], [hi + 1, "rejected"]]
        if rows:
            label = _target_label(u, field, [fid for r in field_rules for fid in r.facts], u.brief)  # M-1: the field's business label, not the code name
            out.append(Scenario(id="", uc=uc.id, kind="boundary", field=field, rows=rows,
                                title=tpl["ts_title_boundary"].format(field=label),
                                given=tpl["ts_boundary"].format(field=label),
                                expected=tpl["ts_expect_boundary"],
                                words=ident_words(field)))
    return out


def _roles(uc: UseCase, matrix: PermissionMatrix, language: str) -> list[Scenario]:
    tpl = _tpl(language)
    perm = _perm_actors(uc)
    if not perm:
        return []
    return [Scenario(id="", uc=uc.id, kind="role", field=role,
                     title=tpl["ts_title_role"].format(role=role), given=tpl["ts_role"].format(role=role),
                     expected=tpl["ts_expect_role"], words=ident_words(role))
            for role in matrix.roles if role not in perm]


def _states(uc: UseCase, machines: list[Any], language: str) -> list[Scenario]:
    tpl = _tpl(language)
    out: list[Scenario] = []
    for pre in uc.preconditions:
        if pre.get("kind") != "state":
            continue
        sm = next((m for m in machines if m.entity == pre.get("entity") and m.field == pre.get("field")), None)
        if sm is None or not pre.get("values"):  # I-4: no known `from` = any state is accepted, nothing to reject
            continue
        for state in sorted(s for s in sm.states if s not in (pre.get("values") or [])):
            out.append(Scenario(id="", uc=uc.id, kind="state", field=sm.field, rows=[[state]],
                                title=tpl["ts_title_state"].format(field=sm.field, state=state),
                                given=tpl["ts_state"].format(entity=sm.entity, state=state),
                                expected=tpl["ts_expect_state"],
                                words=ident_words(sm.field) + ident_words(state)))
    return out


def build_scenarios(u: Understanding, ucs: list[UseCase], rules: list[Rule], matrix: PermissionMatrix,
                    language: str = "en") -> dict[str, list[Scenario]]:
    """FA-TST-01: main, one per exception (permission excluded), boundary sets, role and state scenarios."""
    machines = build_state_machines(u, rules)
    out: dict[str, list[Scenario]] = {}
    for uc in ucs:
        items = [_main(uc, language)]
        if uc.kind == "command":
            items += [x for e in uc.exceptions if e.kind != "permission" and not e.stored and not e.preempted_by
                      and (x := _exception(uc, e, language)) is not None]
            items += _boundaries(u, uc, rules, language)
            items += _roles(uc, matrix, language)
            items += _states(uc, machines, language)
        out[uc.id] = []
        for s in items[:MAX_SCENARIOS]:
            s.id = f"TS-{uc.id}-{len(out[uc.id]) + 1:02d}"
            out[uc.id].append(s)
    return out


def scenario_words(s: Scenario, uc: UseCase, rules: list[Rule]) -> set[str]:
    """Words of a scenario, lower-cased, minus STOPWORDS, stemmed. Words were captured at build time because an
    exception scenario has no link back to its exception record; `uc` and `rules` are kept for the signature."""
    return {stem(w) for w in (x.lower() for x in s.words) if w not in STOPWORDS}


def related_tests(uc: UseCase, tests: Iterable[Fact]) -> list[Fact]:
    """Resolved call targets establish relevance independently of scenario name similarity."""
    reach = set(uc.reach)
    if uc.handler:
        reach.add(uc.handler)
    return sorted((t for t in tests if not reach.isdisjoint(t.attrs.get("targets") or [])),
                  key=lambda t: (t.path, t.start, t.key))


def mark_coverage(u: Understanding, ucs: list[UseCase], scenarios: dict[str, list[Scenario]]) -> None:
    """FA-TST-02: a test marks at most one scenario of each use case it reaches."""
    tests = u.facts_of("test.case")
    for uc in ucs:
        for s in scenarios.get(uc.id, []):
            s.covered_by.clear()
        for test in related_tests(uc, tests):
            words = test.attrs.get("words") or ident_words(str(test.attrs.get("name") or ""))
            raw = [str(w).lower() for w in words]
            negative = any(stem(w) in NEGATIVE_STEMS for w in raw)
            test_words = {stem(w) for w in raw if w not in STOPWORDS}
            best = None
            best_key = None
            for s in scenarios.get(uc.id, []):
                if negative and s.kind == "main":
                    continue
                sw = scenario_words(s, uc, [])
                ov = overlap(test_words, sw)
                if ov < MIN_OVERLAP:
                    continue
                key = (-ov, -jaccard(test_words, sw), s.id)
                if best_key is None or key < best_key:
                    best, best_key = s, key
            if best is not None:
                best.covered_by.append(test.key)
