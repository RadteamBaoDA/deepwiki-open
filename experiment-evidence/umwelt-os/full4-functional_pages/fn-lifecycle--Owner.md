# Lifecycle: Account owner

## Purpose and Scope

This page lists the states of Account owner and the changes between them. [auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62)

## States

- active (initial) [auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62)
- disabled [auth/deletion_routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L127-L127) [auth/recovery.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L80-L80)

## Changes of State

A later change moves the state from disabled to active. The records do not state what triggers the return from disabled to active, so that trigger cannot be confirmed from them. [auth/recovery.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L80-L80)

## Rules That Depend on the State

- BR-GEN-2997: Rejected when the owner is missing, the owner account is not active, the owner has no password set, or the owner has no default workspace [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-2998: Rejected with "Recovery requires the sanitized, fully erased bootstrap tombstone" when the owner is None, or the owner's account_state is not "disabled", or the owner's password_hash is not "", or the owner has an email, a default_workspace_id, an email_verified_at, or an email_verification_source, or the owner's created_at differs from the required datetime with tzinfo=UTC [auth/recovery.py:35-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L35-L45)
- BR-WOR-48: Rejected with "Account erasure scope is not authorized" when the account erasure operation or owner is missing, or the owner's account state is not disabled [auth/deletion_service.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L35-L36)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> active
    state "[any]" as ANY
    ANY --> disabled : Accept account deletion request
    disabled --> active : BR-GEN-4143
```

## Traceability

| Transition | Code |
|---|---|
| BR-WOR-105 | `any -> disabled` [auth/deletion_routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L127-L127) |
| BR-GEN-4143 | `disabled -> active` [auth/recovery.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L80-L80) |
