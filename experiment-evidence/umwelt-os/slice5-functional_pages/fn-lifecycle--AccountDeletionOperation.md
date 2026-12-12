# Lifecycle: Account Deletion Request

## Purpose and Scope

This page lists the states of Account Deletion Request and the changes between them. [auth/deletion_models.py:14-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L14-L46)

## States

### failed

An Account Deletion Request can move to the failed state from the queued state. An Account Deletion Request can also move to the failed state from the running state. [auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136)

### queued

An Account Deletion Request moves from queued to failed. The available records show only this one transition, so they do not describe any other states for this request. The records also do not give a reason for the failure or say whether the request can be retried. [auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136)

### running

**Running:** A deletion request can move from any other state into running. [auth/deletion_worker.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L96-L96) **Failed:** A deletion request moves from running to failed. [auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136) No other state transitions are defined in the available records. [auth/deletion_worker.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L96-L96) [auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136)

### succeeded

The Account Deletion Request can move to the succeeded state from any state it was in before. Because the transition applies from any starting state, the succeeded state does not depend on a particular prior step in the request. [auth/deletion_worker.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L53-L53)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> queued
    state "[any]" as ANY
    ANY --> running : BR-ACC-18
    ANY --> succeeded : BR-ACC-19
    queued --> failed : BR-ACC-20
    running --> failed : BR-ACC-20
```

## Traceability

| Transition | Code |
|---|---|
| BR-ACC-18 | `any -> running` [auth/deletion_worker.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L96-L96) |
| BR-ACC-19 | `any -> succeeded` [auth/deletion_worker.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L53-L53) |
| BR-ACC-20 | `queued -> failed` [auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136) |
| BR-ACC-20 | `running -> failed` [auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136) |
