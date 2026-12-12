# Lifecycle: Episodic memory

## Purpose and Scope

This page lists the states of Episodic memory and the changes between them. [memory/models.py:30-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/models.py#L30-L127)

## States

### active

Cancelling episodic memory creation sets the episodic memory to active from any prior state. The available records describe only this one state transition for episodic memory. They do not name the other states, their triggers, or the conditions for each change. [memory/_service.py:968-968](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L968-L968) [memory/_service.py:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L289-L289)

### forgotten

Episodic memory can move from any of its current states to forgotten. Forgotten is therefore reachable from every state the episodic memory may hold. The available record does not describe the other states or the conditions that trigger this change. [memory/_service.py:459-459](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L459-L459) [memory/_privacy_cleanup.py:525-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L525-L525)

### invalidated

An episodic memory can move into the invalidated state from any other state. This transition is carried out through the action to invalidate an episodic memory. The available records do not list the other states an episodic memory can hold, so this summary covers only the transition into invalidated. [memory/_service.py:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L556-L556)

### superseded

An episodic memory can move to the superseded state from any other state. This change happens when an external client's episodic memory is superseded. The available records do not name the other states, so this summary covers only the transition into superseded. [memory/_service.py:642-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L642-L642)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> active
    state "[any]" as ANY
    ANY --> active : Cancel episodic memory creation
    ANY --> forgotten : BR-GEN-3450
    ANY --> invalidated : Invalidate an episodic memory
    ANY --> superseded : Supersede an episodic memory for an external client
```

## Traceability

| Transition | Code |
|---|---|
| BR-MEM-91 | `any -> active` [memory/_service.py:968-968](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L968-L968) [memory/_service.py:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L289-L289) |
| BR-GEN-3450 | `any -> forgotten` [memory/_service.py:459-459](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L459-L459) [memory/_privacy_cleanup.py:525-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L525-L525) |
| BR-MEM-92 | `any -> invalidated` [memory/_service.py:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L556-L556) |
| BR-MEM-93 | `any -> superseded` [memory/_service.py:642-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L642-L642) |
