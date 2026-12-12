# Lifecycle: Timeline Extraction Job

## Purpose and Scope

This page lists the states of Timeline Extraction Job and the changes between them. [timeline/models.py:339-411](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/models.py#L339-L411)

## States

### blocked

The Timeline Extraction Job can move from any of its states into blocked. [timeline/worker.py:891-894](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/worker.py#L891-L894) [timeline/_extraction_work.py:330-330](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L330-L330) From blocked, the job moves back to pending. [timeline/_extraction_work.py:229-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L229-L229) Blocked therefore works as a holding state that can be entered at any time and exited only to pending. [timeline/worker.py:891-894](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/worker.py#L891-L894) [timeline/_extraction_work.py:330-330](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L330-L330)

### failed

The Timeline Extraction Job moved from running to failed. The available record does not give a cause or a time for this change. [timeline/_extraction_work.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L118-L119)

### pending

The Timeline Extraction Job moves from blocked to pending. [timeline/_extraction_work.py:229-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L229-L229) From pending, it moves to running. [timeline/_extraction_work.py:123-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L123-L123) The available records describe only these two transitions, so other states are not covered here. [timeline/_extraction_work.py:229-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L229-L229) [timeline/_extraction_work.py:123-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L123-L123)

### running

The Timeline Extraction Job begins in a pending state and changes to running. The job then records a further update while it remains in the running state. [timeline/_extraction_work.py:123-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L123-L123) The job later moves from running to failed. [timeline/_extraction_work.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L118-L119)

### succeeded

The Timeline Extraction Job can move into the succeeded state from any other state. Because this change applies to every starting state, a job is marked succeeded no matter where it was before. The available records do not describe the conditions or steps that lead to this change. [timeline/_extraction_work.py:378-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L378-L378)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> blocked : BR-GEN-3458
    ANY --> succeeded : BR-GEN-3459
    blocked --> pending : BR-GEN-3460
    pending --> running : BR-GEN-3461
    running --> failed : BR-GEN-3462
    running --> running : BR-GEN-3461
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-3458 | `any -> blocked` [timeline/worker.py:891-894](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/worker.py#L891-L894) [timeline/_extraction_work.py:330-330](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L330-L330) [timeline/_extraction_work.py:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L79-L79) |
| BR-GEN-3459 | `any -> succeeded` [timeline/_extraction_work.py:378-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L378-L378) |
| BR-GEN-3460 | `blocked -> pending` [timeline/_extraction_work.py:229-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L229-L229) |
| BR-GEN-3461 | `pending -> running` [timeline/_extraction_work.py:123-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L123-L123) |
| BR-GEN-3461 | `running -> running` [timeline/_extraction_work.py:123-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L123-L123) |
| BR-GEN-3462 | `running -> failed` [timeline/_extraction_work.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L118-L119) |
