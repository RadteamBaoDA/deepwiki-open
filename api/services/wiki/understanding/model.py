"""Pydantic records shared by all understanding stages."""
from typing import Annotated, Any, Literal

from pydantic import BaseModel, BeforeValidator, Field


# ---- tolerant schema pieces (fix wave C, general rule): near-miss shapes of a real model are accepted ----

def _as_list(v: Any) -> list:
    if v is None:
        return []
    return v if isinstance(v, list) else [v]


def obj_list(main: str, limit: int | None = None):
    """A list of objects: a bare string becomes {main: string}, a single item becomes a list, cut to limit."""
    def conv(v: Any) -> list:
        out = [{main: x} if isinstance(x, str) else x for x in _as_list(v)]
        return out[:limit] if limit else out
    return conv


def str_list(limit: int | None = None):
    def conv(v: Any) -> list:
        out = [x if isinstance(x, str) else str(x) for x in _as_list(v) if x is not None]
        return out[:limit] if limit else out
    return conv


def _text(v: Any) -> Any:
    if v is None:
        return ""
    if isinstance(v, list):
        return " ".join(str(x) for x in v if x)
    return v if isinstance(v, str) else str(v)


HIGH_WORDS = frozenset({"high", "required", "critical", "core", "essential", "must", "mandatory", "primary"})


def _level(v: Any) -> Any:
    """importance: required/critical/core/essential map to high; low stays low; anything else is medium."""
    if isinstance(v, str):
        w = v.strip().lower()
        return "high" if w in HIGH_WORDS else ("low" if w == "low" else "medium")
    return "medium"


Text = Annotated[str, BeforeValidator(_text)]
StrList = Annotated[list[str], BeforeValidator(str_list())]
Level = Annotated[Literal["high", "medium", "low"], BeforeValidator(_level)]


def label(path: str, a: int, b: int) -> str:
    return f"{path}:{a}-{b}"


class Fact(BaseModel):
    kind: str
    key: str
    attrs: dict[str, Any] = Field(default_factory=dict)
    path: str
    start: int
    end: int
    quote: str = ""
    conf: Literal["exact", "inferred"] = "exact"
    fn: str | None = None
    dup: int = 0   # Z1-1: n-th colliding validation rule of one key; in the id only, never in the key shown on pages

    @property
    def id(self) -> str:
        return f"{self.kind}:{self.key}" + (f"#{self.dup}" if self.dup else "")

    @property
    def label(self) -> str:
        return label(self.path, self.start, self.end)


class Call(BaseModel):
    name: str
    line: int


class Function(BaseModel):
    id: str
    name: str
    qualified: str
    path: str
    start: int
    end: int
    calls: list[Call] = Field(default_factory=list)


class Edge(BaseModel):
    src: str
    dst: str
    line: int
    kind: Literal["call", "link"]
    conf: Literal["exact", "inferred"]


class KeySymbol(BaseModel):
    name: str
    role: str = ""


class FileSummary(BaseModel):
    path: str
    purpose: str | None = None
    key_symbols: list[KeySymbol] = Field(default_factory=list)
    side_effects: list[str] = Field(default_factory=list)
    notes: str = ""
    sources: list[str] = Field(default_factory=list)
    partial: bool = False
    degraded: bool = False
    chunks: int = 0


class KeyFile(BaseModel):
    path: str
    role: str = ""


class Interface(BaseModel):
    name: str
    kind: str = ""
    role: str = ""


class ComponentSummary(BaseModel):
    key: str = ""     # filled by the code, never asked from the model
    purpose: Text = ""
    responsibilities: StrList = Field(default_factory=list)
    key_files: Annotated[list[KeyFile], BeforeValidator(obj_list("path", 10))] = Field(default_factory=list)
    interfaces: Annotated[list[Interface], BeforeValidator(obj_list("name"))] = Field(default_factory=list)
    depends_on: StrList = Field(default_factory=list)
    notes: Text = ""
    sources: list[str] = Field(default_factory=list)
    degraded: bool = False


class MainFlow(BaseModel):
    name: str
    components: StrList = Field(default_factory=list)


class RepoSummary(BaseModel):
    purpose: Text = ""
    domain: Text = ""
    architecture_style: Text = ""
    main_flows: Annotated[list[MainFlow], BeforeValidator(obj_list("name", 8))] = Field(default_factory=list)
    notes: Text = ""


class Component(BaseModel):
    key: str
    unit: str
    files: list[str] = Field(default_factory=list)
    loc: int = 0
    fan_in: int = 0
    fact_count: int = 0


class Entry(BaseModel):
    id: str
    kind: Literal["ui_action", "endpoint", "job", "consumer"]
    fact: str
    handler: str
    screen: str | None = None
    reach: list[str] = Field(default_factory=list)
    truncated: bool = False
    effects: list[str] = Field(default_factory=list)
    write: bool = False
    entities: dict[str, int] = Field(default_factory=dict)


class Label(BaseModel):
    text: str
    lang: str = ""
    cls: Literal["operation", "thing"]
    score: float
    origin: float
    sources: list[str] = Field(default_factory=list)


class FileMeta(BaseModel):
    lines: int
    sha256: str
    kind: str
    component: str
    is_test: bool
    skipped: str | None = None


Confidence = Literal["confirmed", "inferred", "unknown"]


class TextItem(BaseModel):
    text: str = ""
    confidence: Confidence = "unknown"
    evidence: list[str] = Field(default_factory=list)


class Actor(BaseModel):
    id: str
    name: str
    kind: Literal["human", "system", "timer", "device"]
    roles: list[str] = Field(default_factory=list)
    confidence: Confidence = "unknown"
    evidence: list[str] = Field(default_factory=list)


class Capability(BaseModel):
    id: str
    code: str
    name: str = ""
    description: str = ""
    actors: list[str] = Field(default_factory=list)
    entries: list[str] = Field(default_factory=list)
    screens: list[str] = Field(default_factory=list)
    entities: list[str] = Field(default_factory=list)
    key_flows: list[str] = Field(default_factory=list)
    confidence: Confidence = "unknown"
    evidence: list[str] = Field(default_factory=list)
    primary_entity: str | None = None
    route_prefix: str | None = None


class BriefEntity(BaseModel):
    id: str
    name: str
    business_name: str = ""
    description: str = ""
    states: list[str] = Field(default_factory=list)
    confidence: Confidence = "unknown"
    evidence: list[str] = Field(default_factory=list)


class ExternalSystem(BaseModel):
    id: str
    name: str
    kind: Literal["http", "db", "queue", "file", "mail", "other"]
    direction: Literal["in", "out", "both"]
    contracts: list[str] = Field(default_factory=list)
    confidence: Confidence = "unknown"
    evidence: list[str] = Field(default_factory=list)


class GlossaryEntry(BaseModel):
    term: str
    meaning: str
    source: str
    confidence: Confidence


class Unknown(BaseModel):
    id: str
    kind: str
    subject: str
    question: str = ""
    impact: int = 0
    status: Literal["open", "resolved", "report_only"]
    answer: str | None = None
    evidence: list[str] = Field(default_factory=list)


class Brief(BaseModel):
    purpose: TextItem = Field(default_factory=TextItem)
    domain: TextItem = Field(default_factory=TextItem)
    actors: list[Actor] = Field(default_factory=list)
    capabilities: list[Capability] = Field(default_factory=list)
    entities: list[BriefEntity] = Field(default_factory=list)
    external_systems: list[ExternalSystem] = Field(default_factory=list)
    deployment_units: list[str] = Field(default_factory=list)
    stack: list[str] = Field(default_factory=list)
    glossary: list[GlossaryEntry] = Field(default_factory=list)
    unknowns: list[Unknown] = Field(default_factory=list)
    stats: dict[str, int] = Field(default_factory=dict)
    digest: str = ""


class Understanding(BaseModel):
    root: str
    files: dict[str, FileMeta] = Field(default_factory=dict)
    functions: dict[str, Function] = Field(default_factory=dict)
    edges: list[Edge] = Field(default_factory=list)
    facts: list[Fact] = Field(default_factory=list)
    components: dict[str, Component] = Field(default_factory=dict)
    file_summaries: dict[str, FileSummary] = Field(default_factory=dict)
    component_summaries: dict[str, ComponentSummary] = Field(default_factory=dict)
    repo_summary: RepoSummary | None = None
    entries: list[Entry] = Field(default_factory=list)
    labels: dict[str, list[Label]] = Field(default_factory=dict)
    i18n_ns: dict[str, list[str]] = Field(default_factory=dict)
    brief: Brief | None = None
    stats: dict[str, int] = Field(default_factory=dict)
    type_uses: dict[str, list[list[str]]] = Field(default_factory=dict)  # K3: function id -> [[path, ClassName]]
    scope_hints: list[str] = Field(default_factory=list)  # Z3-5: one line per partly indexed parent folder (partial run)

    def facts_of(self, kind: str) -> list[Fact]:
        return [f for f in self.facts if f.kind == kind]

    def declared_only(self, f: Fact) -> bool:
        """A producer fact outside any function, with no producer of the same topic inside one: a declaration, not a publish call."""
        return (f.kind == "messaging.producer" and f.fn is None
                and not any(g.fn is not None for g in self.facts if g.id == f.id))

    def fact(self, fid: str) -> Fact | None:
        for f in self.facts:
            if f.id == fid:
                return f
        return None

    def fn_by_qualified(self, q: str) -> Function | None:
        matches = [f for f in self.functions.values() if f.qualified == q]
        return matches[0] if len(matches) == 1 else None
