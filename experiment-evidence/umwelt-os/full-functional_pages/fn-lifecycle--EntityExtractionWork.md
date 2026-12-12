# Lifecycle: Extraction Job

## Purpose and Scope

This page lists the states of Extraction Job and the changes between them. [entities/models.py:403-461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/models.py#L403-L461)

## States

### blocked

The Extraction Job can move from any of its states to the blocked state. This change applies regardless of the state the job was in before it became blocked. The available records do not describe the other states of an Extraction Job, the conditions that cause a block, or how a blocked job is resolved. [_worker/recover.py:198-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_worker/recover.py#L198-L198)

### failed

The Extraction Job state can change from pending to failed. It can also change from running to failed. Both paths end in the same failed state. [entities/_extraction.py:109-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L109-L110)

### pending

The Extraction Job moves from pending to failed. [entities/_extraction.py:109-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L109-L110)

### running

The Extraction Job is in the running state, and it can leave that state in one of two ways. [entities/_extraction.py:109-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L109-L110) [entities/_extraction.py:384-384](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L384-L384) One outcome is a change from running to failed. [entities/_extraction.py:109-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L109-L110) The other outcome is a change from running to succeeded. [entities/_extraction.py:384-384](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L384-L384) The records do not give timing, causes, or the steps that lead to either outcome. [entities/_extraction.py:109-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L109-L110) [entities/_extraction.py:384-384](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L384-L384)

### succeeded

The Extraction Job state changes from running to succeeded. [entities/_extraction.py:384-384](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L384-L384)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> blocked : BR-GEN-3421
    pending --> failed : BR-GEN-3422
    running --> failed : BR-GEN-3422
    running --> succeeded : BR-GEN-3423
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-3421 | `any -> blocked` [_worker/recover.py:198-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_worker/recover.py#L198-L198) |
| BR-GEN-3422 | `pending -> failed` [entities/_extraction.py:109-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L109-L110) |
| BR-GEN-3422 | `running -> failed` [entities/_extraction.py:109-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L109-L110) |
| BR-GEN-3423 | `running -> succeeded` [entities/_extraction.py:384-384](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L384-L384) |
