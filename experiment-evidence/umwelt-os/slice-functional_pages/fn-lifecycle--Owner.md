# Lifecycle: Account Owner

## Purpose and Scope

This page lists the states of Account Owner and the changes between them. [core/auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62)

## States

### active

The Account Owner state changes from disabled to active. [core/auth/recovery.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L80-L80) The available record does not give a reason, date, or other details for this change. [core/auth/recovery.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L80-L80)

### disabled

The Account Owner starts in the disabled state. [core/auth/recovery.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L80-L80) The state changes from disabled to active. [core/auth/recovery.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L80-L80) The available records do not describe any other states for the Account Owner. [core/auth/recovery.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L80-L80)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> active
    disabled --> active : BR-OWN-18
```

> No transition into these states was found in code: disabled.

## Traceability

| Transition | Code |
|---|---|
| BR-OWN-18 | `disabled -> active` [core/auth/recovery.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L80-L80) |
