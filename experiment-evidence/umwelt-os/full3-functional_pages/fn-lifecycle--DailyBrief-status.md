# Lifecycle: Daily Brief (status)

## Purpose and Scope

This page lists the states of Daily Brief and the changes between them. [dashboard/models.py:279-346](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/models.py#L279-L346)

## States

- stale [dashboard/briefs.py:1259-1259](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/briefs.py#L1259-L1259)

## Changes of State

The only available record describes one state change: the state moves from any state to stale. The record does not name the entity, so this is the only confirmed change for the Daily Brief. It does not give triggers, timing, or intermediate states, so those details remain open. [dashboard/briefs.py:1259-1259](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/briefs.py#L1259-L1259)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> current
    state "[any]" as ANY
    ANY --> stale : BR-GEN-3376
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-3376 | `any -> stale` [dashboard/briefs.py:1259-1259](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/briefs.py#L1259-L1259) |
