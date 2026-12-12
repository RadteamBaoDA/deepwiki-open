# Lifecycle: Outgoing Event Notification

## Purpose and Scope

This page lists the states of Outgoing Event Notification and the changes between them. [events/model.py:30-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/model.py#L30-L91)

## States

### delivered

The Outgoing Event Notification can move to the delivered state from any of its other states. For business readers, this means delivered is a reachable outcome no matter where the notification was before. [ingestion/_outbox.py:141-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_outbox.py#L141-L141)

### failed

An Outgoing Event Notification can move into the failed state from any other state. [ingestion/_event_handlers.py:353-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_event_handlers.py#L353-L353) [events/dispatch.py:280-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/dispatch.py#L280-L281) A notification in the failed state can move back to pending. [events/replay.py:147-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/replay.py#L147-L154) Together, these two transitions mean that a failure can be followed by a return to pending. [ingestion/_event_handlers.py:353-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_event_handlers.py#L353-L353) [events/dispatch.py:280-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/dispatch.py#L280-L281)

### pending

An Outgoing Event Notification can move from failed to pending. [events/replay.py:147-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/replay.py#L147-L154) An Outgoing Event Notification can also move from queued to pending. [events/dispatch.py:331-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/dispatch.py#L331-L334) Both transitions result in the pending state. [events/replay.py:147-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/replay.py#L147-L154) [events/dispatch.py:331-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/dispatch.py#L331-L334)

### queued

Outgoing Event Notification can enter the queued state from any other state. [events/dispatch.py:288-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/dispatch.py#L288-L288) A notification in the queued state moves to the pending state. Pending is the only state recorded as following queued. [events/dispatch.py:331-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/dispatch.py#L331-L334) The available records describe only these transitions and do not define further states. [events/dispatch.py:288-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/dispatch.py#L288-L288) [events/dispatch.py:331-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/dispatch.py#L331-L334)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> delivered : BR-ING-251
    ANY --> failed : BR-ING-252
    ANY --> queued : BR-GEN-3426
    failed --> pending : BR-GEN-3427
    queued --> pending : BR-GEN-3428
```

## Traceability

| Transition | Code |
|---|---|
| BR-ING-251 | `any -> delivered` [ingestion/_outbox.py:141-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_outbox.py#L141-L141) |
| BR-ING-252 | `any -> failed` [ingestion/_event_handlers.py:353-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_event_handlers.py#L353-L353) [events/dispatch.py:280-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/dispatch.py#L280-L281) [ingestion/_outbox.py:168-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_outbox.py#L168-L168) [events/dispatch.py:100-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/dispatch.py#L100-L107) [ingestion/_event_handlers.py:282-282](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_event_handlers.py#L282-L282) |
| BR-GEN-3426 | `any -> queued` [events/dispatch.py:288-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/dispatch.py#L288-L288) |
| BR-GEN-3427 | `failed -> pending` [events/replay.py:147-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/replay.py#L147-L154) |
| BR-GEN-3428 | `queued -> pending` [events/dispatch.py:331-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/dispatch.py#L331-L334) |
