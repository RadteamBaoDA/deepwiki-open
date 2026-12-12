# Lifecycle: Account Deletion Request

## Purpose and Scope

This page lists the states of Account Deletion Request and the changes between them. [auth/deletion_models.py:14-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L14-L46)

## States

### complete

- The request can move from any state to the complete state. - Because the record gives no conditions for this move, a request can reach complete regardless of the state it was in before. - The available records name no other states for an Account Deletion Request. [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> queued
    state "[any]" as ANY
    ANY --> complete : BR-ACC-68
```

## Traceability

| Transition | Code |
|---|---|
| BR-ACC-68 | `any -> complete` [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54) |
