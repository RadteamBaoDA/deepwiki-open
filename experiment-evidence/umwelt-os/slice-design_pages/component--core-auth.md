# Core Auth

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [core/auth/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py)
- [core/auth/dependencies.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py)
- [core/auth/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py)
- [core/auth/deletion_cleanup.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py)
- [core/auth/deletion_service.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py)
- [core/auth/deletion_routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py)
- [core/auth/deletion_auxiliary.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py)
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
- [core/auth/schemas.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py)
- [core/auth/models.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py)
- [core/auth/recovery.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py)
- [core/auth/deletion_models.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py)
- [core/auth/deletion_schemas.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_schemas.py)
- [core/auth/google_schemas.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py)
- [core/auth/service.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/service.py)
- [core/auth/google.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google.py)
- [core/auth/erasure_contracts.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/erasure_contracts.py)
- [core/auth/__init__.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/__init__.py)
</details>

## Purpose and Scope

This page describes the Core Auth component in `core/auth`. It is the authentication, session, and account lifecycle layer of the repository. It covers login and password verification, session and CSRF/origin enforcement for API requests, and owner and bootstrap account handling.

Sources: [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277)

The main route module is `core/auth/routes.py`. It holds the login guard helpers `_allow_attempt`, `_login_precheck`, `_login_record`, `_login_keys`, and `_client_ip`, along with the audit helper `_audit`. Routes are split between `routes.py` and `deletion_routes.py`. Together they expose setup, login, session management, CSRF, password changes, reauthentication, Google sign-in linking, and account deletion. Account identifier normalization lives in `core/auth/public.py`.

Sources: [core/auth/routes.py:148-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L148-L173); [core/auth/routes.py:191-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L191-L205); [core/auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)

## Responsibilities

- Verifies passwords with Argon2 for owner sign-in. When the account is missing, it still runs one check against a dummy hash to reduce timing differences. (`hash_password`, `verify_password`, `verify_login_password`)

Sources: [core/auth/service.py:1-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/service.py#L1-L32)

- Authenticates session tokens, rejecting missing, expired, idle, or disabled sessions. It attaches a detached account identity to the request without granting data access. (`_account_session`)

Sources: [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146)

- Fails closed on incomplete or disabled accounts. It checks account state, password hash, default workspace ownership, and email verification consistency, and it gates non-bootstrap accounts behind the multi-workspace rollout flag. (`get_active_account`, `revalidate_account_session`)

Sources: [core/auth/public.py:57-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L57-L109)

Sources: [core/auth/public.py:129-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L129-L156)

- Enforces Origin and CSRF checks on sensitive requests, such as owner setup, and validates the reauthentication window before sensitive changes. (`create_owner`, `_require_recent_reauthentication`)

Sources: [core/auth/routes.py:242-283](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L242-L283)

Sources: [core/auth/routes.py:425-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L425-L430)

- Changes passwords by verifying the current password, rejecting reuse of the same password, storing the new hash, revoking all owner sessions, and issuing a fresh session. (`change_password`)

Sources: [core/auth/routes.py:651-695](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L651-L695)

- Handles password-confirmed account deletion. It issues a browser-bound receipt cookie so the client can poll progress, even after sessions are revoked. (`preview_account_deletion`, `accept_account_deletion`, `account_deletion_status`)

Sources: [core/auth/deletion_routes.py:58-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L81)

Sources: [core/auth/deletion_routes.py:84-133](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L133)

Sources: [core/auth/deletion_routes.py:136-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L156)

- Runs durable account erasure in stages. It finalizes removal of sessions and Google identities, keeps a tombstone for bootstrap account 1, and recovers pending operations. (`finalize_account_erasure`, `process_account_deletion`, `recover_account_deletions`)

Sources: [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57)

Sources: [core/auth/deletion_worker.py:60-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L60-L73)

Sources: [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202)

- Configures the Google OpenID Connect client with PKCE S256 and bounded timeouts, and resolves a linked Google identity to its owner for login. (`google_client`, `_google_login_branch`)

Sources: [core/auth/google.py:1-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google.py#L1-L25)

Sources: [core/auth/routes.py:886-922](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L886-L922)

## Key Files and Symbols

`core/auth/routes.py` is the main route module. It holds the login guard helpers `_allow_attempt`, `_login_precheck`, `_login_record`, `_login_keys`, and `_client_ip`, along with the audit helper `_audit`. It also defines `setup_status` and `get_auth_redis`.
Sources: [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277); [core/auth/routes.py:148-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L148-L173); [core/auth/routes.py:191-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L191-L205); [core/auth/routes.py:208-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L208-L231); [core/auth/routes.py:181-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L181-L188)

`core/auth/deletion_auxiliary.py` erases account-owned Redis caches, OAuth cleanup state, and in-process discovery hints in bounded pages. It runs after the PostgreSQL checkpoint phase. The main entry point is `erase_auxiliary_data`, and `_owned_cache_key` decides whether a cache key belongs to the account being erased.
Sources: [core/auth/deletion_auxiliary.py:1-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L1-L109); [core/auth/deletion_auxiliary.py:54-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L54-L109); [core/auth/deletion_auxiliary.py:19-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L19-L51)

`core/auth/models.py` defines the SQLAlchemy ORM models for owner accounts, persisted owner sessions, and Google identity links. Its constraints and indexes enforce normalized emails, valid account states, and workspace ownership.
Sources: [core/auth/models.py:1-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L1-L100)

`core/auth/recovery.py` contains `recover_bootstrap_account_in_uow`. It restores the sanitized bootstrap owner tombstone (account 1) on the host only. It stages a new password and default workspace in the caller's unit of work and refuses to proceed if the tombstone or cleanup checks fail.
Sources: [core/auth/recovery.py:1-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L1-L81); [core/auth/recovery.py:16-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L16-L81)

`core/auth/deletion_models.py` defines the SQLAlchemy model for account deletion operations. Each operation binds an opaque receipt to the original account and workspace scope until erasure finishes. After completion, only the status is kept.
Sources: [core/auth/deletion_models.py:1-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L1-L46)

`

## Interfaces and Dependencies

The core/auth component exposes HTTP endpoints for setup, login, session management, CSRF, password changes, reauthentication, Google sign-in linking, and account deletion. Routes are split between `routes.py` and `deletion_routes.py`.

| Method | Path | Handler | Source |
|---|---|---|---|
| GET | /api/v1/auth/setup-status | setup_status | [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) |
| POST | /api/v1/auth/setup | create_owner | [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) |
| GET | /api/v1/auth/csrf | csrf | [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) |
| POST | /api/v1/auth/login | login | [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) |
| POST | /api/v1/auth/reauthenticate | reauthenticate | [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) |
| POST | /api/v1/auth/password | change_password | [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651) |
| GET | /api/v1/auth/google/status | google_status | [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) |
| POST | /api/v1/auth/google/start | google_start | [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) |
| GET | /api/v1/auth/google/callback | google_callback | [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) |
| POST | /api/v1/auth/google/unlink | google_unlink | [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) |
| GET | /api/v1/auth/session | auth_session | [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) |
| POST | /api/v1/auth/logout | logout | [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) |
| GET | /api/v1/auth/sessions | list_sessions | [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) |
| POST | /api/v1/auth/sessions/revoke-others | revoke_other_sessions | [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) |
| DELETE | /api/v1/auth/sessions/{session_id} | revoke_session | [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) |
| GET | /api/v1/auth/account/deletion-preview | preview_account_de

## Data and State

The component persists its state in four tables: `owner`, `auth_session`, `google_identity`, and `account_deletion_operations`. `Owner` holds the password hash, the optional email with its verification fields, `account_state` (default `active`), and `default_workspace_id`. `AuthSession` stores hashed token and CSRF values, owner linkage, expiry, re-authentication time, and last-seen time. `GoogleIdentity` links an owner to an issuer and subject with an email. `AccountDeletionOperation` tracks a deletion request through `status` and `phase` (both default to `queued`), a dict `cursor`, `error_code`, retry timing, and completion and expiry timestamps. It stores a `receipt_hash` rather than the receipt itself.

Sources: [core/auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62)  [core/auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82)  [core/auth/models.py:85-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L85-L100)  [core/auth/deletion_models.py:14-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L14-L46)

Sessions are created in three paths: the password login and first-run flow through `session.add` in `routes.py`, the Google callback, and the bootstrap helper. Sessions are removed in four ways: logout deletes the single session, a password change deletes all of the owner's sessions with `delete(AuthSession)`, a session-management action deletes the other sessions for the owner, and another action deletes one session selected by token prefix. Reads of a session happen in a locked lookup, in a revalidation step, and in the list query that shows active sessions.

Sources: [core/auth/routes.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L414-L414)  [core/auth/routes.py:680-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L680-L688)  [core/auth/routes.py:1112-1120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1112-L1120)  [core/auth/routes.py:1196-1196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1196-L1196)  [core/auth/routes.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L677-L677)  [core/auth/routes.py:1244-1249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1244-L1249)  [core/auth/routes.py:1268-1273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1268-L1273)  [core/auth/routes.py:1214-1224](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1214-L1224)  [core/auth/public.py:141-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L141-L147)  [core/auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263)  [core/auth/public.py:328-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L328-L333)

Owner and identity records change through a small set of paths:

| Entity | Operation | Where it happens |
|---|---|---|
| Owner | create | bootstrap provisioning and invited-account provisioning |
| Owner | update | password change (commit) and recovery (flush) |
| Owner | read | login, active-account lookup, recovery, and erasure |
| GoogleIdentity | create | Google account link |
| GoogleIdentity | delete | final eras

## Error Handling

Account identifiers are checked before they reach the database. `normalize_account_email` trims and lowercases the value, then rejects it if it is longer than 320 characters, has no single `@`, contains whitespace, has an empty local or domain part, or has a local part longer than 64 characters. This is syntax normalization only and does not verify mailbox ownership. `account_id_for_email` runs the same normalization before its lookup.
Sources: [core/auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38) [core/auth/public.py:283-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L283-L287)

Login attempts are limited and locked. `_allow_attempt` throws when the per-address count is above 5, or when the action is not `login` and the global count is above 20. `_login_precheck` throws when a lock is still active, that is, when the remaining lock time is a positive integer.
Sources: [core/auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) [core/auth
