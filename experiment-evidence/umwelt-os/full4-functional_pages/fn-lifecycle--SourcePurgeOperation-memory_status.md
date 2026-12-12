# Lifecycle: Source Purge Operation (memory_status)

## Purpose and Scope

This page lists the states of Source Purge Operation and the changes between them. [sources/models.py:76-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/models.py#L76-L110)

## States

- failed
- running
- succeeded [sources/worker.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L1301-L1301) [sources/worker.py:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L884-L884) [sources/worker.py:912-912](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L912-L912)

## Changes of State

A Source Purge Operation can move from any prior state to failed. [sources/worker.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L1301-L1301) A Source Purge Operation can move from any prior state to running. [sources/worker.py:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L884-L884) A Source Purge Operation can move from any prior state to succeeded. [sources/worker.py:912-912](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L912-L912)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> queued
    state "[any]" as ANY
    ANY --> failed : BR-DAS2-23
    ANY --> running : BR-DAS2-24
    ANY --> succeeded : BR-DAS2-25
```

## Traceability

| Transition | Code |
|---|---|
| BR-DAS2-23 | `any -> failed` [sources/worker.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L1301-L1301) |
| BR-DAS2-24 | `any -> running` [sources/worker.py:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L884-L884) |
| BR-DAS2-25 | `any -> succeeded` [sources/worker.py:912-912](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L912-L912) |
