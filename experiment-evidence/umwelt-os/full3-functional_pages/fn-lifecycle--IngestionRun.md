# Lifecycle: Ingestion Run

## Purpose and Scope

This page lists the states of Ingestion Run and the changes between them. [ingestion/models.py:55-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/models.py#L55-L115)

## States

- failed
- queued (initial) [ingestion/models.py:55-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/models.py#L55-L115)
- succeeded [_worker/normalize.py:524-524](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/normalize.py#L524-L524) [_worker/normalize.py:532-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/normalize.py#L532-L532) [_worker/normalize.py:529-529](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/normalize.py#L529-L529)

## Changes of State

An Ingestion Run can move from any current state to failed. [_worker/normalize.py:524-524](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/normalize.py#L524-L524) An Ingestion Run can also move from any current state to queued. [_worker/normalize.py:532-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/normalize.py#L532-L532) An Ingestion Run can likewise move from any current state to succeeded. [_worker/normalize.py:529-529](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/normalize.py#L529-L529) Because these moves are allowed from any state, a run can reach failed, queued, or succeeded regardless of where it started. The available records do not describe any further moves after these three states, so what happens next for a run is not covered here. [_worker/normalize.py:524-524](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/normalize.py#L524-L524) [_worker/normalize.py:532-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/normalize.py#L532-L532)

## Rules That Depend on the State

- BR-GEN-3317: Rejected with "Source is not active" when the source is missing or its status is not active [ingestion/_runs.py:480-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_runs.py#L480-L481)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> queued
    state "[any]" as ANY
    ANY --> failed : BR-GEN-3412
    ANY --> queued : BR-GEN-3413
    ANY --> succeeded : BR-GEN-3414
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-3412 | `any -> failed` [_worker/normalize.py:524-524](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/normalize.py#L524-L524) |
| BR-GEN-3413 | `any -> queued` [_worker/normalize.py:532-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/normalize.py#L532-L532) |
| BR-GEN-3414 | `any -> succeeded` [_worker/normalize.py:529-529](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/normalize.py#L529-L529) |
