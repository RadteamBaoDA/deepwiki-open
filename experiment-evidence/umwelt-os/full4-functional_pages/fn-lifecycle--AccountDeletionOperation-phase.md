# Lifecycle: Account Deletion Request (phase)

## Purpose and Scope

This page lists the states of Account Deletion Request and the changes between them. [auth/deletion_models.py:14-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L14-L46)

## States

- complete [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54)

## Changes of State

The Account Deletion Request can move from any of its states to complete. The record describes this change as applying every thirty seconds. It does not list the prior states, the conditions that trigger the move, or any intermediate states. Complete is the only documented outcome for this request. [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54)

## Rules That Depend on the State

- BR-WOR-82: Rejected with "Account deletion checkpoint changed during cleanup" when the account deletion operation is missing, its phase or cursor differs from the checkpoint, or its status is not running [auth/deletion_worker.py:113-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L113-L119)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> queued
    state "[any]" as ANY
    ANY --> complete : every thirty seconds Account Deletion Request
```

## Traceability

| Transition | Code |
|---|---|
| BR-WOR-85 | `any -> complete` [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54) |
