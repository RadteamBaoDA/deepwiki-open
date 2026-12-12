# Lifecycle: Source Purge Run (documents_status)

## Purpose and Scope

This page lists the states of Source Purge Run and the changes between them. [sources/models.py:76-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/models.py#L76-L110)

## States

- deleted [sources/worker.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L554-L554) [sources/worker.py:685-685](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L685-L685)
- failed [sources/worker.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L554-L554) [sources/worker.py:685-685](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L685-L685)
- queued (initial) [sources/worker.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L554-L554) [sources/worker.py:685-685](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L685-L685) [sources/models.py:76-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/models.py#L76-L110)

## Changes of State

A Source Purge Run can move from any state to failed. [sources/worker.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L554-L554) A Source Purge Run can move from queued to deleted. [sources/worker.py:685-685](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L685-L685) The available records describe no other state changes for this run. [sources/worker.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L554-L554) [sources/worker.py:685-685](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L685-L685)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> queued
    state "[any]" as ANY
    ANY --> failed : BR-DAS2-20
    queued --> deleted : BR-DAS2-21
```

## Traceability

| Transition | Code |
|---|---|
| BR-DAS2-20 | `any -> failed` [sources/worker.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L554-L554) |
| BR-DAS2-21 | `queued -> deleted` [sources/worker.py:685-685](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L685-L685) |
