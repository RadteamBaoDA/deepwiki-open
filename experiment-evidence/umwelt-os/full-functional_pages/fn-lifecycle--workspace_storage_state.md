# Lifecycle: Workspace Storage Erasure Status

## Purpose and Scope

This page lists the states of Workspace Storage Erasure Status and the changes between them. [versions/0016_workspace_storage_state.py:24-26](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/infrastructure/postgres/migrations/versions/0016_workspace_storage_state.py#L24-L26)

## States

### non-null timestamp



## Diagram

```mermaid
stateDiagram-v2
    state "non-null timestamp" as s1
    state "[any]" as ANY
    ANY --> s1 : BR-GEN-3485
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-3485 | `any -> non-null timestamp` [storage/pg_fence.py:111-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/storage/pg_fence.py#L111-L113) |
