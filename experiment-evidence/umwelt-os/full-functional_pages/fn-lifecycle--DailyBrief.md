# Lifecycle: Daily Brief

## Purpose and Scope

This page lists the states of Daily Brief and the changes between them. [dashboard/models.py:279-346](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/models.py#L279-L346)

## States

### stale

The Daily Brief can move from any of its states to stale. [dashboard/briefs.py:1259-1259](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/briefs.py#L1259-L1259)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> current
    state "[any]" as ANY
    ANY --> stale : BR-GEN-3403
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-3403 | `any -> stale` [dashboard/briefs.py:1259-1259](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/briefs.py#L1259-L1259) |
