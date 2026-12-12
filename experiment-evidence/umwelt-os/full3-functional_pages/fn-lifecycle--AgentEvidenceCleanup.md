# Lifecycle: Agent Evidence Cleanup

## Purpose and Scope

This page lists the states of Agent Evidence Cleanup and the changes between them. [agents/models.py:271-323](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L271-L323)

## States

- pending (initial) [agents/models.py:271-323](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L271-L323) [_public/cleanup.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L792-L792)

## Changes of State

Agent Evidence Cleanup can move from any of its existing states to pending. This change applies regardless of the state the cleanup was in before. The available record does not describe what triggers the change or which steps follow it. [_public/cleanup.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L792-L792)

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
