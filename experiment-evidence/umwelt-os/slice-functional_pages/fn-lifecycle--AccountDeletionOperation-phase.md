# Lifecycle: Account Deletion Request

## Purpose and Scope

This page lists the states of Account Deletion Request and the changes between them. [core/auth/deletion_models.py:14-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L14-L46)

## States

### complete

An Account Deletion Request has one documented state change: it can move from any state to complete. [core/auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54) The provided records do not name the other states an Account Deletion Request can hold, so they cannot be listed here. [core/auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54) Without a described starting state or intermediate steps, no other transitions, triggers, or sequences can be confirmed. [core/auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54) For business purposes, completion is the only confirmed outcome of an Account Deletion Request, and the remaining state detail is an open item to be confirmed. [core/auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> queued
    state "[any]" as ANY
    ANY --> complete : BR-ACCO-06
```

## Traceability

| Transition | Code |
|---|---|
| BR-ACCO-06 | `any -> complete` [core/auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54) |
