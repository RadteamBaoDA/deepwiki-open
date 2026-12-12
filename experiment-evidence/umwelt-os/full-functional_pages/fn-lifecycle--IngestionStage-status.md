# Lifecycle: Ingestion Step

## Purpose and Scope

This page lists the states of Ingestion Step and the changes between them. [ingestion/models.py:118-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/models.py#L118-L146)

## States

### failed

An Ingestion Step can move from any of its states to failed. No state is excluded from this change, so the failed state can be reached from every other state. The available records do not list the other states or the conditions that trigger this change. [_worker/normalize.py:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/normalize.py#L518-L518)

### pending

An Ingestion Step can move from any of its states to pending. Pending is therefore reachable from every state the step may hold, with no state blocking the change. [ingestion/_runs.py:512-512](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_runs.py#L512-L512)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> failed : BR-ING-256
    ANY --> pending : BR-ING-257
```

## Traceability

| Transition | Code |
|---|---|
| BR-ING-256 | `any -> failed` [_worker/normalize.py:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/normalize.py#L518-L518) |
| BR-ING-257 | `any -> pending` [ingestion/_runs.py:512-512](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_runs.py#L512-L512) |
