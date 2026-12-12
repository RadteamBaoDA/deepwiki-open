# Lifecycle: Task

## Purpose and Scope

This page lists the states of Task and the changes between them. [tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

## States

### datetime.now(UTC)

A task can move from any state to a deleted state, stamped with the current UTC time, when it is deleted. Deletion is the only task state change described in the available records. The records do not describe any other task states or when they occur. [tasks/public.py:831-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L831)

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
| BR-GEN-66 | `any -> datetime.now(UTC)` [tasks/public.py:831-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L831) |
