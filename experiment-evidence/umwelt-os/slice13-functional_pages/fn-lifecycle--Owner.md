# Lifecycle: Account owner

## Purpose and Scope

This page lists the states of Account owner and the changes between them. [auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62)

## States

- active (initial) [auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62)
- disabled [auth/deletion_routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L127-L127) [auth/recovery.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L80-L80)

## Changes of State

An account owner's state changes from any state to disabled when the account deletion request is accepted. [auth/deletion_routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L127-L127) The account owner's state changes from disabled to active. The records do not state what triggers this return to active. [auth/recovery.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L80-L80)

## Rules That Depend on the State

- BR-ACC-16: Rejected with "Account erasure scope is not authorized" when no account deletion operation exists, the owner account is missing, or the owner account state is not "disabled" [auth/deletion_service.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L35-L36)
- BR-GEN-81: Rejected when the owner is missing, the account state is not "active", no password is set, or no default workspace is assigned [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-82: Rejected with "Recovery requires the sanitized, fully erased bootstrap tombstone" when owner is None or owner.account_state != "disabled" or owner.password_hash != "" or owner.email is not None or owner.default_workspace_id is not None or owner.email_verified_at is not None or owner.email_verification_source is not None or owner.created_at != datetime(1970, 1, 1, tzinfo=UTC) [auth/recovery.py:35-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L35-L45)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> active
    state "[any]" as ANY
    ANY --> disabled : Accept account deletion request
    disabled --> active : BR-GEN-103
```

## Traceability

| Transition | Code |
|---|---|
| BR-ACC-42 | `any -> disabled` [auth/deletion_routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L127-L127) |
| BR-GEN-103 | `disabled -> active` [auth/recovery.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L80-L80) |
