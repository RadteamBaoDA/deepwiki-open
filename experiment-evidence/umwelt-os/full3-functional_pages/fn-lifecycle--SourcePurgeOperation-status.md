# Lifecycle: Source Purge Run (status)

## Purpose and Scope

This page lists the states of Source Purge Run and the changes between them. [sources/models.py:76-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/models.py#L76-L110)

## States

- failed
- succeeded [sources/worker.py:488-488](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L488-L488) [sources/worker.py:555-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L555-L555) [sources/worker.py:441-442](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L441-L442)

## Changes of State

A Source Purge Run can change from any state to failed. [sources/worker.py:488-488](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L488-L488) [sources/worker.py:555-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L555-L555) A Source Purge Run can also change from any state to succeeded. [sources/worker.py:441-442](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L441-L442) Both changes apply regardless of the run's prior state, so the run's current position does not limit whether it ends as failed or succeeded. [sources/worker.py:488-488](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L488-L488) [sources/worker.py:555-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L555-L555)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> queued
    state "[any]" as ANY
    ANY --> failed : BR-DAS2-25
    ANY --> succeeded : BR-DAS2-26
```

## Traceability

| Transition | Code |
|---|---|
| BR-DAS2-25 | `any -> failed` [sources/worker.py:488-488](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L488-L488) [sources/worker.py:555-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L555-L555) |
| BR-DAS2-26 | `any -> succeeded` [sources/worker.py:441-442](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L441-L442) |
