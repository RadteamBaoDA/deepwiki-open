# Lifecycle: Persist domain events until queued delivery succeeds or is terminally failed.

## Purpose and Scope

This page lists the states of Persist domain events until queued delivery succeeds or is terminally failed. and the changes between them. [events/model.py:30-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/model.py#L30-L91)

## States

- pending (initial) [events/model.py:30-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/model.py#L30-L91)
- queued
- delivered
- failed [events/model.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/model.py#L41-L41)

## Changes of State

Any domain event can also move to failed, which records that delivery has failed. [ingestion/_event_handlers.py:353-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_event_handlers.py#L353-L353) [events/dispatch.py:280-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/dispatch.py#L280-L281) Any domain event can move to queued, which places it in line for delivery. [events/dispatch.py:288-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/dispatch.py#L288-L288) A failed event can also move back to pending, so a failure does not always end the attempts. [events/replay.py:147-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/replay.py#L147-L154) The records show no change out of delivered to any other state. [ingestion/_outbox.py:141-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_outbox.py#L141-L141)

## Rules That Depend on the State

- BR-GEN-3985: Rejected (condition: EventOutbox.status == "failed") [events/replay.py:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/replay.py#L151-L151)
- BR-GEN-4085: Rejected with "Only terminal outbox statuses can be purged" when a purge is requested with a status that is not a terminal outbox status [ingestion/_purge.py:421-422](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_purge.py#L421-L422)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> delivered : BR-GEN-4112
    ANY --> failed : BR-GEN-4113
    ANY --> queued : BR-GEN-4114
    failed --> pending : BR-GEN-4115
    queued --> pending : BR-GEN-4116
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-4112 | `any -> delivered` [ingestion/_outbox.py:141-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_outbox.py#L141-L141) |
| BR-GEN-4113 | `any -> failed` [ingestion/_event_handlers.py:353-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_event_handlers.py#L353-L353) [events/dispatch.py:280-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/dispatch.py#L280-L281) [ingestion/_outbox.py:168-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_outbox.py#L168-L168) [events/dispatch.py:100-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/dispatch.py#L100-L107) [ingestion/_purge.py:340-340](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_purge.py#L340-L340) [ingestion/_event_handlers.py:282-282](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_event_handlers.py#L282-L282) |
| BR-GEN-4114 | `any -> queued` [events/dispatch.py:288-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/dispatch.py#L288-L288) |
| BR-GEN-4115 | `failed -> pending` [events/replay.py:147-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/replay.py#L147-L154) |
| BR-GEN-4116 | `queued -> pending` [events/dispatch.py:331-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/dispatch.py#L331-L334) |
