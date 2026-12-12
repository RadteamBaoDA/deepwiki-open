# Lifecycle: Memory

## Purpose and Scope

This page lists the states of Memory and the changes between them. [memory/models.py:30-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/models.py#L30-L127)

## States

- active (initial) [memory/models.py:30-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/models.py#L30-L127)
- invalidated
- superseded
- forgotten [memory/schemas.py:10-10](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L10-L10)

## Changes of State

A memory can move to the **active** state when it is created. [memory/_service.py:968-968](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L968-L968) [memory/_service.py:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L289-L289) A memory moves to the **forgotten** state when a user deletes it or chooses to forget it. [memory/_service.py:459-459](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L459-L459) [memory/_privacy_cleanup.py:525-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L525-L525) A memory moves to the **invalidated** state when a user marks it as no longer valid. [memory/_service.py:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L556-L556) A memory moves to the **superseded** state when a user replaces it with a newer memory through the supersede action. [memory/_service.py:642-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L642-L642)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> active
    state "[any]" as ANY
    ANY --> active : Create memory
    ANY --> forgotten : Delete a memory, forget memory
    ANY --> invalidated : Invalidate a memory
    ANY --> superseded : POST /api/v1/memories/{memory_id}/supersede Memory
```

## Traceability

| Transition | Code |
|---|---|
| BR-MEM-134 | `any -> active` [memory/_service.py:968-968](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L968-L968) [memory/_service.py:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L289-L289) |
| BR-MEM-135 | `any -> forgotten` [memory/_service.py:459-459](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L459-L459) [memory/_privacy_cleanup.py:525-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L525-L525) |
| BR-MEM-136 | `any -> invalidated` [memory/_service.py:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L556-L556) |
| BR-MEM-137 | `any -> superseded` [memory/_service.py:642-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L642-L642) |
