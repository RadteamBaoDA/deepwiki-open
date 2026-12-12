# Lifecycle: Account Deletion Request (phase)

## Purpose and Scope

This page lists the states of Account Deletion Request and the changes between them. [auth/deletion_models.py:14-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L14-L46)

## States

- complete [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54)

## Changes of State

Account Deletion Requests change state when queued requests are processed. Any existing state of a request can move to complete during this step. Complete is the end result of this transition. The available records do not name the individual states a request holds before processing, so this summary cannot list the full set of states. The records also describe no other transition for this entity, so no further changes of state can be confirmed from them. Business readers should treat the move to complete as the only confirmed change of state for an Account Deletion Request. [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54)

## Rules That Depend on the State

- BR-ACC-35: Rejected with "Account deletion checkpoint changed during cleanup" when the account deletion operation is missing, its phase or cursor has changed from the checkpoint, or its status is not "running" [auth/deletion_worker.py:113-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L113-L119)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> queued
    state "[any]" as ANY
    ANY --> complete : Process queued account deletion requests
```

## Traceability

| Transition | Code |
|---|---|
| BR-ACC-38 | `any -> complete` [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54) |
