# Lifecycle: Graph Reconciliation Run

## Purpose and Scope

This page lists the states of Graph Reconciliation Run and the changes between them. [temporal/models.py:319-359](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L319-L359)

## States

- succeeded [temporal/public.py:852-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L852-L853)

## Changes of State

In a Graph Reconciliation Run, the state can change from any state to succeeded. The run's purpose is to reconcile graph state for one bounded scope, meaning a limited portion of the graph rather than the whole graph. The record does not list specific starting states, so the success change applies from whichever state the run is in. [temporal/public.py:852-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L852-L853)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> succeeded : Reconcile graph state for one bounded scope
```

## Traceability

| Transition | Code |
|---|---|
| BR-REP-339 | `any -> succeeded` [temporal/public.py:852-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L852-L853) |
