# Lifecycle: Translation Admission Slot

## Purpose and Scope

This page lists the states of Translation Admission Slot and the changes between them. [translations/models.py:186-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/models.py#L186-L202)

## States

### None

Translation Admission Slot can move from any of its states to the state None. The provided records describe no other state changes for this item. They also give no detail on what triggers the change, when it happens, or what follows it. [translations/erasure.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/erasure.py#L48-L48)

## Diagram

```mermaid
stateDiagram-v2
    state "[any]" as ANY
    ANY --> None : BR-MODU-79
```

## Traceability

| Transition | Code |
|---|---|
| BR-MODU-79 | `any -> None` [translations/erasure.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/erasure.py#L48-L48) |
