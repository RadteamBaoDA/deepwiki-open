# Lifecycle: Account Owner

## Purpose and Scope

This page lists the states of Account Owner and the changes between them. [auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62)

## States

### active

- The Account Owner state active is entered when the owner's state changes from disabled to active. - The change from disabled to active is the only state transition available in the records for this review. - The records do not describe the conditions that trigger this change or any other Account Owner states. [auth/recovery.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L80-L80)

### disabled

**Disabled:** The Account Owner begins in the disabled state. **Active:** The Account Owner enters the active state after the change from disabled. **Transition:** The only recorded transition moves the Account Owner from disabled to active. **Scope:** The available records do not describe any other Account Owner states or transitions. [auth/recovery.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L80-L80)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> active
    disabled --> active : BR-GEN-65
```

## Traceability

| Transition | Code |
|---|---|
| BR-GEN-65 | `disabled -> active` [auth/recovery.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L80-L80) |
