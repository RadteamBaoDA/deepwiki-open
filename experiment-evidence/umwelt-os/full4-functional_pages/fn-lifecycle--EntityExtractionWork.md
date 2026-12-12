# Lifecycle: Entity Extraction Job

## Purpose and Scope

This page lists the states of Entity Extraction Job and the changes between them. [entities/models.py:403-461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/models.py#L403-L461)

## States

- blocked
- failed
- pending (initial) [entities/models.py:403-461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/models.py#L403-L461)
- running
- succeeded [_worker/recover.py:198-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_worker/recover.py#L198-L198) [entities/_extraction.py:109-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L109-L110) [entities/_extraction.py:384-384](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L384-L384)

## Changes of State

An Entity Extraction Job can move from any state into blocked. [_worker/recover.py:198-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_worker/recover.py#L198-L198) A job that is pending moves to failed. A job that is running moves to failed. [entities/_extraction.py:109-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L109-L110) A job that is running moves to succeeded. [entities/_extraction.py:384-384](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L384-L384) Taken together, a running job can end in either success or failure. [entities/_extraction.py:109-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L109-L110) [entities/_extraction.py:384-384](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L384-L384)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> blocked : BR-GEN-4106
    pending --> failed : BR-GEN-4107
    running --> failed : BR-GEN-4107
    running --> succeeded : BR-GEN-4108
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-4106 | `any -> blocked` [_worker/recover.py:198-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_worker/recover.py#L198-L198) |
| BR-GEN-4107 | `pending -> failed` [entities/_extraction.py:109-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L109-L110) |
| BR-GEN-4107 | `running -> failed` [entities/_extraction.py:109-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L109-L110) |
| BR-GEN-4108 | `running -> succeeded` [entities/_extraction.py:384-384](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L384-L384) |
