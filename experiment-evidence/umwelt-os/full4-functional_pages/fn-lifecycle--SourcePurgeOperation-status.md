# Lifecycle: Source Purge Operation (status)

## Purpose and Scope

This page lists the states of Source Purge Operation and the changes between them. [sources/models.py:76-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/models.py#L76-L110)

## States

- failed
- succeeded [sources/worker.py:488-488](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L488-L488) [sources/worker.py:555-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L555-L555) [sources/worker.py:441-442](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L441-L442)

## Changes of State

Source Purge Operation can move from any of its states to failed. [sources/worker.py:488-488](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L488-L488) [sources/worker.py:555-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L555-L555) Source Purge Operation can also move from any of its states to succeeded. [sources/worker.py:441-442](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L441-L442) The available records describe only these two changes of state. [sources/worker.py:488-488](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L488-L488) [sources/worker.py:555-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L555-L555)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> queued
    state "[any]" as ANY
    ANY --> failed : BR-DAS2-26
    ANY --> succeeded : BR-DAS2-27
```

## Traceability

| Transition | Code |
|---|---|
| BR-DAS2-26 | `any -> failed` [sources/worker.py:488-488](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L488-L488) [sources/worker.py:555-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L555-L555) |
| BR-DAS2-27 | `any -> succeeded` [sources/worker.py:441-442](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L441-L442) |
