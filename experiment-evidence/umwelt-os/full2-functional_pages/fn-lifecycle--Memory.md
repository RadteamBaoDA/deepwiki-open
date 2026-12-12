# Lifecycle: Assistant memory

## Purpose and Scope

This page lists the states of Assistant memory and the changes between them. [memory/models.py:30-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/models.py#L30-L127)

## States

- active (initial) [memory/schemas.py:10-10](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L10-L10) [memory/models.py:30-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/models.py#L30-L127)
- invalidated [memory/schemas.py:10-10](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L10-L10)
- superseded [memory/schemas.py:10-10](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L10-L10)
- forgotten [memory/schemas.py:10-10](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L10-L10)

## Changes of State

Assistant memory can move to the active state from any prior state when a new memory is created. [memory/_service.py:968-968](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L968-L968) [memory/_service.py:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L289-L289) It can move to the forgotten state from any prior state through the forget action, which appears in two records. [memory/_service.py:459-459](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L459-L459) [memory/_privacy_cleanup.py:525-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L525-L525) It can move to the invalidated state from any prior state when a memory is invalidated. [memory/_service.py:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L556-L556) It can move to the superseded state from any prior state when a memory is superseded. [memory/_service.py:642-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L642-L642) Each of the four transitions is tied to an explicit action, and the records place no restriction on the starting state for any of them. [memory/_service.py:968-968](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L968-L968) [memory/_service.py:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L289-L289)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> active
    state "[any]" as ANY
    ANY --> active : Create Assistant memory
    ANY --> forgotten : Forget an assistant memory, Forget an assistant memory
    ANY --> invalidated : Invalidate assistant memory
    ANY --> superseded : Supersede an assistant memory
```

## Traceability

| Transition | Code |
|---|---|
| BR-MEM-114 | `any -> active` [memory/_service.py:968-968](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L968-L968) [memory/_service.py:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L289-L289) |
| BR-MEM-115 | `any -> forgotten` [memory/_service.py:459-459](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L459-L459) [memory/_privacy_cleanup.py:525-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L525-L525) |
| BR-MEM-116 | `any -> invalidated` [memory/_service.py:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L556-L556) |
| BR-MEM-117 | `any -> superseded` [memory/_service.py:642-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L642-L642) |
