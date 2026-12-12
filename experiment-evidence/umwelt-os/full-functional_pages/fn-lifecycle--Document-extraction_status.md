# Lifecycle: Document

## Purpose and Scope

This page lists the states of Document and the changes between them. [documents/models.py:31-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/models.py#L31-L95)

## States

### ready

**Document States** A document can move from any of its states to the ready state. The available records define only this transition and do not list the other states a document may hold. The full set of document states, their entry conditions, and their exit rules therefore cannot be confirmed from the material provided. Until further records are supplied, the ready state is the only confirmed target state for a document. Additional records would be needed to describe intermediate states, failure handling, and any transitions that return a document to an earlier state. [documents/_normalize.py:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_normalize.py#L456-L456) [documents/_normalize.py:961-961](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_normalize.py#L961-L961)

### status

The state of a Document can change from any state to a status. Because the transition is allowed from any state, a Document does not have to pass through a fixed sequence before reaching a given status. The available records do not name the individual states or list the permitted status values, so those details cannot be confirmed here. [documents/_extraction.py:265-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_extraction.py#L265-L265)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> ready
    state "[any]" as ANY
    ANY --> ready : BR-DOC-37
    ANY --> status : BR-DOC-38
```

## Traceability

| Transition | Code |
|---|---|
| BR-DOC-37 | `any -> ready` [documents/_normalize.py:456-456](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_normalize.py#L456-L456) [documents/_normalize.py:961-961](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_normalize.py#L961-L961) |
| BR-DOC-38 | `any -> status` [documents/_extraction.py:265-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_extraction.py#L265-L265) |
