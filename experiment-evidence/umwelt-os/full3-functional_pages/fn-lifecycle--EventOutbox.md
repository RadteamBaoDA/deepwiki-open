# Lifecycle: Pending Event Notification

## Purpose and Scope

This page lists the states of Pending Event Notification and the changes between them. [events/model.py:30-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/model.py#L30-L91)

## States

- pending (initial) [events/model.py:30-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/model.py#L30-L91)
- queued
- delivered
- failed [events/model.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/model.py#L41-L41)

## Changes of State

A Pending Event Notification can move to delivered from any of its states. [ingestion/_outbox.py:141-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_outbox.py#L141-L141) It can also move to failed from any of its states. [ingestion/_event_handlers.py:353-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_event_handlers.py#L353-L353) [events/dispatch.py:280-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/dispatch.py#L280-L281) It can move to queued from any of its states. [events/dispatch.py:288-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/dispatch.py#L288-L288) A notification in the failed state can move back to pending. [events/replay.py:147-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/replay.py#L147-L154) A notification in the queued state can move to pending. [events/dispatch.py:331-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/dispatch.py#L331-L334) Together, the failed and queued changes both lead back to pending, so a notification in either state can return to pending. [events/replay.py:147-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/replay.py#L147-L154) [events/dispatch.py:331-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/dispatch.py#L331-L334) The records list no change that leaves delivered, so this set shows no way out of that state. [ingestion/_outbox.py:141-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_outbox.py#L141-L141)

## Rules That Depend on the State

- BR-GEN-3261: Rejected (condition: EventOutbox.status == "failed") [events/replay.py:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/replay.py#L151-L151)
- BR-GEN-3361: Rejected with "Only terminal outbox statuses can be purged" when the status is set and is not among the purgeable outbox statuses [ingestion/_purge.py:421-422](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_purge.py#L421-L422)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> delivered : BR-GEN-3388
    ANY --> failed : BR-GEN-3389
    ANY --> queued : BR-GEN-3390
    failed --> pending : BR-GEN-3391
    queued --> pending : BR-GEN-3392
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-3388 | `any -> delivered` [ingestion/_outbox.py:141-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_outbox.py#L141-L141) |
| BR-GEN-3389 | `any -> failed` [ingestion/_event_handlers.py:353-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_event_handlers.py#L353-L353) [events/dispatch.py:280-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/dispatch.py#L280-L281) [ingestion/_outbox.py:168-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_outbox.py#L168-L168) [events/dispatch.py:100-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/dispatch.py#L100-L107) [ingestion/_purge.py:340-340](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_purge.py#L340-L340) [ingestion/_event_handlers.py:282-282](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_event_handlers.py#L282-L282) |
| BR-GEN-3390 | `any -> queued` [events/dispatch.py:288-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/dispatch.py#L288-L288) |
| BR-GEN-3391 | `failed -> pending` [events/replay.py:147-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/replay.py#L147-L154) |
| BR-GEN-3392 | `queued -> pending` [events/dispatch.py:331-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/dispatch.py#L331-L334) |
