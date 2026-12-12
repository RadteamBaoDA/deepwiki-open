# Lifecycle: Ingestion Run

## Purpose and Scope

This page lists the states of Ingestion Run and the changes between them. [ingestion/models.py:55-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/models.py#L55-L115)

## States

- failed
- queued (initial) [ingestion/models.py:55-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/models.py#L55-L115)
- succeeded [_worker/normalize.py:524-524](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/normalize.py#L524-L524) [_worker/normalize.py:532-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/normalize.py#L532-L532) [_worker/normalize.py:529-529](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/normalize.py#L529-L529)

## Changes of State

An Ingestion Run can move from any current state to failed. [_worker/normalize.py:524-524](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/normalize.py#L524-L524) An Ingestion Run can move from any current state to queued. [_worker/normalize.py:532-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/normalize.py#L532-L532) An Ingestion Run can move from any current state to succeeded. [_worker/normalize.py:529-529](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/normalize.py#L529-L529) The records do not limit the starting state for any of these three changes. [_worker/normalize.py:524-524](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/normalize.py#L524-L524) [_worker/normalize.py:532-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/normalize.py#L532-L532)

## Rules That Depend on the State

- BR-GEN-3628: Rejected when the source is missing or its status is not 'active' [ingestion/_batches.py:998-999](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_batches.py#L998-L999)
- BR-GEN-4041: Rejected with "Source is not active" when the source is missing or its status is not active [ingestion/_runs.py:480-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_runs.py#L480-L481)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> queued
    state "[any]" as ANY
    ANY --> failed : BR-GEN-4136
    ANY --> queued : BR-GEN-4137
    ANY --> succeeded : BR-GEN-4138
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-4136 | `any -> failed` [_worker/normalize.py:524-524](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/normalize.py#L524-L524) |
| BR-GEN-4137 | `any -> queued` [_worker/normalize.py:532-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/normalize.py#L532-L532) |
| BR-GEN-4138 | `any -> succeeded` [_worker/normalize.py:529-529](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/normalize.py#L529-L529) |
