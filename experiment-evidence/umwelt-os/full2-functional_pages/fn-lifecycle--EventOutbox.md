# Lifecycle: Persist domain events until queued delivery succeeds or is terminally failed.

## Purpose and Scope

This page lists the states of Persist domain events until queued delivery succeeds or is terminally failed. and the changes between them. [events/model.py:30-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/model.py#L30-L91)

## States

- pending (initial) [events/model.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/model.py#L41-L41) [events/model.py:30-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/model.py#L30-L91)
- queued [events/model.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/model.py#L41-L41)
- delivered [events/model.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/model.py#L41-L41)
- failed [events/model.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/model.py#L41-L41)

## Changes of State

Domain events can move into the queued state from any earlier state. [events/dispatch.py:288-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/dispatch.py#L288-L288) Domain events can move into the failed state from any state. [ingestion/_event_handlers.py:353-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_event_handlers.py#L353-L353) [events/dispatch.py:280-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/dispatch.py#L280-L281) Domain events can move into the delivered state from any state. [ingestion/_outbox.py:141-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_outbox.py#L141-L141) A queued event can move back to pending. [events/dispatch.py:331-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/dispatch.py#L331-L334) A failed event can move back to pending, so it can be tried again. [events/replay.py:147-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/replay.py#L147-L154) The records do not show what triggers each change or what happens after an event returns to pending. [events/replay.py:147-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/replay.py#L147-L154) [events/dispatch.py:331-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/dispatch.py#L331-L334)

## Rules That Depend on the State

- BR-GEN-3261: Rejected when the event outbox status is failed [events/replay.py:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/replay.py#L151-L151)
- BR-GEN-3361: Rejected with "Only terminal outbox statuses can be purged" when a status is set and is not a purgeable outbox status, while the state is None or status [ingestion/_purge.py:421-422](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_purge.py#L421-L422)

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
