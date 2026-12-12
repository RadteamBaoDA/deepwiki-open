# High-Level Architecture

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [docker-compose.yml](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/docker-compose.yml)
- [docker-compose.base.yml](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/docker-compose.base.yml)
- [apps/api/main.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/api/main.py)
- [apps/worker/main.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py)
- [core/config.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/config.py)
- [core/modules.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py)
- [core/module_descriptor.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/module_descriptor.py)
- [specs/new-datasource-v2.md](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/specs/new-datasource-v2.md)
</details>

# High-Level Architecture

Umwelt-OS is organized as a set of domain modules under `modules/`, including `sources`, `connectors`, `ingestion`, `knowledge`, `chat`, `tools`, `timeline`, and `dashboard`, with a web frontend in `apps/web`. Each domain exposes a `public` facade (for example `modules.sources.public` and `modules.timeline.public`) that other modules call, while underscore-prefixed files such as `_export.py`, `_evidence.py`, and `_activation.py` hold internals. Sources: [modules/tools/builtins.py:405-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/builtins.py#L405-L436), [tests/unit/modules/connectors/test_provisioning.py:655-681](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_provisioning.py#L655-L681), [tests/unit/modules/ingestion/test_public.py:360-393](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/ingestion/test_public.py#L360-L393)

The excerpts show a consistent design: every mutating path is guarded by scope and multi-workspace parameters, generation and revision fences that reject stale work, and explicit lock ordering. Sources are the central aggregate. Connector provisioning, collection, knowledge ingestion, and tool access all validate against the source's current generation before acting. The excerpts are partial, so the descriptions below cover only behavior visible in the provided code.

## Module Layout and Dependency Flow

Tools and other consumers reach domain state through public facades rather than internal tables. The built-in GitHub timeline tool, for example, resolves a source through `sources_public`, confirms it is a GitHub connector, and reads events through `timeline_public`.

```mermaid
graph TD
    A[Tools builtins] --> B[Sources public]
    A --> C[Connectors public]
    A --> D[Timeline public]
    C --> E[Provisioning activation]
    C --> F[GitHub hints service]
    G[Ingestion public] --> B
    H[Knowledge documents] --> G
    I[Chat retrieval] --> H
```

Sources: [modules/tools/builtins.py:405-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/builtins.py#L405-L436), [tests/unit/modules/connectors/test_provisioning.py:655-681](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_provisioning.py#L655-L681), [tests/unit/modules/ingestion/test_public.py:360-393](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/ingestion/test_public.py#L360-L393), [tests/unit/modules/chat/test_retrieval.py:51-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_retrieval.py#L51-L79)

## Source Domain Model

`SourceRead` is the safe, read-only projection of a source. It carries identity, status, error and lifecycle timestamps, and generation, but no connector configuration. Sources: [tests/unit/modules/sources/test_schemas.py:185-241](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/sources/test_schemas.py#L185-L241)

| Field group | Fields | Purpose |
|---|---|---|
| Identity | `id`, `type`, `name`, `provider` | Source identity and connector kind |
| Status | `status`, `local_only` | Lifecycle state and privacy scope |
| Sync | `last_sync_at`, `last_success_at`, `last_error_at`, `last_error_code` | Sync health |
| Pipeline | `collected_at`, `indexed_at`, `collection_error_code`, `processing_error_code` | Collection and indexing progress |
| Fencing | `generation` | Monotonic fence for stale-work rejection |
| Lifecycle | `retired_at`, `created_at`, `updated_at` | Retirement and audit timestamps |

Export builds records from explicit columns and never loads connector configuration. Sources: [modules/sources/_export.py:158-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_export.py#L158-L205)

```python
def _source_export_read(row: Any) -> SourceRead:
    """Build one safe source record from explicit columns, never loading connector configuration."""
    return SourceRead(**row._mapping)
```
Sources: [modules/sources/_export.py:158-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_export.py#L158-L205)

### Metadata Export

`export_page` validates the owner, record kind, and page limit (1 to 100) before building a cursor fingerprint from scope and sort order, then takes a snapshot timestamp. Sources: [modules/sources/_export.py:158-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_export.py#L158-L205)

## Generation and Lock Fencing

Generation and revision fences are the main consistency mechanism. Work captured under one generation is rejected when the source has moved on. Sources: [tests/unit/modules/connectors/test_provisioning.py:634-664](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_provisioning.py#L634-L664), [modules/sources/worker.py:648-676](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L648-L676)

```mermaid
graph TD
    A[Source lock] --> B[Provisioning row]
    B --> C[GitHub grant]
    C --> D[Hint row]
    D --> E[Capacity slots]
```

The GitHub hint lifecycle documents this order explicitly: the caller holds the Source lock, then the flow continues Source, provisioning, GitHub grant, hint, and capacity. Active rearm acquires provisioning and slots before grant. Sources: [modules/connectors/service/github_hints.py:1155-1201](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/github_hints.py#L1155-L1201)

Worker purge paths re-verify the source and compare the captured dispatch timestamp before acting. They build a `source_fence` from the current source and only proceed if the queued event still matches. Sources: [modules/sources/worker.py:648-676](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L648-L676)

Fence mismatches are tested directly. `begin_enable` returns `None` when the source generation (2) differs from the row's generation (1). Sources: [tests/unit/modules/connectors/test_provisioning.py:634-664](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_provisioning.py#L634-L664)

## Connector Provisioning Lifecycle

Provisioning rows track `desired_enabled`, `desired_revision`, `state`, and `workflow_operation`. Sources: [tests/unit/modules/connectors/test_provisioning.py:549-580](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_provisioning.py#L549-L580), [tests/unit/modules/connectors/test_provisioning.py:655-681](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_provisioning.py#L655-L681)

```mermaid
graph TD
    A[save_desired call] --> B{Fence matches}
    B -- No --> C[Return none]
    B -- Yes --> D[Bump desired revision]
    D --> E{Prior state active}
    E -- Yes --> F[Stage deactivation]
    E -- No --> G[Store new configuration]
    H[begin_enable call] --> I[State provisioning]
    I --> J[Workflow kind enable]
```

Key behaviors:
- `save_desired` increments the revision and stages deactivation when a previously active connector is reconfigured. Sources: [tests/unit/modules/connectors/test_provisioning.py:549-580](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_provisioning.py#L549-L580)
- `begin_enable` sets `desired_enabled` to true, moves the state to `provisioning`, and records a workflow operation of kind `enable`. Sources: [tests/unit/modules/connectors/test_provisioning.py:634-664](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_provisioning.py#L634-L664)
- Pausing or archiving retires GitHub hints. Reactivation rearms them only under a verified binding. If global capacity is full, the state becomes `capacity_deferred` and a bounded worker retries. Sources: [modules/connectors/service/github_hints.py:1155-1201](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/github_hints.py#L1155-L1201)

## Collection Flow

### Queued Crawls

`queue_connector_crawl` creates a batch, a run, and a `collect_web` stage. It checks native-provider status and the collection fence, records collection start in the unit of work, publishes an event, and commits with replay. Sources: [tests/unit/modules/ingestion/test_public.py:360-393](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/ingestion/test_public.py#L360-L393)

### RSS Admission and Collector Calls

The RSS route rejects changed configuration with HTTP 409, proves admission, verifies the collector token, and then calls the collector through `httpx` with a 65-second timeout. The session is rolled back before the external call. Sources: [modules/connectors/routes.py:1296-1324](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1296-L1324)

```mermaid
sequenceDiagram
    autonumber
    participant R as RSS route
    participant DB as Session
    participant C as Collector
    R->>DB: Verify source fence
    alt Configuration changed
        R-->>R: HTTP 409
    else Fence valid
        R->>DB: Prove admission
        R->>DB: Verify collector token
        R->>DB: Rollback
        R->>+C: POST collection request
        C-->>-R: Response
    end
```

Sources: [modules/connectors/routes.py:1296-1324](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1296-L1324)

### Feed Validators

Feed fetches keep HTTP `etag` and `last_modified` values only when they are strings within length limits (256 and 64) and contain no control characters. Valid values are stored per URL for the next fetch. Sources: [modules/connectors/providers/feed_catalog.py:951-967](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/feed_catalog.py#L951-L967)

## Knowledge, Evidence and Cleanup

### Evidence Assembly

Evidence references are built with source generation, version, chunk, title, canonical URL, and excerpt fields. Sources: [modules/knowledge/documents/_evidence.py:267-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_evidence.py#L267-L279)

### Grounded Prompting and Citations

The context formatter marks retrieved text as untrusted reference data inside `<retrieved_evidence>` tags and keeps internal IDs out of model-facing source lines. Citations are validated against the evidence set. Sources: [tests/unit/modules/chat/test_retrieval.py:51-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_retrieval.py#L51-L79), [tests/unit/modules/chat/test_retrieval.py:463-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_retrieval.py#L463-L485)

### Entity Extraction Limits

`ExtractionOutput` enforces a maximum number of entities (`MAX_FACTS`) and rejects overflow with a `ValidationError`. Sources: [tests/unit/modules/knowledge/entities/test_public.py:258-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/knowledge/entities/test_public.py#L258-L289)

### Document Cleanup

Cleanup workers validate an identity (workspace, actor, membership revision, source, and source generation), build an `AccessFence`, and fetch the cleanup event. If it is missing, they publish a `DomainEvent`. Sources: [modules/knowledge/documents/_worker/cleanup.py:483-505](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_worker/cleanup.py#L483-L505)

## Chat, Plans, Tools and Dashboard

### Plan Generation

`build_plan` produces a validated `PlanPayload`. It uses explicit steps when provided, defaults step IDs and titles, and attaches provenance from the first evidence item. The default technology label is `Umwelt-OS Checklist`. Sources: [modules/chat/generative_ui/tools/plan.py:82-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/generative_ui/tools/plan.py#L82-L112)

### Source-Scoped Tools

The GitHub timeline tool takes its scope and local-only privacy from the registry principal and server destination. It captures every evidence identity as an output fence at the source's current generation. Sources: [modules/tools/builtins.py:405-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/builtins.py#L405-L436)

### Dashboard Gadgets

Renderers declare a `source_mode` (single or multiple), a `max_sources` limit, and `accepted_shapes`. Validation rejects incompatible or excess sources with `GadgetConfigError` codes such as `source_limit` and `source_incompatible`. Templates are validated at import time and fail if they name an unknown renderer. Sources: [modules/dashboard/gadgets.py:800-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/gadgets.py#L800-L832)

## Web Frontend

The MCP editor's `ConnectionTechnicalDetails` component shows the selected connection's revision, deployment profile hash (for stdio transports), discovery identity, and grants. It uses translation keys and a collapsible `<details>` element. Sources: [apps/web/src/modules/sources/mcp-editor.tsx:666-697](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-editor.tsx#L666-L697)

## Summary

Umwelt-OS is a modular monolith built around the Source aggregate. Domain modules expose public facades, and generation and revision fences guard every stateful path, from connector provisioning through collection, knowledge ingestion, and tool access. Lock ordering is documented and enforced in the GitHub hint lifecycle. Read models such as `SourceRead` and export pages exclude configuration and secrets by design. Sources: [modules/connectors/service/github_hints.py:1155-1201](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/github_hints.py#L1155-L1201), [modules/sources/_export.py:158-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_export.py#L158-L205), [tests/unit/modules/sources/test_schemas.py:185-241](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/sources/test_schemas.py#L185-L241)