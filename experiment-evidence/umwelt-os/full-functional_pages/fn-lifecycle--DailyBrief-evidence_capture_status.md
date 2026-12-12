# Lifecycle: Daily Brief

## Purpose and Scope

This page lists the states of Daily Brief and the changes between them. [dashboard/models.py:279-346](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/models.py#L279-L346)

## States

### unavailable

Any prior state of the Daily Brief changes to unavailable. [dashboard/briefs.py:1260-1260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/briefs.py#L1260-L1260)

## Diagram

```mermaid
stateDiagram-v2
    state "[any]" as ANY
    ANY --> unavailable : BR-GEN-3402
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-3402 | `any -> unavailable` [dashboard/briefs.py:1260-1260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/briefs.py#L1260-L1260) |
