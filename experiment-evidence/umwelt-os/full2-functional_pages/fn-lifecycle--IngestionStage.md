# Lifecycle: IngestionStage

## Purpose and Scope

This page lists the stages of intake processing and the transitions between them. [ingestion/models.py:118-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/models.py#L118-L146)

## States

- failed [_worker/normalize.py:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/normalize.py#L518-L518) [ingestion/_runs.py:512-512](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_runs.py#L512-L512)
- pending (initial) [_worker/normalize.py:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/normalize.py#L518-L518) [ingestion/_runs.py:512-512](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_runs.py#L512-L512) [ingestion/models.py:118-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/models.py#L118-L146)

## Changes of State

An ingestion stage can move from any current state to failed. [_worker/normalize.py:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/normalize.py#L518-L518) It can also move from any current state to pending. [ingestion/_runs.py:512-512](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_runs.py#L512-L512) Because both changes apply from any state, the stage can be set to failed or pending regardless of where it currently stands. [_worker/normalize.py:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/normalize.py#L518-L518) [ingestion/_runs.py:512-512](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_runs.py#L512-L512)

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
