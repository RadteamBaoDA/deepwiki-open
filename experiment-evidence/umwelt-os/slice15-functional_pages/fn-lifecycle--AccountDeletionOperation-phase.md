# Lifecycle: Account Deletion Request (phase)

## Purpose and Scope

This page lists the states of Account Deletion Request and the changes between them. [auth/deletion_models.py:14-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L14-L46)

## States

- complete [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54)

## Changes of State

An Account Deletion Request moves to complete from any prior state when the scheduled processing of queued requests runs. The timer processes requests that have been queued for account deletion, and each request it handles is marked complete in that run. Because the change applies from any state, a request does not need to pass through intermediate states before it is marked complete. The available records do not describe the other states a request can hold, so the full set of state changes cannot be confirmed from this material. [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54)

## Rules That Depend on the State

- BR-ACC-35: Rejected with "Account deletion checkpoint changed during cleanup" when the account deletion checkpoint is missing or its phase, cursor, or status is not the expected "running" checkpoint [auth/deletion_worker.py:113-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L113-L119)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> queued
    state "[any]" as ANY
    ANY --> complete : Process queued account deletion requests on a timer
```

## Traceability

| Transition | Code |
|---|---|
| BR-ACC-38 | `any -> complete` [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54) |
