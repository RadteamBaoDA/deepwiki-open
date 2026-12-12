# Lifecycle: Translation Admission Slot

## Purpose and Scope

This page lists the states of Translation Admission Slot and the changes between them. [translations/models.py:186-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/models.py#L186-L202)

## States

### fencing_token + 1

The Translation Admission Slot can move from any prior state to a new state whose fencing number is one higher than its current value. Readers should treat this as a single forward step that always increases the fencing number by one. The available records describe only this transition, so no other states are documented here. [translations/erasure.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/erasure.py#L50-L50)

## Diagram

```mermaid
stateDiagram-v2
    state "fencing_token + 1" as s1
    state "0" as s2
    [*] --> s2
    state "[any]" as ANY
    ANY --> s1 : BR-MODU-78
```

## Traceability

| Transition | Code |
|---|---|
| BR-MODU-78 | `any -> fencing_token + 1` [translations/erasure.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/erasure.py#L50-L50) |
