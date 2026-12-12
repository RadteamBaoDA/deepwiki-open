# Core Authentication Layer

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [core/auth/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py)
- [core/auth/dependencies.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py)
- [core/auth/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py)
- [core/auth/deletion_cleanup.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py)
- [core/auth/deletion_service.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py)
- [core/auth/deletion_routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py)
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
- [core/auth/deletion_auxiliary.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py)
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

The Core Authentication Layer lives in `core/auth`, the core platform layer of the repository. It handles owner bootstrap, password and Google OAuth login, session and CSRF handling, account admission, and resumable account deletion for the wider platform.
Sources: [core/auth/routes.py:242-283](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L242-L283); [core/auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)

Within the architecture, this layer sits beneath the backend feature modules (`modules/goals`, `modules/tasks`) and the web app modules (`apps/web/modules/*`). Its HTTP interface is exposed under `/api/v1/auth`, and it covers setup, login, sessions, CSRF, password, Google linking, and account deletion.
Sources: [core/auth/routes.py:242-283](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L242-L283)

Account deletion runs as a resumable process. `erase_auxiliary_data` in `core/auth/deletion_auxiliary.py` removes account-owned Redis caches, OAuth cleanup state, and in-process discovery hints in bounded pages, after a PostgreSQL checkpoint phase.
Sources: [core/auth/deletion_auxiliary.py:1-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L1-L109)

## Responsibilities

- Bootstraps the first owner account and reports setup state through `setup_status` and `create_owner`.
  Sources: [core/auth/routes.py:242-283](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L242-L283)

- Handles password login through `login`, with per-address attempt throttling (`_allow_attempt`) and per-account backoff stored in Redis (`_login_keys`).
  Sources: [core/auth/routes.py:294-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L332)

- Runs the Google OAuth flow: login start, callback, account linking, and unlinking of linked Google identities (`google_start`, `google_status`, `google_unlink`).
  Sources: [core/auth/routes.py:335-417](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L335-L417); [core/auth/routes.py:1031-1031](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1031); [core/auth/routes.py:1134-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1134-L1134)

- Issues, inspects, and ends sessions, including logout, and manages CSRF tokens through `_issue_auth_session`, `_new_csrf`, `auth_session`, and `logout`.
  Sources: [core/auth/routes.py:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L800-L800); [core/auth/routes.py:92-92](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L92-L92); [core/auth/routes.py:1154-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1154-L1154); [core/auth/routes.py:1187-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1187-L1187)

- Requires a successful password check within the last five minutes before sensitive account changes (`_require_recent_reauthentication`).
  Sources: [core/auth/routes.py:425-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L425-L430)

- Authenticates live tokens and confirms the account is active for other modules (`_account_session`, `get_active_account`).
  Sources: [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146); [core/auth/public.py:57-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L57-L109)

- Handles password-confirmed account deletion, preview, and status polling through a browser-bound receipt cookie (`accept_account_deletion`, `preview_account_deletion`, `account_deletion_status`).
  Sources: [core/auth/deletion_routes.py:1-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L1-L156); [core/auth/deletion_routes.py:84-133](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L133)

- Recovers deletions durably: it advances one stage per run under an advisory lock, then finalizes erasure (`process_account_deletion`, `finalize_account_erasure`, `recover_account_deletions`).
  Sources: [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57); [core/auth/deletion_worker.py:60-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L60-L73); [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202)

- Hashes and verifies passwords with Argon2. A dummy hash is used for missing accounts so response timing does not reveal whether an account exists (`hash_password`, `verify_login_password`).
  Sources: [core/auth/service.py:1-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/service.py#L1-L32)

## Key Files and Symbols

`core/auth/deletion_auxiliary.py` erases account-owned Redis caches, OAuth cleanup state, and in-process discovery hints in bounded pages, after a PostgreSQL checkpoint phase. It returns a continuation cursor that holds only numeric SCAN progress and a checkpoint marker. The key symbols are `erase_auxiliary_data` and `_owned_cache_key`.
Sources: [core/auth/deletion_auxiliary.py:1-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L1-L109); [core/auth/deletion_auxiliary.py:54-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L54-L109); [core/auth/deletion_auxiliary.py:19-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L19-L51)

`core/auth/deletion_worker.py` holds `recover_account_deletions`, which scans at startup and every thirty seconds. It recovers lost enqueues and purges expired receipts. At most four stages run per sweep. Failed operations keep their status and original authority, and only terminal records expire, after seven days.
Sources: [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202)

`core/auth/deletion_cleanup.py` holds `_table_owner`, which resolves the registered module contract that owns a table without importing that module's private models. If no owner is registered for a table, it raises `ValueError` with the message "Account-erasure table has no owner".
Sources: [core/auth/deletion_cleanup.py:63-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L63-L68)

`core/auth/recovery.py` holds `recover_bootstrap_account_in_uow`, a host-only recovery path for the sanitized bootstrap owner tombstone (account 1). It stages a new password and a default workspace in the caller's unit of work. It refuses to proceed if the tombstone or cleanup checks fail.
Sources: [core/auth/recovery.py:1-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L1-L81); [core/auth/recovery.py:16-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L16-L81)

`core/auth/public.py` holds `authenticated_session_ref`, which detaches the actor and session locator that `require_account` established for the current request. The returned reference carries no bearer token and proves no later validity. Protected publications pass it to `lock_access_fence` before taking workspace or resource locks. If authentication is missing or mismatched, it raises HTTP 401 with "Authentication required".
Sources: [core/auth/public.py:183-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L183-L204)

`core/auth/models.py` defines the SQLAlchemy ORM models for owner accounts, persisted owner sessions, and Google identity links. Its constraints and indexes enforce normalized emails, valid account states, and workspace ownership. No individual key symbols are listed for this file.
Sources: [core/auth/models.py:1-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L1-L100)

`core/auth/deletion_models.py` defines the SQLAlchemy model for account deletion operations. Each operation binds an opaque receipt to the original account and workspace scope until erasure completes. After completion, only the status is retained.
Sources: [core/auth/deletion_models.py:1-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L1-L46)

`core/auth/google_schemas.py` defines the Pydantic request and response schemas for Google OAuth start, status, and password reauthentication. The field constraints on the request models act as API-layer validation.
Sources: [core/auth/google_schemas.py:1-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L1-L27)

`core/auth/__init__.py` is the package initializer and defines no key symbols.
Sources: [core/auth/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/__init__.py#L1-L1)

## Interfaces and Dependencies

The component exposes its HTTP interface under `/api/v1/auth`. The routes cover setup, login, sessions, CSRF, password, Google linking, and account deletion.

| Method | Path | Handler |
|---|---|---|
| GET | /api/v1/auth/sessions/{session_id} | `revoke_session` (DELETE) |
| GET | /api/v1/auth/account/deletion-preview | `preview_account_deletion` |
| GET | /api/v1/auth/account/deletion-status | `account_deletion_status` |
| GET | /api/v1/auth/csrf | `csrf` |
| GET | /api/v1/auth/google/callback | `google_callback` |
| GET | /api/v1/auth/google/status | `google_status` |
| GET | /api/v1/auth/session | `auth_session` |
| GET | /api/v1/auth/sessions | `list_sessions` |
| GET | /api/v1/auth/setup-status | `setup_status` |
| POST | /api/v1/auth/account/deletion | `accept_account_deletion` |
| POST | /api/v1/auth/google/start | `google_start` |
| POST | /api/v1/auth/google/unlink | `google_unlink` |
| POST | /api/v1/auth/login | `login` |
| POST | /api/v1/auth/logout | `logout` |
| POST | /api/v1/auth/password | `change_password` |
| POST | /api/v1/auth/reauthenticate | `reauthenticate` |
| POST | /api/v1/auth/sessions/revoke-others | `revoke_other_sessions` |
| POST | /api/v1/auth/setup | `create_owner` |

Note: the DELETE row for `revoke_session` is listed in the table above with its method corrected to DELETE. The path is `/api/v1/auth/sessions/{session_id}`.

Sources: [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257), [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59), [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137), [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287), [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032), [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618), [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154), [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209), [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235), [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85), [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699), [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134), [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295), [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187), [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651), [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631), [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238), [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242)

The module `core/auth/dependencies.py` provides the FastAPI dependencies that other feature modules use to authenticate requests. `require_account` and `require_owner` resolve the session. `require_account_write` and `require_owner_write` add origin and CSRF checks for write requests. `require_account_write` carries no instance privilege. Each dependency returns an `AuthSession` or raises an `HTTPException` with status 401 or 403.

Sources: [core/auth/dependencies.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L157-L157), [core/auth/dependencies.py:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L149-L149), [core/auth/dependencies.py:189-189](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L189-L189), [core/auth/dependencies.py:165-186](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L165-L186), [core/auth/dependencies.py:199-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L199-L218)

Internal helpers in the same file are used by these dependencies. `derive_key` derives per-purpose keys from the configured secret. `_csrf_signature` signs the CSRF token and expiry, and it fails closed with status 503 when no signing secret is configured. `_valid_csrf` checks the cookie shape, the expiry window, and the submitted token with a constant-time comparison. `_origin_allowed` checks the request origin against settings. `_hash` hashes tokens. `is_instance_operator` identifies bootstrap-operator sessions.

Sources: [core/auth/dependencies.py:25-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L25-L25), [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60), [core/auth/dependencies.py:63-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L63-L77), [core/auth/dependencies.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L49-L49), [core/auth/dependencies.py:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L44-L44), [core/auth/dependencies.py:88-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L88-L88)

The legacy resolver `_current_session` accepts only complete active bootstrap sessions. It rejects non-bootstrap identities even when the rollout flag is enabled. Account-scoped endpoints must use `require_account` instead.

Sources: [core/auth/dependencies.py:93-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L93-L106)

## Data and State

The component persists its state in four tables: `owner` (`Owner`), `auth_session` (`AuthSession`), `google_identity` (`GoogleIdentity`), and `account_deletion_operations` (`AccountDeletionOperation`). `Owner` stores the password hash, `account_state` (default `active`), `default_workspace_id`, and email verification fields. `AuthSession` stores hashed token and CSRF values, along with `reauthenticated_at`, `expires_at`, and `last_seen_at`. `GoogleIdentity` links an owner to an `issuer` and `subject` with an email. `AccountDeletionOperation` holds a `receipt_hash`, a `status` and `phase` (both default `queued`), a `cursor` dictionary, `error_code`, and `next_attempt_at`.

Sources: [core/auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62) [core/auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82) [core/auth/models.py:85-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L85-L100) [core/auth/deletion_models.py:14-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L14-L46)

Bootstrap creates the first owner as `Owner` with id 1 and flushes it. It then provisions the default workspace and sets `default_workspace_id` last. The helper commits nothing, so the caller owns the unit of work and can roll back on a competing setup. `recover_bootstrap_account_in_uow` reads the owner with `session.get` and updates it after flushing.

Sources: [core/auth/public.py:41-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L41-L54) [core/auth/public.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L50-L51) [core/auth/recovery.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L34-L34) [core/auth/recovery.py:77-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L77-L81)

Login and session state change in several places. `_login_verify` adds a new `AuthSession` and reads the `Owner`. `_account_session` refreshes `last_seen_at` only when the stored value is older than `_LAST_SEEN_TOUCH_SECONDS`, which limits writes. The `auth_session` path updates `csrf_hash`. `logout` deletes the current session, and `revoke_other_sessions` and `revoke_session` delete sessions in bulk or by id. `change_password` updates `password_hash`, deletes existing sessions, and creates a fresh one. `reauthenticate` sets `reauthenticated_at`.

Sources: [core/auth/routes.py:355-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L355-L366) [core/auth/routes.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L414-L414) [core/auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132) [core/auth/routes.py:1160-1196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1160-L1196) [core/auth/routes.py:1244-1273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1244-L1273) [core/auth/routes.py:646-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L646-L688)

Google linking changes `GoogleIdentity` and related owner fields. `_google_link_branch` creates an identity only when none exists, updates its email, and sets `email_verified_at` when the emails match. `google_unlink` deletes the identity. Login lookups read `GoogleIdentity` through `_google_login_branch`.

Sources: [core/auth/routes.py:899-904](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L899-L904) [core/auth/routes.py:945-950](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L945-L950) [core/auth/routes.py:981-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L981-L991) [core/auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148)

Account deletion is persisted as a resumable operation. The table below summarizes the main effects.

| Operation | Entity | Effect | Sources |
|---|---|---|---|
| `accept_account_deletion` | `AccountDeletionOperation` | create | [core/auth/deletion_routes.py:126-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L126) |
| `accept_account_deletion` | `AuthSession` | delete all sessions | [core/auth/deletion_routes.py:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L128-L128) |
| `accept_account_deletion` | `Owner` | set `account_state` to `disabled` | [core/auth/deletion_routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L127-L127) |
| `process_account_deletion` | `AccountDeletionOperation` | update and commit progress | [core/auth/deletion_worker.py:123-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L123-L152) |
| `recover_account_deletions` | `AccountDeletionOperation` | read, then delete | [core/auth/deletion_worker.py:182-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L182-L195) |
| `finalize_account_erasure` | `AuthSession`, `GoogleIdentity` | delete | [core/auth/deletion_worker.py:40-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L40-L41) |
| `finalize_account_erasure` | `Owner` | clear `default_workspace_id`, then delete | [core/auth/deletion_worker.py:37-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L37-L49) |

Sources: [core/auth/deletion_routes.py:126-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L128) [core/auth/deletion_worker.py:37-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L37-L49) [core/auth/deletion_worker.py:123-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L123-L195)

Erasure progresses through named stages. Its checkpoint is stored in the operation's `cursor` dictionary. The database stage erases up to 16 inventory tables per call, using one session and one commit per table. It stores the index of the next table as the checkpoint and rejects invalid checkpoints.

Sources: [core/auth/deletion_cleanup.py:115-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L115-L151)

Rate-limit and backoff state lives in Redis rather than the database. `_allow_attempt` increments per-address and global minute counters with a 120-second expiry. `_login_precheck` reads the TTL of the account or IP lock key.

Sources: [core/auth/routes.py:148-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L148-L173) [core/auth/routes.py:191-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L191-L205)

## Error Handling

Input validation for account identifiers happens in `normalize_account_email`. It strips and lowercases the value, then raises `ValueError("Invalid email identifier")` when the value exceeds 320 characters, does not contain exactly one `@`, or contains whitespace. It also rejects an empty or oversized local part (over 64 characters) and an empty domain. The function performs syntax normalization only and never verifies mailbox ownership.
Sources: [core/auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)

Login attempts are throttled by `_allow_attempt`. It raises when the per-address count is above 5, or when the action is not `login` and the global count is above 20. Before a login proceeds, `_login_precheck` raises when a lockout value `remaining` is an integer greater than zero.
Sources: [core/auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173), [core/auth/routes.py:200-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L200-L205)

CSRF checks are split across two guards in `core/auth/dependencies.py`. `_csrf_signature` raises when the signing secret is missing.
Sources: [core/auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58), [core/auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66), [core/auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74)

Session checks reject requests that lack a valid signed-in state. `_current_session` raises when the session row is not an instance operator. `_account_session` raises when the account is `None`, and also when the session has been idle longer than `idle_hours`.
Sources: [core/auth/dependencies.py:104-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L104-L105), [core/auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140), [core/auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130)

The Google OAuth state is consumed by `_consume_google_state`. It raises HTTP 503 when Redis raises a `RedisError` or the 2-second bound times out, so a lost state is never mistaken for a replay. A state that is absent, longer than 256 characters, or malformed returns `None` without an error, and the caller treats it as missing.
Sources: [core/auth/routes.py:996-1015](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L996-L1015)

`_google_link_branch` guards the link operation under account and session locks. It rolls back and returns `None` when the owner id is not an integer, when the Google subject is already linked to a different owner, when the session hash does not match the transaction, when no active account exists, or when the subject or owner identity conflicts with an existing link. `_require_recent_reauthentication` may raise `HTTPException` as well, which the caller handles through rollback.
Sources: [core/auth/routes.py:925-993](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L925-L993)

Account deletion has guards at both the request and the worker level. `accept_account_deletion` raises when the deletion token is `None`, when the supplied current password does not verify against the owner's password hash, when an existing deletion request is present, or when blockers are reported. `process_account_deletion` raises when the operation is missing or its phase, cursor, or status no longer matches the expected running state. It also raises when the account or workspace id is missing, and when the database backend PID does not match the expected `backend_pid`.
Sources: [core/auth/deletion_routes.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L100-L101), [core/auth/deletion_routes.py:104-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L104-L110), [core/auth/deletion_routes.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L112-L113), [core/auth/deletion_routes.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L115-L116), [core/auth/deletion_worker.py:113-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L113-L119), [core/auth/deletion_worker.py:87-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L87-L90), [core/auth/deletion_worker.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L102-L103)
