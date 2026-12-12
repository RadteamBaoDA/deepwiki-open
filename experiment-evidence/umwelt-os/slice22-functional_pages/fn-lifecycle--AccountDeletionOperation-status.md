# Lifecycle: Account Deletion Request (status)

## Purpose and Scope

This page lists the states of Account Deletion Request and the changes between them. [auth/deletion_models.py:14-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L14-L46)

## States

- failed
- queued (initial) [auth/deletion_models.py:14-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L14-L46)
- running
- succeeded [auth/deletion_worker.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L96-L96) [auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136) [auth/deletion_worker.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L53-L53)

## Changes of State

The state changes from queued to running in: Erase account data through a timed deletion sweep. [auth/deletion_worker.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L96-L96) The state changes from failed to running in: Erase account data through a timed deletion sweep. [auth/deletion_worker.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L96-L96) The state changes from queued to failed in: Erase account data through a timed deletion sweep. [auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136) The state changes from running to failed in: Erase account data through a timed deletion sweep. [auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136) The state changes from running to succeeded in: Erase account data through a timed deletion sweep. [auth/deletion_worker.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L53-L53)

## Rules That Depend on the State

- BR-ACC-19: Rejected with "Account deletion checkpoint changed during cleanup" when the deletion operation is missing, or its phase, cursor or status no longer matches the expected running checkpoint [auth/deletion_worker.py:113-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L113-L119)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> queued
    failed --> running : Erase account data through a timed deletion sweep
    queued --> failed : Erase account data through a timed deletion sweep
    queued --> running : Erase account data through a timed deletion sweep
    running --> failed : Erase account data through a timed deletion sweep
    running --> succeeded : Erase account data through a timed deletion sweep
```

## Traceability

| Transition | Code |
|---|---|
| BR-ACC-22 | `queued -> running` [auth/deletion_worker.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L96-L96) |
| BR-ACC-22 | `failed -> running` [auth/deletion_worker.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L96-L96) |
| BR-ACC-23 | `queued -> failed` [auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136) |
| BR-ACC-23 | `running -> failed` [auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136) |
| BR-ACC-24 | `running -> succeeded` [auth/deletion_worker.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L53-L53) |
