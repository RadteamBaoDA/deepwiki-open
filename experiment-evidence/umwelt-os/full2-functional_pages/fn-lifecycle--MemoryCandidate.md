# Lifecycle: Memory Candidate

## Purpose and Scope

This page lists the states of Memory Candidate and the changes between them. [memory/models.py:130-206](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/models.py#L130-L206)

## States

- accepted [memory/_service.py:951-951](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L951-L951) [memory/_privacy_cleanup.py:536-536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L536-L536) [memory/_service.py:477-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L477-L477)
- expired [memory/_service.py:951-951](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L951-L951) [memory/_privacy_cleanup.py:536-536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L536-L536) [memory/_service.py:477-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L477-L477)
- pending (initial) [memory/_service.py:951-951](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L951-L951) [memory/_privacy_cleanup.py:536-536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L536-L536) [memory/_service.py:477-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L477-L477) [memory/models.py:130-206](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/models.py#L130-L206)
- superseded [memory/_service.py:951-951](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L951-L951) [memory/_privacy_cleanup.py:536-536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L536-L536) [memory/_service.py:477-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L477-L477)

## Changes of State

Memory Candidate can move from any earlier state to accepted. [memory/_service.py:951-951](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L951-L951) It can also move from any state to expired, which closes out a candidate that is no longer valid. [memory/_privacy_cleanup.py:536-536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L536-L536) Any state can return a Memory Candidate to pending, so it waits for another decision. [memory/_service.py:951-951](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L951-L951) The available records describe these four transitions but do not specify further conditions or sequences between them. [memory/_service.py:951-951](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L951-L951) [memory/_privacy_cleanup.py:536-536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L536-L536)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> accepted : BR-MEM-118
    ANY --> expired : BR-MEM-119
    ANY --> pending : BR-MEM-120
    ANY --> superseded : Forget an assistant memory, Forget an assistant memory
```

## Traceability

| Transition | Code |
|---|---|
| BR-MEM-118 | `any -> accepted` [memory/_service.py:951-951](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L951-L951) |
| BR-MEM-119 | `any -> expired` [memory/_privacy_cleanup.py:536-536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L536-L536) |
| BR-MEM-120 | `any -> pending` [memory/_service.py:951-951](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L951-L951) |
| BR-MEM-121 | `any -> superseded` [memory/_service.py:477-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L477-L477) |
