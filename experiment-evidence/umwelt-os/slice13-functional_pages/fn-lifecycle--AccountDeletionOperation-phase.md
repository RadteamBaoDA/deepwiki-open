# Lifecycle: Account deletion request (phase)

## Purpose and Scope

This page lists the states of Account deletion request and the changes between them. [auth/deletion_models.py:14-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L14-L46)

## States

- complete [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54)

## Changes of State

An account deletion request can move from any state to complete during the scheduled account deletion process. Because the record names only the final transition, it does not show which intermediate states a request passes through before completion. [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54)

## Rules That Depend on the State

- BR-ACC-35: Rejected with "Account deletion checkpoint changed during cleanup" when the account deletion operation is missing, its phase, cursor, or status differs from the checkpoint being processed, or its status is not "running" [auth/deletion_worker.py:113-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L113-L119)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> queued
    state "[any]" as ANY
    ANY --> complete : Process scheduled account deletions
```

## Traceability

| Transition | Code |
|---|---|
| BR-ACC-38 | `any -> complete` [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54) |
