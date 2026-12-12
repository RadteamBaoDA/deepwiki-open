# Module Architecture and Boundaries

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [modules/__init__.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/__init__.py)
- [core/module_descriptor.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/module_descriptor.py)
- [core/modules.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py)
- [modules/chat/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/public.py)
- [modules/connectors/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/public.py)
- [modules/knowledge/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/public.py)
- [scripts/importlinter_contracts.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/scripts/importlinter_contracts.py)
- [tests/unit/architecture/test_module_boundaries.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/architecture/test_module_boundaries.py)
</details>

# Module Architecture and Boundaries

Umwelt-OS is organized as a set of feature modules under `modules/`, such as `sources`, `settings`, `memory`, `dashboard`, `chat`, `connectors`, `ingestion`, and `knowledge`. Each module keeps its implementation in private, underscore-prefixed files (for example `_export.py`, `_service.py`, `_activation.py`) and exposes a deliberate surface through a `public.py` module. The architecture enforces these boundaries in two ways: cross-module imports are checked by an import-linter contract, and tests patch and call other modules through their public entry points.

This page covers the boundary conventions, the enforcement mechanism, and how representative modules implement their internal layers. Related areas, such as source lifecycle and connector provisioning, depend on these conventions but are not documented in the provided files.

## Public Module Boundary Pattern

Cross-module access is expected to go through a module's `public` surface. The ingestion tests show this pattern: they patch `modules.connectors.public.is_native_provider` and `modules.sources.public.record_collection_started_in_uow` rather than reaching into owner internals.

```python
with (
    patch_ingestion("_lock_source_projection", return_value=_projection(source)),
    patch("modules.connectors.public.is_native_provider", return_value=False),
    patch("modules.connectors.public.require_collection_fence", return_value=True),
    patch("modules.sources.public.record_collection_started_in_uow", return_value=True),
    patch_ingestion("publish_event", return_value=None) as mock_pub,
    patch_ingestion("commit_with_replay", return_value=None),
):
```

Sources: [tests/unit/modules/ingestion/test_public.py:360-393](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/ingestion/test_public.py#L360-L393)

Internal helpers are also patched by their private module path, which shows the internals are scoped to their owner:

```python
patch(
    "modules.connectors.provisioning._activation.lock_connector",
    return_value=(source, row, {}),
),
```

Sources: [tests/unit/modules/connectors/test_provisioning.py:655-681](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_provisioning.py#L655-L681)

## Import Boundary Enforcement

`scripts/importlinter_contracts.py` defines a custom contract that reports forbidden cross-module imports. Violations are collected into `metadata["violations"]` and printed per importer.

| Element | Behavior | Source |
|---|---|---|
| `render_broken_contract` | Prints each offending import as `importer -> imported (lines)`, grouped by importer | [scripts/importlinter_contracts.py:93-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/scripts/importlinter_contracts.py#L93-L109) |
| Violation metadata | Stores `violations`, `warnings`, and `ignored_import_count` | [scripts/importlinter_contracts.py:93-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/scripts/importlinter_contracts.py#L93-L109) |
| Remediation guidance | Directs developers to import the owner's public module, add a DTO or read projection re-export, or document an exception in `.importlinter` `ignore_imports` | [scripts/importlinter_contracts.py:93-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/scripts/importlinter_contracts.py#L93-L109) |

```mermaid
graph TD
    A[Importer module] --> B{Import contract check}
    B -->|Owner public module| C[Allowed]
    B -->|Owner private file| D[Violation recorded]
    D --> E[Printed as importer to imported]
    E --> F[Fix via public re-export]
    E --> G[Or add ignore_imports entry]
```

Sources: [scripts/importlinter_contracts.py:93-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/scripts/importlinter_contracts.py#L93-L109)

## Module Lifecycle and Dependency Boundaries

`modules/settings/lifecycle.py` manages module enablement at the workspace level. Each module is described by a descriptor that declares dependencies, tools, scheduled jobs, and navigation. The lifecycle layer computes whether a module is blocked by disabled dependencies.

| Field | Source of value |
|---|---|
| `explicitly_disabled` | Membership in the disabled set |
| `dependencies` | `descriptor.dependencies` |
| `blocked_by` | Dependencies that are disabled |
| `tools` | `descriptor.tools` |
| `scheduled_jobs` | `getattr(descriptor, "scheduled_jobs", ())` |
| `navigation` | Copies of `descriptor.navigation` items |

Sources: [modules/settings/lifecycle.py:123-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L123-L159)

`save_module_lifecycle` persists the owner's workspace choice. Its docstring specifies the rules:

- Access and auth locks are acquired before changes, using compare-and-swap (CAS) and dependency checks.
- Instance-level toggles fail with HTTP 422 before any settings mutation.
- Unavailable dependencies fail with HTTP 409.
- A valid workspace save drops legacy instance IDs.
- The function does not update any process registry; the caller commits the session.

Sources: [modules/settings/lifecycle.py:123-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L123-L159)

```mermaid
sequenceDiagram
    autonumber
    participant Caller
    participant Lifecycle as save_module_lifecycle
    participant Settings as Settings store
    Caller->>Lifecycle: ModuleLifecycleUpdate
    Lifecycle->>Lifecycle: require_settings_scope
    alt Instance toggle
        Lifecycle-->>Caller: 422 before mutation
    else Dependency unavailable
        Lifecycle-->>Caller: 409 conflict
    else Valid workspace save
        Lifecycle->>Settings: CAS update, drop legacy IDs
        Lifecycle-->>Caller: ModuleLifecycleRead
    end
    Note over Caller,Settings: Caller commits the session
```

Sources: [modules/settings/lifecycle.py:123-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L123-L159)

## Layered Private Implementation

Modules separate read/export, service, and workflow logic into private files. Each layer is responsible for a single concern.

### Sources Export Layer

`modules/sources/_export.py` returns metadata only. Its docstring states that it excludes all provider configuration and secrets. `_source_export_read` builds `SourceRead` from explicit columns, so connector configuration is never loaded.

```python
def _source_export_read(row: Any) -> SourceRead:
    """Build one safe source record from explicit columns, never loading connector configuration."""
    return SourceRead(**row._mapping)
```

`export_page` enforces scope admission, owner matching, `record_kind == "sources"`, and a page limit of 1 to 100. It uses a cursor fingerprint tied to the fence, scope, and sort order.

Sources: [modules/sources/_export.py:158-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_export.py#L158-L205)

### Sources Worker Purge Flow

`modules/sources/worker.py` runs the purge pipeline. It verifies the event status and dispatch time, re-verifies the source, builds drafts, and deletes documents before proceeding.

Sources: [modules/sources/worker.py:648-676](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L648-L676)

### Memory Service Invalidation

`modules/memory/_service.py` invalidates memories through a fixed sequence: admission with locking, a scoped lookup by ID and workspace, an export-privacy lock, and a provenance evidence lock.

Sources: [modules/memory/_service.py:507-536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L507-L536)

```mermaid
graph TD
    A[invalidate_memory] --> B[_admit with lock]
    B --> C[Scoped memory lookup]
    C -->|Not found| D[Return None]
    C -->|Found| E[lock_export_privacy]
    E --> F[_lock_live_provenance_evidence]
    F --> G[Invalidate memory]
```

Sources: [modules/memory/_service.py:507-536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L507-L536)

## Dashboard Gadget Validation

`modules/dashboard/gadgets.py` validates renderer-to-source compatibility. It checks:

| Check | Error code |
|---|---|
| Renderer does not accept data sources | `source_incompatible` |
| Source count exceeds the limit (1 for `single` mode, else `max_sources`) | `source_limit` |
| Source does not produce an accepted shape | `source_incompatible` |

`_check_templates` runs at import time and raises `ValueError` if a template references an unknown renderer or has an invalid default configuration.

Sources: [modules/dashboard/gadgets.py:800-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/gadgets.py#L800-L832)

## Chat Plan Tool Provenance

`modules/chat/generative_ui/tools/plan.py` builds a validated `PlanPayload`. It accepts explicit steps or grounded answer text. Steps are normalized to `PlanStep` objects, with defaults such as `step-{idx}` and `Step {idx}`. Provenance IDs (source, document, and chunk) are taken from the first evidence item through `_first_provenance`.

Sources: [modules/chat/generative_ui/tools/plan.py:82-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/generative_ui/tools/plan.py#L82-L112)

## Provisioning Fence Rules

Connector provisioning tests show the fence checks that guard module state transitions:

- `begin_enable` returns `None` when the source generation or revision does not match the fence (`test_begin_enable_fence_mismatch_returns_none`).
- `save_desired` bumps the revision and stages deactivation of a previously active connector (`test_save_desired_bumps_revision_and_handles_prior_active`).

Sources: [tests/unit/modules/connectors/test_provisioning.py:549-580](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_provisioning.py#L549-L580), [tests/unit/modules/connectors/test_provisioning.py:634-664](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_provisioning.py#L634-L664)

## Summary

Umwelt-OS keeps module boundaries through three mechanisms: a `public.py` surface for cross-module access, private underscore-prefixed implementation files, and an import-linter contract that reports violations and suggests public re-exports. Lifecycle, export, worker, memory, and dashboard code apply these rules through scope admission, CAS and fence checks, and explicit field projections that exclude secrets. Together these keep each module's internals private while exposing controlled entry points.