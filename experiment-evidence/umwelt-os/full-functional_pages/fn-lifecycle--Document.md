# Lifecycle: Document

## Purpose and Scope

This page lists the states of Document and the changes between them. [documents/models.py:31-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/models.py#L31-L95)

## States

### current.version_number

The Document can move from any of its states to its current version number. The available record does not name the individual Document states or the conditions that trigger the change. [documents/_extraction.py:291-291](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_extraction.py#L291-L291)

### version.version_number

- A Document can move from any of its existing states to a state tied to its version number. - For business readers, this means the Document's state is set by its version number, and a change of version can move it out of whatever state it was in before. - The supplied records do not list the individual named states or the conditions that trigger each change. [documents/_normalize.py:448-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_normalize.py#L448-L448)

## Diagram

```mermaid
stateDiagram-v2
    state "current.version_number" as s1
    state "version.version_number" as s2
    state "[any]" as ANY
    ANY --> s1 : BR-DOC-35
    ANY --> s2 : BR-DOC-36
```

## Traceability

| Transition | Code |
|---|---|
| BR-DOC-35 | `any -> current.version_number` [documents/_extraction.py:291-291](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_extraction.py#L291-L291) |
| BR-DOC-36 | `any -> version.version_number` [documents/_normalize.py:448-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_normalize.py#L448-L448) |
