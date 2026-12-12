# Database Schema and Migrations

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [infrastructure/postgres/migrations/env.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/postgres/migrations/env.py)
- [infrastructure/postgres/migrations/versions/0001_init.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/postgres/migrations/versions/0001_init.py)
- [infrastructure/postgres/migrations/versions/0021_harden_umwelt_app_group_role.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/postgres/migrations/versions/0021_harden_umwelt_app_group_role.py)
- [infrastructure/postgres/migrations/versions/0022_dashboard_panels.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/postgres/migrations/versions/0022_dashboard_panels.py)
- [infrastructure/postgres/migrations/versions/0030_search_generation_provider.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/postgres/migrations/versions/0030_search_generation_provider.py)
- [core/database.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/database.py)
- [scripts/lint_migrations.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/scripts/lint_migrations.py)
- [tests/test_migration_safety.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/test_migration_safety.py)
</details>

# Database Schema and Migrations

This page describes how Umwelt-OS's relational schema is expressed in the provided source files. The evidence comes from SQLAlchemy model declarations, schema-level constraints, bulk SQL statements, and integration-test cleanup code. The provided context does not include the Alembic migration scripts, `core/database.py`, or the migration lint and safety tests, so this page does not describe their contents.

The schema is organized around workspace-scoped tables. Foreign keys are defined as composite keys that include `workspace_id`, which keeps related rows inside one workspace. Document and source lifecycles are coordinated through operation tables such as `DocumentCleanupOperation`. Cleanup and purge work is written with set-based SQL rather than loaded into Python memory.

## Workspace-Scoped Foreign Keys

The `entity_redirects` table records when an entity ID has been merged into another. Its composite foreign keys all include `workspace_id`, so a redirect can only reference rows in the same workspace. Deletion behavior differs per constraint: the old entity reference cascades, the target reference is deferrable with `NO ACTION`, and workspace and principal references use `RESTRICT`.

```mermaid
erDiagram
    WORKSPACES ||--o{ ENTITY_REDIRECTS : "workspace_id"
    ENTITIES ||--o{ ENTITY_REDIRECTS : "old_entity_id (CASCADE)"
    ENTITIES ||--o{ ENTITY_REDIRECTS : "target_entity_id (deferred)"
    ENTITY_REDIRECTS {
        uuid workspace_id
        uuid old_entity_id
        uuid target_entity_id
        uuid actor_id
    }
```

Sources: [modules/knowledge/entities/models.py:276-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/models.py#L276-L309)

### Constraint Summary

| Constraint | Referenced columns | ON DELETE | Notes |
|---|---|---|---|
| `fk_w2_entity_redirects_workspace` | `workspaces.id` | RESTRICT | Workspace reference |
| `fk_w2_entity_redirects_principal` | `workspaces.id, workspaces.owner_user_id` | RESTRICT | Actor must match workspace owner |
| `fk_w2_entity_redirects_old_entity_id` | `entities.workspace_id, entities.id` | CASCADE | Redirect removed with old entity |
| `fk_w2_entity_redirects_target_entity_id` | `entities.workspace_id, entities.id` | NO ACTION | Deferrable, initially deferred |

Sources: [modules/knowledge/entities/models.py:276-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/models.py#L276-L309)

The model's comment states that a scalar `SET NULL` would clear only the parent ID and lose the workspace. Because of this, the target constraint uses a composite key with `NO ACTION` instead.

## Entity Alias Writes and Redirect Conflicts

The alias path in `_crud.py` admits the scope, takes a row lock, and resolves the canonical entity ID before writing. If the ID is absent from `entities` but present in `entity_redirects`, the code raises a terminal conflict. If the ID was merged into another entity, it raises a redirected conflict.

```mermaid
graph TD
    A[Admit scope with lock] --> B[Resolve canonical ID]
    B --> C{Lookup error?}
    C -->|Yes| D{Found in redirects?}
    D -->|Yes| E[Terminal entity conflict]
    D -->|No| F[Re-raise lookup error]
    C -->|No| G{Canonical equals input?}
    G -->|No| H[Redirected entity conflict]
    G -->|Yes| I[Load entity row]
```

Sources: [modules/knowledge/entities/_crud.py:348-380](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_crud.py#L348-L380)

## Document Cleanup Operations

Source purge flows create document cleanup records in bulk. `_capture_source_document_cleanup` uses `insert(...).from_select(...)` so that the database writes receipts and evidence children directly. The docstring states that receipt and child IDs come from the in-database `uuid_generate_v7()` function, and that the caller owns the Source lock and transaction.

```python
await session.execute(
    insert(DocumentCleanupOperation).from_select(
        [
            "id",
            "workspace_id",
            "actor_user_id",
            "membership_revision",
            "configuration_revision",
            "source_generation",
            "source_id",
            "document_id",
```

Sources: [modules/knowledge/documents/_deletion.py:707-746](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_deletion.py#L707-L746)

Each cleanup receipt captures membership, configuration, and Source generation epochs. Evidence references are stored as children with a `reference_kind`, such as `"version"`.

Sources: [modules/knowledge/documents/_versions.py:410-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_versions.py#L410-L448)

## Source Purge Worker Flow

The purge worker verifies the queued operation, checks that the delivery timestamp matches, and then deletes documents before purging ingestion state. The document deletion step runs only while `documents_status` is `"queued"`, and it is followed by a status update to `"deleted"`.

```mermaid
graph TD
    A[Check queued purge event] --> B[Verify source]
    B --> C[Build drafts and fence]
    C --> D{Documents queued?}
    D -->|Yes| E[Delete source documents]
    E --> F[Mark documents deleted]
    F --> G[Cancel and purge ingestion]
    D -->|No| H[Stop]
```

Sources: [modules/sources/worker.py:648-693](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L648-L693)

## Version Fence Queries

`review_version_fences` returns source-generation snapshots for a bounded set of document versions. It removes duplicate IDs with `dict.fromkeys`, rejects sets over 100 entries with `ValueError`, and joins `DocumentVersion`, `Document`, and `Source` to read `generation` and `name`.

Sources: [modules/knowledge/documents/_versions.py:410-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_versions.py#L410-L448)

Evidence rows build their source-generation context from `current_source_generation` and `source_name`, along with version number, chunk ID, and observed time.

Sources: [modules/knowledge/documents/_evidence.py:267-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_evidence.py#L267-L279)

## Source Metadata Export

The export query reads only explicit Source columns, so provider configuration is never loaded. `_source_export_read` builds `SourceRead` from the row mapping. Columns include `generation`, `retired_at`, `created_at`, and `updated_at`. `export_page` requires `limit` in the range 1 to 100 and `record_kind` equal to `"sources"`.

Sources: [modules/sources/_export.py:158-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_export.py#L158-L205)

Validation of an export snapshot checks that each fenced source still matches the expected row, and returns `record_changed` if a row is missing or no longer eligible.

Sources: [modules/sources/_export.py:285-315](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_export.py#L285-L315)

## Test Cleanup Against the Schema

The search integration test removes its fixtures in dependency order: `timeline_events`, then `documents`, then `sources`. This ordering reflects the foreign-key relationships between these tables.

```python
await connection.execute(
    text("DELETE FROM timeline_events WHERE id = ANY(:ids)"), {"ids": ids}
)
await connection.execute(
    text("DELETE FROM documents WHERE id = :d"), {"d": document_id}
)
await connection.execute(text("DELETE FROM sources WHERE id = :s"), {"s": source_id})
```

Sources: [tests/integration/test_p15_search.py:224-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/integration/test_p15_search.py#L224-L233)

## Summary

The provided source files show a schema built on composite, workspace-scoped foreign keys, with explicit delete rules per constraint. Operation tables such as document cleanup receipts are written with set-based SQL, and export and version-fence queries read explicit columns with bounded page sizes. The Alembic migration files, migration linting, and migration safety tests were not included in the provided context, so this page does not document them.