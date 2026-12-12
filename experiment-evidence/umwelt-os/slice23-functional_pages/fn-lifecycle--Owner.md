# Lifecycle: Account Owner

## Purpose and Scope

This page lists the states of Account Owner and the changes between them. [auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62)

## States

- active (initial) [auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62)
- disabled [auth/deletion_routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L127-L127) [auth/recovery.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L80-L80)

## Changes of State

The state is set to disabled in: Delete owner account. [auth/deletion_routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L127-L127) The state changes from disabled to active. [auth/recovery.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L80-L80)

## Rules That Depend on the State

- BR-ACC-07: Rejected with "Account erasure scope is not authorized" when the account erasure operation is missing, the owner record is missing, or the owner account is not in the disabled state [auth/deletion_service.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L35-L36)
- BR-GEN-64: Rejected when the owner record is missing, the owner account is not active, the owner has no password hash, or the owner has no default workspace [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-65: Rejected with "Recovery requires the sanitized, fully erased bootstrap tombstone" when the owner record is missing or the owner's account state is not disabled, the owner's password hash is not empty, the owner has an email, a default workspace, email_verified_at or email_verification_source set, or the owner's created_at differs from the fixed bootstrap tombstone timestamp in UTC [auth/recovery.py:35-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L35-L45)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> active
    disabled --> active : BR-GEN-78
```

## Traceability

| Transition | Code |
|---|---|
| BR-ACC-25 | `-> disabled` [auth/deletion_routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L127-L127) |
| BR-GEN-78 | `disabled -> active` [auth/recovery.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L80-L80) |
