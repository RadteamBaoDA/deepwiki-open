# Lifecycle: Daily Brief (evidence_capture_status)

## Purpose and Scope

This page lists the states of Daily Brief and the changes between them. [dashboard/models.py:279-346](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/models.py#L279-L346)

## States

- unavailable [dashboard/briefs.py:1260-1260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/briefs.py#L1260-L1260)

## Changes of State

The Daily Brief state can move from any current state to unavailable. This is the only state change in the available records, so no other transitions can be reported. [dashboard/briefs.py:1260-1260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/briefs.py#L1260-L1260)

## Diagram

```mermaid
stateDiagram-v2
    state "[any]" as ANY
    ANY --> unavailable : BR-GEN-4099
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-4099 | `any -> unavailable` [dashboard/briefs.py:1260-1260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/briefs.py#L1260-L1260) |
