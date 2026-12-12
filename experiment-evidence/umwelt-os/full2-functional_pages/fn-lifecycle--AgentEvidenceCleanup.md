# Lifecycle: Agent Evidence Cleanup

## Purpose and Scope

This page lists the states of Agent Evidence Cleanup and the changes between them. [agents/models.py:271-323](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L271-L323)

## States

- pending (initial) [_public/cleanup.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L792-L792) [agents/models.py:271-323](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L271-L323)

## Changes of State

The Agent Evidence Cleanup record can move from any of its current states into the pending state. The available record does not describe the other states or the conditions that trigger this change. [_public/cleanup.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L792-L792)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> pending : BR-GEN-3366
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-3366 | `any -> pending` [_public/cleanup.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L792-L792) |
