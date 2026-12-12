# Lifecycle: Graph Reconcile Run

## Purpose and Scope

This page lists the states of Graph Reconcile Run and the changes between them. [temporal/models.py:319-359](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L319-L359)

## States

- succeeded [temporal/public.py:852-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L852-L853)

## Changes of State

A Graph Reconcile Run can move from any prior state to succeeded through the system's graph reconcile operation. The change applies regardless of the run's previous state. [temporal/public.py:852-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L852-L853)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> succeeded : POST /api/v1/system/graph/reconcile Graph Reconcile Run
```

## Traceability

| Transition | Code |
|---|---|
| BR-REP-367 | `any -> succeeded` [temporal/public.py:852-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L852-L853) |
