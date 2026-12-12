# Lifecycle: Task

## Purpose and Scope

This page lists the states of Task and the changes between them. [tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

## States

### datetime.now(UTC)

The Task state changes from any prior state to the current UTC timestamp when a task is deleted. This applies regardless of the state the task was in beforehand. The available records describe no other Task state changes. [tasks/public.py:831-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L831)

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
| BR-TAS-40 | `any -> datetime.now(UTC)` [tasks/public.py:831-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L831) |
