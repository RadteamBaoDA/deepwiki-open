# Lifecycle: Account Deletion Request

## Purpose and Scope

This page lists the states of Account Deletion Request and the changes between them. [core/auth/deletion_models.py:14-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L14-L46)

## States

### failed

An Account Deletion Request can move from queued to failed. [core/auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136) An Account Deletion Request can also move from running to failed. [core/auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136) Both recorded transitions end in the failed state. [core/auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136)

### queued

An account deletion request can move from the queued state to the failed state. [core/auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136) The available records describe only this one transition, so no other states for this request are documented. [core/auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136) Business readers should not assume how a failed deletion request is retried, reported, or resolved, because the records do not cover those steps. [core/auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136)

### running

The Account Deletion Request can move to the running state from any other state. [core/auth/deletion_worker.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L96-L96) From the running state, it can move to the failed state. [core/auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136) The records do not show any other states for this request. [core/auth/deletion_worker.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L96-L96) [core/auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136) They also do not show a transition out of the failed state, so whether a failed request can be retried or resumed cannot be confirmed. [core/auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136)

### succeeded

The Account Deletion Request can move to the succeeded state from any other state. [core/auth/deletion_worker.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L53-L53) Because this transition applies from any state, reaching the succeeded state does not depend on a specific earlier step in the deletion process. [core/auth/deletion_worker.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L53-L53) The available records do not describe the other states or the conditions that must be met before a request succeeds, so those details cannot be confirmed here. [core/auth/deletion_worker.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L53-L53)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> queued
    state "[any]" as ANY
    ANY --> running : BR-ACCO-07
    ANY --> succeeded : BR-ACCO-08
    queued --> failed : BR-ACCO-09
    running --> failed : BR-ACCO-09
```

## Traceability

| Transition | Code |
|---|---|
| BR-ACCO-07 | `any -> running` [core/auth/deletion_worker.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L96-L96) |
| BR-ACCO-08 | `any -> succeeded` [core/auth/deletion_worker.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L53-L53) |
| BR-ACCO-09 | `queued -> failed` [core/auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136) |
| BR-ACCO-09 | `running -> failed` [core/auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136) |
