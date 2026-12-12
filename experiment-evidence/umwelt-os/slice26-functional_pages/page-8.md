# Ingestion, Connectors, and Search Data Pipeline

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [modules/connectors/registry.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/registry.py)
- [modules/connectors/collection.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection.py)
- [modules/connectors/scheduler.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py)
- [modules/ingestion/dispatcher.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/dispatcher.py)
- [modules/ingestion/_worker/normalize.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/normalize.py)
- [modules/knowledge/documents/worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/worker.py)
- [modules/search/indexing/_runner.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_runner.py)
- [core/storage/backend.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/storage/backend.py)
- [core/events/dispatch.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/dispatch.py)
</details>

# Ingestion, Connectors, and Search Data Pipeline

The ingestion pipeline receives source-backed content (uploaded files, connector crawls, and normalization requests), tracks it through durable runs, batches, and stages, and hands normalized evidence to downstream modules such as knowledge documents and search. Connectors (for example GitHub, web crawls, RSS, and Google Calendar) produce the raw content, while the sources module owns the source records that gate collection and purge operations.

The pipeline is event-driven. Each stage is requested through a domain event, consumed by an ingestion stage handler, and guarded by row-level locks and generation fences so that stale or duplicate work is rejected. The provided files cover the ingestion descriptor, the stage locking logic, connector admission and provider collection, source-level cleanup, and tool access. The search indexing internals and the event dispatch and storage backend implementations were not included in the provided context, so this page does not describe them.

For related topics, see [Event System](#event-system) and [Source Management](#source-management). These page anchors are suggested links and are not confirmed by the provided files.

## Module Descriptor and Event Contracts

The ingestion module is declared as a frozen `IngestionDescriptor` dataclass. It names its dependencies, provided and required capabilities, HTTP routes, scheduled jobs, and the events it emits and consumes.

| Field | Value | Purpose |
|---|---|---|
| `id` | `"ingestion"` | Module identifier |
| `dependencies` | `("sources", "knowledge.documents")` | Required modules |
| `optional_dependencies` | `("connectors", "knowledge.observations")` | Optional modules |
| `provides` | `ingestion_runs`, `ingestion_receipts`, `source_observations`, `normalized_evidence` | Capabilities exposed |
| `requires` | `sources`, `document_versions` | Capabilities consumed |
| `routes` | `/api/v1/ingestion`, `/api/v1/documents/upload` | HTTP entry points |

Sources: [modules/ingestion/descriptor.py:1-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L1-L52)

The `emitted_events` field includes `document.file.uploaded`, `ingestion.stage.requested`, `ingestion.normalize.requested`, `document.version.ready`, and `news.document.ready`. The `consumed_events` field includes the same upload, stage, and normalize events plus `connector.crawl.requested`.

Sources: [modules/ingestion/descriptor.py:1-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L1-L52)

Event consumers are registered as `EventConsumerSpec` entries. Connector crawl and normalize requests are both handled by `IngestionStageEventHandler`:

```python
EventConsumerSpec(
    "connector.crawl.requested",
    "process_ingestion_event",
    ("modules.connectors",),
    "modules.ingestion.public:IngestionStageEventHandler",
),
EventConsumerSpec(
    "ingestion.normalize.requested",
    "process_normalize_event",
    ("modules.ingestion",),
    "modules.ingestion.public:IngestionStageEventHandler",
),
```

Sources: [modules/ingestion/descriptor.py:68-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/descriptor.py#L68-L86)

## Stage Model and Event-to-Stage Mapping

Each run is linked to a batch and one or more stages. The incoming event type determines which stage a worker operates on.

| Event type | Stage key |
|---|---|
| `ingestion.stage.requested` | `receive` |
| `connector.crawl.requested` | `collect_web` |
| `ingestion.normalize.requested` | `normalize` |
| `document.file.uploaded` | `parse_file` |

Sources: [modules/ingestion/_worker/lock.py:535-577](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/lock.py#L535-L577)

The normalize stage query joins `IngestionRun`, `IngestionBatch`, and `IngestionStage`, with an outer join to `SourceIngestionState`. It filters on the run, workspace, actor, membership revision, source, batch generation, and stage key.

Sources: [modules/ingestion/_worker/lock.py:87-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/lock.py#L87-L109)

## Locking and Fencing

`_lock_run_batch_stage` acquires locks in a fixed order: source ingestion state first, then the run, the batch, and the stage. It returns `None` if the run or batch no longer matches, so stale work is dropped rather than applied.

```mermaid
graph TD
    A[Lock source state] --> B[Lock run row]
    B --> C{Run found?}
    C -- No --> D[Return None]
    C -- Yes --> E[Lock batch row]
    E --> F{Batch matches generation?}
    F -- No --> D
    F -- Yes --> G[Lock stage row]
    G --> H[Return locked tuple]
```

Sources: [modules/ingestion/_worker/lock.py:535-577](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/lock.py#L535-L577)

The run lookup matches workspace, actor, membership revision, and source ID. The batch lookup matches `source_generation` against the current source generation. Both checks prevent work from running after a source has been reconfigured.

Sources: [modules/ingestion/_worker/lock.py:535-577](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/lock.py#L535-L577)

## Connector Crawl Queuing

`queue_connector_crawl` creates a batch, a run, and a `collect_web` stage, then publishes `connector.crawl.requested` and returns a `CrawlReceipt`. The unit test patches collection fencing, source admission, event publishing, and commit replay to verify this flow.

```mermaid
sequenceDiagram
    autonumber
    participant C as Caller
    participant I as Ingestion Queue
    participant S as Source Lock
    participant E as Event Bus
    C->>+I: queue_connector_crawl
    I->>S: Lock source projection
    S-->>I: Projection and fence
    I->>I: Create batch, run, collect_web stage
    I->>E: publish connector.crawl.requested
    I-->>-C: CrawlReceipt with run_id
```

Sources: [tests/unit/modules/ingestion/test_public.py:360-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/ingestion/test_public.py#L360-L415)

The test asserts that the receipt has a `run_id` and that exactly one event of type `connector.crawl.requested` is published.

Sources: [tests/unit/modules/ingestion/test_public.py:385-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/ingestion/test_public.py#L385-L415)

## RSS Admission and Collector Handoff

The connectors routes validate the RSS configuration before collection. If the configuration has changed since the request was admitted, the route returns HTTP 409.

Sources: [modules/connectors/routes.py:1296-1324](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1296-L1324)

The route then proves admission with a `CollectionRequestRef` built from the request ID and admission token, checks the collector token, and rolls back the session before making an outbound HTTP call with a 65-second timeout.

Sources: [modules/connectors/routes.py:1296-1324](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1296-L1324)

## Provider Collection

### GitHub Repositories

`collect_github_repository` skips any issue record that contains a `pull_request` key, which prevents pull requests returned by the issues endpoint from being collected twice. Pull requests are collected separately from the pulls listing.

Sources: [tests/unit/modules/connectors/test_github_adapter.py:393-418](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_github_adapter.py#L393-L418)

### Google Calendar Events

The Calendar adapter builds an allowlisted `source_fields` provenance dictionary. Identity, status, and up to 32 recurrence rules are always included. Start and end times are truncated to 64 characters, time zones to 128, and recurrence rules to 255. Optional fields appear only when the provider supplies strings.

Sources: [modules/connectors/providers/google_api.py:618-654](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L618-L654)

## Source Status and Provider Selection

`_select_provider_sources` admits the scope once, then selects non-archived sources for the requested providers. Results are ordered oldest first and bounded to 500 rows. The ORM and DTO listings share this selection logic.

Sources: [modules/sources/_connectors.py:51-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_connectors.py#L51-L85)

`_connector_status` builds a `ConnectorStatusRead` per source from fields including `last_success_at`, `last_error_at`, `last_error_code`, and `collected_at`.

Sources: [modules/sources/_connectors.py:51-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_connectors.py#L51-L85)

## Purge and Cleanup

The source purge worker processes a purge event only when it is still `queued` and its `dispatched_at` matches the delivery captured earlier. It then re-verifies the source. If the operation's `documents_status` is `queued`, it deletes source documents before continuing.

Sources: [modules/sources/worker.py:648-676](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L648-L676)

Document cleanup looks up its event with `get_document_cleanup_event`. If the event is missing, the cleanup worker publishes a new `DomainEvent`.

Sources: [modules/knowledge/documents/_worker/cleanup.py:483-505](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_worker/cleanup.py#L483-L505)

## Tool Access to Connector Data

The GitHub-backed tool reads events through the timeline public API. It resolves the source using the registry principal and destination. If the source is missing, detached, or its provider is not `github`, it records empty output fences and returns no items. Otherwise, every evidence identity is captured as an output fence at the source's current generation.

Sources: [modules/tools/builtins.py:405-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/builtins.py#L405-L436)

## Event Validation

`make_source_change` rejects a `generation` below 1 and any status outside the allowed literal set, raising a `ValidationError`. `make_ingestion_change` builds a validated `IngestionChanged` event from source and run IDs.

Sources: [tests/unit/core/test_events.py:173-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_events.py#L173-L207)

## Summary

The pipeline turns connector crawls, file uploads, and normalize requests into durable, fenced stages. Ingestion's descriptor declares its contracts, and `_lock_run_batch_stage` enforces lock ordering and generation checks. Connector admission guards RSS collection. Provider adapters for GitHub and Google Calendar control what content and provenance are stored. Source purge and document cleanup run as queued, verified operations. Search indexing and the event dispatch and storage backend implementations are outside the provided files and are not covered here.