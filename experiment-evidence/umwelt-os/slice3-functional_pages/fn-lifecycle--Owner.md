# Lifecycle: Account Owner

## Purpose and Scope

This page lists the states of Account Owner and the changes between them. [auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62)

## States

### active

The Account Owner state changes from disabled to active. The records do not describe any other Account Owner states or transitions. The records also do not say what triggers this change. [auth/recovery.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L80-L80)

### disabled

The Account Owner state changes from disabled to active. For business readers, this means an Account Owner starts in the disabled state and moves to the active state. The available records describe only this one transition for the Account Owner, so no other states can be confirmed from them. The records do not say what triggers the change or when it happens. [auth/recovery.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L80-L80)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> active
    disabled --> active : BR-GEN-162
```

> No transition into these states was found in code: disabled.

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-162 | `disabled -> active` [auth/recovery.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L80-L80) |
