# Lifecycle: Event

## Purpose and Scope

This page lists the states of Event and the changes between them. [timeline/models.py:28-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/models.py#L28-L128)

## States

### deleted

An Event can move from any of its current states to the deleted state. Because the transition applies from any state, deletion is available no matter where the Event stands in its lifecycle. The available records do not describe the individual states an Event passes through before deletion, or any steps that follow it. [timeline/_writes.py:698-698](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_writes.py#L698-L698)

## Diagram

```mermaid
stateDiagram-v2
    state "[any]" as ANY
    ANY --> deleted : BR-GEN-3424
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-3424 | `any -> deleted` [timeline/_writes.py:698-698](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_writes.py#L698-L698) |
