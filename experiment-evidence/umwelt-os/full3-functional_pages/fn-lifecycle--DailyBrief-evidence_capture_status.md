# Lifecycle: Daily Brief (evidence_capture_status)

## Purpose and Scope

This page lists the states of Daily Brief and the changes between them. [dashboard/models.py:279-346](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/models.py#L279-L346)

## States

- unavailable [dashboard/briefs.py:1260-1260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/briefs.py#L1260-L1260)

## Changes of State

The Daily Brief's only recorded state change is a move from any prior state to unavailable. The record does not say when this transition happens or what triggers it. It also does not describe what "unavailable" means for users reading the brief. No other state changes are recorded for the Daily Brief in the material provided. Further detail would need to come from additional records before the brief can describe the impact on readers. [dashboard/briefs.py:1260-1260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/briefs.py#L1260-L1260)

## Diagram

```mermaid
stateDiagram-v2
    state "[any]" as ANY
    ANY --> unavailable : BR-GEN-3375
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-3375 | `any -> unavailable` [dashboard/briefs.py:1260-1260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/briefs.py#L1260-L1260) |
