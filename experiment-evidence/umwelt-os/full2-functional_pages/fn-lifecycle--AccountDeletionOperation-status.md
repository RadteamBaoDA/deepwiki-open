# Lifecycle: Account Deletion Request (status)

## Purpose and Scope

This page lists the states of Account Deletion Request and the changes between them. [auth/deletion_models.py:14-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L14-L46)

## States

- failed [auth/deletion_worker.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L96-L96) [auth/deletion_worker.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L53-L53) [auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136)
- queued (initial) [auth/deletion_worker.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L96-L96) [auth/deletion_worker.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L53-L53) [auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136) [auth/deletion_models.py:14-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L14-L46)
- running [auth/deletion_worker.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L96-L96) [auth/deletion_worker.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L53-L53) [auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136)
- succeeded [auth/deletion_worker.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L96-L96) [auth/deletion_worker.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L53-L53) [auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136)

## Changes of State

The Account Deletion Request can move from any state to running, and this change is evaluated every thirty seconds. [auth/deletion_worker.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L96-L96) A queued Account Deletion Request can move to failed on the thirty-second cycle. A running Account Deletion Request can also move to failed on the same cycle. [auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136) Taken together, a request can be started from any state and can end as either succeeded or failed, with both outcomes checked every thirty seconds. [auth/deletion_worker.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L96-L96) [auth/deletion_worker.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L53-L53)

## Rules That Depend on the State

- BR-GEN-3282: Rejected with "Operation not found or not failed" (only when `action == "retry"`) [scripts/account_deletion.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/scripts/account_deletion.py#L58-L59)
- BR-WOR-74: Rejected with "Account deletion checkpoint changed during cleanup" [auth/deletion_worker.py:113-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L113-L119)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> queued
    state "[any]" as ANY
    ANY --> running : every thirty seconds Account Deletion Request
    ANY --> succeeded : every thirty seconds Account Deletion Request
    queued --> failed : every thirty seconds Account Deletion Request
    running --> failed : every thirty seconds Account Deletion Request
```

## Traceability

| Transition | Code |
|---|---|
| BR-WOR-78 | `any -> running` [auth/deletion_worker.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L96-L96) |
| BR-WOR-79 | `any -> succeeded` [auth/deletion_worker.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L53-L53) |
| BR-WOR-80 | `queued -> failed` [auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136) |
| BR-WOR-80 | `running -> failed` [auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136) |
