# Extending Domain Modules

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [modules/goals/descriptor.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py)
- [modules/goals/tools.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py)
- [modules/tasks/tools.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py)
- [modules/goals/seed.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py)
- [modules/tasks/erasure.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py)
</details>

# Extending Domain Modules

Umwelt-OS is organized as a set of domain modules. Each module declares its identity, dependencies, routes, events, tools, scheduled jobs, and navigation through a descriptor class that extends `ModuleDescriptor`. The example in the ingestion module is `IngestionDescriptor`, a frozen dataclass that sets these declarations as typed fields. Sources: [modules/ingestion/descriptor.py:1-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L1-L52)

The descriptors feed the module lifecycle, which computes enabled state, dependency blocking, and the navigation and tools each module exposes. Changes to module choices are persisted through `save_module_lifecycle`, which enforces dependency checks. Other extension points include tool registration (`modules/tools/builtins.py`), the generative UI tool layer (`modules/chat/generative_ui/tools/plan.py`), and bounded export pages for sources and timeline records. This page covers how a new domain module declares itself and how those contracts are used. The provided files do not include the module discovery or registry loader code, so that part is not described here.

## Module Descriptor Contract

A descriptor declares metadata and integration points as class-level fields. The ingestion descriptor shows the full set of fields used.

| Field | Type | Purpose |
|---|---|---|
| `id`, `name`, `version`, `description` | `str` | Module identity and display metadata |
| `enabled` | `bool` | Default enablement flag |
| `dependencies` | `tuple[str, ...]` | Required modules (`sources`, `knowledge.documents`) |
| `optional_dependencies` | `tuple[str, ...]` | Modules used when present (`connectors`, `knowledge.observations`) |
| `scheduled_jobs` | `tuple[str, ...]` | Named background jobs |
| `provides` / `requires` | `tuple[str, ...]` | Capabilities offered and needed |
| `routes` | `tuple[str, ...]` | HTTP path prefixes owned by the module |
| `emitted_events` / `consumed_events` | `tuple[str, ...]` | Domain event contracts |
| `tools` / `navigation` | tuples | Tool names and navigation entries |
| `settings_schema` | `dict[str, object] \| None` | Optional settings schema |
| `routers` | `tuple[RouterSpec, ...]` | Router import paths with numeric ordering values |

Sources: [modules/ingestion/descriptor.py:1-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L1-L52)

The descriptor also imports `EventConsumerSpec`, which indicates event consumers can be declared alongside routers. The ingestion descriptor leaves `tools` and `navigation` empty, so these fields are optional in practice.

```python
@dataclass(frozen=True)
class IngestionDescriptor(ModuleDescriptor):
    id: str = "ingestion"
    dependencies: tuple[str, ...] = ("sources", "knowledge.documents")
    optional_dependencies: tuple[str, ...] = ("connectors", "knowledge.observations")
    routers: tuple[RouterSpec, ...] = (
        RouterSpec("modules.ingestion.routes:documents_router", 130),
```

Sources: [modules/ingestion/descriptor.py:1-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L1-L52)

### Event Contract Pattern

Event names are declared on both sides of the contract. The ingestion module emits `document.file.uploaded` and `ingestion.stage.requested`, and consumes `connector.crawl.requested` and `ingestion.normalize.requested`. A new module extending the system should declare the events it emits and consumes in the same way so the wiring is visible in its descriptor. Sources: [modules/ingestion/descriptor.py:1-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L1-L52)

## Lifecycle and Enablement

The lifecycle layer builds one `ModuleLifecycleEntry` per registered descriptor. Each entry records whether the module is enabled, whether it was explicitly disabled, its dependencies, the modules blocking it, and its tools, scheduled jobs, and navigation.

```python
entries.append(
    ModuleLifecycleEntry(
        id=module_id,
        name=descriptor.name,
        enabled=enabled[module_id].enabled,
        explicitly_disabled=module_id in disabled,
        dependencies=list(descriptor.dependencies),
        blocked_by=blocked,
        tools=list(descriptor.tools),
        scheduled_jobs=list(getattr(descriptor, "scheduled_jobs", ())),
        navigation=[dict(item) for item in descriptor.navigation],
    )
)
```

Sources: [modules/settings/lifecycle.py:123-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L123-L159)

A descriptor with `enabled` set to `False` is added to `blocked`. Scheduled jobs are read with `getattr` and a default, so descriptors without that attribute still load. Navigation items are copied into plain dicts. Sources: [modules/settings/lifecycle.py:123-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L123-L159)

```mermaid
graph TD
    A[ModuleDescriptor] --> B[Lifecycle loop]
    B --> C{descriptor.enabled}
    C -->|False| D[Add to blocked]
    C -->|True| E[Build lifecycle entry]
    D --> E
    E --> F[ModuleLifecycleRead]
```

Sources: [modules/settings/lifecycle.py:123-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L123-L159)

### Saving Module Choices

`save_module_lifecycle` persists the owner's workspace module selection. Per its docstring, it runs after auth and access locks, uses compare-and-swap (CAS) and dependency checks, and does not update the process registry. The caller commits the session.

- Instance-level toggles that are invalid fail with HTTP 422 before any settings change.
- Unavailable dependencies fail with HTTP 409.
- A valid workspace save drops legacy instance IDs.

Sources: [modules/settings/lifecycle.py:123-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L123-L159)

```mermaid
sequenceDiagram
    autonumber
    participant C as Caller
    participant L as save_module_lifecycle
    participant S as Settings store
    C->>L: update, scope, auth_sessions
    L->>L: require_settings_scope
    alt Invalid instance toggle
        L-->>C: 422 error
    else Dependency unavailable
        L-->>C: 409 error
    else Valid save
        L->>S: CAS write workspace modules
        L-->>C: ModuleLifecycleRead
    end
```

Sources: [modules/settings/lifecycle.py:123-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L123-L159)

## Tool Registration and Access

Tools are exposed to the registry through functions in `modules/tools/builtins.py`. The timeline-backed tool shows the required pattern:

- It resolves the principal scope with `_principal_scope(context)`.
- It checks source visibility through `sources_public.get_tool_source`, using the registry principal and server destination.
- It applies a second check (`get_connector_source`) and returns an empty result when the source is missing or is not a GitHub provider.
- It records output fences with `_record_output_fences` in every branch.

Sources: [modules/tools/builtins.py:405-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/builtins.py#L405-L436)

```mermaid
graph TD
    A[Tool call with context] --> B[Resolve principal scope]
    B --> C[Get tool source]
    C --> D{Source valid and github}
    D -->|No| E[Record empty fences]
    E --> F[Return empty items]
    D -->|Yes| G[Query timeline events]
    G --> H[Record output fences]
    H --> I[Return items and cursor]
```

Sources: [modules/tools/builtins.py:405-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/builtins.py#L405-L436)

Tools read data through public APIs of other modules (`sources.public`, `timeline.public`) rather than their internals. Sources: [modules/tools/builtins.py:405-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/builtins.py#L405-L436)

## Generative UI Plan Tool

`modules/chat/generative_ui/tools/plan.py` builds a validated `PlanPayload`. It accepts explicit steps or grounded answer text, plus optional evidence for provenance. Steps can be `PlanStep` instances or dicts. Dict fields fall back to generated defaults such as `step-{idx}` and `Step {idx}`. Sources: [modules/chat/generative_ui/tools/plan.py:82-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/generative_ui/tools/plan.py#L82-L112)

| Parameter | Type | Default | Description |
|---|---|---|---|
| `prompt` | `str` | required | User request text |
| `answer_text` | `str` | required | Grounded assistant response |
| `steps` | sequence | `None` | Explicit steps |
| `approach` | `str \| None` | `None` | Strategy summary |
| `technology` | `str` | `"Umwelt-OS Checklist"` | Workflow label |
| `evidence` | `Sequence[Any]` | `()` | Items providing provenance IDs |

Sources: [modules/chat/generative_ui/tools/plan.py:82-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/generative_ui/tools/plan.py#L82-L112)

## Bounded Export Pattern

The source and timeline export modules show the paging contract a new module should follow for exports.

- **Source export** returns a `SourceMetadataExportPage`. It validates owner, record kind (`"sources"`), and a page limit between 1 and 100. It builds a cursor fingerprint from the scope, sort order (`created_at,id:asc`), and limit. The `SourceRead` record is built from explicit columns, so connector configuration is never loaded. Sources: [modules/sources/_export.py:158-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_export.py#L158-L205)
- **Timeline export** records one fence per item with `id`, timestamps, `revision`, and a SHA-256 `record_digest`. It stops when the page byte budget is reached, and it encodes the next cursor only when more records exist. Sources: [modules/timeline/_export.py:407-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_export.py#L407-L434)

```python
def _source_export_read(row: Any) -> SourceRead:
    """Build one safe source record from explicit columns, never loading connector configuration."""
    return SourceRead(**row._mapping)
```

Sources: [modules/sources/_export.py:158-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_export.py#L158-L205)

```mermaid
sequenceDiagram
    autonumber
    participant Caller
    participant Export as export_page
    participant DB as Session
    Caller->>Export: owner_id, record_kind, limit, cursor
    Export->>Export: validate owner and limit
    Export->>DB: count snapshot rows
    Export->>DB: select page by created_at, id
    Export-->>Caller: SourceMetadataExportPage with next cursor
```

Sources: [modules/sources/_export.py:158-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_export.py#L158-L205)

## Summary

A domain module in Umwelt-OS extends the platform through a `ModuleDescriptor` subclass. The descriptor declares dependencies, routes, event contracts, tools, scheduled jobs, and navigation. The lifecycle layer uses these declarations to compute enablement and blocking, and it persists workspace choices with CAS and dependency checks. Tools must resolve scope and record output fences, and exports must use bounded pages with explicit columns. The provided files do not show the module discovery mechanism or the full router and event-consumer wiring.