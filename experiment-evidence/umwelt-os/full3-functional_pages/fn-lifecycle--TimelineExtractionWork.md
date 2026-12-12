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

A Timeline Extraction Job can move from any state to blocked. [timeline/worker.py:891-894](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/worker.py#L891-L894) [timeline/_extraction_work.py:330-330](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L330-L330) A blocked job can move back to pending. [timeline/_extraction_work.py:229-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L229-L229) A pending job moves to running when work begins. [timeline/_extraction_work.py:123-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L123-L123) A running job moves to failed when the run fails. [timeline/_extraction_work.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L118-L119) A job can move from any state to succeeded. [timeline/_extraction_work.py:378-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L378-L378)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> blocked : BR-AUT-179
    ANY --> succeeded : BR-AUT-180
    blocked --> pending : BR-AUT-181
    pending --> running : BR-AUT-182
    running --> failed : BR-AUT-183
    running --> running : BR-AUT-182
```

## Traceability

| Transition | Code |
|---|---|
| BR-AUT-179 | `any -> blocked` [timeline/worker.py:891-894](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/worker.py#L891-L894) [timeline/_extraction_work.py:330-330](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L330-L330) [timeline/_extraction_work.py:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L79-L79) |
| BR-AUT-180 | `any -> succeeded` [timeline/_extraction_work.py:378-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L378-L378) |
| BR-AUT-181 | `blocked -> pending` [timeline/_extraction_work.py:229-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L229-L229) |
| BR-AUT-182 | `pending -> running` [timeline/_extraction_work.py:123-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L123-L123) |
| BR-AUT-182 | `running -> running` [timeline/_extraction_work.py:123-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L123-L123) |
| BR-AUT-183 | `running -> failed` [timeline/_extraction_work.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_extraction_work.py#L118-L119) |
