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

The `core/auth` package is the authentication and account-lifecycle layer of the web app. It handles owner bootstrap, password and Google OAuth login, session and CSRF handling, password hashing, and the account access rules that scope data to its owner. It also covers account deletion, including the auxiliary cleanup that runs after the database phase.

Sources: [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277); [core/auth/deletion_auxiliary.py:1-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L1-L109)

The package lives under `core/auth` in the repository. Its HTTP interface is mounted at `/api/v1/auth`, with route handlers in `core/auth/routes.py` and account-deletion handlers in `core/auth/deletion_routes.py`. Its erasure logic sits in `core/auth/deletion_auxiliary.py`. For how these pieces fit with the rest of the system, see [Architecture](architecture), [Key Flows](key_flows), [Repository Overview](overview), and [Configuration](configuration).

Sources: [core/auth/routes.py:242-283](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L242-L283); [core/auth/deletion_auxiliary.py:1-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L1-L109)

## Responsibilities

- Bootstraps the first owner and handles password login, Google OAuth login, Google account linking, and invitation enrollment through the auth routes (`create_owner`, `login`, `google_start`, `google_unlink`).
  Sources: [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277); [core/auth/routes.py:242-283](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L242-L283); [core/auth/routes.py:294-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L332); [core/auth/routes.py:699-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L699-L699); [core/auth/routes.py:1134-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1134-L1134)

- Issues login sessions and CSRF tokens, and enforces CSRF checks and a five-minute reauthentication window before sensitive actions (`_issue_auth_session`, `_new_csrf`, `_require_recent_reauthentication`, `_lock_owner_session`).
  Sources: [core/auth/routes.py:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L800-L800); [core/auth/routes.py:92-92](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L92-L92); [core/auth/routes.py:425-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L425-L430); [core/auth/routes.py:496-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L496-L542)

- Admits only complete, active accounts and fails closed on disabled or incomplete identities (`get_active_account`, `_account_session`).
  Sources: [core/auth/public.py:57-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L57-L109); [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146)

- Hashes passwords with Argon2 and runs one check on every login, including a dummy hash for missing accounts, to reduce timing differences (`hash_password`, `verify_password`, `verify_login_password`).
  Sources: [core/auth/service.py:1-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/service.py#L1-L32)

- Runs password-confirmed account deletion: preview, acceptance, and a browser-bound status receipt in an HTTP-only cookie (`preview_account_deletion`, `accept_account_deletion`, `account_deletion_status`, `set_receipt_cookie`).
  Sources: [core/auth/deletion_routes.py:1-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L1-L156); [core/auth/deletion_routes.py:42-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L42-L42)

- Authorizes each erasure write against the durable operation scope and the disabled owner state (`authorize_account_erasure`, `receipt_operation`, `deletion_status`).
  Sources: [core/auth/deletion_service.py:1-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L1-L56)

- Recovers erasure durably: advances one stage per run under a session advisory lock, finalizes identity removal, and purges expired succeeded operations (`process_account_deletion`, `finalize_account_erasure`, `recover_account_deletions`).
  Sources: [core/auth/deletion_worker.py:1-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L1-L202)

## Key Files and Symbols

`core/auth/deletion_auxiliary.py` handles the auxiliary cleanup step of account erasure. Its `erase_auxiliary_data` function removes account-owned Redis caches, OAuth cleanup state, and in-process discovery hints in bounded pages, and it runs after a PostgreSQL checkpoint phase. It returns a continuation cursor that holds only numeric SCAN progress and a checkpoint marker. The `_owned_cache_key` helper decides whether a cache key belongs to the account being erased.
Sources: [core/auth/deletion_auxiliary.py:1-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L1-L109) [core/auth/deletion_auxiliary.py:54-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L54-L109) [core/auth/deletion_auxiliary.py:19-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L19-L51) [core/auth/deletion_auxiliary.py:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L19-L19)

`core/auth/models.py` defines the SQLAlchemy ORM models for owner accounts, persisted owner sessions, and Google identity links. Its constraints and indexes enforce normalized emails, valid account states, and workspace ownership. The file defines no standalone functions.
Sources: [core/auth/models.py:1-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L1-L100)

`core/auth/recovery.py` contains `recover_bootstrap_account_in_uow`, which performs host-only recovery of the sanitized bootstrap owner tombstone (account 1). It stages a new password and a default workspace in the caller's unit of work, and it refuses to proceed if the tombstone or cleanup checks fail.
Sources: [core/auth/recovery.py:1-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L1-L81) [core/auth/recovery.py:16-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L16-L81)

`core/auth/deletion_models.py` defines the SQLAlchemy model for account deletion operations. Each operation binds an opaque receipt to the original account and workspace scope until erasure finishes. After completion, only the status is retained.
Sources: [core/auth/deletion_models.py:1-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L1-L46)

`core/auth/google_schemas.py` defines the Pydantic request and response schemas for Google OAuth start, status, and password reauthentication. The field constraints on the request models act as API-layer validation.
Sources: [core/auth/google_schemas.py:1-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L1-L27)

`core/auth/deletion_cleanup.py` contains `_table_owner`, which resolves the registered module contract that owns a given table without importing that module's private models. If no registered owner claims the table, it raises `ValueError`.
Sources: [core/auth/deletion_cleanup.py:63-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L63-L68)

`core/auth/deletion_worker.py` contains `recover_account_deletions`, the periodic sweep for account deletion. According to its docstring, it runs at startup and every thirty seconds, recovers lost enqueues, and purges terminal receipts after seven days. It runs at most four stages per sweep, and a failed operation keeps its status and original authority.
Sources: [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202)

`core/auth/public.py` contains `authenticated_session_ref`, which detaches the exact actor and session locator set by `require_account` for the current request. The returned reference carries no bearer token and does not prove that the session is still valid later. Protected publication code passes it to `lock_access_fence(auth_sessions=(ref,))`. If authentication is missing or mismatched, the function raises an HTTP 401 with the detail "Authentication required".
Sources: [core/auth/public.py:183-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L183-L204)

`core/auth/__init__.py` is the package initializer and defines no symbols.
Sources: [core/auth/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/__init__.py#L1-L1)

## Interfaces and Dependencies

The `core/auth` package exposes its HTTP interface under `/api/v1/auth`. Route handlers for sessions, login, Google linking, password changes, and owner setup are in `core/auth/routes.py`, and the account-deletion handlers are in `core/auth/deletion_routes.py`. The table below lists every endpoint the package provides.

Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235), [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287), [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59)

| Contract | Method | Path | Handler | Source |
|---|---|---|---|---|
| `setup_status` | GET | `/api/v1/auth/setup-status` | `setup_status` | [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) |
| `create_owner` | POST | `/api/v1/auth/setup` | `create_owner` | [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) |
| `csrf` | GET | `/api/v1/auth/csrf` | `csrf` | [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) |
| `login` | POST | `/api/v1/auth/login` | `login` | [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) |
| `google_status` | GET | `/api/v1/auth/google/status` | `google_status` | [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) |
| `reauthenticate` | POST | `/api/v1/auth/reauthenticate` | `reauthenticate` | [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) |
| `change_password` | POST | `/api/v1/auth/password` | `change_password` | [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651) |
| `google_start` | POST | `/api/v1/auth/google/start` | `google_start` | [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) |
| `google_callback` | GET | `/api/v1/auth/google/callback` | `google_callback` | [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) |
| `google_unlink` | POST | `/api/v1/auth/google/unlink` | `google_unlink` | [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) |
| `auth_session` | GET | `/api/v1/auth/session` | `auth_session` | [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) |
| `logout` | POST | `/api/v1/auth/logout` | `logout` | [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) |
| `list_sessions` | GET | `/api/v1/auth/sessions` | `list_sessions` | [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) |
| `revoke_other_sessions` | POST | `/api/v1/auth/sessions/revoke-others` | `revoke_other_sessions` | [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) |
| `revoke_session` | DELETE | `/api/v1/auth/sessions/{session_id}` | `revoke_session` | [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) |
| `preview_account_deletion` | GET | `/api/v1/auth/account/deletion-preview` | `preview_account_deletion` | [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) |
| `accept_account_deletion` | POST | `/api/v1/auth/account/deletion` | `accept_account_deletion` | [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85) |
| `account_deletion_status` | GET | `/api/v1/auth/account/deletion-status` | `account_deletion_status` | [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) |

Write endpoints depend on the request's `Origin` header, the `X-CSRF-Token` header, and the CSRF cookie. `require_account_write` checks the origin against the configured settings, then requires the CSRF token to match both the cookie and the session's stored hash. A failed origin check returns 403 with "Origin is not allowed", and a failed CSRF check returns 403 with an `X-CSRF-Error: invalid` header.

Sources: [core/auth/dependencies.py:165-186](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L165-L186)

The package depends on the FastAPI runtime and on the application's `Settings`, which it reads from `request.app.state.settings`. Database access goes through a dependency that yields an `AsyncSession` from `get_session`. Cryptographic helpers use `hmac`, `hashlib`, and `compare_digest`, and `derive_key` produces purpose-specific keys from the configured secret, such as the `"csrf-hmac"` key used for CSRF signatures.

Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235), [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242), [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287), [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295), [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618), [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631), [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651), [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699), [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032), [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134), [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154), [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187), [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209), [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238), [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257), [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59), [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85), [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)

Sources: [core/auth/dependencies.py:25-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L25-L34), [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60), [core/auth/dependencies.py:63-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L63-L77)

Other modules call the dependencies in `core/auth/dependencies.py` rather than these functions directly. `require_account` authenticates any account session, `require_owner` checks owner access, and `require_owner_write` adds the origin and CSRF checks for owner writes. `is_instance_operator` identifies bootstrap-operator sessions. The legacy `_current_session` resolver accepts only bootstrap operator sessions, so account-scoped endpoints must use `require_account` instead. Each dependency returns an `AuthSession` or raises an `HTTPException` with status 401 or 403.

Sources: [core/auth/dependencies.py:88-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L88-L88), [core/auth/dependencies.py:93-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L93-L106), [core/auth/dependencies.py:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L149-L149), [core/auth/dependencies.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L157-L157), [core/auth/dependencies.py:189-189](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L189-L189), [core/auth/dependencies.py:199-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L199-L218)

Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218)

None are documented here.

## Data and State

The core auth package keeps its persistent state in four tables: `owner`, `auth_session`, `google_identity`, and `account_deletion_operations`. Owner rows hold the password hash, account state, default workspace pointer, and email verification fields. Session rows hold hashed token and CSRF values, timestamps, and an owner reference. Google identity rows link an owner to an external issuer and subject. Deletion operation rows track a queued or running erasure, including its phase, resumable cursor, and retry time.

| Entity | Table | Key fields |
|---|---|---|
| `Owner` | `owner` | `password_hash`, `email`, `account_state` (default `active`), `default_workspace_id`, `email_verified_at` |
| `AuthSession` | `auth_session` | `token_hash`, `csrf_hash`, `reauthenticated_at`, `expires_at`, `last_seen_at` |
| `GoogleIdentity` | `google_identity` | `owner_id`, `issuer`, `subject`, `email` |
| `AccountDeletionOperation` | `account_deletion_operations` | `receipt_hash`, `status`, `phase`, `cursor`, `error_code`, `next_attempt_at` |

Sources: [core/auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62), [core/auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82), [core/auth/models.py:85-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L85-L100), [core/auth/deletion_models.py:14-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L14-L46)

Bootstrap creates the first account in a caller-owned unit of work. `provision_bootstrap_account_in_uow` adds `Owner` with `id=1`, flushes it, then sets `default_workspace_id` from a newly provisioned workspace. It commits nothing and issues no session, so the caller can roll back the whole unit if setup races. `provision_invited_account_in_uow` adds an `Owner` and a `GoogleIdentity` in the same way. `recover_bootstrap_account_in_uow` reads the owner and updates it on flush.

Sources: [core/auth/public.py:41-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L41-L54), [core/auth/public.py:352-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L352-L405), [core/auth/recovery.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L34-L34), [core/auth/recovery.py:77-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L77-L81)

Sessions change during login, reauthentication, and logout. `_login_verify` creates an `AuthSession` row. `reauthenticate` sets `reauthenticated_at` to the current UTC time. `_account_session` updates `last_seen_at`, but only when the stored value is older than `_LAST_SEEN_TOUCH_SECONDS`, which limits write frequency. `logout` deletes the current session, and `revoke_session` and `revoke_other_sessions` delete one or all other sessions for the owner.

Sources: [core/auth/routes.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L414-L414), [core/auth/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L646-L646), [core/auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132), [core/auth/routes.py:1196-1196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1196-L1196), [core/auth/routes.py:1244-1249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1244-L1249), [core/auth/routes.py:1268-1273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1268-L1273)

Password and Google link changes also write state. `change_password` replaces `password_hash` with a hash computed in a worker thread, deletes existing sessions, and creates a new session. `_google_link_branch` creates a `GoogleIdentity` when none exists, updates its email when it differs, sets `email_verified_at` when the owner's email matches, and deletes the current session. `google_unlink` deletes the identity row.

Sources: [core/auth/routes.py:676-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L676-L688), [core/auth/routes.py:981-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L981-L991), [core/auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148)

Account deletion is a staged, resumable process. `accept_account_deletion` creates an `AccountDeletionOperation`, deletes every `AuthSession` for the owner, and sets `account_state` to `"disabled"`. `process_account_deletion` commits progress updates to the operation. `recover_account_deletions` reads pending operations and removes those that are finished. The erasure stages in `erase_account_data` each return an `ErasureProgress` checkpoint. The database stage commits one table per session and stores the table index in `cursor`, so an interrupted run resumes from the last saved index. `finalize_account_erasure` finally deletes sessions and Google identities, clears `default_workspace_id`, and deletes the `Owner` row.

Sources: [core/auth/deletion_routes.py:126-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L128), [core/auth/deletion_routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L127-L127), [core/auth/deletion_worker.py:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L84-L84), [core/auth/deletion_worker.py:123-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L123-L125), [core/auth/deletion_worker.py:136-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L136-L152), [core/auth/deletion_worker.py:182-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L182-L195), [core/auth/deletion_cleanup.py:115-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L115-L151), [core/auth/deletion_worker.py:37-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L37-L49)

Locks guard concurrent changes. `lock_account_admission`, `lock_account_lifecycle`, and `_lock_auth_session` read the owner or session row under a lock before admitting a request or changing account state. Login rate limits and backoff are not stored in the database. They are counters and lock keys kept in Redis, with per-address counters that expire after 120 seconds.

Sources: [core/auth/public.py:250-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L263), [core/auth/public.py:319-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L319-L333), [core/auth/routes.py:478-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L478-L483), [core/auth/routes.py:148-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L148-L173), [core/auth/routes.py:191-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L191-L205)

## Error Handling

The `core/auth` package rejects bad input or state in two ways. Most guards raise an exception, which stops the request. A few guards return a failure value early instead.

| Symbol | Guard condition | Outcome |
|---|---|---|
| `_allow_attempt` | `per_address > 5`, or action is not `login` and `global_count > 20` | Raise |
| `_login_precheck` | `remaining` is an int and `remaining > 0` | Raise |
| `_current_session` | Session row fails `is_instance_operator` | Raise |
| `_account_session` | Account is missing, or session idle time exceeds `idle_hours` | Raise |
| `_csrf_signature` | No secret configured | Raise |
| `_valid_csrf` | Cookie or submitted token is missing | Return failure |
| `_valid_csrf` | Token expiry is in the past or beyond `CSRF_MAX_AGE_SECONDS` | Return failure |
| `accept_account_deletion` | Deletion token is `None` | Raise |
| `accept_account_deletion` | `current_password` does not verify against the stored hash | Raise |
| `accept_account_deletion` | An existing deletion request is present | Raise |
| `accept_account_deletion` | Blockers are present | Raise |
| `process_account_deletion` | Operation is missing, or its phase, cursor, or status does not match | Raise |
| `process_account_deletion` | `account_id` or `workspace_id` is missing | Raise |
| `process_account_deletion` | Connection backend PID does not match | Raise |

Rate limiting is enforced by `_allow_attempt`. It raises when a single address has more than five attempts, or when a non-login action exceeds twenty attempts globally. `_login_precheck` raises when a login attempt is still inside a remaining wait period.

Sources: [core/auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) [core/auth/routes.py:200-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L200-L205) [core/auth/dependencies.py:104-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L104-L105) [core/auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140) [core/auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130) [core/auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) [core/auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74) [core/auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66) [core/auth/deletion_routes.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L100-L101) [core/auth/deletion_routes.py:104-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L104-L110) [core/auth/deletion_routes.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L115-L116) [core/auth/deletion_routes.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L112-L113) [core/auth/deletion_worker.py:113-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L113-L119) [core/auth/deletion_worker.py:87-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L87-L90) [core/auth/deletion_worker.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L102-L103)

Sources: [core/auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) [core/auth/routes.py:200-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L200-L205)

Session checks happen in `_current_session` and `_account_session`. `_current_session` raises when the session row does not pass the operator check. `_account_session` raises when the account no longer exists or when the session has been idle longer than the allowed hours.

Sources: [core/auth/dependencies.py:104-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L104-L105) [core/auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140) [core/auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130)

CSRF handling has two levels. `_csrf_signature` raises when no signing secret is configured. `_valid_csrf` does not raise. It returns a failure when the cookie or submitted token is missing, or when the token's expiry is not within `CSRF_MAX_AGE_SECONDS` of now.

Sources: [core/auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) [core/auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74) [core/auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66)

`accept_account_deletion` applies four raising guards in order. It rejects a missing token, a wrong `current_password`, an already existing deletion request, and any remaining blockers. The worker `process_account_deletion` raises when the operation is out of step with the expected phase, cursor, or running status. It also raises when the account or workspace ID is missing, or when the database connection's backend PID does not match the expected one.

Sources: [core/auth/deletion_routes.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L100-L101) [core/auth/deletion_routes.py:104-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L104-L110) [core/auth/deletion_routes.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L115-L116) [core/auth/deletion_routes.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L112-L113) [core/auth/deletion_worker.py:113-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L113-L119) [core/auth/deletion_worker.py:87-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L87-L90) [core/auth/deletion_worker.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L102-L103)

Input validation for identifiers is handled by `normalize_account_email`. It raises `ValueError` for an identifier that is empty, longer than 320 characters, contains whitespace, or does not contain exactly one `@`. It also raises when the local part is empty or longer than 64 characters. `account_id_for_email` depends on this normalization, so invalid input stops there before any lookup.

Sources: [core/auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38) [core/auth/public.py:283-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L283-L287)

Google OAuth state handling distinguishes between infrastructure failures and bad state. `_consume_google_state` raises an HTTP 503 when Redis errors or exceeds the 2-second timeout. A state value that is absent, too long, or malformed returns `None` instead of raising, so the caller can reject the attempt without treating it as a Redis failure.

Sources: [core/auth/routes.py:996-1015](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L996-L1015)

`_google_link_branch` checks ownership before it links a Google identity. It returns `None` after a rollback when the Google subject belongs to another owner, when the owner or auth session cannot be locked, when the session hash does not match the transaction, or when the account is no longer active. It also returns `None` without a rollback when the owner ID is malformed. Recent password reauthentication is enforced separately by `_require_recent_reauthentication`, which can raise.

Sources: [core/auth/routes.py:925-993](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L925-L993)
