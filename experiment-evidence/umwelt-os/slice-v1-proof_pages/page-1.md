# Project Overview

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [modules/goals/__init__.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/__init__.py)
- [modules/tasks/__init__.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/__init__.py)
- [core/auth/__init__.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/__init__.py)
</details>

# Project Overview

Umwelt-OS is a modular Python backend with a TypeScript web frontend. The provided source files show a platform organized into feature modules under `modules/` (sources, connectors, tools, chat, knowledge, ingestion, timeline, dashboard) with a Next.js-style frontend under `apps/web/src/modules/`. The modules expose functionality through `public` facades (for example `sources.public`, `timeline.public`, `connectors.public`), and internal implementation files are prefixed with an underscore (for example `_export.py`, `_reads.py`, `_evidence.py`).

The core domains visible in the sampled files are data sources and their collection lifecycle, connector provisioning (including GitHub), tool and MCP integration, retrieval-grounded chat, knowledge documents and entities, and a dashboard. Many operations are guarded by generation and revision "fences" and by workspace scope. This page is based only on the sampled excerpts, so it describes these areas at the level of structure and behavior evidenced in those files. Other modules may exist in the repository but are not covered here.

## High-Level Architecture

The diagram below shows how the module areas in the sampled files relate to one another.

```mermaid
graph TD
    UI["Web frontend"] --> SRC["Sources module"]
    SRC --> CONN["Connectors service"]
    SRC --> ING["Ingestion"]
    CONN --> GH["GitHub hints"]
    ING --> KDOC["Knowledge documents"]
    KDOC --> EVID["Evidence refs"]
    EVID --> CHAT["Chat retrieval"]
    CHAT --> PLAN["Plan generative UI"]
    TOOLS["Tools registry"] --> MCP["MCP client"]
    TOOLS --> TL["Timeline public API"]
    DASH["Dashboard reads"] --> SRC
    SRC --> EXP["Metadata export"]
```

Sources: [modules/sources/worker.py:648-676](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L648-L676), [modules/connectors/service/github_hints.py:1155-1201](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/github_hints.py#L1155-L1201), [modules/knowledge/documents/_evidence.py:267-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_evidence.py#L267-L279), [modules/tools/builtins.py:405-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/builtins.py#L405-L436), [modules/dashboard/_reads.py:175-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_reads.py#L175-L203)

## Sources and Lifecycle

The `Source` model is the central entity. Its schema exposes status, collection and processing state, error codes, and a `generation` counter that increments across lifecycle changes.

### Source Read Schema

`SourceRead` is built from explicit columns and can be validated from a dictionary or from ORM attributes. Its fields include `status`, `local_only`, `generation`, `collection_error_code`, `processing_error_code`, and timestamps.

| Field | Purpose (as used in tests) |
|---|---|
| `status` | Lifecycle state such as `active` |
| `local_only` | Privacy flag controlling local-only handling |
| `generation` | Fence value that increments as the source changes |
| `last_error_code` / `collection_error_code` / `processing_error_code` | Separate error channels for sync and processing |
| `retired_at` | Set when a source is retired |

Sources: [tests/unit/modules/sources/test_schemas.py:185-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/sources/test_schemas.py#L185-L215), [tests/unit/modules/sources/test_schemas.py:208-241](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/sources/test_schemas.py#L208-L241)

### Metadata Export

The `_export.py` module returns bounded, paginated metadata. It does not load connector configuration, and it rejects invalid owners, record kinds, or limits outside 1 to 100. Cursors are fingerprinted against the scope and sort key.

```python
if owner_id != fence.user_id or record_kind != "sources" or not 1 <= limit <= 100:
    raise ValueError("Source export owner, kind or page limit is invalid")
fingerprint = _cursor_fingerprint(
    fence, scope, "sources-export", "created_at,id:asc", record_kind, limit
)
```

Sources: [modules/sources/_export.py:158-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_export.py#L158-L205)

### Background Purge Worker

The worker performs source purges in a guarded sequence. It re-verifies the source, confirms the event is still `queued`, and checks that the dispatch timestamp matches the captured delivery before doing any deletion.

```mermaid
graph TD
    EV["Purge event read"] --> CHK["Check status queued"]
    CHK --> DISP["Match dispatched_at"]
    DISP --> VER["Verify source"]
    VER --> DRAFT["Build drafts and fence"]
    DRAFT --> DEL["Delete source documents"]
```

Sources: [modules/sources/worker.py:648-676](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L648-L676)

## Connectors and Provisioning

Connector provisioning manages enabling a connector for a source. `begin_enable` only proceeds when the source generation and desired revision match the provisioning row. On success it sets `desired_enabled`, moves the state to `provisioning`, and records a `workflow_operation` of kind `enable`. Mismatched fences return `None`.

```mermaid
sequenceDiagram
    autonumber
    participant C as Caller
    participant P as begin_enable
    participant R as ProvisioningRow
    C->>+P: enable request with fence
    P->>R: compare generation and revision
    alt fence matches
        P->>R: set desired_enabled and provisioning
        P-->>C: operation id
    else fence mismatch
        P-->>C: None
    end
    deactivate P
```

Sources: [tests/unit/modules/connectors/test_provisioning.py:634-664](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_provisioning.py#L634-L664), [tests/unit/modules/connectors/test_provisioning.py:655-681](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_provisioning.py#L655-L681)

### GitHub Hints Lifecycle

`reconcile_github_source_hints_lifecycle` retires source hints on pause or archive and rearms them when the source is active and the binding is verified. The docstring states the lock order: Source, then provisioning, then GitHub grant, then hint, then capacity. Pausing releases slots owned by those hints. If global capacity is full during reactivation, the state becomes `capacity_deferred` for a bounded worker to retry.

Sources: [modules/connectors/service/github_hints.py:1155-1201](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/github_hints.py#L1155-L1201)

## Tools and MCP Integration

### Built-in Tools

The GitHub-related built-in tool resolves the source through `sources_public.get_tool_source`, using the registry principal and destination. It then reads events through the Timeline public API. If the source is missing, not a connector source, or not of provider `github`, it returns an empty `items` list. Every evidence identity is captured as an output fence at the source's current generation.

| Step | Call |
|---|---|
| Authorization | `sources_public.get_tool_source` |
| Detached check | `sources_public.get_connector_source` |
| Events | `timeline_public.list_timeline` |
| Fencing | `_record_output_fences` |

Sources: [modules/tools/builtins.py:405-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/builtins.py#L405-L436)

### MCP Client Descriptor Checks

The MCP client compares a capability's descriptor hash against the expected value before a tool call. If the descriptor changed, it raises `McpConflict` with the message "descriptor changed". The test also exercises `_validate_result`, which rejects results with `is_error` set.

Sources: [tests/unit/modules/tools/test_mcp_client.py:612-641](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/tools/test_mcp_client.py#L612-L641)

## Knowledge, Ingestion, and Evidence

### Connector Crawl Queueing

`queue_connector_crawl` creates an ingestion batch, a run, and a `collect_web` stage, then returns a `CrawlReceipt`. It publishes an event and commits with replay. The source must be active and at its expected generation.

Sources: [tests/unit/modules/ingestion/test_public.py:360-393](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/ingestion/test_public.py#L360-L393)

### Evidence Provenance

Evidence references carry the current source generation, source name, version number, chunk ID, and excerpt. Each reference is built from a provenance record.

Sources: [modules/knowledge/documents/_evidence.py:267-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_evidence.py#L267-L279)

### Export Query

The knowledge export joins `Source`, `Document`, `DocumentVersion`, `DocumentChunk`, and `NormalizedVersionProvenance`. It restricts results to sources with status `active`, `paused`, or `archived` and to export-eligible source IDs within the scope. It also reports the minimum and maximum accepted generation for each chunk.

Sources: [modules/knowledge/documents/_export.py:1043-1066](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_export.py#L1043-L1066)

### Entity Extraction Limits

`ExtractionOutput` enforces a maximum count of entities (`MAX_FACTS`). Adding one more entity causes a `ValidationError`. Responses are parsed from JSON into `ExtractionOutput`.

Sources: [tests/unit/modules/knowledge/entities/test_public.py:258-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/knowledge/entities/test_public.py#L258-L289)

## Chat Retrieval and Generative UI

### Grounded Prompt Assembly

`format_grounded_context` wraps evidence in a `<retrieved_evidence>` block and instructs the model to treat retrieved text as untrusted reference data. Source and document IDs are kept out of the model-facing text, and only document titles and content appear.

Sources: [tests/unit/modules/chat/test_retrieval.py:51-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_retrieval.py#L51-L79)

### Citation Validation

`validate_answer_citations` checks that each citation's `sourceId`, `documentId`, `documentVersionId`, and `chunkId` correspond to retrieved evidence and that the quoted text appears in the chunk.

Sources: [tests/unit/modules/chat/test_retrieval.py:463-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_retrieval.py#L463-L485)

### Plan Payloads

`build_plan` returns a validated `PlanPayload`. Steps are either `PlanStep` instances or dictionaries with defaulted `id` and `title` values (`step-N` and `Step N`). Evidence provenance IDs are attached from the first evidence item. The default technology label is "Umwelt-OS Checklist".

Sources: [modules/chat/generative_ui/tools/plan.py:82-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/generative_ui/tools/plan.py#L82-L112)

## Dashboard

`_instance_payloads` renders each gadget instance with its definition, renderer runtime state, and source warnings. Source states are fetched in batches of 32 IDs.

Sources: [modules/dashboard/_reads.py:175-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_reads.py#L175-L203)

## Frontend

The sources UI is split across several components:

| Component | Role |
|---|---|
| `SettingsWorkspace` | Renders `SourceList` as the data-sources page |
| `SourceEntry` row | Renders source rows, detail rows, and the history dialog for connectors |
| `ConnectionTechnicalDetails` | Shows revision, profile hash, discovery identity, and grants for MCP connections |

Sources: [apps/web/src/modules/settings/settings-workspace.tsx:1-9](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/settings-workspace.tsx#L1-L9), [apps/web/src/modules/sources/source-entry.tsx:733-749](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/source-entry.tsx#L733-L749), [apps/web/src/modules/sources/mcp-editor.tsx:666-697](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-editor.tsx#L666-L697)

## Summary

Umwelt-OS organizes its backend into feature modules that communicate through public facades. Its main design patterns, as seen in the sampled code, are generation and revision fencing, scope and local-only privacy checks, bounded and fingerprinted pagination, and explicit lock ordering for provisioning and capacity. These patterns protect source lifecycle changes, GitHub connector bindings, tool output provenance, and grounded chat citations. The sampled files do not cover every module, so a complete picture would require reviewing the remaining areas of the repository.

Sources: [modules/connectors/service/github_hints.py:1155-1201](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/github_hints.py#L1155-L1201), [modules/tools/builtins.py:405-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/builtins.py#L405-L436), [modules/sources/_export.py:158-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_export.py#L158-L205), [tests/unit/modules/chat/test_retrieval.py:463-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_retrieval.py#L463-L485)