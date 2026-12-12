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

The Core Auth Package is the authentication, authorization, and account lifecycle layer of the application. It covers owner bootstrap and first-run setup, password and Google OpenID Connect login, session and CSRF handling, and the guards and state transitions that govern account state.

In the repository, the package lives under `core/auth`. Its HTTP endpoints are served under `/api/v1/auth`, with routes split between `core/auth/routes.py` and `core/auth/deletion_routes.py`. Other parts of the system depend on it to determine which owner a request belongs to and whether that account is active and complete.

The page's scope is the auth layer's own behavior: login and throttling, session and reauthentication handling, and password-confirmed account deletion with its resumable erasure. Erasure of account-owned Redis caches and OAuth cleanup state is handled by `core/auth/deletion_auxiliary.py`, which runs after a PostgreSQL checkpoint phase. Persistent state for these features is held in the `Owner`, `AuthSession`, `GoogleIdentity`, and `AccountDeletionOperation` models.

Sources: [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277), [core/auth/deletion_routes.py:1-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L1-L156), [core/auth/deletion_auxiliary.py:1-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L1-L109), [core/auth/models.py:1-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L1-L100), [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218)

## Responsibilities

- Bootstrap the owner account and handle first-run setup through `create_owner` and `setup_status`.
- Authenticate users with password login (`login`) and Google OpenID Connect (`google_start`, `google_unlink`, `/google/callback`).
- Issue, rotate, and validate sessions and CSRF tokens (`_issue_auth_session`, `_new_csrf`, `auth_session`, `logout`).
- Throttle login attempts per address and per account in Redis (`_allow_attempt`, `_login_keys`, `_login_precheck`).
- Change passwords and require recent reauthentication for sensitive actions (`change_password`, `reauthenticate`, `_require_recent_reauthentication`).
- Decide whether an account is active and complete (`get_active_account`) and enforce it on each request (`_account_session`).
- Run password-confirmed account deletion, expose a browser-bound status receipt, and resume erasure durably through the worker.

Sources: [core/auth/routes.py:92-92](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L92-L92) [core/auth/routes.py:242-283](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L242-L283) [core/auth/routes.py:294-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L332) [core/auth/routes.py:425-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L425-L430) [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146) [core/auth/deletion_routes.py:1-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L1-L156) [core/auth/deletion_worker.py:60-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L60-L73)

## Key Files and Symbols

`core/auth/deletion_auxiliary.py` erases account-owned Redis caches, OAuth cleanup state, and in-process discovery hints in bounded pages. It runs after a PostgreSQL checkpoint phase and returns a continuation cursor that holds only numeric SCAN progress and a checkpoint marker. The key symbols are `erase_auxiliary_data` and `_owned_cache_key`, the latter taking a key, an `AccountErasureScope`, and a set of mailboxes and returning a bool.

Sources: [core/auth/deletion_auxiliary.py:1-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L1-L109); [core/auth/deletion_auxiliary.py:54-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L54-L109); [core/auth/deletion_auxiliary.py:19-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L19-L51)

`core/auth/models.py` defines the SQLAlchemy ORM models for owner accounts, persisted owner sessions, and Google identity links. Its constraints and indexes enforce normalized emails, valid account states, and workspace ownership.

Sources: [core/auth/models.py:1-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L1-L100)

`core/auth/recovery.py` provides host-only recovery of the sanitized bootstrap owner tombstone (account 1). The key symbol is `recover_bootstrap_account_in_uow`, which stages a new password and default workspace in the caller's unit of work. It refuses to proceed if the tombstone or cleanup checks fail.

Sources: [core/auth/recovery.py:1-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L1-L81); [core/auth/recovery.py:16-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L16-L81)

`core/auth/deletion_models.py` defines the SQLAlchemy model for account deletion operations. Each operation binds an opaque receipt to the original account and workspace scope until erasure. After completion, only the status is retained.

Sources: [core/auth/deletion_models.py:1-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L1-L46)

`core/auth/google_schemas.py` defines the Pydantic request and response schemas for Google OAuth start, status, and password reauthentication. Field constraints on the request models act as API-layer validation.

Sources: [core/auth/google_schemas.py:1-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L1-L27)

`core/auth/deletion_cleanup.py` contains `_table_owner`, which resolves the registered erasure owner for a table from the module contracts without importing private models. It raises `ValueError` when a table has no owner.

Sources: [core/auth/deletion_cleanup.py:63-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L63-L68)

`core/auth/deletion_worker.py` contains `recover_account_deletions`, a sweep that runs at startup and every thirty seconds. It recovers lost enqueues and purges expired receipts, running at most four stages per sweep. Failed operations keep their status and original authority. Only terminal records expire, after seven days.

Sources: [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202)

`core/auth/public.py` contains `authenticated_session_ref`, which builds an `AccountSessionRef` from the actor and session locator established by `require_account` on the current request. It carries no bearer token and proves no later validity. Missing or mismatched authentication raises a 401 `HTTPException`. Callers pass the result to `lock_access_fence` before taking workspace and resource locks.

Sources: [core/auth/public.py:183-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L183-L204)

`core/auth/__init__.py` has no key symbols; it only marks the package.

Sources: [core/auth/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/__init__.py#L1-L1)

## Interfaces and Dependencies

The package exposes HTTP endpoints under `/api/v1/auth`. The routes are split between `core/auth/routes.py` and `core/auth/deletion_routes.py`. The table below lists each provided endpoint with its HTTP method, path, and handler.

| Method | Path | Handler | Source |
|---|---|---|---|
| GET | `/api/v1/auth/csrf` | `csrf` | [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) |
| GET | `/api/v1/auth/setup-status` | `setup_status` | [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) |
| POST | `/api/v1/auth/setup` | `create_owner` | [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) |
| POST | `/api/v1/auth/login` | `login` | [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) |
| GET | `/api/v1/auth/session` | `auth_session` | [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) |
| POST | `/api/v1/auth/logout` | `logout` | [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) |
| POST | `/api/v1/auth/reauthenticate` | `reauthenticate` | [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) |
| POST | `/api/v1/auth/password` | `change_password` | [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651) |
| GET | `/api/v1/auth/google/status` | `google_status` | [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) |
| POST | `/api/v1/auth/google/start` | `google_start` | [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) |
| GET | `/api/v1/auth/google/callback` | `google_callback` | [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) |
| POST | `/api/v1/auth/google/unlink` | `google_unlink` | [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) |
| GET | `/api/v1/auth/sessions` | `list_sessions` | [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) |
| POST | `/api/v1/auth/sessions/revoke-others` | `revoke_other_sessions` | [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) |
| DELETE | `/api/v1/auth/sessions/{session_id}` | `revoke_session` | [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) |
| GET | `/api/v1/auth/account/deletion-preview` | `preview_account_deletion` | [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) |
| POST | `/api/v1/auth/account/deletion` | `accept_account_deletion` | [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85) |
| GET | `/api/v1/auth/account/deletion-status` | `account_deletion_status` | [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) |

Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651) [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85) [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)

The shared authentication and authorization helpers live in `core/auth/dependencies.py`. The file provides cryptographic helpers, bootstrap-operator identity checks, and FastAPI dependencies. Each dependency returns the authenticated `AuthSession` or raises an `HTTPException` with status 401 or 403.

Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218)

The main helper functions are:

- `derive_key` derives purpose-specific keys from a secret. `_csrf_signature` uses it to sign CSRF tokens with the `csrf-hmac` purpose.
- `_hash` hashes token values. `_origin_allowed` checks the request origin against settings.
- `_valid_csrf` validates the CSRF cookie shape, expiry window, submitted token, and constant-time signature equality.
- `is_instance_operator` checks whether an `AuthSession` belongs to the bootstrap operator.

Sources: [core/auth/dependencies.py:25-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L25-L25) [core/auth/dependencies.py:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L44-L44) [core/auth/dependencies.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L49-L49) [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60) [core/auth/dependencies.py:63-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L63-L77) [core/auth/dependencies.py:88-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L88-L88)

The session-resolution and access dependencies are:

- `_current_session` resolves only a complete active bootstrap session. It is kept for unconverted legacy auth paths. It calls `_account_session` and rejects non-bootstrap identities with a 401.
- `require_owner` and `require_account` are the FastAPI dependencies that authenticate session tokens for owner-scoped and account-scoped access.
- `require_account_write` requires an account-bound CSRF proof before scoped writes. It carries no instance privilege.
- `require_owner_write` and `_authorize_owner_write` check the owner session, the same-origin policy, and the session-bound signed CSRF proof.

Sources: [core/auth/dependencies.py:93-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L93-L106) [core/auth/dependencies.py:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L149-L149) [core/auth/dependencies.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L157-L157) [core/auth/dependencies.py:165-186](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L165-L186) [core/auth/dependencies.py:189-189](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L189-L189) [core/auth/dependencies.py:199-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L199-L218)

## Data and State

The component persists its state in four ORM models: `Owner`, `AuthSession`, `GoogleIdentity`, and `AccountDeletionOperation`. `Owner` is the account row. It holds the password hash, `account_state` (default `active`), `default_workspace_id`, and the email verification fields. `AuthSession` stores hashed session tokens and CSRF hashes, along with expiry and reauthentication timestamps. `GoogleIdentity` links an owner to an OAuth issuer and subject. `AccountDeletionOperation` tracks a resumable erasure job, including its status, phase, JSON `cursor`, retry time, and receipt hash.

Sources: [core/auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62); [core/auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82); [core/auth/models.py:85-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L85-L100); [core/auth/deletion_models.py:14-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L14-L46)

| Entity | Table | Main writers |
|---|---|---|
| Owner | `owner` | `provision_bootstrap_account_in_uow`, `provision_invited_account_in_uow`, `change_password`, `accept_account_deletion`, `finalize_account_erasure` |
| AuthSession | `auth_session` | `_login_verify`, `logout`, `auth_session`, `reauthenticate`, `revoke_session`, `revoke_other_sessions` |
| GoogleIdentity | `google_identity` | `_google_link_branch`, `google_unlink`, `provision_invited_account_in_uow` |
| AccountDeletionOperation | `account_deletion_operations` | `accept_account_deletion`, `process_account_deletion`, `recover_account_deletions` |

Sources: [core/auth/public.py:41-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L41-L54); [core/auth/public.py:352-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L352-L405); [core/auth/routes.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L414-L414); [core/auth/routes.py:1196-1196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1196-L1196); [core/auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148); [core/auth/deletion_routes.py:126-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L128); [core/auth/deletion_worker.py:123-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L123-L152)

Bootstrap and invited-owner provisioning both work inside a caller-owned unit of work. `provision_bootstrap_account_in_uow` creates owner `1` with an active state and flushes it first. It then adds the private workspace and membership, and sets `default_workspace_id` last. The helper commits nothing and issues no session, so the caller can roll back the whole unit if setup is raced. Invited-owner provisioning adds an `Owner` and a `GoogleIdentity` in the same way. Recovery of a bootstrap account reads the `Owner` by id and updates it on flush.

Sources: [core/auth/public.py:41-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L41-L54); [core/auth/public.py:352-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L352-L405); [core/auth/recovery.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L34-L34); [core/auth/recovery.py:77-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L77-L81)

Session state changes follow the request lifecycle. Login creates an `AuthSession`. Each authenticated request may update `last_seen_at`, but only when the stored value is older than `_LAST_SEEN_TOUCH_SECONDS`, which limits write frequency. Reauthentication sets `reauthenticated_at`. The CSRF endpoint rotates `csrf_hash`. Logout deletes the current session, and revoke operations delete the other sessions. Password change updates `password_hash`, deletes existing sessions, and then issues a new session. Reads such as `revalidate_account_session` and `lock_account_admission` take the session or owner row under a lock before admission.

Sources: [core/auth/routes.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L414-L414); [core/auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132); [core/auth/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L646-L646); [core/auth/routes.py:1180-1180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1180-L1180); [core/auth/routes.py:1196-1196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1196-L1196); [core/auth/routes.py:1244-1249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1244-L1249); [core/auth/routes.py:1268-1273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1268-L1273); [core/auth/routes.py:676-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L676-L688); [core/auth/public.py:141-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L141-L147); [core/auth/public.py:250-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L263)

Google account linking changes both the identity and the owner. `_google_link_branch` creates a `GoogleIdentity` only when none exists, updates its email when it differs, and sets `email_verified_at` only when the owner's email matches. It then deletes the current auth session. `google_unlink` deletes the identity row.

Sources: [core/auth/routes.py:981-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L981-L991); [core/auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148)

Account deletion is stored as a resumable operation. `accept_account_deletion` creates an `AccountDeletionOperation`, deletes the `AuthSession` rows, and sets the owner's `account_state` to `disabled`. The worker then advances the operation, saving progress with each commit. `erase_account_data` moves through named stages and keeps a checkpoint in `cursor`. The database stage erases up to 16 inventory tables per call and commits once per table. The worker's finalize step deletes auth sessions and Google identities, clears `default_workspace_id`, and deletes the `Owner`. `recover_account_deletions` reads pending operations and deletes those that are finished.

Sources: [core/auth/deletion_routes.py:126-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L128); [core/auth/deletion_routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L127-L127); [core/auth/deletion_worker.py:37-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L37-L49); [core/auth/deletion_worker.py:123-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L123-L152); [core/auth/deletion_worker.py:182-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L182-L195); [core/auth/deletion_cleanup.py:115-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L115-L151)

## Error Handling

Login attempts are rate-limited by `_allow_attempt`, which raises when the per-address count exceeds 5, or when the action is not `login` and the global count exceeds 20. `_login_precheck` also raises when `remaining` is a positive integer, so a blocked attempt is rejected before credentials are checked.

Sources: [core/auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) [core/auth/routes.py:200-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L200-L205)

`_csrf_signature` raises when no signing secret is available. `_valid_csrf` returns early with a plain `return` when the CSRF cookie or the submitted token is missing, and when `expires_at` is not in the future or is further out than `CSRF_MAX_AGE_SECONDS` allows.

Sources: [core/auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) [core/auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66) [core/auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74)

Session checks happen in `_current_session` and `_account_session`. `_current_session` raises when the row is not an instance operator. `_account_session` raises when the account is missing, or when the time since the session was last seen exceeds the idle timeout in `idle_hours`.

Sources: [core/auth/dependencies.py:104-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L104-L105) [core/auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130) [core/auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140)

`accept_account_deletion` enforces several preconditions, and each failure raises. It rejects the request when the deletion token is `None`, when `verify_password` does not match `body.current_password`, when blockers are present, and when an existing deletion request already exists.

Sources: [core/auth/deletion_routes.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L100-L101) [core/auth/deletion_routes.py:104-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L104-L110) [core/auth/deletion_routes.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L112-L113) [core/auth/deletion_routes.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L115-L116)

`process_account_deletion` raises when the operation is missing, when its phase, cursor, or status does not match the expected values (status must be `running`), when `account_id` or `workspace_id` is `None`, or when the database backend PID does not match the current connection.

Sources: [core/auth/deletion_worker.py:87-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L87-L90) [core/auth/deletion_worker.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L102-L103) [core/auth/deletion_worker.py:113-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L113-L119)

`normalize_account_email` rejects identifiers that are empty, longer than 320 characters, contain whitespace, or do not contain exactly one `@`. It also rejects a local part that is empty or longer than 64 characters. It raises `ValueError` in each case and performs syntax checks only, not mailbox ownership verification.

Sources: [core/auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)

Google OAuth state handling has two distinct outcomes. `_consume_google_state` raises an HTTP 503 when Redis fails or does not respond within the 2-second bound, so a lost state is not mistaken for a replay. A missing, oversized, or malformed state payload returns `None` instead of raising.

Sources: [core/auth/routes.py:996-1015](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L996-L1015)

`_google_link_branch` rejects linking when the owner ID is not an integer, when the Google subject is already bound to a different owner, when the owner or auth session cannot be locked, or when the session hash or active account check fails. It also rejects when the identity conflicts with the subject or issuer. In these cases it rolls back and returns `None`. The exception is a malformed owner ID, which returns `None` without a rollback because no locks are held. Recent reauthentication is enforced through `_require_recent_reauthentication`, which may raise an `HTTPException`.

Sources: [core/auth/routes.py:925-993](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L925-L993)
