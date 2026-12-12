# Lifecycle: Document

## Purpose and Scope

This page lists the states of Document and the changes between them. [documents/models.py:31-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/models.py#L31-L95)

## States

- ready (initial) [documents/_normalize.py:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_normalize.py#L456-L456) [documents/_normalize.py:961-961](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_normalize.py#L961-L961) [documents/_extraction.py:265-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_extraction.py#L265-L265) [documents/models.py:31-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/models.py#L31-L95)
- status [documents/_normalize.py:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_normalize.py#L456-L456) [documents/_normalize.py:961-961](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_normalize.py#L961-L961) [documents/_extraction.py:265-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_extraction.py#L265-L265)

## Changes of State

- Document can move from any prior state to ready. [documents/_normalize.py:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_normalize.py#L456-L456) [documents/_normalize.py:961-961](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_normalize.py#L961-L961) - Document can also move from any prior state to status. [documents/_extraction.py:265-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_extraction.py#L265-L265) - The available records do not describe the conditions, triggers, or order of these changes. [documents/_normalize.py:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_normalize.py#L456-L456) [documents/_normalize.py:961-961](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_normalize.py#L961-L961)

## Rules That Depend on the State

- BR-GEN-3363: Rejected with "Invalid extraction status" [documents/_extraction.py:250-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_extraction.py#L250-L251)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> ready
    state "[any]" as ANY
    ANY --> ready : BR-GEN-3379
    ANY --> status : BR-GEN-3380
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-3379 | `any -> ready` [documents/_normalize.py:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_normalize.py#L456-L456) [documents/_normalize.py:961-961](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_normalize.py#L961-L961) |
| BR-GEN-3380 | `any -> status` [documents/_extraction.py:265-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_extraction.py#L265-L265) |
