"""Business rules merge (FA-RUL-01..05, PC-22) and entity state machines (FA section 4.4). Pure code, no model call."""
import ast
import re
from collections import defaultdict
from pathlib import Path
from typing import Any

from pydantic import BaseModel, ConfigDict, Field

from api.services.wiki.understanding.guards import guard_form
from api.services.wiki.understanding.branches import _lines, branch_when
from api.services.wiki.understanding.graph import class_facts
from api.services.wiki.understanding.labels import text_for_key
from api.services.wiki.understanding.lifecycle import scan_field
from api.services.wiki.understanding.model import Brief, Fact, Understanding, Unknown
from api.services.wiki.understanding.origins import guard_operands, transition_from
from api.services.wiki.understanding.reach import Reach
from api.services.wiki.understanding.textutil import ident_words, norm_name, norm_ws

# whole name parts only (snake_case or camelCase): `status`, `orderState`, `lifecycle_stage`; not `useState`,
# `statement`, `estate`, `status_code`, `statusCode`, `http_status`
_STATUS_WORD = re.compile(r"(?i)^(?:status|state|stage|phase|lifecycle)$")


class _StatusRe:
    """`STATUS_RE.search(name)`: true when a name part (split on `_`, `-`, `.` and camelCase) is a status word,
    unless the name is a status code (`status_code`, `statusCode`, `http_status`) or a hook (`useState`)."""

    @staticmethod
    def search(name: str) -> bool:
        text = str(name)
        parts = [p.lower() for p in re.findall(r"[A-Z]+(?![a-z])|[A-Z]?[a-z]+|\d+", text)]
        if not any(_STATUS_WORD.match(p) for p in parts):
            return False
        for i, p in enumerate(parts):
            if not _STATUS_WORD.match(p):
                continue
            prev = parts[i - 1] if i else ""
            nxt = parts[i + 1] if i + 1 < len(parts) else ""
            if nxt in ("code", "codes", "text", "line") or prev in ("http", "use", "exit", "return", "response", "error"):
                continue
            return True
        return False


STATUS_RE = _StatusRe()
LAYER_ORDER = ["api", "domain", "db", "ui"]
CLASS_ORDER = ["validation", "authorization", "state", "calculation", "integrity"]
SOURCE_ORDER = ["validation", "guard", "transition", "calculation"]
CURRENT_USER_SUBJECTS = ("currentUser", "principal")


class Rule(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    id: str = ""
    cap: str = ""
    cls: str = Field("", alias="class")
    source: str
    merge_key: str
    target: str | None = None
    constraint: str | None = None
    enforced_at: list[str] = Field(default_factory=list)
    values: dict[str, Any] = Field(default_factory=dict)
    message: str | None = None
    condition_text: str | None = None
    subjects: list[str] = Field(default_factory=list)
    entity: str | None = None
    field: str | None = None
    from_: list[str] = Field(default_factory=list, alias="from")
    to: str | None = None
    facts: list[str] = Field(default_factory=list)
    inconsistency: bool = False
    statement: str = ""
    negated: bool = False   # M5: a guard's condition_text is what must hold; the request is rejected when it is false
    code: str | None = None   # M5: the guard's "message" was an error code (`stale_revision`); never worded as a message
    collection: bool = False   # M2: the validated field is a list/set; its bounds count items, not characters
    owner: str = ""   # O6: merge owner of a validation (entity or class); two owners never share a statement or a flag
    when: str = ""   # O4: branch condition shared by every fact of a guard rule
    form: str | None = None   # P2: guard direction read from the source: "reject" | "hold" | "unknown"; None = not read
    user_message: str | None = None   # X1/B3: what every use case answers instead of the raised message (a catcher remaps it)
    user_status: int = 0   # X1/B3: the HTTP status of that answer
    dead_clauses: list[str] = Field(default_factory=list, exclude=True)   # X3/6: or-clauses a proven dedupe makes impossible, dropped from condition_text
    operands: dict[str, tuple[str, bool]] | None = Field(default=None, exclude=True)   # X6/4: guard operand -> (payload | db | other, read under a lock); None = not read yet
    clause: str = Field(default="", exclude=True)   # X7/2: the "when" clause of the statement ("" = none)
    missing: str | None = Field(default=None, exclude=True)   # X7/3: entity a `x is None` guard says is not found ("" = not that shape); None = not read yet
    missing_op: str = Field(default="", exclude=True)   # X8/4: "or" / "and" of a compound condition with a bare-local read part
    missing_parts: list[tuple[str, str]] = Field(default_factory=list, exclude=True)   # X8/4: (part source, entity or "") of that condition
    compound: bool = Field(default=False, exclude=True)   # X8/2: the condition is an `a or b` / `a and b`
    shown_as: list[str] = Field(default_factory=list)   # X1/B3: remaps that differ between use cases: `<outcome> on <UC>`
    unworded: bool = False  # the statement is the fixed "could not be worded" sentence; the condition is in condition_text


class StateMachine(BaseModel):
    entity: str
    field: str
    states: list[str] = Field(default_factory=list)
    initial: str | None = None
    transitions: list[dict[str, Any]] = Field(default_factory=list)
    final: list[str] = Field(default_factory=list)
    no_incoming: list[str] = Field(default_factory=list)
    free_in: list[str] = Field(default_factory=list)   # N4: ids of the use cases whose walk sets the field from input
    assign_fns: list[str] = Field(default_factory=list)   # N4: ids of the functions with a `state.assign` fact
    evidence: list[str] = Field(default_factory=list)   # N4: ids of the `state.assign` facts (citation)
    states_evidence: list[str] = Field(default_factory=list)   # N5: labels of the enumeration facts of the states
    initial_evidence: list[str] = Field(default_factory=list)   # N5: label of the fact that gave the initial value


def norm_target(t: str) -> str:
    return t.split(".")[-1].lower().replace("_", "")


def _fields(entity: Fact) -> list[dict]:
    return [x for x in entity.attrs.get("fields") or [] if isinstance(x, dict)]


def _strs(v: Any) -> list[str]:
    if v is None:
        return []
    if isinstance(v, str):
        return [v]
    return [str(x) for x in v]


def entity_of_target(u: Understanding, target: str) -> str | None:
    entities = u.facts_of("data.entity")
    names = {f.key for f in entities}
    if "." in target:
        prefix = target.rsplit(".", 1)[0]
        if prefix in names:
            return prefix
        by_table = sorted(f.key for f in entities if f.attrs.get("table") == prefix)
        if len(by_table) == 1:
            return by_table[0]
    want = norm_target(target)
    hits = sorted({f.key for f in entities for fld in _fields(f)
                   if norm_target(str(fld.get("name", ""))) == want})
    return hits[0] if len(hits) == 1 else None


def type_capabilities(u: Understanding, brief: Brief, entry_cap: dict[str, str] | None = None) -> dict[str, set[str]]:
    """K3: fact id -> codes of the capabilities whose entries reach a function that names the fact's class.
    O1: `entry_cap` (entry id -> capability of its use case) replaces the brief's grouping when given."""
    cf = class_facts(u.facts, u.functions, lambda p: _lines(u.root, p))
    entries = {e.id: e for e in u.entries}
    caps = ({c.code: c.entries for c in brief.capabilities} if entry_cap is None else
            {code: [eid for eid, c in entry_cap.items() if c == code] for code in set(entry_cap.values())})
    out: dict[str, set[str]] = defaultdict(set)
    for code, eids in caps.items():
        for eid in eids:
            e = entries.get(eid)
            for fid in (e.reach if e else []):
                for pair in u.type_uses.get(fid, []):
                    for f in cf.get((pair[0], pair[1]), []):
                        out[f.id].add(code)
    return out


COMPONENT_SHARE = 0.7   # O1: share of the entries of a component one capability needs to own the component


def _component_cap(u: Understanding, entry_cap: dict[str, str], comp: str) -> str | None:
    """The capability that owns a component: the only one with entries there, or one with >= 70 % of them."""
    counts: dict[str, int] = defaultdict(int)
    for e in u.entries:
        fn = u.functions.get(e.handler)
        meta = u.files.get(fn.path) if fn is not None else None
        if meta is not None and meta.component == comp and e.id in entry_cap:
            counts[entry_cap[e.id]] += 1
    total = sum(counts.values())
    if not total:
        return None
    code, n = max(counts.items(), key=lambda kv: (kv[1], kv[0]))
    return code if len(counts) == 1 or n / total >= COMPONENT_SHARE else None


def rule_capabilities(u: Understanding, brief: Brief, rule: Rule,
                      type_caps: dict[str, set[str]] | None = None,
                      entry_cap: dict[str, str] | None = None) -> list[str]:
    """M6/O1: codes of the capabilities a rule belongs to, first match: (1) the capability of the use cases whose
    walk reaches one of the rule's facts, when they agree (`entry_cap` = entry id -> capability of its use case);
    (2) the capability of the functions that name the rule's owner class (K3); (3) the capability that owns the
    component of the rule's file (the only one with entries there, or one with >= 70 %); (4) the capability that
    owns the rule's entity. The capability only files the rule: the use cases it applies to come from their walks,
    so a rule placed by (3) or (4) is never worded as part of an operation it is not on."""
    wanted = set(rule.facts)
    fns = {f.fn for f in u.facts if f.id in wanted and f.fn}
    caps_of = entry_cap if entry_cap is not None else {eid: c.code for c in brief.capabilities for eid in c.entries}
    codes = {caps_of[e.id] for e in u.entries if e.id in caps_of and fns & set(e.reach)}
    if len(codes) == 1:
        return sorted(codes)
    if u.type_uses:
        if type_caps is None:
            type_caps = type_capabilities(u, brief, entry_cap)
        codes = {c for fid in rule.facts for c in type_caps.get(fid, ())}
        if len(codes) == 1:
            return sorted(codes)
    comps = {m.component for f in u.facts if f.id in wanted and (m := u.files.get(f.path)) is not None}
    owners = {_component_cap(u, caps_of, c) for c in comps}
    if len(owners) == 1 and None not in owners:
        return sorted(owners)   # type: ignore[arg-type]
    if rule.entity:   # a rule on an entity no walk reaches (a column, a request field)
        ent = f"data.entity:{rule.entity}"
        by_entity = {c.code for c in brief.capabilities if ent in c.entities}
        if len(by_entity) == 1:
            return sorted(by_entity)
    return []


def field_words(target: str) -> str:
    """L4: the field of a validation target, last segment, as words (`TaskCreate.due_at` -> `Due at`)."""
    words = " ".join(ident_words(str(target).split(".")[-1]))
    return words[:1].upper() + words[1:]


def _bounds(constraints: dict[str, Any], low: str, high: str) -> tuple[Any, Any]:
    lo, hi = constraints.get(low), constraints.get(high)
    rng = constraints.get("range") if low == "min" else None
    if isinstance(rng, (list, tuple)) and len(rng) == 2:
        lo, hi = rng
    elif isinstance(rng, dict):
        lo, hi = rng.get("min", lo), rng.get("max", hi)
    return lo, hi


_COLLECTION_RE = re.compile(r"\b(?:list|List|set|Set|tuple|Tuple|frozenset)\[|\[\]|Array<|\bcon(?:list|set)\b")


def is_collection(quote: str | None) -> bool:
    """M2: the source line of a validation shows a collection type, so its length bounds count items."""
    return bool(quote and _COLLECTION_RE.search(quote))


def validation_text(target: str, constraints: dict[str, Any], constraint: str, message: str | None = None,
                    field: str | None = None, collection: bool = False) -> str:
    """L4 wording of a validation: the fact's message (first letter upper-cased); else built from the constraint,
    merging the min and max of the same target (`constraints` = constraint -> value of that target). Never a raw
    key such as `TaskCreate.title.max_length`."""
    if message and str(message).strip():
        text = str(message).strip()
        return text[:1].upper() + text[1:]
    name = field or field_words(target)
    if constraint in ("min_length", "max_length", "min", "max") and collection:
        lo, hi = _bounds(constraints, "min_length", "max_length")
        if lo is None and hi is None:
            lo, hi = _bounds(constraints, "min", "max")
        unit = " items"
    elif constraint in ("min_length", "max_length"):
        lo, hi = _bounds(constraints, "min_length", "max_length")
        unit = " items" if collection else " characters long"
    elif constraint in ("min", "max", "range"):
        lo, hi = _bounds(constraints, "min", "max")
        unit = ""
    else:
        lo = hi = None
        unit = ""
    if constraint in ("min_length", "max_length", "min", "max", "range"):
        if collection and constraint in ("min_length", "max_length", "min", "max"):   # M2
            if lo is not None and hi is not None:
                return f"{name} may contain between {lo} and {hi} items"
            if lo is not None:
                return f"{name} may contain at least {lo} items"
            if hi is not None:
                return f"{name} may contain at most {hi} items"
        if lo is not None and hi is not None:
            return f"{name} must be between {lo} and {hi}{unit}"
        if lo is not None:
            return f"{name} must be at least {lo}{unit}"
        if hi is not None:
            return f"{name} must be at most {hi}{unit}"
        return f"{name} has a {'length' if 'length' in constraint else 'value'} limit"
    if constraint == "pattern":
        return f"{name} must match the required format"
    if constraint == "required":
        return f"{name} is required"
    if constraint == "email":
        return f"{name} must be a valid email address"
    if constraint == "unique":
        return f"{name} must be unique"
    return f"{name} must pass its {' '.join(ident_words(constraint)) or 'validation'} check"


def _owner(u: Understanding, raw: str) -> str:
    """M1: the merge owner of a validation target: the data entity its prefix names (by name or table), else the
    prefix itself (the class `LoginRequest` of `LoginRequest.password`); `""` for a bare field name. Two classes
    never share an owner, so their facts never merge; the entity guessed from a field name is not a link."""
    if "." not in raw:
        return ""
    prefix = raw.rsplit(".", 1)[0]
    entities = u.facts_of("data.entity")
    if prefix in {f.key for f in entities}:
        return prefix
    by_table = sorted(f.key for f in entities if f.attrs.get("table") == prefix)
    return by_table[0] if len(by_table) == 1 else prefix


def _value_key(v: Any) -> tuple[str, ...]:
    """O6: `100`, `'100'`, `[0, 100]` and `0 to 100` are the same bound; compare the numbers, else the text."""
    nums = re.findall(r"(?<!\d)-?\d+(?:\.\d+)?", str(v))
    return tuple(str(float(n)) for n in nums) if nums else (str(v).strip().lower(),)


def _resolved(u: Understanding, message: str, path: str) -> str:
    """H-h1: a message that is a catalogue key (`a.b`) is the text the catalogue gives it; an unknown key stays."""
    if re.fullmatch(r"[A-Za-z_][\w\-]*(?:\.[\w\-]+)+", message.strip()):
        hit = text_for_key(u, message.strip(), "en", path)
        if hit and hit[0].strip():
            return hit[0].strip()
    if re.fullmatch(r"[A-Za-z][a-z0-9]+(?:[A-Z][a-z0-9]+)+", message.strip()):   # X4/2c: a CamelCase constant is words, not a statement
        words = ident_words(message.strip())
        return " ".join([words[0].capitalize(), *words[1:]])
    return message


def _validation_rules(u: Understanding, facts: list[Fact]) -> tuple[list[Rule], list[tuple[str, str]]]:
    # M1: one rule per (owner class or entity, field, constraint); a bare field name joins the only owned group
    # with the same field and constraint, else stays a name-only group.
    groups: dict[tuple[str, str, str, str], list[Fact]] = defaultdict(list)
    for f in facts:
        raw = str(f.attrs.get("target", ""))
        cons = str(f.attrs.get("constraint", ""))
        # X10/4: a custom check says what it tests only in its message: two checks with other messages are two rules
        msg = norm_ws(str(f.attrs.get("message") or "")).lower() if cons == "custom" else ""
        groups[(_owner(u, raw), norm_target(raw), cons, msg)].append(f)
    for key in [k for k in groups if not k[0]]:
        same = [k for k in groups if k[0] and k[1:3] == key[1:3]]
        if len(same) == 1:
            groups[same[0]].extend(groups.pop(key))
    out: list[Rule] = []
    flags: list[tuple[str, str]] = []
    siblings: dict[tuple[str, str], dict[str, Any]] = defaultdict(dict)   # L4: constraint -> value of one target
    for (ent, tgt, cons, _msg), fs in groups.items():
        for layer in LAYER_ORDER:
            hit = next((f.attrs["value"] for f in fs if f.attrs.get("layer") == layer and "value" in f.attrs), None)
            if hit is not None:
                siblings[(ent, tgt)].setdefault(cons, hit)
                break
    for (_ent, target, constraint, _msg), fs in sorted(groups.items()):
        layers = sorted({str(f.attrs.get("layer", "")) for f in fs})
        values: dict[str, Any] = {}
        for f in fs:
            if "value" in f.attrs:
                values.setdefault(str(f.attrs.get("layer", "")), f.attrs["value"])
        mfact = next((f for layer in LAYER_ORDER for f in fs if f.attrs.get("layer") == layer and f.attrs.get("message")), None)
        message = _resolved(u, str(mfact.attrs["message"]), mfact.path) if mfact else None
        entity = entity_of_target(u, str(fs[0].attrs.get("target", ""))) or None
        collection = any(is_collection(f.quote) for f in fs)
        inconsistent = bool(_ent) and len({_value_key(v) for v in values.values()}) > 1   # O6: layers of one owner only
        if inconsistent:
            flags.append((target, constraint))
        out.append(Rule(
            cls="integrity" if layers == ["db"] else "validation", source="validation",
            merge_key=f"{target}:{constraint}", target=target, constraint=constraint, enforced_at=layers,
            values=values, message=message, entity=entity, facts=sorted(f.id for f in fs),
            inconsistency=inconsistent, collection=collection, owner=_ent,
            statement=validation_text(str(fs[0].attrs.get("target", "")), siblings[(_ent, target)], constraint,
                                      message, collection=collection)))
    return out, flags


_CATCH_RES = (re.compile(r"^\s*except\s*\(?([\w.,\s]+?)\)?\s*(?:as\s+\w+\s*)?:"),
              re.compile(r"^\s*(?:\}\s*)?catch\s*\(\s*([\w.|\s]+?)\s+\w+\s*\)"),
              re.compile(r"^\s*exc\s+is\s+([\w.]+)\s*$"),
              re.compile(r"^\s*isinstance\(\s*exc\s*,\s*\(?([\w.,\s]+?)\)?\s*\)\s*$"))


def caught_types(f: Fact) -> set[str]:
    """M3: exception types a throwing guard fact catches (an `except X` clause, `exc is X`, `isinstance(exc, X)`),
    last dotted segment; empty for any other fact. Such a fact maps an error; it is no rule of its own."""
    if f.kind != "rule.guard" or f.attrs.get("outcome") != "throw":
        return set()
    for text, res in ((f.quote, _CATCH_RES[:2]), (str(f.attrs.get("condition_text") or ""), _CATCH_RES[2:])):
        for rx in res:
            if m := rx.match(text):
                return {t.strip().split(".")[-1] for t in re.split(r"[,|]", m.group(1)) if t.strip()}
    return set()


_CODE_RE = re.compile(r"^[a-z0-9]+(?:[_.][a-z0-9]+)+$")


def is_code(message: str | None) -> bool:
    """M5: an error code such as `stale_revision` or `auth.invalid_token`, not a text for a person."""
    return bool(message and _CODE_RE.match(str(message).strip()))


def _stated_condition(recorded: str | None, forms: list[str]) -> str | None:
    """X10/2: the condition a guard rule states. The source form (`forms`, the longest one) replaces the recorded condition,
    except when the recorded one states strictly more comparisons: a part-by-part form that drops some of them does not
    replace the fuller condition."""
    src = max(forms, key=len, default="")
    if not src or not recorded:
        return src or recorded

    def comparisons(cond: str) -> set[str] | None:
        try:
            tree = ast.parse(cond.strip(), mode="eval")
        except SyntaxError:
            return None
        return {ast.unparse(n) for n in ast.walk(tree) if isinstance(n, ast.Compare)}

    have, want = comparisons(src), comparisons(recorded)
    return recorded if have is not None and want is not None and want > have else src


def site_operands(reach: Reach, fact: Fact, condition: str | None) -> dict[str, tuple[str, bool]]:
    """Prefer the source condition when the recorded one is prose (Z2/2)."""
    if condition and condition != fact.attrs.get("condition_text"):
        source = fact.model_copy(update={"attrs": {**fact.attrs, "condition_text": condition}})
        if ops := guard_operands(reach, source):
            return ops
    return guard_operands(reach, fact)


def _guard_rules(u: Understanding, facts: list[Fact]) -> list[Rule]:
    facts = [f for f in facts if not caught_types(f)]
    roles = {f.key for f in u.facts_of("auth.role")}
    groups: dict[tuple, list[Fact]] = defaultdict(list)
    reach = Reach(u, set(), u.edges)
    for f in facts:
        recorded = norm_ws(str(f.attrs.get("condition_text") or ""))
        form, source = guard_form(u.root, f.path, f.start, f.end)
        stated = (_stated_condition(recorded, [source]) if form else recorded) or recorded
        # NW5: identical conditions can refer to different reads. Resolve before picking a representative.
        origins = tuple(sorted(site_operands(reach, f, stated).items()))
        groups[(recorded.lower(), str(f.attrs.get("message") or ""), _site_status(u, f),
                stated, form, origins)].append(f)
    out: list[Rule] = []
    for (cond, msg, _status, stated, form, origins), fs in sorted(groups.items()):
        subjects = sorted({str(s) for f in fs for s in f.attrs.get("subjects") or []})
        if any(STATUS_RE.search(s) for s in subjects):
            cls = "state"
        elif any(s in roles or s in CURRENT_USER_SUBJECTS for s in subjects):
            cls = "authorization"
        else:
            cls = "validation"
        code = msg if is_code(msg) else None
        whens = {branch_when(u.root, f.path, f.start, fn.start, str(f.attrs.get("condition_text") or ""))
                 if (fn := u.functions.get(f.fn or "")) is not None else "" for f in fs}
        out.append(Rule(
            when=whens.pop() if len(whens) == 1 else "",   # O4: only when every fact sits in the same branch
            cls=cls, source="guard", merge_key=f"{cond}|{msg}", message=None if code else (msg or None), code=code,
            condition_text=stated or None, operands=dict(origins),
            negated=form == "hold", form=form or "unknown",
            subjects=subjects, facts=sorted(f.id for f in fs), statement=(None if code else msg) or cond))
    return out


def _field_universe(u: Understanding, entity: str, field: str) -> list[str]:
    """The values of the enumeration of `entity.field` (declared type, then `<table>.<field>`, then `<Entity><field>`)."""
    enums = {f.key: f for f in u.facts_of("data.enum")}
    by_flat = {_flat(k): k for k in enums}
    ents = [e for e in u.facts_of("data.entity") if e.key == entity]
    tables = {str(e.attrs["table"]) for e in ents if e.attrs.get("table")}
    for ent in ents:
        for item in _fields(ent):
            if _flat(str(item.get("name", ""))) != _flat(field):
                continue
            hit = _enum_name(item.get("type"))
            hit = hit if hit in enums else next((f"{t}.{item.get('name')}" for t in sorted(tables)
                                                  if f"{t}.{item.get('name')}" in enums), "")
            hit = hit or by_flat.get(_flat(entity + str(item.get("name", ""))), "")
            if hit:
                return [str(v) for v in enums[hit].attrs.get("values") or []]
    seen: list[str] = []   # no enumeration: the states the code itself names (transitions, the column default)
    for f in u.facts_of("rule.state_transition"):
        if f.attrs.get("entity") == entity and _flat(str(f.attrs.get("field", ""))) == _flat(field):
            seen += [*_strs(f.attrs.get("from")), str(f.attrs.get("to", ""))]
    for c in u.facts_of("data.column"):
        if c.attrs.get("table") in tables and c.attrs.get("default") is not None and _flat(c.key.split(".")[-1]) == _flat(field):
            seen.append(str(c.attrs["default"]))
    return list(dict.fromkeys(x for x in seen if x and _PLAIN_STATE.fullmatch(x)))


def _transition_rules(facts: list[Fact], origins: dict[str, list[str]] | None = None) -> list[Rule]:
    """G: a transition the extraction gave without `from` takes the from-states the code proves (origins), else none."""
    groups: dict[tuple, list[Fact]] = defaultdict(list)
    keyed = lambda f: (str(f.attrs.get("entity", "")), _flat(str(f.attrs.get("field", ""))))
    literal = {keyed(f) for f in facts if "(" not in str(f.attrs.get("to", ""))}
    for f in facts:
        if "(" in str(f.attrs.get("to", "")) and keyed(f) not in literal:
            continue   # X3/8c: every value the field is given is computed (`datetime.now(..)`): not a state field
        frm = tuple(_strs(f.attrs.get("from"))) or tuple((origins or {}).get(f.id, ()))
        key = (str(f.attrs.get("entity", "")), str(f.attrs.get("field", "")), frm, str(f.attrs.get("to", "")))
        groups[key].append(f)
    out: list[Rule] = []
    for (entity, field, frm, to), fs in sorted(groups.items()):
        out.append(Rule(
            cls="state", source="transition", merge_key=f"{entity}.{field}:{'|'.join(frm)}->{to}",
            entity=entity, field=field, from_=list(frm), to=to, facts=sorted(f.id for f in fs),
            statement=(f"{entity}.{field} may change from {'|'.join(frm)} to {to}" if frm else f"{entity}.{field} is set to {to}")))
    return out


def _calculation_rules(u: Understanding, facts: list[Fact]) -> list[Rule]:
    groups: dict[str, list[Fact]] = defaultdict(list)
    for f in facts:
        groups[str(f.attrs.get("target", ""))].append(f)
    out: list[Rule] = []
    for target, fs in sorted(groups.items()):
        expr = str(fs[0].attrs.get("expression_text") or "")
        out.append(Rule(
            cls="calculation", source="calculation", merge_key=target, target=target,
            entity=entity_of_target(u, target), facts=sorted(f.id for f in fs),
            statement=f"{target} = {expr}" if expr else target))
    return out


def merge_rules(u: Understanding, brief: Brief) -> tuple[list[Rule], list[Unknown]]:
    facts = sorted(u.facts, key=lambda f: (f.id, f.path, f.start))
    validations, flags = _validation_rules(u, [f for f in facts if f.kind == "rule.validation"])
    moves = [f for f in facts if f.kind == "rule.state_transition"]
    reach = Reach(u, set(), u.edges) if any(not _strs(f.attrs.get("from")) for f in moves) else None
    origins = {f.id: transition_from(reach, f, _field_universe(u, str(f.attrs.get("entity", "")), str(f.attrs.get("field", ""))))
               for f in moves if reach is not None and not _strs(f.attrs.get("from"))}
    rules = (validations + _guard_rules(u, [f for f in facts if f.kind == "rule.guard"])
             + _transition_rules(moves, origins)
             + _calculation_rules(u, [f for f in facts if f.kind == "rule.calculation"]))
    rules.sort(key=lambda r: (CLASS_ORDER.index(r.cls), SOURCE_ORDER.index(r.source), r.merge_key))

    rules = _merge_same_statement(rules, u)
    counters: dict[str, int] = defaultdict(int)
    from api.services.wiki.understanding.fn_usecases import entry_capabilities   # M6: use cases are built after rules
    entry_cap = entry_capabilities(u, brief)
    type_caps = type_capabilities(u, brief, entry_cap) if u.type_uses else {}
    for r in rules:
        codes = rule_capabilities(u, brief, r, type_caps, entry_cap)
        r.cap = codes[0] if len(codes) == 1 else "GEN"
        counters[r.cap] += 1
        r.id = f"BR-{r.cap}-{counters[r.cap]:02d}"

    unknowns: list[Unknown] = []
    base = sum(1 for k in brief.unknowns if k.kind == "rule_inconsistency")
    for r in rules:
        if not r.inconsistency:
            continue
        n = base + len(unknowns) + 1
        unknowns.append(Unknown(
            id=f"unk-rule_inconsistency-{n}", kind="rule_inconsistency",
            subject=f"{r.target}:{r.constraint}", status="open", evidence=list(r.facts),
            question=f"Which value or layer is correct for {r.target} {r.constraint}?"))
    return rules, unknowns


_RAISE_STATUS = re.compile(r"status_code\s*=\s*(\d{3})|HTTPException\(\s*(\d{3})")


def _site_status(u: Understanding, f: Fact) -> str:
    """X5/2a: the HTTP status a raise site answers with: the fact's `status`, else the one written on its own lines; '' when none."""
    got = f.attrs.get("status")
    if got is None and (m := _RAISE_STATUS.search(" ".join(_lines(u.root, f.path)[max(f.start - 1, 0):f.end + 1]))):
        got = m.group(1) or m.group(2)
    return "" if got is None else str(got)


def _site_key(u: Understanding | None, r: Rule) -> tuple:
    """X5/2a: what must be equal besides the message for two guard rules to be one rule: the normalised condition and the
    status of their raise sites. Rules with no condition (validations) have an empty key."""
    if r.source != "guard" or u is None:
        return ()
    from api.services.wiki.understanding.fn_usecases import _norm_cond   # fn_usecases imports this module
    cond = _norm_cond(r.condition_text or "") if r.condition_text else None
    statuses = {st for fid in r.facts if (f := u.fact(fid)) is not None and (st := _site_status(u, f))}
    # Preserve receiver normalization for ordinary guards. A database read (including which
    # operand is locked) is site-specific evidence and cannot be borrowed by another guard.
    reads = tuple(sorted((k, locked) for k, (origin, locked) in (r.operands or {}).items() if origin == "db"))
    return (cond if cond is not None else norm_ws(r.condition_text or "").lower(), frozenset(statuses), r.form, reads)


_OWNER_SUFFIX = re.compile(r"(?:Create|Update|Patch|Read|Request|Response|Payload|Body|Input|Out|In|Base|Schema|Model)$")


def _owner_entity(r: Rule) -> str:
    """X6/6a: the entity a validation's class belongs to (`TaskCreate`, `TaskUpdate` -> `Task`): X4/3 merged equal statements
    across owners, so "Task title at least 1 character" joined `GoalCreate.title` and left the Field Limits table.
    '' for a rule with no owner (and for any rule that is not a validation)."""
    return _OWNER_SUFFIX.sub("", r.owner).lower() if r.source == "validation" and r.owner else ""


def _merge_same_statement(rules: list[Rule], u: Understanding | None = None) -> list[Rule]:
    """X4/3: two rules of one class with the same normalised statement, target and constraint are one rule (the first
    in catalogue order, so the lower id; the other's facts, layers and values join it). No id exists yet, so no
    reference needs redirecting. A rule with an inconsistency flag or no statement is never merged.
    X5/2a: two guard rules merge only when message, status and normalised condition are all equal."""
    out: list[Rule] = []
    at: dict[tuple, int] = {}
    for r in rules:
        text = norm_ws(r.statement or "").lower().rstrip(".")
        if not text or r.inconsistency or r.unworded:
            out.append(r)
            continue
        key = (r.cls, r.source, text, norm_target(r.target or ""), r.constraint or "", _site_key(u, r), _owner_entity(r))
        if key not in at:
            at[key] = len(out)
            out.append(r)
            continue
        first = out[at[key]]
        first.facts = sorted({*first.facts, *r.facts})
        first.enforced_at = sorted({*first.enforced_at, *r.enforced_at})
        for layer, v in r.values.items():
            first.values.setdefault(layer, v)
    return out


_PLAIN_STATE = re.compile(r"[A-Za-z0-9_\- ]+")
_NOT_STATE = {"none", "null", "true", "false", "undefined"}


def _flat(name: str) -> str:
    return re.sub(r"[^a-z0-9]", "", name.lower())


def _enum_name(typ: Any) -> str:
    """N2b: the enum name inside a declared type (`Optional[X]`, `X | None`, `Mapped[X]`)."""
    t = str(typ or "")
    t = re.sub(r"\b(?:Optional|Mapped)\[", "", t).replace("]", "")
    return next((p.strip() for p in t.split("|") if p.strip() not in ("", "None")), "")


def sources_of(u: Understanding) -> dict[str, str]:
    """X3/8: the text of the Python source files of the repository (tests excluded)."""
    out: dict[str, str] = {}
    for path, meta in u.files.items():
        if path.endswith(".py") and meta.kind == "code" and not meta.is_test:
            try:
                out[path] = (Path(u.root) / path).read_text(encoding="utf-8")
            except (OSError, UnicodeDecodeError):
                continue
    return out


def build_state_machines(u: Understanding, rules: list[Rule]) -> list[StateMachine]:
    """N1: one machine per (entity key, field); the entity facts of every file that declares the entity are merged.
    N2: states come from an enumeration (declared type, then `<table>.<field>`, then `<Entity><field>`), in source
    order. N3: a transition to a value that is not plain text (`datetime.now(UTC)`, `None`) is dropped."""
    enums: dict[str, list[Fact]] = defaultdict(list)
    for f in u.facts_of("data.enum"):
        enums[f.key].append(f)
    by_flat = {_flat(k): k for k in enums}
    columns = u.facts_of("data.column")
    assigns = [f for f in u.facts_of("state.assign") if not f.attrs.get("on_create")]
    groups: dict[str, list[Fact]] = defaultdict(list)
    for ent in sorted(u.facts_of("data.entity"), key=lambda f: (f.key, f.path, f.start)):
        groups[ent.key].append(ent)
    out: list[StateMachine] = []
    sources: dict[str, str] | None = None
    for key, ents in groups.items():
        fields: dict[str, list[tuple[Fact, dict]]] = {}
        for ent in ents:
            for item in _fields(ent):
                fields.setdefault(_flat(str(item.get("name", ""))), []).append((ent, item))
        tables = {str(e.attrs["table"]) for e in ents if e.attrs.get("table")}
        for flat, items in fields.items():
            name = str(items[0][1].get("name", ""))
            trs: list[dict[str, Any]] = []
            for r in rules:
                if r.source != "transition" or r.entity != key or _flat(str(r.field)) != flat:
                    continue
                if str(r.to).strip().lower() in _NOT_STATE or not _PLAIN_STATE.fullmatch(str(r.to)):
                    continue
                for frm in r.from_ or [None]:
                    trs.append({"from": frm, "to": r.to, "use_cases": [], "rule": r.id})
            enum_keys: list[str] = []
            for _ent, item in items:
                hit = _enum_name(item.get("type"))
                hit = hit if hit in enums else next((f"{t}.{item.get('name')}" for t in sorted(tables)
                                                      if f"{t}.{item.get('name')}" in enums), "")
                hit = hit or by_flat.get(_flat(key + str(item.get("name", ""))), "")
                if hit and hit not in enum_keys:
                    enum_keys.append(hit)
            # I-12 (FA-STM-01) and N3: a status-named field, or a field with an enumeration and a transition
            if not (STATUS_RE.search(name) or (enum_keys and trs)):
                continue
            enum_facts = [f for k in enum_keys for f in enums[k]]
            states = list(dict.fromkeys(str(v) for f in enum_facts for v in f.attrs.get("values") or []))
            extra = sorted({s for t in trs for s in (t["from"], t["to"]) if s and s not in states})
            states = states + extra if enum_facts else extra
            col = next((c for c in columns if c.attrs.get("table") in tables and c.attrs.get("default") is not None
                        and norm_name(c.key.split(".")[-1]) == norm_name(name)), None)
            default_fact = col
            initial = col.attrs.get("default") if col else None
            for ent, item in sorted(items, key=lambda p: p[0].path):
                if initial is None and item.get("default") is not None:
                    initial, default_fact = item.get("default"), ent
            initial = str(initial) if initial is not None else None
            mine = [f for f in assigns if f.attrs.get("entity") == key and _flat(str(f.attrs.get("field", ""))) == flat]
            if not (states or trs or initial):
                continue
            states_evidence = [f.label for f in enum_facts]
            if not enum_facts:   # X3/8: no enumeration: the literals the code assigns, compares and passes, and their order
                srcs = sources if sources is not None else sources_of(u)
                sources = srcs
                code = scan_field(srcs, key, name)
                for lit, at in code.states.items():
                    if lit not in states and _PLAIN_STATE.fullmatch(lit) and lit.lower() not in _NOT_STATE:
                        states.append(lit)
                        states_evidence.append(f"{at.rsplit(':', 1)[0]}:{at.rsplit(':', 1)[1]}-{at.rsplit(':', 1)[1]}")
                have = {(t["from"], t["to"]) for t in trs}
                for a, b, at in code.edges:
                    if a in states and b in states and (a, b) not in have:
                        have.add((a, b))
                        line = at.rsplit(":", 1)[1]
                        trs.append({"from": a, "to": b, "use_cases": [], "rule": "", "cite": f"{at}-{line}"})
            leaving = {t["from"] for t in trs}
            arriving = {t["to"] for t in trs}
            out.append(StateMachine(
                entity=key, field=name, states=states, initial=initial, transitions=trs,
                final=[s for s in states if s not in leaving],
                no_incoming=[s for s in states if s not in arriving and s != initial],
                assign_fns=sorted({str(f.fn) for f in mine if f.fn}), evidence=sorted(f.id for f in mine),
                states_evidence=states_evidence,
                initial_evidence=[default_fact.label] if default_fact and initial else []))
    return out


def _code_text(u: Understanding, r: Rule) -> str:
    """X8/1: the rule's condition and the expression of its facts: the code text a state name may be matched against."""
    facts = (u.fact(fid) for fid in r.facts)
    return " ".join([r.condition_text or "", *(str(f.attrs.get(k) or "") for f in facts if f is not None for k in ("condition_text", "expression_text"))])


def state_dependent_rules(u: Understanding, rules: list[Rule], sm: StateMachine) -> list[Rule]:
    """N6: guards and calculations that belong to the machine (the rule's entity is the machine's entity, a subject
    names it as a variable, or its facts lie in a function that touches the entity) and whose condition names the
    field as a whole word or compares with one of the states in quotes. Sorted by id, at most 12."""
    ent_fns = {f.fn for f in u.facts_of("data.effect") if f.fn and f.attrs.get("entity") == sm.entity}
    fact_fn = {f.id: f.fn for f in u.facts if f.kind.startswith("rule.")}
    flat_ent = _flat(sm.entity)
    word = re.compile(rf"(?<![A-Za-z0-9_]){re.escape(sm.field)}(?![A-Za-z0-9_])", re.I)
    quoted = [re.compile(rf"""["']{re.escape(st)}["']""") for st in sm.states]
    out: list[Rule] = []
    for r in rules:
        if r.source not in ("guard", "calculation") or r.id in {x.id for x in out}:
            continue
        mine = (r.entity == sm.entity or any(_flat(str(x).split(".")[0]) == flat_ent for x in r.subjects)
                or any(fact_fn.get(fid) in ent_fns for fid in r.facts))
        text = _code_text(u, r)   # X8/1: code only; the statement is the model's words
        if mine and (word.search(text) or any(q.search(text) for q in quoted)):
            out.append(r)
    return sorted(out, key=lambda r: r.id)[:12]


def label_transitions(machines: list[StateMachine], use_cases: Any) -> None:
    """Fills each transition's use_cases: ids of the use cases whose `rules` contain its rule id; and `free_in`: ids of
    the use cases whose walk holds a function that sets the field from input (N4)."""
    cases = list(use_cases)
    for m in machines:
        for t in m.transitions:
            t["use_cases"] = sorted(uc.id for uc in cases if t["rule"] and t["rule"] in uc.rules)
        m.free_in = sorted(uc.id for uc in cases if set(m.assign_fns) & set(getattr(uc, "reach", [])))


def _state_id(name: str, ids: dict[str, str]) -> str:
    """Mermaid-safe state id (M-12); the original text is shown through a quoted description."""
    return ids.setdefault(name, f"s{len(ids) + 1}")


def _mm(text: str) -> str:
    return " ".join(str(text).replace('"', "'").replace(":", " ").replace(chr(10), " ").split())


def render_state_diagram(sm: StateMachine, titles: dict[str, str]) -> str:
    lines = ["```mermaid", "stateDiagram-v2"]
    ids: dict[str, str] = {}
    names = [s for s in sm.states]
    for t in sm.transitions:
        names += [x for x in (t["from"], t["to"]) if x]
    if sm.initial:
        names.append(sm.initial)
    plain = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")

    def ref(name: str) -> str:
        return name if plain.fullmatch(name) else _state_id(name, ids)

    for name in dict.fromkeys(names):
        if not plain.fullmatch(name):
            lines.append(f'    state "{_mm(name)}" as {ref(name)}')
    if sm.initial:
        lines.append(f"    [*] --> {ref(sm.initial)}")
    drawn = [t for t in sm.transitions if t["from"]]   # G: a transition with no proven origin has no edge
    edged = {x for t in drawn for x in (t["from"], t["to"])} | ({sm.initial} if sm.initial else set())
    for name in dict.fromkeys(n for n in names if n not in edged):
        lines.append(f'    state "{_mm(name)}" as {ref(name)}')   # a state with no edge is still drawn
    body = []
    for t in drawn:
        label = _mm(", ".join(titles.get(uc, uc) for uc in t["use_cases"]) or t["rule"])
        body.append(f"    {ref(t['from'])} --> {ref(t['to'])}" + (f" : {label}" if label else ""))
    lines.extend(sorted(body))
    lines.append("```")
    return chr(10).join(lines)
