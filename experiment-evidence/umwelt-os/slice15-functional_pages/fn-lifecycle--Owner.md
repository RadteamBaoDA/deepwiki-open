# Lifecycle: Account Owner

## Purpose and Scope

This page lists the states of Account Owner and the changes between them. [auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62)

## States

- active (initial) [auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62)
- disabled [auth/deletion_routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L127-L127) [auth/recovery.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L80-L80)

## Changes of State

An Account Owner can move from any state to disabled through the Delete user account step. The records do not describe any other trigger for this change, so the conditions for it are not specified here. [auth/deletion_routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L127-L127) An Account Owner in the disabled state can move to active. [auth/recovery.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L80-L80) Taken together, the records show that deletion disables the owner and a later change can return the owner from disabled to active. [auth/deletion_routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L127-L127) [auth/recovery.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L80-L80) The records do not state what the active state leads to next, so the full set of transitions is not confirmed. [auth/recovery.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L80-L80)

## Rules That Depend on the State

- BR-ACC-16: Rejected with "Account erasure scope is not authorized" when the erasure operation cannot be found, the owner cannot be found, or the owner's account state is not disabled [auth/deletion_service.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L35-L36)
- BR-GEN-81: Rejected when the owner cannot be found, the account state is not active, the owner has no password hash, or no default workspace is set [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-82: Rejected with "Recovery requires the sanitized, fully erased bootstrap tombstone" when the owner is None, or the owner's account_state is not "disabled", or the owner's password_hash is not "", or the owner's email is not None, or the owner's default_workspace_id is not None, or the owner's email_verified_at is not None, or the owner's email_verification_source is not None, or the owner's created_at is not datetime(1970, 1, 1, tzinfo=UTC) [auth/recovery.py:35-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L35-L45)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> active
    state "[any]" as ANY
    ANY --> disabled : Delete user account
    disabled --> active : BR-GEN-103
```

## Traceability

| Transition | Code |
|---|---|
| BR-ACC-42 | `any -> disabled` [auth/deletion_routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L127-L127) |
| BR-GEN-103 | `disabled -> active` [auth/recovery.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L80-L80) |
