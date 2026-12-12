# Lifecycle: Graph Reconcile Run

## Purpose and Scope

This page lists the states of Graph Reconcile Run and the changes between them. [temporal/models.py:319-359](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L319-L359)

## States

- succeeded [temporal/public.py:852-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L852-L853)

## Changes of State

Graph Reconcile Run moves from any prior state to succeeded when a graph reconciliation request is submitted. The supplied records describe only this one state change. They do not describe other transitions, triggers, or failure outcomes for this run. [temporal/public.py:852-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L852-L853)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> succeeded : Submit graph reconciliation request
```

## Traceability

| Transition | Code |
|---|---|
| BR-REP-339 | `any -> succeeded` [temporal/public.py:852-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L852-L853) |
