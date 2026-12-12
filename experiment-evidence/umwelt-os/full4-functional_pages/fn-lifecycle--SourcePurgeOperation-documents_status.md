# Lifecycle: Source Purge Operation (documents_status)

## Purpose and Scope

This page lists the states of Source Purge Operation and the changes between them. [sources/models.py:76-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/models.py#L76-L110)

## States

- deleted
- failed
- queued (initial) [sources/models.py:76-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/models.py#L76-L110) [sources/worker.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L554-L554) [sources/worker.py:685-685](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L685-L685)

## Changes of State

A Source Purge Operation can move from any of its states to failed, so a failure can be recorded regardless of where the operation currently stands. [sources/worker.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L554-L554) A queued Source Purge Operation can move to deleted. The deleted transition applies only from the queued state, so it does not describe removal of an operation in any other state. [sources/worker.py:685-685](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L685-L685)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> queued
    state "[any]" as ANY
    ANY --> failed : BR-DAS2-21
    queued --> deleted : BR-DAS2-22
```

## Traceability

| Transition | Code |
|---|---|
| BR-DAS2-21 | `any -> failed` [sources/worker.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L554-L554) |
| BR-DAS2-22 | `queued -> deleted` [sources/worker.py:685-685](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L685-L685) |
