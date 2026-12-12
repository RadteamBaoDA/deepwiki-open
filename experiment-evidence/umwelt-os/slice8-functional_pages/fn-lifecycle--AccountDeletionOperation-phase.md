# Lifecycle: Account Deletion Request (phase)

## Purpose and Scope

This page lists the states of Account Deletion Request and the changes between them. [auth/deletion_models.py:14-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L14-L46)

## States

- complete [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54)

## Changes of State

Account deletion requests can move to the complete state from any earlier state during processing. The supplied records describe no other state changes for account deletion requests, so this is the only transition that can be confirmed from the source. [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54)

## Rules That Depend on the State

- BR-ACC-35: Rejected with "Account deletion checkpoint changed during cleanup" when the account deletion operation is missing, its phase or cursor no longer matches the checkpoint, or its status is no longer running [auth/deletion_worker.py:113-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L113-L119)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> queued
    state "[any]" as ANY
    ANY --> complete : Process account deletion requests
```

## Traceability

| Transition | Code |
|---|---|
| BR-ACC-38 | `any -> complete` [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54) |
