# Lifecycle: Agent Evidence Cleanup

## Purpose and Scope

This page lists the states of Agent Evidence Cleanup and the changes between them. [agents/models.py:271-323](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L271-L323)

## States

- pending (initial) [agents/models.py:271-323](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L271-L323) [_public/cleanup.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L792-L792)

## Changes of State

Agent Evidence Cleanup can move from any of its states to pending. The provided records include only this one transition, so they do not describe its triggers, intermediate steps, or end states. [_public/cleanup.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L792-L792)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> pending : BR-GEN-4090
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-4090 | `any -> pending` [_public/cleanup.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L792-L792) |
