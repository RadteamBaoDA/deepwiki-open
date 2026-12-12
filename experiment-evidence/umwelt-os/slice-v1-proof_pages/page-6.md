# Data Models and Erasure

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [modules/goals/models.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py)
- [modules/tasks/models.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py)
- [modules/goals/erasure.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py)
- [modules/tasks/erasure.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py)
</details>

# Data Models and Erasure

This page describes the core data models used for sources, connector provisioning, knowledge entities, relationships, and extraction evidence, and the erasure paths that remove or retire that data. The erasure logic is spread across knowledge graph partitions, connector workflows in n8n, account deletion orchestration, and source purge workers.

The provided excerpts show partial implementations only. The full SQLAlchemy model class definitions, the `ERASE_PARTITION_FENCE` query text, and the complete account deletion orchestrator are not included, so those details are not described here.

## Source Data Model

The `SourceRead` schema is the read representation of a source. It carries lifecycle, error, and generation metadata. The tests confirm that it validates from a dictionary and from ORM-style attributes.

| Field | Purpose (as evidenced by tests) |
|---|---|
| `id`, `type`, `name`, `provider`, `status` | Source identity and classification |
| `local_only` | Boolean flag; defaults to `False` in the dictionary case |
| `last_sync_at`, `last_success_at`, `last_error_at` | Sync timing |
| `last_error_code`, `collection_error_code`, `processing_error_code` | Separate error codes per pipeline stage |
| `collected_at`, `indexed_at` | Pipeline completion timestamps |
| `generation` | Integer version of the source; used as a fence in other modules |
| `retired_at` | Set when a source is retired |
| `created_at`, `updated_at` | Audit timestamps |

Sources: [tests/unit/modules/sources/test_schemas.py:185-241](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/sources/test_schemas.py#L185-L241)

## Connector Provisioning Fences

Connector provisioning state is keyed by `source_id` and `source_generation`. `begin_enable` only proceeds when both the source generation and the desired revision match the stored row. The test case for a generation mismatch confirms the rejection path.

```python
row = ConnectorProvisioning(
    source_id=source_id,
    source_generation=1,
    desired_revision=2,
)
```

Sources: [tests/unit/modules/connectors/test_provisioning.py:634-681](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_provisioning.py#L634-L681)

On success, the row is updated to `desired_enabled = True`, `state = "provisioning"`, and `workflow_operation["kind"] = "enable"`.

```mermaid
flowchart TD
    A["begin_enable request"] --> B["Lock connector row"]
    B --> C{"Generation and revision match?"}
    C -->|No| D["Return None"]
    C -->|Yes| E["Set desired_enabled true"]
    E --> F["Set state provisioning"]
    F --> G["Store workflow_operation enable"]
```

Sources: [tests/unit/modules/connectors/test_provisioning.py:634-681](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_provisioning.py#L634-L681)

## Knowledge Entity and Relationship Schemas

### Extraction Output

`ExtractedEntity` carries `key`, `name`, `type`, `description`, `chunk_ids`, and `confidence`. `ExtractionOutput` enforces a `MAX_FACTS` limit on entities; exceeding it raises `ValidationError`.

Sources: [tests/unit/modules/knowledge/entities/test_public.py:258-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/knowledge/entities/test_public.py#L258-L289)

### Graph Read Models

| Model | Key fields |
|---|---|
| `EntityGraphRead` | `id`, `type`, `name`, `revision` |
| `RelationshipRead` | `id`, `source_entity_id`, `target_entity_id`, `type`, `origin`, `confidence`, `valid_from`, `valid_to`, `metadata`, `created_at` |
| `NeighborRead` | `entity`, `relationship` |
| `NeighborPage` | `items`, `truncated`, `next_cursor` |

Sources: [tests/unit/modules/knowledge/relationships/test_schemas.py:268-301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/knowledge/relationships/test_schemas.py#L268-L301)

### Evidence References

`ExtractionEvidenceRef` binds an extracted chunk to its document, version, source, and source generation. The query only accepts chunks whose source is `active`, whose generation matches, and whose document is at its current version. If the row count does not equal the requested chunk count, the function returns `None`.

```python
return [
    ExtractionEvidenceRef(
        document_id=row[0],
        document_version_id=row[1],
        source_id=row[2],
        source_generation=row[3],
        chunk_id=row[4],
    )
    for row in rows
]
```

Sources: [modules/knowledge/documents/_extraction.py:571-592](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_extraction.py#L571-L592)

## Entity Deletion

`_crud.py` deletes one alias from a canonical entity. The admission fence runs before any canonical, entity, or alias lock is taken. The outcome depends on the entity's state:

- Redirected IDs raise `RedirectedEntityConflict`.
- Previously deleted IDs, detected through `EntityRedirect.old_entity_id`, raise `TerminalEntityConflict`.
- A missing entity or alias returns `False`.
- Success records the actor and reason in the owner audit and schedules graph desired state in the same transaction.

Sources: [modules/knowledge/entities/_crud.py:438-470](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_crud.py#L438-L470)

## Temporal Graph Partition Erasure

Graph erasure is paged and fenced. `erasure.py` first confirms a partition fence, then deletes edges, checks for foreign relationships, and deletes nodes. Each step returns `(False, cursor)` when more work remains, so the caller resumes from the checkpoint.

```mermaid
flowchart TD
    A["Confirm partition fence"] --> B{"Fence erased is true?"}
    B -->|No| X["Raise fence not confirmed"]
    B -->|Yes| C["Delete edge page"]
    C --> D{"Edges deleted?"}
    D -->|Yes| R["Return false and cursor"]
    D -->|No| E{"Foreign edge found?"}
    E -->|Yes| Y["Raise foreign relationship"]
    E -->|No| F["Delete node page"]
    F --> G{"Nodes deleted?"}
    G -->|Yes| R
    G -->|No| Z["Partition graph erased"]
```

The fence result is consumed before any content deletion starts, which the code comment says confirms auto-commit first. Edges with stale or missing endpoints can survive node-only deletion, so edges are removed before nodes. The `group_id` property is used to detect relationships that belong to another partition.

Sources: [modules/knowledge/temporal/erasure.py:142-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/erasure.py#L142-L167)

## Account Erasure of Remote Connector Workflows

`erase_account_remote_page` removes connector workflows from n8n in pages. The test shows that a workflow created after the initial scan is still deleted, and the page returns a cursor (`{"after": str(source_id)}`) with `False` to indicate continuation.

```mermaid
sequenceDiagram
    participant C as Erasure Task
    participant D as Database Session
    participant N as n8n API
    C->>D: Load provisioning row
    C->>N: find_workflows
    N-->>C: Empty list
    C->>N: DELETE workflows late-created-id
    N-->>C: 404 status
    C-->>C: Return false with cursor
```

Sources: [tests/unit/modules/connectors/test_account_erasure_remote.py:199-245](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_account_erasure_remote.py#L199-L245)

## Source Purge Worker

The purge worker only proceeds when the stored event is still `queued` and its `dispatched_at` equals the value captured at dispatch. This guards against stale events. The source is then re-verified, drafts are built, and document deletion runs when `documents_status` is `queued`.

```mermaid
flowchart TD
    A["Load purge event"] --> B{"Status queued and dispatch match?"}
    B -->|No| S["Return without action"]
    B -->|Yes| C["Verify source"]
    C --> D{"Source present?"}
    D -->|No| S
    D -->|Yes| E["Build source drafts"]
    E --> F{"documents_status queued?"}
    F -->|Yes| G["Delete source documents"]
```

Sources: [modules/sources/worker.py:648-676](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L648-L676)

## Account Deletion Failure Handling

When account erasure fails in an auxiliary step, the operation is marked `failed` and its `phase` stays `queued`. The test asserts exactly two commits: one for the running claim and one for the safe failure. No progress checkpoint is written.

Sources: [tests/unit/core/test_account_deletion_auth.py:223-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_account_deletion_auth.py#L223-L235)

## Summary

Erasure in this codebase is fenced, paged, and generation-aware. Source and provisioning records carry generation and revision values that are checked before any destructive step. Graph erasure removes edges before nodes and refuses to continue when foreign relationships exist. Remote workflow deletion and source purge both re-verify state before acting. Failed erasure steps are recorded without advancing progress.

Sources: [modules/knowledge/temporal/erasure.py:142-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/erasure.py#L142-L167), [modules/sources/worker.py:648-676](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L648-L676), [tests/unit/modules/connectors/test_account_erasure_remote.py:199-245](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_account_erasure_remote.py#L199-L245)