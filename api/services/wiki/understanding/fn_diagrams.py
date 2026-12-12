"""T2: Mermaid diagrams built by code from the functional model. No model call, no model-written diagram.

Every diagram is made through `Chart` or `Seq`: ids are generated (`a1`, `u3`, `e2`), labels are cleaned (`clean`:
no quotes, colons, brackets, pipes, `#`, `;`, `<`, `>` or line breaks; at most 60 characters, cut at a word boundary with an ellipsis)
and a diagram with nothing to draw, or one that the package's Mermaid light check refuses, is not emitted ("").
"""
import re
from collections.abc import Callable, Sequence
from typing import Any

from api.services.wiki.understanding.fn_phrase import code_like
from api.services.wiki.understanding.fn_usecases import UseCase
from api.services.wiki.understanding.textutil import cut_label, ident_words, is_constant_name
from api.services.wiki.understanding.validate import mermaid_ok

MAX_LABEL = 60
MAX_BREAKS = 4
MAX_CHECKS = 3
MAX_DATA = 3
MAX_MAP_UCS = 12
MAX_ATTRS = 8
MAX_CAPS = 25
_BAD = re.compile(r"""["'`\[\]{}()<>|#;:\\&%~]""")
_WORDS = {
    "en": {"validates": "validates the request", "checks": "checks", "reads": "reads", "creates": "creates",
           "updates": "updates", "deletes": "deletes", "writes": "writes", "may": "may", "status_set": "status set from request",
           "result": "result", "shows": "shows the result", "more": "more exceptions: see table", "rejected": "rejected",
           "invalid": "invalid", "denied": "not allowed", "data": "Data", "system": "System", "ui": "UI", "user": "User",
           "view": "View / search"},
    "vi": {"validates": "kiểm tra yêu cầu", "checks": "kiểm tra", "reads": "đọc", "creates": "tạo", "updates": "cập nhật",
           "deletes": "xóa", "writes": "ghi", "may": "có thể", "status_set": "trạng thái lấy từ yêu cầu", "result": "kết quả",
           "shows": "hiển thị kết quả", "more": "ngoại lệ khác: xem bảng", "rejected": "bị từ chối", "invalid": "không hợp lệ",
           "denied": "không được phép", "data": "Dữ liệu", "system": "Hệ thống", "ui": "UI", "user": "Người dùng",
           "view": "Xem / tìm kiếm"},
}
_VERB = {"create": "creates", "update": "updates", "delete": "deletes"}
_LETTER = {"create": "C", "update": "U", "delete": "D"}


def words(language: str) -> dict[str, str]:
    return _WORDS.get(language.split("-")[0].lower(), _WORDS["en"])


def clean(text: Any, limit: int = MAX_LABEL) -> str:
    """A label that always parses: forbidden characters become spaces, line breaks go, long text is cut with `…`."""
    return cut_label(" ".join(_BAD.sub(" ", str(text or "")).split()), limit)   # X4/2i: at a word boundary


def fence(lines: list[str]) -> str:
    """The block, or "" when it holds only its header or the Mermaid light check refuses it."""
    if len(lines) < 2:
        return ""
    block = "\n".join(lines)
    return f"```mermaid\n{block}\n```" if mermaid_ok(block) else ""


class Chart:
    """`flowchart` builder: nodes are declared once, ids are generated per prefix."""

    def __init__(self, header: str):
        self.header = header
        self.ids: dict[tuple[str, str], str] = {}
        self.count: dict[str, int] = {}
        self.decl: list[str] = []
        self.edges: list[str] = []

    def node(self, prefix: str, key: str, label: str, shape: str = "box") -> str:
        ident = self.ids.get((prefix, key))
        if ident is None:
            self.count[prefix] = self.count.get(prefix, 0) + 1
            ident = f"{prefix}{self.count[prefix]}"
            self.ids[(prefix, key)] = ident
            text = f'"{clean(label) or key[:20] or ident}"'
            self.decl.append(f"{ident}({text})" if shape == "round" else f"{ident}[({text})]" if shape == "cyl" else f"{ident}[{text}]")
        return ident

    def edge(self, a: str, b: str, label: str = "", dotted: bool = False) -> None:
        arrow = "-.->" if dotted else "-->"
        text = f'|"{clean(label, 20)}"|' if clean(label, 20) else ""
        line = f"{a} {arrow}{text} {b}"
        if line not in self.edges:
            self.edges.append(line)

    def render(self, extra: Sequence[str] = ()) -> str:
        if not self.edges and not self.decl:
            return ""
        return fence([self.header, *(f"  {x}" for x in self.decl), *(f"  {x}" for x in self.edges), *extra])


class Seq:
    """`sequenceDiagram` builder: participants are declared in the order the caller asks, messages in call order."""

    def __init__(self) -> None:
        self.parts: dict[str, tuple[str, str]] = {}
        self.body: list[str] = []
        self.count: dict[str, int] = {}

    def part(self, prefix: str, key: str, label: str) -> str:
        if key not in self.parts:
            self.count[prefix] = self.count.get(prefix, 0) + 1
            self.parts[key] = (f"{prefix}{self.count[prefix]}", clean(label) or key)
        return self.parts[key][0]

    def say(self, a: str, b: str, text: str, ret: bool = False) -> None:
        self.body.append(f"{a}{'-->>' if ret else '->>'}{b}: {clean(text) or '.'}")

    def raw(self, line: str) -> None:
        self.body.append(line.strip())

    def render(self, order: Sequence[str]) -> str:
        decl = [f"participant {i} as {lab}" for k in order if k in self.parts for i, lab in [self.parts[k]]]
        return fence(["sequenceDiagram", *(f"  {x}" for x in [*decl, *self.body])])


def entity_items(value: Any) -> list[str]:
    """X4/2d, 2e: the entities of a step slot (a merged step carries a list), one by one; a constant or config name
    (UPPER_SNAKE such as a cookie name) is never an entity."""
    items = value if isinstance(value, (list, tuple)) else [value]
    return [e for e in dict.fromkeys(str(x).strip() for x in items if x) if e and not is_constant_name(e)]


def uc_effects(uc: UseCase) -> dict[str, set[str]]:
    """Entity -> letters C/R/U/D from the steps of a use case (a read of the primary entity of a query counts)."""
    out: dict[str, set[str]] = {}
    for s in uc.steps:
        if s.type not in ("write", "read"):
            continue
        letters = {"R"} if s.type == "read" else {_LETTER[o] for o in str(s.slots.get("op") or "").split("/") if o in _LETTER}
        for ent in entity_items(s.slots.get("entity")):   # X4/2e: one node per entity
            out.setdefault(ent, set()).update(letters or {"U"})
    if uc.kind == "query" and uc.entity:
        out.setdefault(uc.entity, set()).add("R")
    return out


# ---------- T2.1 use case flow ----------

def use_case_flow(uc: UseCase, *, title: str, actor: str, screen_label: str, entity_name: Callable[[str], str],
                  exc_text: Callable[[Any], tuple[str, str]], language: str = "en", trigger: str = "") -> str:
    """Sequence diagram of the steps; one `break` block per exception for at most four of them."""
    w = words(language)
    if len(uc.steps) < 2:
        return ""
    seq = Seq()
    a = seq.part("a", "actor", actor or w["user"])
    ui = seq.part("u", "ui", f"{w['ui']} {screen_label}") if uc.screen else ""
    sy = seq.part("s", "system", w["system"])
    data_keys: list[str] = []

    def data(entity: str) -> str:
        name = entity_name(entity) or entity
        if name not in data_keys and len(data_keys) >= MAX_DATA:
            return seq.part("d", "Data", w["data"])
        if name not in data_keys:
            data_keys.append(name)
        return seq.part("d", name, f"{w['data']} {name}")

    if ui:
        seq.say(a, ui, trigger or uc.trigger.get("label") or title)
        seq.say(ui, sy, title)
    else:
        seq.say(a, sy, title)
    checks = 0
    last_data = sy
    result = False
    for s in uc.steps:
        if s.type in ("validate_input", "check") and checks < MAX_CHECKS:
            checks += 1
            subject = ", ".join(" ".join(ident_words(str(x))) or str(x) for x in s.slots.get("subjects") or [])
            seq.say(sy, sy, w["validates"] if s.type == "validate_input" or s.slots.get("kind") == "request"
                    else f"{w['checks']} {subject}".strip())
        elif s.type == "read":
            for ent in entity_items(s.slots.get("entity")) or [""]:   # X4/2e: one participant per entity
                last_data = data(ent)
                seq.say(sy, last_data, w["reads"])
        elif s.type == "write":
            ops = [o for o in str(s.slots.get("op") or "").split("/") if o in _VERB]
            verb = w[_VERB[ops[0]]] if ops else w["writes"]
            for ent in entity_items(s.slots.get("entity")) or [""]:
                last_data = data(ent)
                if s.slots.get("conditional"):
                    base = ops[0] if ops and language.startswith("en") else verb
                    seq.raw(f"opt {w['may']} {base} {clean(entity_name(ent), 20)}")
                    seq.say(sy, last_data, verb)
                    seq.raw("end")
                else:
                    seq.say(sy, last_data, verb)
        elif s.type == "transition":
            frm = s.slots.get("from")
            frm = [frm] if isinstance(frm, str) else list(frm or [])
            raw_to = str(s.slots.get("to") or "")
            to = clean(raw_to, 20)
            text = (f"status: {clean(frm[0], 20) if frm else 'any'} -> {to}" if to and not code_like(raw_to)
                    else w["status_set"])
            seq.raw(f"Note over {data(entity_items(s.slots.get('entity'))[0]) if entity_items(s.slots.get('entity')) else last_data}: {text}")
        elif s.type in ("notify", "publish", "call_external"):
            label = s.slots.get("channel") or s.slots.get("topic") or s.slots.get("system") or s.type
            ext = seq.part("x", f"ext:{label}", str(label))
            seq.say(sy, ext, clean(label))
        elif s.type == "result":
            result = True
            msg = str(s.slots.get("message") or "") or w["shows"]
            seq.say(sy, ui or a, msg, ret=True)
            if ui:
                seq.say(ui, a, msg, ret=True)
    if not result:
        seq.say(sy, ui or a, w["result"], ret=True)
    shown_pairs: list[tuple[str, str]] = []
    triggered = [x for x in uc.exceptions if not x.stored]   # X1: a check on stored data is no break arm
    for x in triggered:
        pair = tuple(clean(t) for t in exc_text(x))
        if len(shown_pairs) < MAX_BREAKS and pair not in shown_pairs:
            shown_pairs.append(pair)   # type: ignore[arg-type]
    for cond, shown in shown_pairs:
        seq.raw(f"break {cond or w['rejected']}")
        seq.say(sy, ui or a, shown or w["rejected"], ret=True)
        seq.raw("end")
    if len(triggered) > len(shown_pairs):
        seq.raw(f"Note over {sy}: {len(triggered) - len(shown_pairs)} {w['more']}")
    order = ["actor", "ui", "system", *data_keys, "Data", *(k for k in seq.parts if k.startswith("ext:"))]
    return seq.render(order)


# ---------- T2.3 feature map ----------

def feature_map(ucs: Sequence[UseCase], *, title: Callable[[UseCase], str], entity_name: Callable[[str], str],
                screen_label: Callable[[str], str], language: str = "en") -> tuple[str, int]:
    """`flowchart LR`: actors -> use cases -> entities. Returns (block, use cases left out)."""
    w = words(language)
    cmds = [uc for uc in ucs if uc.kind == "command"]
    views: dict[str, list[UseCase]] = {}
    for uc in ucs:
        if uc.kind == "query":
            views.setdefault(uc.screen or uc.entity or uc.id, []).append(uc)
    items: list[tuple[str, str, list[str], dict[str, set[str]]]] = []   # (key, label, actors, effects)
    for uc in cmds:
        items.append((uc.id, title(uc), uc.actors, uc_effects(uc)))
    for key, group in views.items():
        fx: dict[str, set[str]] = {}
        for uc in group:
            for ent, letters in uc_effects(uc).items():
                fx.setdefault(ent, set()).update(letters)
        name = screen_label(group[0].screen) if group[0].screen else entity_name(group[0].entity or "")
        items.append((f"view:{key}", f"{w['view']} {name}".strip(), sorted({x for uc in group for x in uc.actors}), fx))
    left = max(len(items) - MAX_MAP_UCS, 0)
    chart = Chart("flowchart LR")
    for key, label, actors, fx in items[:MAX_MAP_UCS]:
        node = chart.node("u", key, label)
        for name in actors:
            chart.edge(chart.node("a", name, name, "round"), node)
        for ent, letters in sorted(fx.items()):
            target = chart.node("e", ent, entity_name(ent) or ent, "cyl")
            if letters - {"R"}:
                chart.edge(node, target, "/".join(x for x in "CRUD" if x in letters))
            else:
                chart.edge(node, target, "R", dotted=True)
    return chart.render(), left


# ---------- T2.4 screen navigation ----------

def screen_navigation(edges: Sequence[tuple[str, str, str]], label: Callable[[str], str]) -> str:
    """`flowchart LR` of screens from (source, target, action text) edges; no edge, no diagram."""
    chart = Chart("flowchart LR")
    for src, dst, text in edges:
        chart.edge(chart.node("s", src, label(src)), chart.node("s", dst, label(dst)), text)
    return chart.render()


# ---------- T2.5 data model ----------

def _type_word(raw: Any) -> str:
    text = str(raw or "")
    m = re.search(r"\[([^\[\]]+)\]", text)
    base = (m.group(1) if m and text.startswith(("Mapped", "Optional", "Annotated")) else text).split("|")[0].split(",")[0]
    return re.sub(r"[^A-Za-z0-9_]", "", base) or "string"


def _nullable(f: dict) -> bool:
    """W5: a column that may be empty: `nullable` says so, or its type is `X | None` / `X | null` / `Optional[X]`."""
    if str(f.get("nullable")).lower() in ("true", "1", "yes"):
        return True
    return bool(re.search(r"\|\s*(?:None|null)|Optional\[|None\s*\|", str(f.get("type") or "")))


def data_model(entities: Sequence[tuple[str, str, list[dict]]], status_fields: dict[str, set[str]]) -> str:
    """`erDiagram` of (key, label, fields) entities: up to 8 attributes each, the status field marked; a relation
    `}o--||` for a field `<x>_id` / `<x>Id` that names another entity of the diagram (`}o--o|` when the column is nullable)."""
    if not entities:
        return ""
    ids = {key: f"e{i}" for i, (key, _, _) in enumerate(entities, 1)}
    norm = {re.sub(r"[^a-z0-9]", "", key.lower()): key for key, _, _ in entities}
    lines = ["erDiagram"]
    rel: list[str] = []
    for key, label, fields in entities:
        marked = status_fields.get(key, set())
        shown = [f for f in fields if isinstance(f, dict) and re.fullmatch(r"[A-Za-z_]\w*", str(f.get("name") or ""))]
        keep = shown[:MAX_ATTRS]
        extra = [f for f in shown[MAX_ATTRS:] if f["name"] in marked][:1]
        if extra and keep:
            keep = [*keep[:-1], *extra]
        if keep:
            lines.append(f'  {ids[key]}["{clean(label) or key}"] {{')
            for f in keep:
                note = ' "state"' if f["name"] in marked else ""
                lines.append(f"    {_type_word(f.get('type'))} {f['name']}{note}")
            lines.append("  }")
        else:
            lines.append(f'  {ids[key]}["{clean(label) or key}"]')
        for f in shown:
            m = re.fullmatch(r"(.+?)(?:_id|Id)", str(f["name"]))
            target = norm.get(re.sub(r"[^a-z0-9]", "", m.group(1).lower())) if m else None
            if target and target != key:
                one = "o|" if _nullable(f) else "||"   # W5: a nullable foreign key is zero-or-one, not exactly one
                rel.append(f'  {ids[key]} }}o--{one} {ids[target]} : "{clean(m.group(1), 20) or "ref"}"')
    for r in dict.fromkeys(rel):
        lines += [r, "  %% {"]   # ponytail: `mermaid_ok` counts braces naively; the comment pairs the one in `}o--||`
    return fence(lines)


# ---------- T2.6 system overview ----------

def system_overview(caps: Sequence[tuple[str, str, list[str], list[str]]], externals: Sequence[tuple[str, str]]) -> str:
    """`flowchart TB`: actors on top, capabilities in the subgraph `System`, external systems below.
    caps: (key, label, actor names, external keys); externals: (key, label)."""
    chart = Chart("flowchart TB")
    inner: list[str] = []
    for key, label, actors, outs in caps[:MAX_CAPS]:
        cap = chart.node("c", key, label)
        inner.append(cap)
        for name in actors:
            chart.edge(chart.node("a", name, name, "round"), cap)
        for ext in outs:
            chart.edge(cap, chart.node("x", ext, dict(externals).get(ext, ext), "cyl"))
    if not inner:
        return ""
    members = {i for i in inner}
    decl = [d for d in chart.decl if d.split("[")[0].split("(")[0] not in members]
    boxed = [d for d in chart.decl if d.split("[")[0].split("(")[0] in members]
    chart.decl = [*decl, 'subgraph sys1["System"]', *(f"  {d}" for d in boxed), "end"]
    return chart.render()
