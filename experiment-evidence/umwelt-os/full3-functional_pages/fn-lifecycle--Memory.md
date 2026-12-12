# Lifecycle: Episodic memory

## Purpose and Scope

This page lists the states of Episodic memory and the changes between them. [memory/models.py:30-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/models.py#L30-L127)

## States

- active (initial) [memory/models.py:30-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/models.py#L30-L127)
- invalidated
- superseded
- forgotten [memory/schemas.py:10-10](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L10-L10)

## Changes of State

Cancelling the creation of an episodic memory sets its state to active, regardless of the state it was in before. [memory/_service.py:968-968](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L968-L968) [memory/_service.py:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L289-L289) Forgetting an episodic memory moves it to the forgotten state from any prior state. [memory/_service.py:459-459](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L459-L459) [memory/_privacy_cleanup.py:525-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L525-L525) Invalidating an episodic memory moves it to the invalidated state from any prior state. [memory/_service.py:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L556-L556) Superseding an episodic memory moves it to the superseded state from any prior state. [memory/_service.py:642-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L642-L642) The available records do not describe transitions out of these states or the starting state of a new episodic memory. [memory/_service.py:968-968](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L968-L968) [memory/_service.py:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L289-L289)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> active
    state "[any]" as ANY
    ANY --> active : Cancel episodic memory creation
    ANY --> forgotten : Forget an episodic memory, Forget episodic memory
    ANY --> invalidated : Invalidate Episodic Memory
    ANY --> superseded : Supersede an episodic memory
```

## Traceability

| Transition | Code |
|---|---|
| BR-MEM-114 | `any -> active` [memory/_service.py:968-968](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L968-L968) [memory/_service.py:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L289-L289) |
| BR-MEM-115 | `any -> forgotten` [memory/_service.py:459-459](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L459-L459) [memory/_privacy_cleanup.py:525-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L525-L525) |
| BR-MEM-116 | `any -> invalidated` [memory/_service.py:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L556-L556) |
| BR-MEM-117 | `any -> superseded` [memory/_service.py:642-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L642-L642) |
