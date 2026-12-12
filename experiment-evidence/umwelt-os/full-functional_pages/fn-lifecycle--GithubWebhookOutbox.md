# Lifecycle: GitHub Webhook Queue Item

## Purpose and Scope

This page lists the states of GitHub Webhook Queue Item and the changes between them. [connectors/models.py:551-585](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L551-L585)

## States

### complete

A GitHub Webhook Queue Item can move to complete from any other state. [_worker/outbox.py:395-395](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/outbox.py#L395-L395) A pending queue item can move to complete. A dispatched queue item can move to complete. A queue item that needs attention can move to complete. [_worker/outbox.py:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/outbox.py#L107-L107) The records describe no other state changes for this item. [_worker/outbox.py:395-395](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/outbox.py#L395-L395) [_worker/outbox.py:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/outbox.py#L107-L107)

### dispatched

A GitHub webhook queue item in the dispatched state moves to complete. The available records describe only this one transition, so they do not explain what triggers it or what happens before or after it. [_worker/outbox.py:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/outbox.py#L107-L107)

### needs_attention

A GitHub webhook queue item that needed attention is now marked complete. [_worker/outbox.py:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/outbox.py#L107-L107)

### pending

Its state changes from pending to complete once processing finishes. The available records do not describe any other states, triggers, or timing for this change. [_worker/outbox.py:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/outbox.py#L107-L107)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> complete : BR-GEN-3441
    dispatched --> complete : BR-GEN-3442
    needs_attention --> complete : BR-GEN-3442
    pending --> complete : BR-GEN-3442
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-3441 | `any -> complete` [_worker/outbox.py:395-395](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/outbox.py#L395-L395) |
| BR-GEN-3442 | `pending -> complete` [_worker/outbox.py:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/outbox.py#L107-L107) |
| BR-GEN-3442 | `dispatched -> complete` [_worker/outbox.py:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/outbox.py#L107-L107) |
| BR-GEN-3442 | `needs_attention -> complete` [_worker/outbox.py:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/_worker/outbox.py#L107-L107) |
