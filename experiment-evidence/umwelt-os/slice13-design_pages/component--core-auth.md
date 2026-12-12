# Core Auth Package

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

This page documents the core auth package in `core/auth`. The package handles owner bootstrap, password and Google OpenID Connect sign-in, reauthentication, session and CSRF handling, account identity linking, and resumable account erasure. It serves the owner-scoped workspace for goals and tasks, so the rest of the system depends on it for identity and session checks.

Sources: [core/auth/routes.py:242-283](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L242-L283) [core/auth/routes.py:294-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L332) [core/auth/google.py:11-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google.py#L11-L25) [core/auth/deletion_worker.py:60-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L60-L163)

Within the repository, the package is a core layer that feature modules build on. Its HTTP routes sit under `/api/v1/auth/...`, and its session and account helpers are used by request handling. Deletion is split across `deletion_routes.py`, `deletion_service.py`, `deletion_worker.py`, `deletion_cleanup.py`, and `deletion_auxiliary.py`.

Sources: [core/auth/routes.py:242-283](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L242-L283) [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146) [core/auth/deletion_routes.py:36-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L36-L39) [core/auth/deletion_auxiliary.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py)

## Responsibilities

- Bootstraps the owner account and handles password sign-in, using `create_owner` and `login`, with per-address attempt throttling and per-account login backoff. Sources: [core/auth/routes.py:242-283](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L242-L283) [core/auth/routes.py:294-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L332)
- Verifies passwords with Argon2 through `verify_password` and `verify_login_password`, running a dummy hash check for missing accounts to reduce timing differences. Sources: [core/auth/service.py:16-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/service.py#L16-L32)
- Runs Google OpenID Connect sign-in and account linking, validating the userinfo payload with `_google_userinfo_valid` before completing sign-in. Sources: [core/auth/google.py:11-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google.py#L11-L25) [core/auth/routes.py:335-417](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L335-L417) [core/auth/routes.py:1018-1028](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1018-L1028)
- Enforces reauthentication, requiring a successful password check within five minutes via `_require_recent_reauthentication`, and performs password changes. Sources: [core/auth/routes.py:425-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L425-L430) [core/auth/routes.py:651-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L651-L651)
- Manages session lifecycle and CSRF handling, locking the owner and session rows in order through `_lock_owner_session`, and authenticating requests through `_account_session`. Sources: [core/auth/routes.py:496-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L496-L542) [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146)
- Accepts password-confirmed account deletion and issues a browser-bound status receipt that is read through `receipt_token` and checked with `receipt_operation`. Sources: [core/auth/deletion_routes.py:36-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L36-L39) [core/auth/deletion_routes.py:84-133](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L133) [core/auth/deletion_service.py:42-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L42-L49)
- Authorizes each erasure write with `authorize_account_erasure`, which requires a disabled owner and a matching durable operation scope. Sources: [core/auth/deletion_service.py:15-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L15-L39)
- Resumes account erasure durably: `process_account_deletion` advances one stage under an advisory lock, `erase_account_data` runs the phases, and `finalize_account_erasure` removes sessions, Google identities, and the owner record (or leaves a bootstrap tombstone for account 1). Sources: [core/auth/deletion_worker.py:60-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L60-L163) [core/auth/deletion_cleanup.py:181-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L181-L240) [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57)

## Key Files and Symbols

`core/auth/deletion_auxiliary.py` handles auxiliary cleanup during account erasure. It erases account-owned Redis caches, OAuth cleanup state, and in-process discovery hints in bounded pages, after a PostgreSQL checkpoint phase. The main entry point is `erase_auxiliary_data`, and `_owned_cache_key` decides whether a cache key belongs to the account being erased. The continuation cursor it returns holds only numeric SCAN progress and a checkpoint marker.

Sources: [core/auth/deletion_auxiliary.py:1-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L1-L109); [core/auth/deletion_auxiliary.py:54-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L54-L109); [core/auth/deletion_auxiliary.py:19-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L19-L51); [core/auth/deletion_auxiliary.py:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L19-L19)

`core/auth/models.py` defines the SQLAlchemy ORM models for owner accounts, persisted owner sessions, and Google identity links. Its constraints and indexes enforce normalized emails, valid account states, and workspace ownership.

Sources: [core/auth/models.py:1-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L1-L100)

`core/auth/recovery.py` provides host-only recovery of the sanitized bootstrap owner tombstone (account 1). The key symbol is `recover_bootstrap_account_in_uow`, which stages a new password and a default workspace in the caller's unit of work. It refuses to proceed if the tombstone or cleanup checks fail.

Sources: [core/auth/recovery.py:1-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L1-L81); [core/auth/recovery.py:16-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L16-L81)

`core/auth/deletion_models.py` defines the SQLAlchemy model for account deletion operations. Each operation binds an opaque receipt to the original account and workspace scope until erasure finishes. After completion, only the status is retained.

Sources: [core/auth/deletion_models.py:1-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L1-L46)

`core/auth/google_schemas.py` defines the Pydantic request and response schemas for Google OAuth start, status, and password reauthentication. Field constraints on the request models act as validation at the API layer.

Sources: [core/auth/google_schemas.py:1-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L1-L27)

`core/auth/deletion_cleanup.py` maps each erasure table to its owner. The `_table_owner` function resolves a table through the registered module contracts without importing their private models. If no owner is registered for a table, it raises `ValueError`.

Sources: [core/auth/deletion_cleanup.py:63-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L63-L68)

`core/auth/deletion_worker.py` contains `recover_account_deletions`, the sweep that recovers lost enqueues and purges expired receipts. It runs at startup and every thirty seconds, processes at most four stages per sweep, and leaves failed operations with their status and original authority intact. Only terminal records expire, after seven days.

Sources: [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202)

`core/auth/public.py` contains `authenticated_session_ref`, which returns the exact actor and session locator set by `require_account` for the current request. It carries no bearer token and does not prove that the session is still valid later. Protected publications pass this reference to `lock_access_fence(auth_sessions=(ref,))` before taking workspace or resource locks. If authentication is missing or mismatched, it raises a 401 `HTTPException`.

Sources: [core/auth/public.py:183-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L183-L204)

`core/auth/__init__.py` is a one-line package marker with no exported symbols.

Sources: [core/auth/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/__init__.py#L1-L1)

## Interfaces and Dependencies

The core auth package exposes 18 HTTP endpoints. The auth router serves `/api/v1/auth/...` and covers setup, login, CSRF, sessions, Google OAuth, password, and account deletion. The table lists each route with its handler.

| Method | Path | Handler |
|---|---|---|
| GET | `/api/v1/auth/setup-status` | `setup_status` |
| POST | `/api/v1/auth/setup` | `create_owner` |
| GET | `/api/v1/auth/csrf` | `csrf` |
| POST | `/api/v1/auth/login` | `login` |
| GET | `/api/v1/auth/google/status` | `google_status` |
| POST | `/api/v1/auth/reauthenticate` | `reauthenticate` |
| POST | `/api/v1/auth/password` | `change_password` |
| POST | `/api/v1/auth/google/start` | `google_start` |
| GET | `/api/v1/auth/google/callback` | `google_callback` |
| POST | `/api/v1/auth/google/unlink` | `google_unlink` |
| GET | `/api/v1/auth/session` | `auth_session` |
| POST | `/api/v1/auth/logout` | `logout` |
| GET | `/api/v1/auth/sessions` | `list_sessions` |
| POST | `/api/v1/auth/sessions/revoke-others` | `revoke_other_sessions` |
| DELETE | `/api/v1/auth/sessions/{session_id}` | `revoke_session` |
| GET | `/api/v1/auth/account/deletion-preview` | `preview_account_deletion` |
| POST | `/api/v1/auth/account/deletion` | `accept_account_deletion` |
| GET | `/api/v1/auth/account/deletion-status` | `account_deletion_status` |

Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235), [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242), [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287), [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295), [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618), [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631), [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651), [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699), [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032), [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134), [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154), [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187), [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209), [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238), [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257), [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59), [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85), [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)

The dependencies module in `core/auth/dependencies.py` is the shared entry point for other feature modules. It provides the FastAPI dependencies `require_owner`, `require_account`, `require_owner_write`, and `require_account_write`, along with the `is_instance_operator` check. Each dependency returns the authenticated `AuthSession` or raises an `HTTPException` with status 401 or 403. Write dependencies also apply origin and CSRF checks.

Sources: [core/auth/dependencies.py:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L149-L149), [core/auth/dependencies.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L157-L157), [core/auth/dependencies.py:165-186](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L165-L186), [core/auth/dependencies.py:189-189](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L189-L189), [core/auth/dependencies.py:88-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L88-L88)

Write requests pass through a fixed chain of checks. `require_owner_write` delegates to `_authorize_owner_write`, which checks the origin, resolves the owner session, and then validates the CSRF proof. That proof is verified by `_valid_csrf`, which in turn calls `_csrf_signature`.

```mermaid
graph TD
    A[require_owner_write] --> B[_authorize_owner_write]
    B --> C[_origin_allowed]
    B --> D[require_owner]
    B --> E[_valid_csrf]
    E --> F[_csrf_signature]
    F --> G[derive_key]
```

The CSRF signing key comes from the configured settings value `csrf_signing_secret`. `_csrf_signature` derives an HMAC key with `derive_key` and the purpose `"csrf-hmac"`. If the secret is not configured, the call fails closed with a 503 response. Callers send the token in the `X-CSRF-Token` header, and the signed cookie is read from the request.

Sources: [core/auth/dependencies.py:189-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L189-L218), [core/auth/dependencies.py:63-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L63-L77), [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60), [core/auth/dependencies.py:25-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L25-L25), [core/auth/dependencies.py:165-186](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L165-L186)

`_current_session` is a legacy resolver for auth paths that have not been converted yet. It accepts only complete, active bootstrap sessions. Non-bootstrap identities are rejected with a 401 "Authentication required" response, even when the rollout flag is enabled. Account-scoped endpoints must use `require_account` instead.

Sources: [core/auth/dependencies.py:93-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L93-L106)

## Data and State

The core auth component keeps its persistent state in four entities: `Owner`, `AuthSession`, `GoogleIdentity`, and `AccountDeletionOperation`. Most changes go through SQLAlchemy sessions that the caller owns. Public helpers in `core/auth/public.py` flush or read within a caller-supplied unit of work, and routes and workers commit.

Sources: [core/auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62) [core/auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82) [core/auth/models.py:85-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L85-L100) [core/auth/deletion_models.py:14-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L14-L46)

The `Owner` table (`owner`) holds the account row, including `password_hash`, `email`, `account_state` (default `active`), `default_workspace_id`, and `email_verified_at`. `AuthSession` (`auth_session`) stores hashed tokens (`token_hash`, `csrf_hash`), `owner_id`, `expires_at`, `reauthenticated_at`, and `last_seen_at`. `GoogleIdentity` (`google_identity`) links an owner to an external `issuer` and `subject`, with an `email`. `AccountDeletionOperation` (`account_deletion_operations`) tracks a resumable erasure with `receipt_hash`, `status` and `phase` (both default `queued`), a `cursor` dictionary, `error_code`, and `next_attempt_at`.

Sources: [core/auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62) [core/auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82) [core/auth/models.py:85-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L85-L100) [core/auth/deletion_models.py:14-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L14-L46)

Bootstrap creates the first owner. `provision_bootstrap_account_in_uow` adds `Owner` with id 1 and an active state, flushes it, then provisions the default workspace and sets `default_workspace_id`. It commits nothing, so the caller can roll back the whole unit. `provision_invited_account_in_uow` follows the same pattern for invited owners and also creates a `GoogleIdentity`.

Sources: [core/auth/public.py:41-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L41-L54) [core/auth/public.py:352-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L352-L405)

The table below summarises the main write paths. Reads used only for lookups or locking are omitted.

| Symbol | Entity | Change |
|---|---|---|
| `_login_verify` | `AuthSession` | Creates a session row on successful sign-in |
| `reauthenticate` | `AuthSession` | Sets `reauthenticated_at` to the current UTC time |
| `_account_session` | `AuthSession` | Updates `last_seen_at`, only when the previous touch is older than the touch interval |
| `auth_session` | `AuthSession` | Updates `csrf_hash` |
| `logout` | `AuthSession` | Deletes the session row |
| `change_password` | `Owner`, `AuthSession` | Replaces `password_hash`, deletes existing sessions, and creates a new session |
| `_google_link_branch` | `GoogleIdentity`, `Owner` | Creates or updates the identity, and sets `email_verified_at` when the emails match |
| `google_unlink` | `GoogleIdentity` | Deletes the identity row |
| `revoke_session`, `revoke_other_sessions` | `AuthSession` | Deletes selected session rows |
| `accept_account_deletion` | `AccountDeletionOperation`, `Owner`, `AuthSession` | Creates the operation, sets `account_state` to `disabled`, and deletes the owner's sessions |

Sources: [core/auth/routes.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L414-L414) [core/auth/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L646-L646) [core/auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132) [core/auth/routes.py:1180-1180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1180-L1180) [core/auth/routes.py:1196-1196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1196-L1196) [core/auth/routes.py:676-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L676-L688) [core/auth/routes.py:981-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L981-L991) [core/auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148) [core/auth/routes.py:1244-1273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1244-L1273) [core/auth/deletion_routes.py:126-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L128)

Account deletion is the most stateful flow. Accepting a deletion creates an operation row and disables the owner. Each worker tick advances that operation and commits its progress. The database stage stores a checkpoint in `cursor["table"]`, which indexes the erasure inventory, and it erases up to 16 tables per call. Finalization removes the auth data and the owner row, and recovery later deletes operation rows.

Sources: [core/auth/deletion_routes.py:126-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L128) [core/auth/deletion_worker.py:123-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L123-L152) [core/auth/deletion_cleanup.py:115-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L115-L151) [core/auth/deletion_worker.py:37-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L37-L49) [core/auth/deletion_worker.py:182-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L182-L195)

```mermaid
graph TD
    A[accept_account_deletion: create operation, disable owner, delete sessions] --> B[process_account_deletion: advance phase and cursor, commit]
    B --> C{Database stage: table rows remain?}
    C -- yes --> B
    C -- no --> D[finalize_account_erasure: delete auth rows, GoogleIdentity, Owner]
    D --> E[recover_account_deletions: delete operation rows]
```

Sources: [core/auth/deletion_routes.py:126-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L128) [core/auth/deletion_worker.py:123-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L123-L152) [core/auth/deletion_cleanup.py:115-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L115-L151) [core/auth/deletion_worker.py:37-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L37-L49) [core/auth/deletion_worker.py:182-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L182-L195)

Recovery of the bootstrap owner is a separate path. `recover_bootstrap_account_in_uow` reads `Owner` and updates it in place with a flush, so it does not create a new account row.

Sources: [core/auth/recovery.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L34-L34) [core/auth/recovery.py:77-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L77-L81)

## Error Handling

Rate limiting on login attempts is enforced by `_allow_attempt`. It raises when the per-address count exceeds 5, or when the action is not `login` and the global count exceeds 20. `_login_precheck` raises when a positive remaining wait is reported.

Sources: [core/auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) [core/auth/routes.py:200-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L200-L205)

CSRF validation in `_valid_csrf` returns early, without raising, when the cookie or submitted token is missing, or when `expires_at` is in the past or further ahead than `CSRF_MAX_AGE_SECONDS`. `_csrf_signature` raises when no secret is configured.

Sources: [core/auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66) [core/auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74) [core/auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)

Session checks raise on invalid state. `_current_session` raises when the row is not an instance operator. `_account_session` raises when the account is missing, or when the session has been idle for longer than `idle_hours`.

Sources: [core/auth/dependencies.py:104-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L104-L105) [core/auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140) [core/auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130)

Account deletion is guarded in `accept_account_deletion`. It raises when there are blockers, when the deletion token is `None`, when the supplied current password does not verify against the owner's password hash, or when a deletion request already exists.

Sources: [core/auth/deletion_routes.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L112-L113) [core/auth/deletion_routes.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L100-L101) [core/auth/deletion_routes.py:104-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L104-L110) [core/auth/deletion_routes.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L115-L116)

The deletion worker in `process_account_deletion` raises when the operation is missing, or when its phase, cursor, or status (expected `"running"`) does not match the caller's expectations. It also raises when the account or workspace ID is missing, or when the database backend PID does not match the expected connection.

Sources: [core/auth/deletion_worker.py:113-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L113-L119) [core/auth/deletion_worker.py:87-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L87-L90) [core/auth/deletion_worker.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L102-L103)

The OAuth state lookup in `_consume_google_state` raises a 503 when Redis is unavailable or exceeds the 2-second bound. This keeps a lost state from being mistaken for a replay. A malformed or absent state returns `None` instead of raising.

Sources: [core/auth/routes.py:996-1015](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L996-L1015)

`_google_link_branch` rejects the link without raising in several cases: a malformed owner ID, a Google identity already linked to a different owner, a missing owner, a session hash mismatch, or a failed active-account check. In those cases it rolls back and returns `None`. Reauthentication is enforced by `_require_recent_reauthentication`, which can raise `HTTPException`.

Sources: [core/auth/routes.py:925-993](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L925-L993)

Email identifiers are validated by `normalize_account_email`. It raises `ValueError("Invalid email identifier")` for values longer than 320 characters, values without exactly one `@`, values containing whitespace, or an empty or oversized local part (over 64 characters). This is syntax checking only and does not verify mailbox ownership.

Sources: [core/auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
