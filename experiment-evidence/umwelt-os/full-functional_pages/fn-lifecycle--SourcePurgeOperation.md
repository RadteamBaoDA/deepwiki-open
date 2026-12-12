# Lifecycle: Source purge run

## Purpose and Scope

This page lists the states of Source purge run and the changes between them. [sources/models.py:76-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/models.py#L76-L110)

## States

### deleted

The source purge run moves from queued to deleted. The available record describes only this state change and does not cover other states or timing. [sources/worker.py:685-685](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L685-L685)

### failed

A Source purge run can move from any of its states to failed. The records provided describe only this transition, so no other states of a Source purge run are covered here. [sources/worker.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L554-L554)

### queued

The Source purge run is in the queued state before the change. The state then changes from queued to deleted. The available records cover only this transition and do not describe other states. [sources/worker.py:685-685](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L685-L685)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> queued
    state "[any]" as ANY
    ANY --> failed : BR-CONN-20
    queued --> deleted : BR-CONN-21
```

## Traceability

| Transition | Code |
|---|---|
| BR-CONN-20 | `any -> failed` [sources/worker.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L554-L554) |
| BR-CONN-21 | `queued -> deleted` [sources/worker.py:685-685](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L685-L685) |
