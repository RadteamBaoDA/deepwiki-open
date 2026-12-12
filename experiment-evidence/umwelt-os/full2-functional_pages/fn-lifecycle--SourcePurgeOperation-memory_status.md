# Lifecycle: Source Purge Run (memory_status)

## Purpose and Scope

This page lists the states of Source Purge Run and the changes between them. [sources/models.py:76-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/models.py#L76-L110)

## States

- failed [sources/worker.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L1301-L1301) [sources/worker.py:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L884-L884) [sources/worker.py:912-912](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L912-L912)
- running [sources/worker.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L1301-L1301) [sources/worker.py:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L884-L884) [sources/worker.py:912-912](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L912-L912)
- succeeded [sources/worker.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L1301-L1301) [sources/worker.py:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L884-L884) [sources/worker.py:912-912](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L912-L912)

## Changes of State

A Source Purge Run can move from any current state to failed, which marks the run as unsuccessful. [sources/worker.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L1301-L1301) Because each of these changes is allowed from any state, a run is not restricted to a fixed sequence and can enter failed, running, or succeeded wherever it currently stands. [sources/worker.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L1301-L1301) [sources/worker.py:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L884-L884)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> queued
    state "[any]" as ANY
    ANY --> failed : BR-DAS2-22
    ANY --> running : BR-DAS2-23
    ANY --> succeeded : BR-DAS2-24
```

## Traceability

| Transition | Code |
|---|---|
| BR-DAS2-22 | `any -> failed` [sources/worker.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L1301-L1301) |
| BR-DAS2-23 | `any -> running` [sources/worker.py:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L884-L884) |
| BR-DAS2-24 | `any -> succeeded` [sources/worker.py:912-912](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L912-L912) |
