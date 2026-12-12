# Lifecycle: Task

## Purpose and Scope

This page lists the states of Task and the changes between them. [tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

## States

### datetime.now(UTC)

When an owner deletes a task, the task moves from its current state to a deleted state, recorded with the current UTC time. This transition applies from any state a task can hold, so the task's prior status does not prevent deletion. The available records describe only this deletion path and do not list the other task states or transitions. [tasks/public.py:831-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L831)

## Diagram

```mermaid
stateDiagram-v2
    state "datetime.now(UTC)" as s1
    state "[any]" as ANY
    ANY --> s1 : Delete task
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-117 | `any -> datetime.now(UTC)` [tasks/public.py:831-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L831) |
