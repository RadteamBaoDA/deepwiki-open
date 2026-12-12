# Lifecycle: Document

## Purpose and Scope

This page lists the states of Document and the changes between them. [documents/models.py:31-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/models.py#L31-L95)

## States

- ready (initial) [documents/models.py:31-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/models.py#L31-L95)
- status [documents/_normalize.py:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_normalize.py#L456-L456) [documents/_normalize.py:961-961](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_normalize.py#L961-L961) [documents/_extraction.py:265-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_extraction.py#L265-L265)

## Changes of State

A document can move from any prior state to ready. [documents/_normalize.py:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_normalize.py#L456-L456) [documents/_normalize.py:961-961](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_normalize.py#L961-L961) A document can also move from any prior state to status. [documents/_extraction.py:265-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_extraction.py#L265-L265) The available records describe only these two state changes. [documents/_normalize.py:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_normalize.py#L456-L456) [documents/_normalize.py:961-961](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_normalize.py#L961-L961)

## Rules That Depend on the State

- BR-GEN-4087: Rejected with "Invalid extraction status" when the extraction status is not one of queued, processing, succeeded, failed, ready or needs_ocr [documents/_extraction.py:250-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_extraction.py#L250-L251)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> ready
    state "[any]" as ANY
    ANY --> ready : BR-GEN-4103
    ANY --> status : BR-GEN-4104
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-4103 | `any -> ready` [documents/_normalize.py:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_normalize.py#L456-L456) [documents/_normalize.py:961-961](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_normalize.py#L961-L961) |
| BR-GEN-4104 | `any -> status` [documents/_extraction.py:265-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_extraction.py#L265-L265) |
