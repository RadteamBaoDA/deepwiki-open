# Lifecycle: Daily Brief (status)

## Purpose and Scope

This page lists the states of Daily Brief and the changes between them. [dashboard/models.py:279-346](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/models.py#L279-L346)

## States

- stale [dashboard/briefs.py:1259-1259](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/briefs.py#L1259-L1259)

## Changes of State

The Daily Brief can move from any of its states to stale. The available records do not specify what triggers this transition or how quickly it occurs. [dashboard/briefs.py:1259-1259](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/briefs.py#L1259-L1259)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> current
    state "[any]" as ANY
    ANY --> stale : BR-GEN-4100
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-4100 | `any -> stale` [dashboard/briefs.py:1259-1259](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/briefs.py#L1259-L1259) |
