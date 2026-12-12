# Lifecycle: Ingestion Step

## Purpose and Scope

This page lists the states of Ingestion Step and the changes between them. [ingestion/models.py:118-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/models.py#L118-L146)

## States

- failed
- pending (initial) [ingestion/models.py:118-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/models.py#L118-L146) [_worker/normalize.py:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/normalize.py#L518-L518) [ingestion/_runs.py:512-512](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_runs.py#L512-L512)

## Changes of State

An Ingestion Step can move from any current state to failed. [_worker/normalize.py:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/normalize.py#L518-L518) An Ingestion Step can also move from any current state to pending. [ingestion/_runs.py:512-512](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_runs.py#L512-L512)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> failed : BR-GEN-3415
    ANY --> pending : BR-GEN-3416
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-3415 | `any -> failed` [_worker/normalize.py:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/normalize.py#L518-L518) |
| BR-GEN-3416 | `any -> pending` [ingestion/_runs.py:512-512](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_runs.py#L512-L512) |
