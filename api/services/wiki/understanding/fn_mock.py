"""T1: a low-fidelity mock screen built by code from the facts of one screen. No model call.

`render_mock` returns ONE line of HTML (inline styles only: no class, style tag, script, image or event attribute);
every text taken from the repository goes through `html.escape`. `mock_table` is the compact element table that
goes under the mock, so the mock itself stays clean.
"""
import html
import re
from collections.abc import Callable, Sequence
from dataclasses import dataclass, field

from api.services.wiki.understanding.fn_rules import Rule, is_code, norm_target
from api.services.wiki.understanding.fn_usecases import UseCase, rules_for_inputs
from api.services.wiki.understanding.labels import screen_name, text_for_key
from api.services.wiki.understanding.model import Fact, Understanding
from api.services.wiki.understanding.ui_errors import cut_expression, enable_info
from api.services.wiki.understanding.textutil import condition_words, ident_words, placeholders_in_words

MAX_HINTS = 6
MAX_ACTIONS = 6
MAX_RULE_LEN = 90
LIST_ROWS = 3
UI_EXTS = (".tsx", ".jsx", ".vue", ".svelte", ".html", ".ts", ".js")
_HINT_ROLES = ("hint", "help", "description")
_CONTROLS = {"textarea": "textarea", "select": "select", "dropdown": "select", "combobox": "select",
             "checkbox": "checkbox", "switch": "checkbox", "toggle": "checkbox", "radio": "radio",
             "date": "date", "datetime": "date", "datetime-local": "date", "number": "number",
             "password": "password"}
_FRAME = "max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"
_FULL = "width:100%;box-sizing:border-box"


def esc(text: object) -> str:
    return html.escape(placeholders_in_words(" ".join(str(text or "").split())), quote=True)   # X4/2b


def control_of(raw: object) -> str:
    """Drawn control of a `ui.field` control word: textarea, select, checkbox, radio, date, number, password, text."""
    return _CONTROLS.get(str(raw or "").strip().lower(), "text")


@dataclass
class MockField:
    name: str
    label: str
    control: str
    required: bool
    rules: list[str]            # rule ids
    statements: list[str]       # worded, short statements (at most 2)
    use_cases: list[str]
    fact: str                   # citation label
    disabled: str = ""           # H-h2: the expression of the control's `disabled=` prop


@dataclass
class MockAction:
    label: str
    primary: bool
    condition: str
    use_cases: list[str]
    fact: str
    prop: str = ""               # X5/3: "disabled" when the expression is the control's `disabled=` prop; "" / "enabled": it enables


@dataclass
class MockScreen:
    key: str
    label: str
    route: str
    headings: list[str] = field(default_factory=list)
    hints: list[str] = field(default_factory=list)
    fields: list[MockField] = field(default_factory=list)
    actions: list[MockAction] = field(default_factory=list)
    columns: list[str] = field(default_factory=list)
    is_list: bool = False
    labels: list[str] = field(default_factory=list)   # citation labels (screen file)

    @property
    def weight(self) -> int:
        return len(self.fields) + len(self.actions)


def screen_files(u: Understanding, key: str) -> set[str]:
    bare = re.sub(r"^screen[:.]", "", str(key))
    out = {s.path for s in u.facts_of("ui.screen") if s.key in (key, bare)}
    for fn in u.functions.values():
        if fn.path.endswith(UI_EXTS) and (fn.name in (key, bare) or fn.qualified.endswith(f"::{bare}")):
            out.add(fn.path)
    return out


def screen_facts(u: Understanding, key: str, kind: str) -> list[Fact]:
    """Facts of a kind that belong to the screen, in source order: bound by `screen`, or in a file of the screen
    and not bound to another screen."""
    files = screen_files(u, key)
    bare = re.sub(r"^screen[:.]", "", str(key))
    out = [f for f in u.facts_of(kind)
           if f.attrs.get("screen") in (key, bare) or (f.path in files and not f.attrs.get("screen"))]
    return sorted(out, key=lambda f: (f.path, f.start, f.id))


def _text(u: Understanding, f: Fact, key_attr: str, text_attr: str, language: str) -> str:
    key = f.attrs.get(key_attr)
    hit = text_for_key(u, str(key), language, f.path) if key else None
    return str(hit[0]) if hit else str(f.attrs.get(text_attr) or "")


def _bar(label: str, route: str) -> str:
    right = f'<span style="font-size:11px;font-weight:400;opacity:.7">{esc(route)}</span>' if route else ""
    return ('<div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;'
            f'border-bottom:1px solid #8884;font-weight:600"><span>{esc(label)}</span>{right}</div>')


_BOX = "border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7"
_TICK = "display:inline-block;width:14px;height:14px;box-sizing:border-box;border:1px solid #8888;vertical-align:middle;margin-right:6px"


def _control_html(control: str, label: str = "") -> str:
    """V1: plain elements with inline styles; the front end's CSS strips form elements, so none is used."""
    if control in ("checkbox", "radio"):
        shape = ";border-radius:50%" if control == "radio" else ";border-radius:2px"
        return f'<div><span style="{_TICK}{shape}"></span><span>{esc(label)}</span></div>'
    text = {"date": "yyyy-mm-dd", "number": "0", "password": "••••••"}.get(control, "")
    height = "56px" if control == "textarea" else "24px"
    flex = ";display:flex;justify-content:space-between" if control == "select" else ""
    inner = f"<span>{esc(text)}</span>" if flex else esc(text)
    inner += "<span>▾</span>" if flex else ""
    return f'<div style="{_BOX};height:{height};{_FULL}{flex}">{inner}</div>'


def _field_html(fd: MockField) -> str:
    star = " *" if fd.required else ""
    note = "".join(f'<div style="font-size:11px;opacity:.7">{esc(s)}</div>' for s in fd.statements)
    if fd.control in ("checkbox", "radio"):
        return f'<div style="margin:8px 0">{_control_html(fd.control, fd.label + star)}{note}</div>'
    return (f'<div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">{esc(fd.label)}{star}</div>'
            f'{_control_html(fd.control)}{note}</div>')


def _list_html(columns: list[str]) -> str:
    bar = '<div style="height:8px;background:#8883;width:70%"></div>'
    cols = columns or ["", ""]
    head = "".join(f'<th style="text-align:left;font-size:12px;border-bottom:1px solid #8884;padding:4px">{esc(c)}</th>'
                   if c else '<th style="border-bottom:1px solid #8884;padding:4px">' + bar + "</th>" for c in cols)
    row = "<tr>" + "".join(f'<td style="padding:4px">{bar}</td>' for _ in cols) + "</tr>"
    return f'<table style="width:100%;border-collapse:collapse"><tr>{head}</tr>{row * LIST_ROWS}</table>'


def _actions_html(actions: list[MockAction]) -> str:
    shown = actions[:MAX_ACTIONS]
    base = "display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0"
    btn = "".join(
        f'<span style="{base}{";border:2px solid currentColor;font-weight:700" if a.primary else ""}">{esc(a.label)}</span>'
        for a in shown)
    more = f'<span style="font-size:11px;opacity:.7">+{len(actions) - MAX_ACTIONS} more</span>' if len(actions) > MAX_ACTIONS else ""
    return f'<div style="margin-top:12px">{btn}{more}</div>'


def render_html(m: MockScreen) -> str:
    body = "".join(f'<div style="font-weight:700;margin:4px 0">{esc(h)}</div>' for h in m.headings)
    body += "".join(f'<div style="font-size:12px;opacity:.7">{esc(h)}</div>' for h in m.hints)
    body += "".join(_field_html(fd) for fd in m.fields)
    if m.is_list:
        body += _list_html(m.columns)
    if m.actions:
        body += _actions_html(m.actions)
    return f'<div style="{_FRAME}">{_bar(m.label, m.route)}<div style="padding:12px">{body}</div></div>'


_KINDS = {"max_length": "length", "min_length": "length", "max": "length", "min": "length", "range": "length",
          "required": "required", "pattern": "format", "email": "format", "unique": "unique"}


def _bare(text: str) -> bool:
    t = (text or "").strip()
    return bool(t) and (" " not in t or is_code(t))


def _one_per_kind(rs: list[Rule], name: str) -> list[Rule]:
    """V2: drop a rule whose statement is a bare identifier or code; keep one rule per constraint kind: the one named
    exactly like the field, else the first in rule-id order."""
    out: dict[str, Rule] = {}
    for r in sorted((r for r in rs if not _bare(r.statement)), key=lambda r: r.id):
        kind = _KINDS.get(r.constraint or "", "other")
        if kind not in out or (name in (r.field, *r.subjects) and name not in (out[kind].field, *out[kind].subjects)):
            out[kind] = r
    return sorted(out.values(), key=lambda r: r.id)


def _requires(r: Rule) -> bool:
    """W5: the rule demands a value: `required`, or a minimum length of at least 1 (any layer)."""
    if r.constraint == "required":
        return True
    if r.constraint != "min_length":
        return False
    for v in r.values.values():
        try:
            if float(v) >= 1:
                return True
        except (TypeError, ValueError):
            continue
    return False


def build_mock(key: str, u: Understanding, language: str, *, rules: Sequence[Rule] = (),
               ucs: Sequence[UseCase] = (), route: str = "") -> MockScreen | None:
    label = screen_name(u, key)
    mine = [uc for uc in ucs if uc.screen == key]
    entity = next((uc.entity for uc in mine if uc.entity), None)
    screen_rules = {rid for uc in mine for rid in uc.rules}   # V2: only the rules of the use cases this screen triggers
    own_paths = set(screen_files(u, key))
    for r in rules:   # H-h1: the client-side checks written in the screen's own files belong to it, whatever the use cases hold
        if r.cls == "validation" and "ui" in r.enforced_at and any((g := u.fact(fid)) is not None and g.path in own_paths
                                                                    and g.attrs.get("layer") == "ui" for fid in r.facts):
            screen_rules.add(r.id)
    messages = {f.attrs.get("key") for f in u.facts_of("ui.message") if f.attrs.get("key")}
    texts = [f for f in screen_facts(u, key, "ui.text") if f.attrs.get("key") not in messages]
    shown = lambda f: _text(u, f, "key", "text", language)   # noqa: E731
    m = MockScreen(key=key, label=label, route=route)
    m.headings = [t for f in texts if f.attrs.get("role") == "heading" and (t := shown(f)) and t != label][:MAX_HINTS]
    m.hints = [t for f in texts if f.attrs.get("role") in _HINT_ROLES and (t := shown(f))][:MAX_HINTS - len(m.headings)]
    seen_names: set[str] = set()
    for f in screen_facts(u, key, "ui.field"):
        name = str(f.attrs.get("name") or f.key.split(".")[-1].split(":")[-1])
        if name in seen_names:
            continue
        seen_names.add(name)
        text = _text(u, f, "label_key", "label", language) or " ".join(ident_words(name)) or name
        own = [r for r in rules_for_inputs(list(rules), {norm_target(name)}, entity) if r.id in screen_rules]
        rs = _one_per_kind(own, name)
        worded = [r.statement for r in rs if r.constraint != "required" and r.statement and not r.unworded
                  and len(r.statement) <= MAX_RULE_LEN][:2]
        used = [uc.id for uc in mine if uc.kind == "command" and norm_target(name) in {norm_target(i) for i in uc.inputs}]
        m.fields.append(MockField(name, text, control_of(f.attrs.get("control")), bool(f.attrs.get("required"))
                                  or any(_requires(r) for r in own), [r.id for r in rs], worded, used, f.label, str(f.attrs.get("disabled_when") or "")))
    conditions: dict[str, str] = {}
    props: dict[str, str] = {}
    for f in screen_facts(u, key, "ui.enable_condition"):
        if f.attrs.get("kind", "enabled") == "enabled":
            name = str(f.attrs.get("action", "")).split("#")[-1]
            if name not in conditions:
                props[name], conditions[name] = enable_info(u, f)
    submit = {_trigger(uc).lower(): uc for uc in mine if uc.kind == "command" and _trigger(uc)}
    names: set[str] = {fd.label.lower() for fd in m.fields}   # W5: a button never repeats the label of a field
    for f in sorted(screen_facts(u, key, "ui.action"), key=lambda x: (x.path, x.start)):   # U4: source order
        text = _text(u, f, "label_key", "label", language)
        if not text or text.lower() in names:
            continue
        names.add(text.lower())
        handler = str(f.attrs.get("handler") or "")
        at = f.key.split("#")[-1] if conditions.get(f.key.split("#")[-1]) else handler
        cond = conditions.get(at) or ""
        uc = submit.get(text.lower())
        m.actions.append(MockAction(text, uc is not None, cond, [uc.id] if uc else [], f.label, props.get(at, "") if cond else ""))
    for text, uc in submit.items():   # the trigger of a command use case whose button has no label text of its own
        if text not in names and m.fields:
            names.add(text)
            m.actions.append(MockAction(_trigger(uc), True, "", [uc.id], m.fields[0].fact))
    for a in [a for a in m.actions if a.primary][1:]:   # U4: one primary button per mock, the first in source order
        a.primary = False
    m.actions.sort(key=lambda a: not a.primary)   # stable: the primary action first
    m.is_list = bool(not m.fields and m.actions and any(uc.kind == "query" for uc in mine))
    if m.is_list:
        m.columns = [t for f in texts if f.attrs.get("role") in ("column", "header") and (t := shown(f))][:6]
    if not (m.fields or m.actions or m.headings):
        return None
    shell = [s.label for s in u.facts_of("ui.screen") if s.key == key]
    ev = [*shell[:1], *dict.fromkeys([*(x.fact for x in m.fields), *(x.fact for x in m.actions)])]
    m.labels = list(dict.fromkeys(ev))[:2]
    return m


def _trigger(uc: UseCase) -> str:
    text = uc.title if uc.trigger_mode in ("submits", "starts") else uc.trigger.get("label", "")
    return text or ""


def render_mock(screen: str, u: Understanding, language: str, *, rules: Sequence[Rule] = (),
                ucs: Sequence[UseCase] = (), route: str = "") -> str | None:
    """The HTML mock of one screen, or None when there is nothing to draw."""
    m = build_mock(screen, u, language, rules=rules, ucs=ucs, route=route)
    return render_html(m) if m is not None else None


def mock_table(m: MockScreen, cell: Callable[[object], str], codespan: Callable[[object], str],
               uc_link: Callable[[str], str]) -> list[str]:
    """`Element | Type | Rule or condition | Use case` rows (Markdown), fields first, then actions."""
    lines = ["| Element | Type | Rule or condition | Use case |", "|---|---|---|---|"]
    for fd in m.fields:
        rule = (", ".join(fd.rules[:4]) + (f" +{len(fd.rules) - 4}" if len(fd.rules) > 4 else "")) or ("" if fd.disabled else "—")
        if fd.disabled:   # H-h2: repository text goes in a code span
            rule = (rule + "; " if rule else "") + f"Disabled when {condition_words(fd.disabled) or codespan(cut_expression(fd.disabled))}"
        lines.append(f"| {cell(fd.label)}{' *' if fd.required else ''} | {fd.control} | {rule} "
                     f"| {', '.join(uc_link(i) for i in fd.use_cases) or '—'} |")
    for a in m.actions:
        lines.append(f"| {cell(a.label)} | button{' (primary)' if a.primary else ''} | "
                     f"{(('Disabled when ' if a.prop == 'disabled' else 'Enabled when ') + (condition_words(a.condition) or codespan(cut_expression(a.condition)))) if a.condition else '—'} "
                     f"| {', '.join(uc_link(i) for i in a.use_cases) or '—'} |")   # X5/3: the word follows the prop the code wrote
    return lines
