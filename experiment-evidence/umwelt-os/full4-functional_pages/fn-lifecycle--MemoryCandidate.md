# Lifecycle: Memory

## Purpose and Scope

This page lists the states of Memory and the changes between them. [memory/models.py:130-206](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/models.py#L130-L206)

## States

- accepted
- expired
- pending (initial) [memory/models.py:130-206](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/models.py#L130-L206)
- superseded [memory/_service.py:951-951](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L951-L951) [memory/_privacy_cleanup.py:536-536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L536-L536) [memory/_service.py:477-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L477-L477)

## Changes of State

A Memory can move from any current state to accepted. [memory/_service.py:951-951](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L951-L951) A Memory can also move from any current state to expired. [memory/_privacy_cleanup.py:536-536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L536-L536) A Memory can move from any current state to pending. [memory/_service.py:951-951](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L951-L951) When a user deletes or forgets a Memory, its state changes from any current state to superseded. [memory/_service.py:477-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L477-L477)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> accepted : BR-MEM-138
    ANY --> expired : BR-MEM-139
    ANY --> pending : BR-MEM-140
    ANY --> superseded : Delete a memory, forget memory
```

## Traceability

| Transition | Code |
|---|---|
| BR-MEM-138 | `any -> accepted` [memory/_service.py:951-951](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L951-L951) |
| BR-MEM-139 | `any -> expired` [memory/_privacy_cleanup.py:536-536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L536-L536) |
| BR-MEM-140 | `any -> pending` [memory/_service.py:951-951](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L951-L951) |
| BR-MEM-141 | `any -> superseded` [memory/_service.py:477-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L477-L477) |
