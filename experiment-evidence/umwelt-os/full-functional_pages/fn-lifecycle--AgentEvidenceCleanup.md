# Lifecycle: Agent evidence cleanup

## Purpose and Scope

This page lists the states of Agent evidence cleanup and the changes between them. [agents/models.py:271-323](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L271-L323)

## States

### pending

Agent evidence cleanup can move to the pending state from any other state. The pending state is reachable regardless of where the cleanup currently stands. [_public/cleanup.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L792-L792)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> pending : BR-GEN-3384
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-3384 | `any -> pending` [_public/cleanup.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L792-L792) |
