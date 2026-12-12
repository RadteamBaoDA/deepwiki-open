# Lifecycle: Account Deletion Request (phase)

## Purpose and Scope

This page lists the states of Account Deletion Request and the changes between them. [auth/deletion_models.py:14-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L14-L46)

## States

- complete [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54)

## Changes of State

The state is set to complete in: Run background account deletion sweeps. [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54)

## Rules That Depend on the State

- BR-ACC-19: Rejected with "Account deletion checkpoint changed during cleanup" when the account deletion operation is missing or its phase, cursor or status no longer matches the expected checkpoint with status "running" [auth/deletion_worker.py:113-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L113-L119)

## Diagram

The order of these states is not determined from the code.

```mermaid
stateDiagram-v2
    [*] --> queued
    state "complete" as complete
```

## Traceability

| Transition | Code |
|---|---|
| BR-ACC-21 | `-> complete` [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54) |
