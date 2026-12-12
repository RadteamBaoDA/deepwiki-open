# Lifecycle: Task

## Purpose and Scope

This page lists the states of Task and the changes between them. [tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

## States

### datetime.now(UTC)

Any Task state can change to any other state, and each change is recorded at the current UTC date and time. The timestamp reflects the moment the change happens, not a value set in advance. Because the rule applies from any state, no state blocks a move to another state. The available record does not list the individual Task states, so this summary cannot name them. [tasks/public.py:831-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L831)

## Diagram

```mermaid
stateDiagram-v2
    state "datetime.now(UTC)" as s1
    state "[any]" as ANY
    ANY --> s1 : BR-GEN-163
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-163 | `any -> datetime.now(UTC)` [tasks/public.py:831-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L831) |
