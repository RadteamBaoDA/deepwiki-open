# Lifecycle: Extraction Job

## Purpose and Scope

This page lists the states of Extraction Job and the changes between them. [entities/models.py:403-461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/models.py#L403-L461)

## States

- blocked [_worker/recover.py:198-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_worker/recover.py#L198-L198) [entities/_extraction.py:109-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L109-L110) [entities/_extraction.py:384-384](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L384-L384)
- failed [_worker/recover.py:198-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_worker/recover.py#L198-L198) [entities/_extraction.py:109-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L109-L110) [entities/_extraction.py:384-384](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L384-L384)
- pending (initial) [_worker/recover.py:198-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_worker/recover.py#L198-L198) [entities/_extraction.py:109-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L109-L110) [entities/_extraction.py:384-384](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L384-L384) [entities/models.py:403-461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/models.py#L403-L461)
- running [_worker/recover.py:198-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_worker/recover.py#L198-L198) [entities/_extraction.py:109-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L109-L110) [entities/_extraction.py:384-384](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L384-L384)
- succeeded [_worker/recover.py:198-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_worker/recover.py#L198-L198) [entities/_extraction.py:109-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L109-L110) [entities/_extraction.py:384-384](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L384-L384)

## Changes of State

The Extraction Job can move from any current state into blocked. [_worker/recover.py:198-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_worker/recover.py#L198-L198) A pending Extraction Job can move to failed. A running Extraction Job can move to failed. [entities/_extraction.py:109-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L109-L110) A running Extraction Job can move to succeeded. [entities/_extraction.py:384-384](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L384-L384)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> blocked : BR-GEN-3382
    pending --> failed : BR-GEN-3383
    running --> failed : BR-GEN-3383
    running --> succeeded : BR-GEN-3384
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-3382 | `any -> blocked` [_worker/recover.py:198-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_worker/recover.py#L198-L198) |
| BR-GEN-3383 | `pending -> failed` [entities/_extraction.py:109-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L109-L110) |
| BR-GEN-3383 | `running -> failed` [entities/_extraction.py:109-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L109-L110) |
| BR-GEN-3384 | `running -> succeeded` [entities/_extraction.py:384-384](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L384-L384) |
