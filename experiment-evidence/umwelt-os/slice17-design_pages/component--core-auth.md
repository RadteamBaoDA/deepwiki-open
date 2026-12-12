# Core Auth Component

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

The Core Auth Component handles authentication, session management, first-run owner setup, Google OAuth sign-in, and staged, resumable erasure of account data. It is the backend for how a visitor becomes an authenticated owner and how that owner's account is later removed.

Sources: [core/auth/routes.py:242-283](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L242-L283)

In the repository, the component lives under `core/auth/`, which is one of the nine folders in `core/`. Its main entry points are in `core/auth/routes.py`, where `setup_status` and `create_owner` run first-run bootstrap and `login` handles password sign-in. Other parts of the application, such as the goal and task modules under `modules/`, depend on this component to establish the signed-in owner.

Sources: [core/auth/routes.py:242-283](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L242-L283)

## Responsibilities

- Runs first-run owner bootstrap, reporting setup status and creating the owner account through `setup_status` and `create_owner`.
  Sources: [core/auth/routes.py:242-283](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L242-L283)

- Handles password login with per-address attempt throttling and per-account backoff, using `login`, `_login_verify`, and `_allow_attempt`.
  Sources: [core/auth/routes.py:294-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L332)

- Verifies passwords with Argon2 through `verify_password` and `verify_login_password`, running a dummy check for missing accounts to reduce timing differences.
  Sources: [core/auth/service.py:1-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/service.py#L1-L32)

- Provides Google OAuth sign-in, account linking, and invitation enrollment, with an OpenID Connect client built by `google_client`.
  Sources: [core/auth/routes.py:335-417](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L335-L417) and [core/auth/google.py:1-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google.py#L1-L25)

- Issues CSRF tokens and cookies that protect auth requests.
  Sources: [core/auth/routes.py:92-92](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L92-L92)

- Admits sessions and revalidates them against expiry, idle limits, and complete active identity through `_account_session` and `revalidate_account_session`.
  Sources: [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146) and [core/auth/public.py:129-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L129-L156)

- Accepts password-confirmed account deletion and exposes a browser-bound status receipt through `accept_account_deletion`, `preview_account_deletion`, and `account_deletion_status`.
  Sources: [core/auth/deletion_routes.py:1-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L1-L156)

- Authorizes erasure scope before cleanup writes with `authorize_account_erasure`, and projects deletion progress with `deletion_status`.
  Sources: [core/auth/deletion_service.py:1-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L1-L56)

- Carries out staged, resumable erasure: `process_account_deletion` advances one stage under an advisory lock, and `finalize_account_erasure` removes sessions, Google identities, and the owner record after cleanup.
  Sources: [core/auth/deletion_worker.py:1-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L1-L202) and [core/auth/deletion_cleanup.py:181-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L181-L240)

## Key Files and Symbols

`core/auth/routes.py` is the largest file in the component and holds the main entry points. It defines `login`, `setup_status`, `create_owner`, and `require_account`, along with `normalize_account_email`, `hash_password`, `verify_login_password`, and `google_client`. It also contains the provisioning helpers `provision_bootstrap_account_in_uow` and `provision_invited_account_in_uow`, the session check `revalidate_account_session`, and the `AccountSessionRef` type. For erasure, it defines `authorize_account_erasure`, `erase_account_data`, `ErasureProgress`, `accept_account_deletion`, and `account_deletion_status`. It also defines `recover_account_deletions` and `recover_bootstrap_account_in_uow`.

Sources: [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277) [core/auth/routes.py:235-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L235-L238) [core/auth/routes.py:242-283](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L242-L283) [core/auth/routes.py:294-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L332) [core/auth/routes.py:335-417](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L335-L417)

`core/auth/deletion_auxiliary.py` holds `erase_auxiliary_data`, which erases account-owned Redis caches, OAuth cleanup state, and in-process discovery hints. It works in bounded pages and runs after a PostgreSQL checkpoint phase. It returns a continuation cursor that stores only numeric SCAN progress and a checkpoint marker. The helper `_owned_cache_key` decides whether a cache key belongs to the account being erased.

Sources: [core/auth/deletion_auxiliary.py:1-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L1-L109) [core/auth/deletion_auxiliary.py:54-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L54-L109) [core/auth/deletion_auxiliary.py:19-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L19-L51)

`core/auth/deletion_cleanup.py` contains `_table_owner`. It resolves which registered module contract owns a table, without importing that module's private models. If no owner is found, it raises `ValueError`.

Sources: [core/auth/deletion_cleanup.py:63-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L63-L68)

`core/auth/deletion_worker.py` contains `recover_account_deletions`, which runs at startup and every thirty seconds. Each sweep runs at most four stages. Failed operations keep their status and original authority, so they are retried rather than dropped. Succeeded records are purged after they expire, which happens seven days after completion.

Sources: [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202)

`core/auth/public.py` contains `authenticated_session_ref`. It returns the exact actor and session locator that `require_account` established for the current request. The function carries no bearer token and does not prove that the session is still valid. Protected publications pass the returned reference to `lock_access_fence`. If authentication is missing or mismatched, it raises a 401.

Sources: [core/auth/public.py:183-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L183-L204)

`core/auth/models.py` defines the SQLAlchemy ORM models for owner accounts, persisted owner sessions, and Google identity links. Its constraints and indexes enforce normalized emails, valid account states, and workspace ownership.

Sources: [core/auth/models.py:1-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L1-L100)

`core/auth/recovery.py` contains `recover_bootstrap_account_in_uow`. It is host-only and restores the sanitized bootstrap owner tombstone, account 1. It stages a new password and a default workspace in the caller's unit of work. It refuses to continue if the tombstone or cleanup checks fail.

Sources: [core/auth/recovery.py:1-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L1-L81) [core/auth/recovery.py:16-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L16-L81)

`core/auth/deletion_models.py` defines the model for account deletion operations. Each operation binds an opaque receipt to the original account and workspace scope until erasure completes. After completion, only the status is kept.

Sources: [core/auth/deletion_models.py:1-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L1-L46)

`core/auth/google_schemas.py` defines the Pydantic schemas for Google OAuth start, status, and password reauthentication. Field constraints on the request models provide API-layer validation.

Sources: [core/auth/google_schemas.py:1-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L1-L27)

`core/auth/__init__.py` is the package entry point. It contains no symbols of its own.

Sources: [core/auth/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/__init__.py#L1-L1)

## Interfaces and Dependencies

The component exposes 18 HTTP endpoints under `/api/v1/auth`. They cover login and logout, CSRF tokens, first-run owner setup, session listing and revocation, password and reauthentication, Google OAuth, and account deletion.

| Method | Path | Handler | Source |
|---|---|---|---|
| GET | `/api/v1/auth/setup-status` | `setup_status` | [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) |
| POST | `/api/v1/auth/setup` | `create_owner` | [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) |
| GET | `/api/v1/auth/csrf` | `csrf` | [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) |
| POST | `/api/v1/auth/login` | `login` | [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) |
| POST | `/api/v1/auth/reauthenticate` | `reauthenticate` | [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) |
| GET | `/api/v1/auth/google/status` | `google_status` | [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) |
| POST | `/api/v1/auth/google/start` | `google_start` | [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) |
| GET | `/api/v1/auth/google/callback` | `google_callback` | [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) |
| POST | `/api/v1/auth/google/unlink` | `google_unlink` | [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) |
| POST | `/api/v1/auth/password` | `change_password` | [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651) |
| GET | `/api/v1/auth/session` | `auth_session` | [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) |
| POST | `/api/v1/auth/logout` | `logout` | [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) |
| GET | `/api/v1/auth/sessions` | `list_sessions` | [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) |
| POST | `/api/v1/auth/sessions/revoke-others` | `revoke_other_sessions` | [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) |
| DELETE | `/api/v1/auth/sessions/{session_id}` | `revoke_session` | [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) |
| GET | `/api/v1/auth/account/deletion-preview` | `preview_account_deletion` | [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) |
| POST | `/api/v1/auth/account/deletion` | `accept_account_deletion` | [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85) |
| GET | `/api/v1/auth/account/deletion-status` | `account_deletion_status` | [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) |

Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235); [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242); [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287); [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295); [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631); [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618); [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699); [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032); [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134); [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651); [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154); [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187); [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209); [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238); [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257); [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59); [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85); [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)

The routes depend on FastAPI dependencies defined in `core/auth/dependencies.py`. `require_account` and `require_owner` resolve the authenticated `AuthSession`. `require_account_write` and `require_owner_write` add origin and CSRF checks for write requests. `require_account_write` carries no instance privilege, and `require_owner_write` delegates to `_authorize_owner_write`, which also validates the session-bound CSRF proof. Each dependency returns the authenticated `AuthSession` or raises an `HTTPException` with status 401 or 403.

Sources: [core/auth/dependencies.py:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L149-L149); [core/auth/dependencies.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L157-L157); [core/auth/dependencies.py:165-186](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L165-L186); [core/auth/dependencies.py:189-189](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L189-L189); [core/auth/dependencies.py:199-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L199-L218)

The dependencies rely on the following internal helpers:

- `_current_session` accepts only complete, active bootstrap sessions for legacy auth paths. Non-bootstrap identities are rejected even when the rollout flag is enabled, so account-scoped endpoints must use `require_account`.
- `is_instance_operator` identifies bootstrap operators.
- `_origin_allowed` enforces the origin policy.
- `_csrf_signature` signs the CSRF token with a key derived by `derive_key`, using the `csrf_signing_secret` setting. It fails closed with status 503 when that secret is not configured.
- `_valid_csrf` checks the cookie shape, the expiry window, the submitted token, and the signature with a constant-time comparison.

Sources: [core/auth/dependencies.py:25-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L25-L25); [core/auth/dependencies.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L49-L49); [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60); [core/auth/dependencies.py:63-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L63-L77); [core/auth/dependencies.py:88-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L88-L88); [core/auth/dependencies.py:93-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L93-L106)

The component reads its configuration from `request.app.state.settings`, which is typed as `Settings`. It also uses the `get_session` dependency to obtain an `AsyncSession` for each request.

Sources: [core/auth/dependencies.py:157-186](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L157-L186); [core/auth/dependencies.py:199-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L199-L218)

## Data and State

The component keeps its state in four SQLAlchemy-mapped tables: `owner`, `auth_session`, `google_identity`, and `account_deletion_operations`. The `Owner` row holds the password hash, optional email, `account_state` (default `active`), `default_workspace_id`, and email verification fields. `AuthSession` stores hashed tokens (`token_hash`, `csrf_hash`) with `expires_at`, `last_seen_at`, and `reauthenticated_at`. `GoogleIdentity` links an owner to an external `issuer` and `subject`, and `AccountDeletionOperation` tracks a staged erasure with `status`, `phase`, `cursor`, `error_code`, and `next_attempt_at`.

Sources: [core/auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62) [core/auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82) [core/auth/models.py:85-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L85-L100) [core/auth/deletion_models.py:14-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L14-L46)

First-run setup creates the owner in one caller-owned unit. `provision_bootstrap_account_in_uow` adds `Owner` with id 1, flushes it, provisions the default workspace, and then sets `default_workspace_id`. The helper commits nothing, so the caller can roll back the whole unit if setup competes with another request. `recover_bootstrap_account_in_uow` later reads the owner and updates it on recovery.

Sources: [core/auth/public.py:41-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L41-L54) [core/auth/recovery.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L34-L34) [core/auth/recovery.py:77-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L77-L81)

Sessions change through login, logout, password change, and reauthentication. Login creates an `AuthSession` in `_login_verify`. `logout` deletes the row, and `change_password` deletes existing sessions and creates a new one while updating `Owner.password_hash`. `reauthenticate` sets `reauthenticated_at`. `_account_session` refreshes `last_seen_at` only when the stored value is older than `_LAST_SEEN_TOUCH_SECONDS`, which limits write frequency on every request. `revoke_session` and `revoke_other_sessions` delete rows directly.

Sources: [core/auth/routes.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L414-L414) [core/auth/routes.py:1196-1196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1196-L1196) [core/auth/routes.py:676-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L676-L688) [core/auth/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L646-L646) [core/auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132) [core/auth/routes.py:1244-1249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1244-L1249) [core/auth/routes.py:1268-1273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1268-L1273)

Google sign-in linking writes to `GoogleIdentity` and `Owner`. `_google_link_branch` creates an identity when none exists, updates its email on a match, and sets `email_verified_at` only when the owner's email equals the linked email. It also deletes the current auth session. `google_unlink` deletes the identity. Provisioning an invited owner creates both an `Owner` and a `GoogleIdentity` through `provision_invited_account_in_uow`.

Sources: [core/auth/routes.py:981-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L981-L991) [core/auth/routes.py:985-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L985-L985) [core/auth/routes.py:988-988](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L988-L988) [core/auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148) [core/auth/public.py:386-397](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L386-L397)

Account deletion is staged. `accept_account_deletion` creates an `AccountDeletionOperation`, deletes all `AuthSession` rows for the account, and sets `account_state` to `disabled`. The worker `process_account_deletion` advances the operation and commits each step, and `recover_account_deletions` reads and removes operations as needed. `erase_account_data` moves through named stages. `_erase_database_stage` processes up to 16 inventory tables per call, using one session and one commit per table, and stores its checkpoint as an index into `account_erasure_tables()`. When all tables are processed, it moves to the `references` stage. `finalize_account_erasure` deletes the account's sessions and Google identities, clears `default_workspace_id`, and finally deletes the `Owner`.

Sources: [core/auth/deletion_routes.py:126-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L128) [core/auth/deletion_routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L127-L127) [core/auth/deletion_worker.py:123-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L123-L125) [core/auth/deletion_worker.py:136-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L136-L152) [core/auth/deletion_worker.py:182-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L182-L195) [core/auth/deletion_cleanup.py:115-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L115-L151) [core/auth/deletion_worker.py:37-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L37-L49)

## Error Handling

Input and state checks in this component fail in three ways: they raise an exception, they return early with no value, or they return `None` and roll back any open locks. The sections below group the guards by area.

Login attempts are rate-limited by `_allow_attempt`, which raises when the per-address count exceeds 5, or when the action is not `"login"` and the global count exceeds 20. `_login_precheck` raises when `remaining` is a positive integer, which blocks the login while the wait is still active.

Sources: [core/auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) [core/auth/routes.py:200-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L200-L205)

CSRF validation has two layers. `_csrf_signature` raises when no signing secret is configured. `_valid_csrf` returns early, without raising, when either the cookie or the submitted token is missing, or when `expires_at` is already past or further in the future than `CSRF_MAX_AGE_SECONDS` allows.

Sources: [core/auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) [core/auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66) [core/auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74)

Session admission is guarded in two places. `_current_session` raises when the session row is not an instance operator. `_account_session` raises when the account no longer exists, or when the session has been idle for longer than `idle_hours`.

Sources: [core/auth/dependencies.py:104-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L104-L105) [core/auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140) [core/auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130)

`accept_account_deletion` checks four conditions before it stages a deletion, and each one raises. It rejects a missing deletion token, a wrong current password (checked with `verify_password`), an existing deletion request for the same account, and any remaining blockers.

Sources: [core/auth/deletion_routes.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L100-L101) [core/auth/deletion_routes.py:104-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L104-L110) [core/auth/deletion_routes.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L112-L113) [core/auth/deletion_routes.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L115-L116)

`process_account_deletion` guards the resumable erasure worker. It raises when the operation is missing, or when its phase, cursor, or status no longer matches the expected `"running"` state. It also raises when the operation has no `account_id` or `workspace_id`, and when the database backend PID does not match the expected `backend_pid`, which stops a stale worker from continuing.

Sources: [core/auth/deletion_worker.py:113-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L113-L119) [core/auth/deletion_worker.py:87-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L87-L90) [core/auth/deletion_worker.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L102-L103)

`normalize_account_email` rejects identifiers that are empty, longer than 320 characters, contain whitespace, or do not contain exactly one `@`. It also rejects a local part that is empty or longer than 64 characters, or a missing domain. It raises `ValueError("Invalid email identifier")`. The function only checks syntax and never verifies mailbox ownership.

Sources: [core/auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)

`_consume_google_state` atomically takes the stored OAuth state. If Redis raises a `RedisError`, or the call exceeds the 2-second bound, it raises HTTP 503 with "Authentication is temporarily unavailable". This keeps a lost state from being mistaken for a replay. If the state is absent, longer than 256 characters, or its stored value is not valid JSON, the function returns `None` instead of raising.

Sources: [core/auth/routes.py:996-1015](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L996-L1015)

`_google_link_branch` links a Google identity only when every ownership check passes. It returns `None` and rolls back the session when the owner id is not an integer (or is a boolean), when the Google subject is already linked to a different owner, when the owner or the auth session cannot be locked, when the auth session token does not match the transaction, or when the account is no longer active. It also returns `None` when the subject or the owner's identity is bound to a different issuer or subject. `_require_recent_reauthentication` may raise `HTTPException` before the link is applied, and the caller handles that with a rollback.

Sources: [core/auth/routes.py:925-993](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L925-L993)

`account_id_for_email` adds no guard of its own. It calls `normalize_account_email` first, so malformed identifiers fail there, and it returns `None` when no owner matches. It performs no locking and discloses no credential or account state.

Sources: [core/auth/public.py:283-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L283-L287)
