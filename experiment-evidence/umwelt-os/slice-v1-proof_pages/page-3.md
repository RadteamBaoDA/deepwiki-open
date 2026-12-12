# Module Boundaries and Descriptors

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [modules/goals/descriptor.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py)
- [modules/tasks/descriptor.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py)
- [scripts/importlinter_contracts.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/scripts/importlinter_contracts.py)
</details>

# Module Boundaries and Descriptors

Umwelt-OS is organized as a set of backend modules, each declaring its identity, dependencies, routes, events, and scheduled work through a frozen descriptor dataclass. The descriptors are the declarative layer that the platform reads to decide how modules are wired together, which routers are mounted, which events are emitted or consumed, and whether a module can be enabled or disabled.

The descriptors are complemented by enforcement at two other levels. An import-linter contract script rejects cross-module imports that bypass a module's public API, and the dashboard gadget registry validates its own renderer and template definitions when the module is imported. Module lifecycle management in settings uses the descriptor's dependency data to block unsafe enable or disable operations.

For related topics, see [Module Lifecycle and Settings](#module-lifecycle-and-settings), [Event-Driven Ingestion](#event-driven-ingestion), and [Dashboard Gadget Registry](#dashboard-gadget-registry).

## Descriptor Structure

Every module describes itself with a frozen dataclass that subclasses `ModuleDescriptor`. The `SourceDescriptor` and `IngestionDescriptor` follow the same shape: identity fields, dependency tuples, routes, event tuples, and router specifications.

```python
@dataclass(frozen=True)
class SourceDescriptor(ModuleDescriptor):
    id: str = "sources"
    dependencies: tuple[str, ...] = ()
    optional_dependencies: tuple[str, ...] = ("chat", "connectors", "dashboard", ...)
    routes: tuple[str, ...] = ("/api/v1/sources",)
    routers: tuple[RouterSpec, ...] = (
        RouterSpec("modules.sources.system_routes", 55),
        RouterSpec("modules.sources.routes", 60),
    )
    erasure_module: str | None = "modules.sources.erasure"
    erasure_order: int = 190
```

Sources: [modules/sources/descriptor.py:1-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L1-L49)

| Field | Purpose | Sources example |
|---|---|---|
| `id`, `name`, `version` | Module identity | `"sources"`, `"Sources"`, `"1.0.0"` |
| `dependencies` | Hard requirements that block enablement | `()` for sources |
| `optional_dependencies` | Soft integrations, not required to run | `chat`, `connectors`, `ingestion`, and others |
| `routes` | Public API prefixes | `/api/v1/sources` |
| `routers` | `RouterSpec` entries with module path and ordering value | `system_routes` at 55, `routes` at 60 |
| `emitted_events` / `consumed_events` | Event contract | `source.purge.requested`, `source.purge.coverage` |
| `event_consumers` | `EventConsumerSpec` handlers bound to events | Purge processing |
| `erasure_module` / `erasure_order` | Data erasure participation and ordering | `modules.sources.erasure`, 190 |
| `tools`, `navigation`, `settings_schema` | Exposed tools, UI nav, and settings | `sources.list_sources`, `/sources` |

Sources: [modules/sources/descriptor.py:1-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L1-L49)

The ingestion module shows the same pattern with a richer dependency graph and explicit scheduled jobs:

```python
dependencies: tuple[str, ...] = ("sources", "knowledge.documents")
optional_dependencies: tuple[str, ...] = ("connectors", "knowledge.observations")
requires: tuple[str, ...] = ("sources", "document_versions")
provides: tuple[str, ...] = ("ingestion_runs", "ingestion_receipts", ...)
```

Sources: [modules/ingestion/descriptor.py:1-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L1-L52)

### Dependency Model

The distinction between `dependencies` and `optional_dependencies` determines runtime behavior. Hard dependencies gate enablement, while optional dependencies only add capability when present. The ingestion descriptor, for example, requires `sources` and `knowledge.documents` but can operate with `connectors` or `knowledge.observations` absent.

```mermaid
graph TD
    A[ingestion] --> B[sources]
    A --> C[knowledge.documents]
    A -.optional.-> D[connectors]
    A -.optional.-> E[knowledge.observations]
    F[sources] --> G[no hard deps]
```

Sources: [modules/ingestion/descriptor.py:1-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L1-L52), [modules/sources/descriptor.py:1-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L1-L49)

### Event Contracts

Descriptors declare both sides of the event bus. `IngestionDescriptor` emits `document.file.uploaded`, `ingestion.stage.requested`, and `news.document.ready`, and consumes `connector.crawl.requested` alongside its own stage events. `SourceDescriptor` pairs `source.purge.requested` as both emitted and consumed, with `EventConsumerSpec` binding the handler `process_source_purge` to the `modules.sources` module.

```mermaid
graph TD
    U[document.file.uploaded] --> I[ingestion]
    C[connector.crawl.requested] --> I
    I --> R[ingestion.stage.requested]
    I --> N[news.document.ready]
    P[source.purge.requested] --> S[sources]
    S --> Q[source.purge.coverage]
```

Sources: [modules/ingestion/descriptor.py:1-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L1-L52), [modules/sources/descriptor.py:1-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/descriptor.py#L1-L49)

## Module Lifecycle Using Descriptors

The settings lifecycle reads each descriptor to build a `ModuleLifecycleEntry` per module. It records the declared dependencies, marks modules as `blocked_by` when a dependency is disabled, and treats a descriptor with `enabled=False` as blocked.

```python
if not descriptor.enabled:
    blocked.append(module_id)
entries.append(
    ModuleLifecycleEntry(
        id=module_id,
        enabled=enabled[module_id].enabled,
        explicitly_disabled=module_id in disabled,
        dependencies=list(descriptor.dependencies),
        blocked_by=blocked,
        scheduled_jobs=list(getattr(descriptor, "scheduled_jobs", ())),
    )
)
```

Sources: [modules/settings/lifecycle.py:123-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L123-L159)

`save_module_lifecycle` enforces the rules at write time. Per its docstring, instance-level toggles fail with HTTP 422 before any settings mutation, unavailable dependencies fail with 409, and writes use compare-and-swap on the configuration revision.

| Condition | Result | Sources |
|---|---|---|
| Instance-level toggle invalid | 422, no settings mutation | [modules/settings/lifecycle.py:123-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L123-L159) |
| Required dependency unavailable | 409 conflict | [modules/settings/lifecycle.py:123-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L123-L159) |
| Valid workspace save | Persists choice, drops legacy instance IDs | [modules/settings/lifecycle.py:123-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L123-L159) |

```mermaid
graph TD
    A[Save lifecycle update] --> B{Instance toggle valid}
    B -- no --> C[422 rejected]
    B -- yes --> D{Dependencies available}
    D -- no --> E[409 conflict]
    D -- yes --> F[CAS write revision]
    F --> G[Persist workspace choice]
```

Sources: [modules/settings/lifecycle.py:123-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L123-L159)

## Boundary Enforcement with Import Contracts

Module boundaries are enforced at the import level by `scripts/importlinter_contracts.py`. When a contract is broken, the script groups the offending imports by importer, prints each as `importer -> imported (lines)`, and instructs developers to import the owner's public module instead. Exceptions must be documented in `.importlinter` under `ignore_imports`.

```python
for item in check.metadata["violations"]:
    lines = ", ".join(f"l.{n}" for n in item["lines"])
    output.print_error(f"{item['importer']} -> {item['imported']} ({lines})", bold=False)
output.print_error(
    "Import the owner's public module instead (add a DTO/query re-export or an approved read projection "
    "there), or document a justified exception in .importlinter ignore_imports.",
    bold=False,
)
```

Sources: [scripts/importlinter_contracts.py:93-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/scripts/importlinter_contracts.py#L93-L109)

This complements the descriptor model. Descriptors declare what a module exposes (`provides`, `routes`, `tools`), and the contracts ensure other modules consume only those exposed surfaces, such as the `sources` public module used by other packages.

```mermaid
graph TD
    A[Other module code] --> B{Imports owner public module}
    B -- yes --> C[Allowed]
    B -- no --> D[Contract violation]
    D --> E[Reported with line numbers]
    E --> F[Fix or ignore_imports entry]
```

Sources: [scripts/importlinter_contracts.py:93-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/scripts/importlinter_contracts.py#L93-L109)

## Import-Time Validation of Registry Descriptors

The dashboard gadget module applies similar fail-fast validation to its own descriptors. `_check_templates` runs at import, raising `ValueError` when a template references an unknown renderer or an invalid default configuration. `validate_renderer_sources` checks selected data sources against each renderer's `source_mode`, `max_sources`, and `accepted_shapes`.

```python
def _check_templates() -> None:
    for template in TEMPLATES:
        descriptor = _RENDERERS_BY_ID.get(template.renderer)
        if descriptor is None:
            raise ValueError(f"Template {template.id} uses unknown renderer {template.renderer}")
```

Sources: [modules/dashboard/gadgets.py:800-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/gadgets.py#L800-L832)

| Renderer `source_mode` | Source limit | Behavior |
|---|---|---|
| `none` | 0 | Any source raises `source_incompatible` |
| `single` | 1 | More than one source raises `source_limit` |
| Other | `descriptor.max_sources` | Limit applied if not `None` |

Sources: [modules/dashboard/gadgets.py:775-808](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/gadgets.py#L775-L808)

## Summary

Umwelt-OS encodes module boundaries declaratively. Each descriptor states its identity, hard and optional dependencies, routers, events, and erasure participation, and the lifecycle service uses these fields to block unsafe enable and disable operations. Import contracts enforce that other code only crosses into a module through its public surface, and the dashboard registry validates its own descriptor references at import time. Together these mechanisms keep module coupling explicit and checkable.