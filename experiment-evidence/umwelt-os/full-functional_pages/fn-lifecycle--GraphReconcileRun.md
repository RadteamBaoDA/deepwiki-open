# Lifecycle: Graph Reconciliation Run

## Purpose and Scope

This page lists the states of Graph Reconciliation Run and the changes between them. [temporal/models.py:319-359](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L319-L359)

## States

### succeeded

A Graph Reconciliation Run can move from any of its states to succeeded. The available record describes only this transition and does not list the other states involved. [temporal/public.py:852-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L852-L853)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> succeeded : BR-CON2-71
```

## Traceability

| Transition | Code |
|---|---|
| BR-CON2-71 | `any -> succeeded` [temporal/public.py:852-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L852-L853) |
