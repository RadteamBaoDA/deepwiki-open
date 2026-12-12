# Lifecycle: Task

## Purpose and Scope

This page lists the states of Task and the changes between them. [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

## States

### datetime.now(UTC)

A task can change from any current state to a new state. [modules/tasks/public.py:831-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L831) The new state is set to the current date and time in Coordinated Universal Time (UTC) at the moment of the change. [modules/tasks/public.py:831-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L831) The change is not limited to a specific prior state, so any task state can move to this timestamped state. [modules/tasks/public.py:831-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L831)

## Diagram

```mermaid
stateDiagram-v2
    state "datetime.now(UTC)" as s1
    state "[any]" as ANY
    ANY --> s1 : BR-GEN-160
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-160 | `any -> datetime.now(UTC)` [modules/tasks/public.py:831-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L831) |
