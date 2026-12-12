# Lifecycle: Account Owner

## Purpose and Scope

This page lists the states of Account Owner and the changes between them. [auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62)

## States

### active

The Account Owner's state changes from disabled to active. The available records do not describe any other states or transitions for the Account Owner. [auth/recovery.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L80-L80)

### disabled

The Account Owner begins in the disabled state. The Account Owner state then changes from disabled to active. [auth/recovery.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L80-L80)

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
