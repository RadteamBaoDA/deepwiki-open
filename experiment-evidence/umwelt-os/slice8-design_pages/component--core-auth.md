# Core Auth Package (core/auth)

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

The `core/auth` package is the authentication and account-lifecycle layer of the platform. It handles owner bootstrap and first-run setup, password and Google OAuth login, session and CSRF handling, password reauthentication, and account deletion support. The wider system lets owners view, create, edit, and delete strategic goals and their tasks, and the auth layer provides the login, session, and account lifecycle around that owner-scoped data.

Sources: [core/auth/routes.py:235-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L235-L238); [core/auth/deletion_auxiliary.py:1-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L1-L109)

Within the repository, `core/auth` is one of the per-feature modules of a modular monorepo. It exposes its HTTP interface under `/api/v1/auth`, with routes split between `core/auth/routes.py` and `core/auth/deletion_routes.py`. For the surrounding flows and configuration, see the related pages on Key Flows, Architecture, Platform Overview, and Configuration.

Sources: [core/auth/routes.py:235-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L235-L238); [core/auth/deletion_auxiliary.py:1-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L1-L109)

## Responsibilities

- Bootstraps the owner account and first-run setup, including setup status checks and owner creation (`setup_status`, `create_owner`).
  Sources: [core/auth/routes.py:235-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L235-L238); [core/auth/routes.py:242-283](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L242-L283)

- Handles password login with per-address attempt throttling and per-account backoff in Redis (`login`, `_login_verify`, `_allow_attempt`, `_login_keys`).
  Sources: [core/auth/routes.py:294-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L332); [core/auth/routes.py:181-181](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L181-L181)

- Provides Google OAuth login, account linking, and invitation enrollment, with Google OpenID Connect client setup (`google_start`, `google_status`, `google_unlink`).
  Sources: [core/auth/routes.py:335-417](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L335-L417); [core/auth/google.py:1-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google.py#L1-L25)

- Issues and rotates sessions and CSRF tokens under ordered row locks (`_issue_auth_session`, `_new_csrf`, `_lock_owner_session`).
  Sources: [core/auth/routes.py:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L800-L800); [core/auth/routes.py:92-92](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L92-L92); [core/auth/routes.py:496-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L496-L542)

- Requires a successful password check within the preceding five minutes before sensitive account actions (`_require_recent_reauthentication`, `reauthenticate`, `change_password`).
  Sources: [core/auth/routes.py:425-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L425-L430); [core/auth/routes.py:631-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L631-L651)

- Gates every session on a complete active account, failing closed on disabled or incomplete identities (`get_active_account`, `_account_session`).
  Sources: [core/auth/public.py:57-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L57-L109); [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146)

- Accepts password-confirmed account deletion, previews its effects, and exposes a status receipt in an HTTP-only cookie (`accept_account_deletion`, `preview_account_deletion`, `account_deletion_status`, `set_receipt_cookie`).
  Sources: [core/auth/deletion_routes.py:1-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L1-L156); [core/auth/deletion_routes.py:42-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L42-L42)

- Performs resumable, durable account erasure: authorizes each cleanup stage, advances one stage per run under an advisory lock, and finalizes identity removal (`authorize_account_erasure`, `process_account_deletion`, `recover_account_deletions`, `finalize_account_erasure`).
  Sources: [core/auth/deletion_service.py:15-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L15-L39); [core/auth/deletion_worker.py:60-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L60-L163); [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57)

- Hashes passwords with Argon2 and always runs one verification check, using a dummy hash for missing accounts, to reduce timing differences (`hash_password`, `verify_password`, `verify_login_password`).
  Sources: [core/auth/service.py:1-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/service.py#L1-L32); [core/auth/service.py:16-16](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/service.py#L16-L16); [core/auth/service.py:24-24](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/service.py#L24-L24)

## Key Files and Symbols

`core/auth/deletion_auxiliary.py` erases account-owned Redis caches, OAuth cleanup state, and in-process discovery hints in bounded pages, after a PostgreSQL checkpoint phase. It returns a continuation cursor that holds only numeric SCAN progress and a checkpoint marker. The key symbols are `erase_auxiliary_data` and `_owned_cache_key`, which decides whether a cache key belongs to the account being erased.
Sources: [core/auth/deletion_auxiliary.py:1-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L1-L109) [core/auth/deletion_auxiliary.py:54-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L54-L109) [core/auth/deletion_auxiliary.py:19-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L19-L51)

`core/auth/models.py` defines the SQLAlchemy ORM models for owner accounts, persisted owner sessions, and Google identity links. Its constraints and indexes enforce normalized emails, valid account states, and workspace ownership.
Sources: [core/auth/models.py:1-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L1-L100)

`core/auth/recovery.py` provides host-only recovery of the sanitized bootstrap owner tombstone (account 1). The key symbol is `recover_bootstrap_account_in_uow`, which stages a new password and a default workspace in the caller's unit of work. It refuses to proceed if the tombstone or cleanup checks fail.
Sources: [core/auth/recovery.py:1-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L1-L81) [core/auth/recovery.py:16-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L16-L81)

`core/auth/deletion_models.py` defines the SQLAlchemy model for account deletion operations. Each operation binds an opaque receipt to the original account and workspace scope until erasure completes. After completion, only the status is retained.
Sources: [core/auth/deletion_models.py:1-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L1-L46)

`core/auth/google_schemas.py` defines the Pydantic request and response schemas for Google OAuth start, status, and password reauthentication. Field constraints on the request models act as API-layer validation.
Sources: [core/auth/google_schemas.py:1-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L1-L27)

`core/auth/__init__.py` is the package initializer.
Sources: [core/auth/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/__init__.py#L1-L1)

`core/auth/deletion_cleanup.py` contains `_table_owner`, which resolves a registered module contract without importing that module's private models. If no owner is registered for a table, it raises `ValueError`.
Sources: [core/auth/deletion_cleanup.py:63-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L63-L68)

`core/auth/deletion_worker.py` contains `recover_account_deletions`, which scans at startup and every thirty seconds. It recovers lost enqueues and purges expired receipts. At most four stages run per sweep. Failed operations keep their status and original authority, and only terminal records expire, after seven days.
Sources: [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202)

`core/auth/public.py` contains `authenticated_session_ref`, which detaches the exact actor and session locator established by `require_account` on the current request. It carries no bearer token and proves no later validity. Protected publications pass the reference to `lock_access_fence` before taking workspace or resource locks. If authentication is missing or mismatched, it raises a 401 error.
Sources: [core/auth/public.py:183-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L183-L204)

## Interfaces and Dependencies

The package exposes its HTTP interface under `/api/v1/auth`. The routes are split between `core/auth/routes.py` and `core/auth/deletion_routes.py`. The table lists each endpoint with its method, path, and handler.

| Method | Path | Handler | Source |
|---|---|---|---|
| GET | /api/v1/auth/setup-status | `setup_status` | [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) |
| POST | /api/v1/auth/setup | `create_owner` | [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) |
| GET | /api/v1/auth/csrf | `csrf` | [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) |
| POST | /api/v1/auth/login | `login` | [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) |
| POST | /api/v1/auth/reauthenticate | `reauthenticate` | [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) |
| POST | /api/v1/auth/password | `change_password` | [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651) |
| GET | /api/v1/auth/google/status | `google_status` | [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) |
| POST | /api/v1/auth/google/start | `google_start` | [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) |
| GET | /api/v1/auth/google/callback | `google_callback` | [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) |
| POST | /api/v1/auth/google/unlink | `google_unlink` | [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) |
| GET | /api/v1/auth/session | `auth_session` | [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) |
| POST | /api/v1/auth/logout | `logout` | [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) |
| GET | /api/v1/auth/sessions | `list_sessions` | [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) |
| POST | /api/v1/auth/sessions/revoke-others | `revoke_other_sessions` | [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) |
| DELETE | /api/v1/auth/sessions/{session_id} | `revoke_session` | [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) |
| GET | /api/v1/auth/account/deletion-preview | `preview_account_deletion` | [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) |
| POST | /api/v1/auth/account/deletion | `accept_account_deletion` | [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85) |
| GET | /api/v1/auth/account/deletion-status | `account_deletion_status` | [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) |

Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235), [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242), [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287), [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295), [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631), [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651), [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618), [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699), [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032), [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134), [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154), [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187), [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209), [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238), [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257), [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59), [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85), [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)

The dependencies module, `core/auth/dependencies.py`, is the shared guard layer for these routes. It provides the FastAPI dependencies `require_owner`, `require_account`, `require_owner_write`, and `require_account_write`. Each one returns the authenticated `AuthSession` or raises an `HTTPException` with status 401 or 403. The write variants also check origin and CSRF. `require_account_write` takes its database session from `get_session` and does not grant instance privilege. `is_instance_operator` identifies bootstrap operators. `_current_session` is a legacy resolver that accepts only complete active bootstrap sessions.

Sources: [core/auth/dependencies.py:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L149-L149), [core/auth/dependencies.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L157-L157), [core/auth/dependencies.py:189-189](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L189-L189), [core/auth/dependencies.py:165-186](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L165-L186), [core/auth/dependencies.py:88-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L88-L88), [core/auth/dependencies.py:93-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L93-L106)

For CSRF and key handling, the module relies on `derive_key` for HKDF-style key derivation and on HMAC-SHA256 through `hmac` and `hashlib`. `_csrf_signature` signs the token and its expiry using `settings.csrf_signing_secret`. If that secret is not configured, it fails closed with a 503. Signing configuration is covered in [Configuration](configuration).

Sources: [core/auth/dependencies.py:25-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L25-L25), [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60), [core/auth/dependencies.py:63-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L63-L77)

None are listed here.

## Data and State

The auth layer persists its state in six tables: `owner`, `auth_session`, `google_identity`, and `account_deletion_operations`. The `Owner` model holds `password_hash`, `email`, `account_state` (default `active`), `default_workspace_id`, `email_verified_at`, and `email_verification_source`.

Sources: [core/auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62)

`AuthSession` maps to `auth_session` and stores `token_hash`, `owner_id`, `csrf_hash`, `created_at`, `reauthenticated_at`, `expires_at`, and `last_seen_at`. It has an association to `owner`.

Sources: [core/auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82)

`GoogleIdentity` maps to `google_identity` and stores the `owner_id`, `issuer`, `subject`, and `email` of a linked Google account.

Sources: [core/auth/models.py:85-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L85-L100)

`AccountDeletionOperation` maps to `account_deletion_operations`. Its `id` is a UUID with a `uuid7` default. It also records `receipt_hash`, `account_id`, `workspace_id`, `status` and `phase` (both default `queued`), a `cursor` dict, `error_code`, `next_attempt_at`, `created_at`, `completed_at`, and `expires_at`.

Sources: [core/auth/deletion_models.py:14-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L14-L46)

Bootstrap creates the first owner. `provision_bootstrap_account_in_uow` adds `Owner` with `id=1` and flushes it. It then provisions the default workspace and sets `default_workspace_id`, flushing again at each step. The helper commits nothing, so the caller can roll back the whole unit if setup competes with another attempt.

Sources: [core/auth/public.py:41-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L41-L54)

`recover_bootstrap_account_in_uow` reads the `Owner` through `session.get` and updates it with a flush. This repairs the bootstrap account state.

Sources: [core/auth/recovery.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L34-L34), [core/auth/recovery.py:77-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L77-L81)

Login and session writes go through `AuthSession`. `_login_verify` adds a new `AuthSession` row. `auth_session` updates `csrf_hash`, and `_account_session` refreshes `last_seen_at` only when more than `_LAST_SEEN_TOUCH_SECONDS` has passed since the last touch. `logout` deletes the session row. `reauthenticate` sets `reauthenticated_at` to the current UTC time.

Sources: [core/auth/routes.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L414-L414), [core/auth/routes.py:1160-1160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1160-L1160), [core/auth/routes.py:1180-1180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1180-L1180), [core/auth/routes.py:1196-1196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1196-L1196), [core/auth/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L646-L646), [core/auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132)

Password changes rotate sessions. `change_password` replaces `owner.password_hash` with a hash computed off the event loop, deletes existing `AuthSession` rows, and adds a new session row.

Sources: [core/auth/routes.py:676-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L676-L688)

Google linking and login read and write `GoogleIdentity`. `_google_login_branch` reads an identity by subject. `_google_link_branch` adds an identity only when none exists, updates its `email`, and sets `email_verified_at` on the owner when the owner's email matches. It also deletes an auth session row. `google_unlink` deletes the identity.

Sources: [core/auth/routes.py:899-904](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L899-L904), [core/auth/routes.py:945-950](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L945-L950), [core/auth/routes.py:981-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L981-L991), [core/auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148)

Session revocation deletes `AuthSession` rows in bulk. `revoke_other_sessions` and `revoke_session` both run a delete statement against `auth_session`.

Sources: [core/auth/routes.py:1244-1249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1244-L1249), [core/auth/routes.py:1268-1273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1268-L1273)

Account deletion starts in `accept_account_deletion`. It adds an `AccountDeletionOperation`, deletes all `AuthSession` rows, and sets `owner.account_state` to `"disabled"`.

Sources: [core/auth/deletion_routes.py:126-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L128), [core/auth/deletion_routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L127-L127)

`authorize_account_erasure` and `receipt_operation` read the `AccountDeletionOperation` and the `Owner` before any erasure begins.

Sources: [core/auth/deletion_service.py:22-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L22-L34), [core/auth/deletion_service.py:44-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L44-L46)

The deletion worker advances the operation. `process_account_deletion` reads the operation with `session.get` and commits updates to it. `recover_account_deletions` reads pending operations with `session.scalars` and deletes operations that are no longer needed.

Sources: [core/auth/deletion_worker.py:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L84-L84), [core/auth/deletion_worker.py:123-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L123-L125), [core/auth/deletion_worker.py:136-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L136-L152), [core/auth/deletion_worker.py:182-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L182-L195)

Data erasure is staged and resumable. `erase_auxiliary_data` reads the `Owner` and `GoogleIdentity` rows. The database stage erases up to 16 inventory tables per call, commits one table at a time, and stores a checkpoint of the form `{"table": index}` in the cursor.

Sources: [core/auth/deletion_auxiliary.py:73-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L73-L76), [core/auth/deletion_cleanup.py:115-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L115-L151)

`finalize_account_erasure` finishes the deletion. It deletes `AuthSession` and `GoogleIdentity` rows, clears `owner.default_workspace_id`, and deletes the `Owner`.

Sources: [core/auth/deletion_worker.py:37-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L37-L49)

Most other operations only read state. `lock_account_admission` and `revalidate_account_session` read `AuthSession` and `Owner`. `get_active_account`, `account_id_for_email`, and `account_emails` read `Owner` rows. `setup_status` reads the owner to report first-run status.

Sources: [core/auth/public.py:250-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L263), [core/auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73), [core/auth/public.py:141-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L141-L147), [core/auth/public.py:285-296](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L285-L296), [core/auth/routes.py:237-237](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L237-L237)

## Error Handling

The `_allow_attempt` guard in `core/auth/routes.py` rate-limits attempts. It raises when a single address has more than 5 attempts, or when a non-login action exceeds 20 attempts globally.
Sources: [core/auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173)

The `_login_precheck` guard raises when a positive integer `remaining` value is present, which blocks a login attempt that is still inside a lockout window.
Sources: [core/auth/routes.py:200-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L200-L205)

The `_csrf_signature` guard in `core/auth/dependencies.py` raises when no CSRF secret is configured, so a token cannot be signed or verified without it.
Sources: [core/auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)

The `_valid_csrf` guard returns an error outcome, without raising, in two cases. The first is when the CSRF cookie or the submitted token is missing. The second is when the token's `expires_at` is at or before the current time, or is further ahead than `CSRF_MAX_AGE_SECONDS` allows.
Sources: [core/auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66)
Sources: [core/auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74)

The `_current_session` guard raises when the session row does not resolve to an instance operator, so a stale or foreign session cannot be used for operator-scoped requests.
Sources: [core/auth/dependencies.py:104-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L104-L105)

The `_account_session` guard raises when the owning account no longer exists. It also raises when the session has been idle for longer than the configured `idle_hours` window.
Sources: [core/auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140)
Sources: [core/auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130)

The `accept_account_deletion` route in `core/auth/deletion_routes.py` has four guards. It raises when no deletion token is present. It raises when the supplied current password does not verify against the owner's stored hash. It raises when an existing deletion request is already on record. It also raises when blockers prevent deletion.
Sources: [core/auth/deletion_routes.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L100-L101)
Sources: [core/auth/deletion_routes.py:104-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L104-L110)
Sources: [core/auth/deletion_routes.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L115-L116)
Sources: [core/auth/deletion_routes.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L112-L113)

The `process_account_deletion` worker in `core/auth/deletion_worker.py` guards resumable erasure. It raises when the operation is missing, or when its phase, cursor, or running status does not match the expected values. It raises when the operation lacks an account or workspace identifier. It also raises when the database connection's backend PID differs from the recorded one, which prevents a resumed run from acting on a different connection.
Sources: [core/auth/deletion_worker.py:113-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L113-L119)
Sources: [core/auth/deletion_worker.py:87-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L87-L90)
Sources: [core/auth/deletion_worker.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L102-L103)

The `_consume_google_state` helper raises HTTP 503 when Redis is unavailable or does not respond within the 2-second bound. A lost OAuth state is therefore reported as a service outage, not as a replay. The helper returns `None` when the state is absent, oversized (over 256 characters), or malformed JSON.
Sources: [core/auth/routes.py:996-1015](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L996-L1015)

The `_google_link_branch` helper rejects a Google link in several cases. It returns `None` and rolls back when the Google identity is already bound to a different owner, when the owner or auth session cannot be locked, or when the session hash no longer matches the transaction. It also returns `None` when the owner has no active account. It calls `_require_recent_reauthentication`, which raises if the password reauthentication is stale. Verified-mailbox evidence is applied only when the owner's email equals the Google email.
Sources: [core/auth/routes.py:925-993](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L925-L993)

The `normalize_account_email` function in `core/auth/public.py` raises `ValueError` for identifiers that are empty, longer than 320 characters, contain whitespace, or do not contain exactly one `@`. It also rejects a local part that is empty or longer than 64 characters. This check is syntax only and does not verify mailbox ownership.
Sources: [core/auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
