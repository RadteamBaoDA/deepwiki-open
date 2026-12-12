# Lifecycle: Memory Suggestion

## Purpose and Scope

This page lists the states of Memory Suggestion and the changes between them. [memory/models.py:130-206](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/models.py#L130-L206)

## States

- accepted
- expired
- pending (initial) [memory/models.py:130-206](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/models.py#L130-L206)
- superseded [memory/_service.py:951-951](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L951-L951) [memory/_privacy_cleanup.py:536-536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L536-L536) [memory/_service.py:477-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L477-L477)

## Changes of State

- A memory suggestion can move from any prior state to accepted. [memory/_service.py:951-951](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L951-L951) - A memory suggestion can move from any prior state to expired. [memory/_privacy_cleanup.py:536-536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L536-L536) - A memory suggestion can move from any prior state to pending. [memory/_service.py:951-951](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L951-L951) - In the episodic memory forgetting flows, a memory suggestion can move from any prior state to superseded. [memory/_service.py:477-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L477-L477)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> accepted : BR-MEM-118
    ANY --> expired : BR-MEM-119
    ANY --> pending : BR-MEM-120
    ANY --> superseded : Forget an episodic memory, Forget episodic memory
```

## Traceability

| Transition | Code |
|---|---|
| BR-MEM-118 | `any -> accepted` [memory/_service.py:951-951](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L951-L951) |
| BR-MEM-119 | `any -> expired` [memory/_privacy_cleanup.py:536-536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L536-L536) |
| BR-MEM-120 | `any -> pending` [memory/_service.py:951-951](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L951-L951) |
| BR-MEM-121 | `any -> superseded` [memory/_service.py:477-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L477-L477) |
