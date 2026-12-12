# Lifecycle: Timeline Extraction Job

## Purpose and Scope

This page lists the states of Timeline Extraction Job and the changes between them. [timeline/models.py:339-411](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/models.py#L339-L411)

## States

- blocked
- failed
- pending (initial) [timeline/models.py:339-411](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/models.py#L339-L411)
- running
- succeeded [timeline/worker.py:891-894](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/worker.py#L891-L894) [timeline/_extraction_work.py:330-330](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L330-L330) [timeline/_extraction_work.py:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L79-L79) [timeline/_extraction_work.py:378-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L378-L378) [timeline/_extraction_work.py:229-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L229-L229) [timeline/_extraction_work.py:123-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L123-L123) [timeline/_extraction_work.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L118-L119)

## Changes of State

The Timeline Extraction Job can move from any state to blocked. [timeline/worker.py:891-894](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/worker.py#L891-L894) [timeline/_extraction_work.py:330-330](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L330-L330) It can also move from any state to succeeded. [timeline/_extraction_work.py:378-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L378-L378) A blocked job returns to pending before it can continue. [timeline/_extraction_work.py:229-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L229-L229) A pending job starts running. A running job can stay in the running state. [timeline/_extraction_work.py:123-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L123-L123) A running job can also move to failed. [timeline/_extraction_work.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L118-L119) In practice, a job that has been blocked must go back to pending and then to running before it can run again. [timeline/_extraction_work.py:229-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L229-L229) [timeline/_extraction_work.py:123-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L123-L123)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> blocked : BR-AUT-200
    ANY --> succeeded : BR-AUT-201
    blocked --> pending : BR-AUT-202
    pending --> running : BR-AUT-203
    running --> failed : BR-AUT-204
    running --> running : BR-AUT-203
```

## Traceability

| Transition | Code |
|---|---|
| BR-AUT-200 | `any -> blocked` [timeline/worker.py:891-894](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/worker.py#L891-L894) [timeline/_extraction_work.py:330-330](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L330-L330) [timeline/_extraction_work.py:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L79-L79) |
| BR-AUT-201 | `any -> succeeded` [timeline/_extraction_work.py:378-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L378-L378) |
| BR-AUT-202 | `blocked -> pending` [timeline/_extraction_work.py:229-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L229-L229) |
| BR-AUT-203 | `pending -> running` [timeline/_extraction_work.py:123-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L123-L123) |
| BR-AUT-203 | `running -> running` [timeline/_extraction_work.py:123-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L123-L123) |
| BR-AUT-204 | `running -> failed` [timeline/_extraction_work.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L118-L119) |
