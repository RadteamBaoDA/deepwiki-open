# Components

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

The `core/auth` package covers owner bootstrap and first-run setup, password and Google OAuth login, login sessions, CSRF protection, and the rules and guards for account lifecycle. It supports the owner-scoped web and API application for managing goals and tasks. Its job is to control who can sign in, which sessions stay valid, and when an account can be deleted.

Sources: [core/auth/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/__init__.py#L1-L1), [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218), [core/auth/deletion_service.py:1-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L1-L56), [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277), [core/auth/service.py:1-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/service.py#L1-L32)

In the repository, the package is part of a modular layout. Each module exposes a public facade and barrels, and the auth package is the core piece for authentication. Its HTTP endpoints sit under `/api/v1/auth`. Each route handler delegates to the auth services rather than holding business logic itself. The layering is described in the component text, not in build files.

## Responsibilities

- Bootstrap the first owner account and report setup status (`setup_status`, `create_owner`).
- Verify passwords with Argon2 and throttle login attempts per address and per account in Redis (`verify_login_password`, `_allow_attempt`, `_login_keys`).
- Run Google OpenID Connect login, account linking, and invitation enrollment (`google_client`, `_google_userinfo_valid`).
- Issue and rotate CSRF tokens and sessions, and enforce idle timeouts (`_new_csrf`, `_issue_auth_session`, `_account_session`).
- Require recent password reauthentication for sensitive changes (`_require_recent_reauthentication`).
- Gate account admission and lifecycle locks, and fail closed on incomplete or disabled accounts (`get_active_account`, `lock_account_lifecycle`).
- Run password-confirmed account deletion with a browser-bound status receipt (`accept_account_deletion`, `receipt_token`).
- Advance resumable erasure stages and recover pending operations (`process_account_deletion`, `recover_account_deletions`).

Sources: [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277) [core/auth/service.py:1-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/service.py#L1-L32) [core/auth/google.py:1-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google.py#L1-L25) [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146) [core/auth/public.py:57-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L57-L109) [core/auth/public.py:300-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L300-L349) [core/auth/deletion_routes.py:1-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L1-L156) [core/auth/deletion_worker.py:1-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L1-L202)

## Key Files and Symbols

- `core/auth/deletion_auxiliary.py` erases account-owned Redis caches, OAuth cleanup state, and in-process discovery hints in bounded pages, after a PostgreSQL checkpoint phase. Its key symbols are `erase_auxiliary_data` and `_owned_cache_key`. The continuation cursor holds only numeric SCAN progress and a checkpoint marker.

Sources: [core/auth/deletion_auxiliary.py:1-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L1-L109)

- `_owned_cache_key` in `core/auth/deletion_auxiliary.py` decides whether a cache key belongs to the account being erased, using the account erasure scope and the set of mailboxes.

Sources: [core/auth/deletion_auxiliary.py:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L19-L19)

- `core/auth/models.py` defines the SQLAlchemy ORM models for owner accounts, persisted owner sessions, and Google identity links. Its constraints and indexes enforce normalized emails, valid account states, and workspace ownership.

Sources: [core/auth/models.py:1-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L1-L100)

- `core/auth/recovery.py` provides host-only recovery of the sanitized bootstrap owner tombstone (account 1). Its key symbol is `recover_bootstrap_account_in_uow`, which stages a new password and default workspace in the caller's unit of work and refuses to proceed if the tombstone or cleanup checks fail.

Sources: [core/auth/recovery.py:1-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L1-L81) and [core/auth/recovery.py:16-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L16-L81)

- `core/auth/deletion_models.py` defines the SQLAlchemy model for account deletion operations. Each operation binds an opaque receipt to the original account and workspace scope until erasure. After completion, only the status is retained.

Sources: [core/auth/deletion_models.py:1-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L1-L46)

- `core/auth/google_schemas.py` defines the Pydantic request and response schemas for Google OAuth start, status, and password reauthentication. Field constraints on the request models act as API-layer validation.

Sources: [core/auth/google_schemas.py:1-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L1-L27)

- `core/auth/__init__.py` is a one-line package entry with no key symbols.

Sources: [core/auth/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/__init__.py#L1-L1)

- `_table_owner` in `core/auth/deletion_cleanup.py` resolves which registered module contract owns a given table, without importing that module's private models. It raises `ValueError` when a table has no owner.

Sources: [core/auth/deletion_cleanup.py:63-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L63-L68)

- `recover_account_deletions` in `core/auth/deletion_worker.py` runs at startup and every thirty seconds. It recovers lost enqueues and purges expired receipts, running at most four stages per sweep. Failed operations keep their status and original authority. Only terminal records expire, after seven days.

Sources: [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202)

- `authenticated_session_ref` in `core/auth/public.py` detaches the exact actor and session locator that `require_account` established for the current request. It does not carry a bearer token and does not prove later validity. Protected publications pass the reference to the access fence before taking workspace or resource locks. A missing or mismatched authentication raises a 401 `HTTPException`.

Sources: [core/auth/public.py:183-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L183-L204)

## Interfaces and Dependencies

The `core/auth` package exposes HTTP endpoints under `/api/v1/auth`. The routes below are grouped by the module that defines them. Each handler delegates to the auth services.

| Method | Path | Handler | Module |
|---|---|---|---|
| POST | /api/v1/auth/setup | `create_owner` | routes.py |
| GET | /api/v1/auth/setup-status | `setup_status` | routes.py |
| POST | /api/v1/auth/login | `login` | routes.py |
| POST | /api/v1/auth/logout | `logout` | routes.py |
| POST | /api/v1/auth/reauthenticate | `reauthenticate` | routes.py |
| POST | /api/v1/auth/password | `change_password` | routes.py |
| GET | /api/v1/auth/csrf | `csrf` | routes.py |
| GET | /api/v1/auth/session | `auth_session` | routes.py |
| GET | /api/v1/auth/sessions | `list_sessions` | routes.py |
| DELETE | /api/v1/auth/sessions/{session_id} | `revoke_session` | routes.py |
| POST | /api/v1/auth/sessions/revoke-others | `revoke_other_sessions` | routes.py |
| POST | /api/v1/auth/google/start | `google_start` | routes.py |
| GET | /api/v1/auth/google/callback | `google_callback` | routes.py |
| GET | /api/v1/auth/google/status | `google_status` | routes.py |
| POST | /api/v1/auth/google/unlink | `google_unlink` | routes.py |
| GET | /api/v1/auth/account/deletion-preview | `preview_account_deletion` | deletion_routes.py |
| POST | /api/v1/auth/account/deletion | `accept_account_deletion` | deletion_routes.py |
| GET | /api/v1/auth/account/deletion-status | `account_deletion_status` | deletion_routes.py |

The component's internal dependencies are FastAPI dependencies and helpers in `core/auth/dependencies.py`. Route handlers use these to authenticate sessions, enforce access, and check writes. The module reads the application `Settings` through `request.app.state.settings`, including the `csrf_signing_secret` value. Write guards also receive a database session from the `get_session` dependency.

The access guards are as follows:

- `require_owner` returns the authenticated owner session.
- `require_account` returns the authenticated account session.
- `require_owner_write` adds owner, same-origin, and CSRF checks for owner write requests.
- `require_account_write` adds origin and account-bound CSRF checks before scoped writes. It grants no instance privilege.

Sources: [core/auth/dependencies.py:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L149-L149); [core/auth/dependencies.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L157-L157); [core/auth/dependencies.py:189-189](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L189-L189); [core/auth/dependencies.py:165-186](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L165-L186); [core/auth/dependencies.py:37-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L37-L41)

Each guard returns an `AuthSession` or raises an `HTTPException` with status 401 or 403.

The helpers that the guards depend on are:

- `derive_key` derives purpose-specific keys from the configured secret.
- `_hash` hashes token values.
- `_origin_allowed` checks the request origin against settings.
- `_csrf_signature` signs the CSRF token and expiry using the `csrf-hmac` key. It raises a 503 when `csrf_signing_secret` is empty.
- `_valid_csrf` checks the cookie shape, expiry window, submitted token, and signature in constant time.
- `is_instance_operator` identifies bootstrap operator sessions.
- `_current_session` is a legacy resolver. It accepts only complete, active bootstrap sessions. Account-scoped endpoints must use `require_account` instead.

Sources: [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257), [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287), [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032), [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618), [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154), [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209), [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235), [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699), [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134), [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295), [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187), [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651), [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631), [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238), [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242), [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59), [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137), [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85), [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218), [core/auth/dependencies.py:165-186](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L165-L186), [core/auth/dependencies.py:199-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L199-L218), [core/auth/dependencies.py:25-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L25-L25), [core/auth/dependencies.py:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L44-L44), [core/auth/dependencies.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L49-L49), [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60), [core/auth/dependencies.py:63-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L63-L77), [core/auth/dependencies.py:88-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L88-L88), [core/auth/dependencies.py:93-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L93-L106)

For more context, see [Architecture](architecture) and [Flows](key_flows).

## Data and State

The component keeps its persistent state in four relational entities: `Owner`, `AuthSession`, `GoogleIdentity`, and `AccountDeletionOperation`. `Owner` has one `password_hash`, an `account_state` that defaults to `active`, an optional `email` with `email_verified_at` and `email_verification_source`, and a `default_workspace_id` (Sources: [core/auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62)). `AuthSession` stores hashed tokens (`token_hash`, `csrf_hash`), an `expires_at`, an optional `reauthenticated_at`, and a `last_seen_at`, and it is associated with an owner (Sources: [core/auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82)). `GoogleIdentity` links an owner to an external identity through `issuer`, `subject`, and `email` (Sources: [core/auth/models.py:85-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L85-L100)).

| Entity | Table | Key state fields |
|---|---|---|
| `Owner` | `owner` | `password_hash`, `account_state`, `email`, `email_verified_at`, `default_workspace_id` |
| `AuthSession` | `auth_session` | `token_hash`, `csrf_hash`, `expires_at`, `reauthenticated_at`, `last_seen_at` |
| `GoogleIdentity` | `google_identity` | `issuer`, `subject`, `email` |
| `AccountDeletionOperation` | `account_deletion_operations` | `status`, `phase`, `cursor`, `error_code`, `next_attempt_at`, `expires_at` |

Sources: [core/auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62) [core/auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82) [core/auth/models.py:85-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L85-L100) [core/auth/deletion_models.py:14-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L14-L46)

Bootstrap creates the first owner. `provision_bootstrap_account_in_uow` adds `Owner` with id 1 and `account_state` set to `active`, flushes it, and then provisions the default workspace. It sets `default_workspace_id` last. The helper commits nothing, so the caller can roll back the whole unit if a competing setup wins (Sources: [core/auth/public.py:41-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L41-L54)). Invited owners follow a similar path in `provision_invited_account_in_uow`, which adds an `Owner` and a `GoogleIdentity` (Sources: [core/auth/public.py:386-397](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L386-L397)).

Login and session changes are written to `AuthSession`. `_login_verify` adds a new session row, and `auth_session` updates `csrf_hash` when a CSRF token is rotated (Sources: [core/auth/routes.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L414-L414) [core/auth/routes.py:1180-1180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1180-L1180)). Session reads go through `_account_session`, which updates `last_seen_at` only when more than `_LAST_SEEN_TOUCH_SECONDS` has passed since the last touch, which limits write traffic (Sources: [core/auth/routes.py:1160-1160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1160-L1160) [core/auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132)). `reauthenticate` sets `reauthenticated_at` to the current UTC time (Sources: [core/auth/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L646-L646)). `change_password` replaces `password_hash`, deletes other sessions, and creates a new session row (Sources: [core/auth/routes.py:676-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L676-L688)). `logout` deletes the current session (Sources: [core/auth/routes.py:1196-1196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1196-L1196)).

Sources: [core/auth/public.py:41-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L41-L54) [core/auth/public.py:386-397](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L386-L397) [core/auth/routes.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L414-L414) [core/auth/routes.py:1160-1160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1160-L1160) [core/auth/routes.py:1180-1180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1180-L1180) [core/auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132) [core/auth/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L646-L646) [core/auth/routes.py:676-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L676-L688) [core/auth/routes.py:1196-1196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1196-L1196) [core/auth/routes.py:981-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L981-L991) [core/auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148) [core/auth/deletion_routes.py:126-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L128) [core/auth/deletion_worker.py:37-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L37-L49) [core/auth/deletion_worker.py:123-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L123-L125) [core/auth/deletion_worker.py:182-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L182-L195) [core/auth/deletion_cleanup.py:115-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L115-L151) [core/auth/routes.py:148-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L148-L173) [core/auth/routes.py:191-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L191-L205)

Google linking mutates both entities. `_google_link_branch` creates a `GoogleIdentity` only when none exists for the subject, updates `email` on an existing identity, and sets `email_verified_at` when the emails match. It then deletes the current auth session (Sources: [core/auth/routes.py:981-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L981-L991)). `google_unlink` deletes the identity row (Sources: [core/auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148)).

Account deletion is stored as a resumable operation. `accept_account_deletion` creates an `AccountDeletionOperation`, sets the owner's `account_state` to `disabled`, and deletes all `AuthSession` rows (Sources: [core/auth/deletion_routes.py:126-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L128)). `process_account_deletion` commits status and phase updates to the operation. `recover_account_deletions` reads and deletes operations (Sources: [core/auth/deletion_worker.py:123-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L123-L125) [core/auth/deletion_worker.py:182-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L182-L195)). The database stage erases up to 16 inventory tables per call, one session and commit per table. Its checkpoint is a table index stored in `cursor`, so erasure can resume (Sources: [core/auth/deletion_cleanup.py:115-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L115-L151)). `finalize_account_erasure` deletes sessions and Google identities, clears `default_workspace_id`, and finally deletes the `Owner` row (Sources: [core/auth/deletion_worker.py:37-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L37-L49)).

Some state lives in Redis rather than the database. Per-address and global attempt counters use keys with a 120-second expiry, and a Redis failure fails closed (Sources: [core/auth/routes.py:148-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L148-L173)). Login backoff reads a TTL on a lock key for the account and IP bucket (Sources: [core/auth/routes.py:191-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L191-L205)).

## Error Handling

Sign-in attempts are rate-limited by `_allow_attempt`. It raises when one address has more than five attempts, or when a non-login action pushes the global count above twenty.

Sources: [core/auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173)

`_login_precheck` also blocks login. It raises when the remaining lockout value is a positive integer.

Sources: [core/auth/routes.py:200-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L200-L205)

`normalize_account_email` checks identifier syntax before any lookup. It raises `ValueError("Invalid email identifier")` for empty or oversized values, whitespace, and addresses that do not contain exactly one `@`. It does not verify mailbox ownership.

Sources: [core/auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)

`_consume_google_state` takes the OAuth state transaction with a get-and-delete. It raises HTTP 503 ("Authentication is temporarily unavailable") when Redis fails or takes longer than 2 seconds, so a lost state is not treated as a replay. A missing, oversized, or malformed state returns `None` without raising.

Sources: [core/auth/routes.py:996-1015](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L996-L1015)

`_google_link_branch` rejects a Google link by rolling back and returning `None` when:
- the transaction `owner_id` is not an integer (no locks are open in this case, so nothing is rolled back);
- the Google subject is already linked to a different owner;
- the owner lock cannot be acquired;
- the session hash does not match the transaction, or the account is not active;
- the identity or subject ownership checks fail.

Sources: [core/auth/routes.py:925-993](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L925-L993)

It also calls `_require_recent_reauthentication`, which can raise `HTTPException`. The caller handles that exception and rolls back.

CSRF checks are split between two behaviors. `_csrf_signature` raises when no secret is configured. `_valid_csrf` does not raise. It exits by returning when the cookie or submitted token is missing, or when the token's `expires_at` is already past or further ahead than `CSRF_MAX_AGE_SECONDS`.

Sources: [core/auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58), [core/auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66), [core/auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74)

Session guards raise in three cases. `_current_session` raises when the row fails `is_instance_operator`. `_account_session` raises when the account is missing, and also when the session has been idle longer than `idle_hours`.

Sources: [core/auth/dependencies.py:104-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L104-L105), [core/auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140), [core/auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130)

`accept_account_deletion` raises in four cases: the deletion token is `None`; the supplied current password fails `verify_password`; an existing deletion request is already present; or blockers are present.

Sources: [core/auth/deletion_routes.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L100-L101), [core/auth/deletion_routes.py:104-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L104-L110), [core/auth/deletion_routes.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L115-L116), [core/auth/deletion_routes.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L112-L113)

`process_account_deletion` guards the resumable erasure run. It raises when the operation is missing, or when its phase, cursor, or status no longer matches the expected running state. It also raises when the operation lacks an `account_id` or `workspace_id`, and when the database connection's `backend_pid` no longer matches.

Sources: [core/auth/deletion_worker.py:113-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L113-L119), [core/auth/deletion_worker.py:87-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L87-L90), [core/auth/deletion_worker.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L102-L103)
