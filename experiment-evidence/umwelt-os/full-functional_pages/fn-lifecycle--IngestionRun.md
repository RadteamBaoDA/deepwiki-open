# Lifecycle: Ingestion Run

## Purpose and Scope

This page lists the states of Ingestion Run and the changes between them. [ingestion/models.py:55-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/models.py#L55-L115)

## States

### failed

An Ingestion Run can move from any of its states to failed. This means a run does not have to pass through a particular step before it can be marked as failed. The source material for this summary covers only this transition, so it does not describe what causes a failure or how a failed run is recovered. [_worker/normalize.py:524-524](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/normalize.py#L524-L524)

### queued

An Ingestion Run can move to the queued state from any other state. Queued therefore does not depend on the run's prior state. The available records describe no other states for an Ingestion Run. [_worker/normalize.py:532-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/normalize.py#L532-L532)

### succeeded

The Ingestion Run can move from any state to succeeded. The available records describe only this transition, so other states and their conditions are not covered here. [_worker/normalize.py:529-529](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/normalize.py#L529-L529)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> queued
    state "[any]" as ANY
    ANY --> failed : BR-ING-253
    ANY --> queued : BR-ING-254
    ANY --> succeeded : BR-ING-255
```

## Traceability

| Transition | Code |
|---|---|
| BR-ING-253 | `any -> failed` [_worker/normalize.py:524-524](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/normalize.py#L524-L524) |
| BR-ING-254 | `any -> queued` [_worker/normalize.py:532-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/normalize.py#L532-L532) |
| BR-ING-255 | `any -> succeeded` [_worker/normalize.py:529-529](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/normalize.py#L529-L529) |
