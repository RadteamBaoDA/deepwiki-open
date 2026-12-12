# Lifecycle: User Account

## Purpose and Scope

This page lists the states of User Account and the changes between them. [auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62)

## States

### active

This is the only state change the records describe, so no other transitions are shown here. The records do not say what triggers the move from disabled to active, so the trigger is unknown. The records do not describe a move from active back to disabled, so the reverse transition is not confirmed. Business readers should treat this state model as partial until more records are provided. [auth/recovery.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L80-L80)

### disabled



## Diagram

```mermaid
stateDiagram-v2
    [*] --> active
    disabled --> active : BR-GEN-116
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-116 | `disabled -> active` [auth/recovery.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L80-L80) |
