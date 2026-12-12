# Lifecycle: Account Deletion Request

## Purpose and Scope

This page lists the states of Account Deletion Request and the changes between them. [auth/deletion_models.py:14-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L14-L46)

## States

### complete

It can change from any state to complete. An Account Deletion Request reaches it from any other state. - The records do not name or describe any other states for this request, so no intermediate states can be listed here. Product owners should confirm it before this document is treated as complete. [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> queued
    state "[any]" as ANY
    ANY --> complete : BR-ACC-11
```

## Traceability

| Transition | Code |
|---|---|
| BR-ACC-11 | `any -> complete` [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54) |
