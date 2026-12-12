# Lifecycle: Ingestion Step

## Purpose and Scope

This page lists the states of Ingestion Step and the changes between them. [ingestion/models.py:118-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/models.py#L118-L146)

## States

- failed
- pending (initial) [ingestion/models.py:118-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/models.py#L118-L146) [_worker/normalize.py:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/normalize.py#L518-L518) [ingestion/_runs.py:512-512](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_runs.py#L512-L512)

## Changes of State

For an Ingestion Step, the state can change from any prior state to failed. [_worker/normalize.py:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/normalize.py#L518-L518) An Ingestion Step can also change from any prior state to pending. [ingestion/_runs.py:512-512](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_runs.py#L512-L512) The available records describe only these two changes of state for an Ingestion Step. [_worker/normalize.py:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/normalize.py#L518-L518) [ingestion/_runs.py:512-512](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_runs.py#L512-L512)

## Rules That Depend on the State

- BR-GEN-3628: Rejected when the source is missing or its status is not 'active' [ingestion/_batches.py:998-999](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_batches.py#L998-L999)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> failed : BR-GEN-4139
    ANY --> pending : BR-GEN-4140
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-4139 | `any -> failed` [_worker/normalize.py:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/normalize.py#L518-L518) |
| BR-GEN-4140 | `any -> pending` [ingestion/_runs.py:512-512](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_runs.py#L512-L512) |
