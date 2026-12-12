# Core Auth (core/auth)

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

`core/auth` is the authentication, session, OAuth, and account lifecycle layer of the owner-scoped goal and task workspace. It handles password login with attempt throttling and per-account backoff, which are stored in Redis. It also covers owner bootstrap, Google sign-in linking, CSRF and origin checks, and resumable account erasure.

Sources: [core/auth/routes.py:294-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L332) [core/auth/deletion_auxiliary.py:1-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L1-L109)

Within the repository, this component is the backend module that supports the rest of the workspace. The web frontend (`apps/web`) and the goal and task modules (`modules/goals`, `modules/tasks`) rely on it for sign-in, session handling, and account lifecycle. The component exposes its HTTP interface through `core/auth/routes.py` for session, login, Google OAuth, password, and owner setup endpoints, and through `core/auth/deletion_routes.py` for account deletion. Its internal state, such as session persistence, stays private to the module.

Sources: [core/auth/deletion_auxiliary.py:1-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L1-L109) [core/auth/routes.py:181-181](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L181-L181)

## Responsibilities

- Authenticates visitors with password login, protected by per-address attempt throttling and per-account login backoff in Redis (`login`, `_login_verify`, `_allow_attempt`, `_login_keys`).
Sources: [core/auth/routes.py:294-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L332) [core/auth/routes.py:181-181](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L181-L181)

- Runs owner bootstrap, so a visitor can check whether initial setup is complete and create the first owner (`setup_status`, `create_owner`).
Sources: [core/auth/routes.py:242-283](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L242-L283)

- Handles Google OAuth sign-in, account linking, and unlinking of Google identities, using a PKCE S256 OpenID Connect client (`google_start`, `google_unlink`, `google_client`).
Sources: [core/auth/routes.py:699-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L699-L699) [core/auth/routes.py:1134-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1134-L1134) [core/auth/google.py:11-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google.py#L11-L25)

- Issues CSRF tokens and checks them on protected requests, including origin-related cookie checks (`_new_csrf`, `_lock_owner_session`).
Sources: [core/auth/routes.py:92-92](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L92-L92), [core/auth/routes.py:496-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L496-L542), [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146)

- Lists sessions for the signed-in user, changes passwords, and requires a successful password check within the preceding five minutes for sensitive actions (`auth_session`, `change_password`, `_require_recent_reauthentication`).
Sources: [core/auth/routes.py:1154-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1154-L1154) [core/auth/routes.py:651-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L651-L651) [core/auth/routes.py:425-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L425-L430)

- Provides password-confirmed account deletion, with a preview, an HTTP-only browser-bound receipt cookie, and status polling (`preview_account_deletion`, `accept_account_deletion`, `account_deletion_status`).
Sources: [core/auth/deletion_routes.py:1-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L1-L156) [core/auth/deletion_routes.py:36-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L36-L39)

- Recovers account erasure durably: authorizes each stage, advances it under an advisory lock, and finalizes by removing sessions, Google identities, and the owner record, or by resetting bootstrap account 1 to a tombstone (`authorize_account_erasure`, `process_account_deletion`, `finalize_account_erasure`, `recover_account_deletions`).
Sources: [core/auth/deletion_service.py:15-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L15-L39) [core/auth/deletion_worker.py:60-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L60-L163) [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57) [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202)

## Key Files and Symbols

`core/auth/deletion_auxiliary.py` erases account-owned Redis caches, OAuth cleanup state, and in-process discovery hints in bounded pages, after a PostgreSQL checkpoint phase. The main symbol is `erase_auxiliary_data`. Its continuation cursor holds only numeric SCAN progress and a checkpoint marker.
Sources: [core/auth/deletion_auxiliary.py:1-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L1-L109); [core/auth/deletion_auxiliary.py:54-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L54-L109); [core/auth/deletion_auxiliary.py:19-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L19-L51)

`_owned_cache_key` decides whether a cache key belongs to the account being erased. It takes a key, an `AccountErasureScope`, and a set of mailboxes, and returns a `bool`.
Sources: [core/auth/deletion_auxiliary.py:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L19-L19)

`_table_owner` in `core/auth/deletion_cleanup.py` resolves which registered module contract owns a table, without importing that module's private models. If no registered owner claims the table, it raises `ValueError`.
Sources: [core/auth/deletion_cleanup.py:63-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L63-L68)

`recover_account_deletions` in `core/auth/deletion_worker.py` runs at startup and every thirty seconds to recover lost enqueues and purge expired receipts. Each sweep runs at most four stages. Failed operations keep their status and original authority, and only succeeded records expire, after seven days.
Sources: [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202)

`core/auth/models.py` defines the SQLAlchemy ORM models for owner accounts, persisted owner sessions, and Google identity links. Its constraints and indexes enforce normalized emails, valid account states, and workspace ownership.
Sources: [core/auth/models.py:1-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L1-L100)

`core/auth/deletion_models.py` defines the SQLAlchemy model for account deletion operations. Each operation binds an opaque receipt to the original account and workspace scope until erasure. After completion, only the status is kept.
Sources: [core/auth/deletion_models.py:1-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L1-L46)

`recover_bootstrap_account_in_uow` in `core/auth/recovery.py` is a host-only recovery path for the sanitized bootstrap owner tombstone (account 1). It stages a new password and a default workspace in the caller's unit of work, and it refuses to proceed if the tombstone or cleanup checks fail.
Sources: [core/auth/recovery.py:1-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L1-L81); [core/auth/recovery.py:16-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L16-L81)

`authenticated_session_ref` in `core/auth/public.py` detaches the exact actor and session locator set by `require_account` on the current request. It carries no bearer token and proves no later validity. Missing or mismatched authentication raises a 401 `HTTPException`.
Sources: [core/auth/public.py:183-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L183-L204)

`core/auth/google_schemas.py` defines Pydantic request and response schemas for Google OAuth start, status, and password reauthentication. Field constraints on the request models act as API-layer validation.
Sources: [core/auth/google_schemas.py:1-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L1-L27)

`core/auth/__init__.py` is a one-line package marker with no key symbols.
Sources: [core/auth/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/__init__.py#L1-L1)

## Interfaces and Dependencies

The component exposes its HTTP interface through two route modules. `core/auth/routes.py` provides session, login, Google OAuth, password, and owner setup endpoints. `core/auth/deletion_routes.py` provides the account deletion preview, acceptance, and status endpoints.

| Method | Path | Handler |
|---|---|---|
| GET | `/api/v1/auth/csrf` | `csrf` |
| GET | `/api/v1/auth/setup-status` | `setup_status` |
| POST | `/api/v1/auth/setup` | `create_owner` |
| POST | `/api/v1/auth/login` | `login` |
| GET | `/api/v1/auth/session` | `auth_session` |
| POST | `/api/v1/auth/logout` | `logout` |
| GET | `/api/v1/auth/sessions` | `list_sessions` |
| DELETE | `/api/v1/auth/sessions/{session_id}` | `revoke_session` |
| POST | `/api/v1/auth/sessions/revoke-others` | `revoke_other_sessions` |
| POST | `/api/v1/auth/reauthenticate` | `reauthenticate` |
| POST | `/api/v1/auth/password` | `change_password` |
| POST | `/api/v1/auth/google/start` | `google_start` |
| GET | `/api/v1/auth/google/callback` | `google_callback` |
| GET | `/api/v1/auth/google/status` | `google_status` |
| POST | `/api/v1/auth/google/unlink` | `google_unlink` |
| GET | `/api/v1/auth/account/deletion-preview` | `preview_account_deletion` |
| POST | `/api/v1/auth/account/deletion` | `accept_account_deletion` |
| GET | `/api/v1/auth/account/deletion-status` | `account_deletion_status` |

Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235); [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242); [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295); [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154); [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187); [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209); [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257); [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238); [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631); [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651); [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699); [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032); [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618); [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134); [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59); [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85); [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137); [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287)

The component depends on helpers in `core/auth/dependencies.py`. These helpers provide key derivation (`derive_key`), CSRF signing and validation (`_csrf_signature`, `_valid_csrf`), origin checks (`_origin_allowed`), and token hashing (`_hash`). They also provide the FastAPI guards that other modules use to protect their routes. `require_owner` and `require_account` resolve the authenticated `AuthSession`. `require_owner_write` and `require_account_write` add origin and CSRF checks for write requests. `_authorize_owner_write` applies the same checks for owner writes. `is_instance_operator` identifies bootstrap operators. The guards depend on the `get_session` database dependency and on the `Settings` object stored in `request.app.state`.

Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218); [core/auth/dependencies.py:25-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L25-L34); [core/auth/dependencies.py:37-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L37-L41); [core/auth/dependencies.py:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L44-L44); [core/auth/dependencies.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L49-L49); [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60); [core/auth/dependencies.py:63-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L63-L77); [core/auth/dependencies.py:88-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L88-L88); [core/auth/dependencies.py:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L149-L149); [core/auth/dependencies.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L157-L157); [core/auth/dependencies.py:165-186](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L165-L186); [core/auth/dependencies.py:189-189](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L189-L189); [core/auth/dependencies.py:199-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L199-L218)

`_current_session` is a legacy resolver. It accepts only complete, active bootstrap sessions, and it rejects non-bootstrap identities even when the rollout flag is enabled. Account-scoped endpoints must use `require_account` instead.

Sources: [core/auth/dependencies.py:93-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L93-L106)

## Data and State

The component persists its state in four tables. `Owner` (table `owner`) holds the account, with `password_hash`, `email`, `account_state` (default `active`), `default_workspace_id`, and `email_verified_at`. `AuthSession` (table `auth_session`) stores the hashed session token in `token_hash`, along with `csrf_hash`, `reauthenticated_at`, `expires_at`, and `last_seen_at`. `GoogleIdentity` (table `google_identity`) links an owner to an external identity through `issuer`, `subject`, and `email`. `AccountDeletionOperation` (table `account_deletion_operations`) tracks a resumable erasure with `status` and `phase` (both default `queued`), a `cursor` dict, `error_code`, `next_attempt_at`, and `expires_at`.

Sources: [core/auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62) [core/auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82) [core/auth/models.py:85-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L85-L100) [core/auth/deletion_models.py:14-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L14-L46)

Account creation writes the owner first. `provision_bootstrap_account_in_uow` adds `Owner` with `account_state="active"`, flushes it, then provisions the default workspace and sets `default_workspace_id`. It commits nothing, so the caller can roll back the whole unit if setup competes. `provision_invited_account_in_uow` creates an `Owner` and a `GoogleIdentity` in the same way. `recover_bootstrap_account_in_uow` reads the `Owner` and updates it with a flush.

Sources: [core/auth/public.py:41-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L41-L54) [core/auth/public.py:386-397](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L386-L397) [core/auth/recovery.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L34-L34) [core/auth/recovery.py:77-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L77-L81)

Session state changes through several paths. Login adds an `AuthSession`, and logout deletes it. `change_password` updates `owner.password_hash`, deletes the existing sessions, and adds a new one. `reauthenticate` sets `reauthenticated_at`. The `auth_session` route updates `csrf_hash`. Session revocation for a single session or for all other sessions deletes `AuthSession` rows.

Sources: [core/auth/routes.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L414-L414) [core/auth/routes.py:1196-1196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1196-L1196) [core/auth/routes.py:676-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L676-L688) [core/auth/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L646-L646) [core/auth/routes.py:1180-1180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1180-L1180) [core/auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132) [core/auth/routes.py:1244-1249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1244-L1249) [core/auth/routes.py:1268-1273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1268-L1273)

Google linking follows a branch that depends on existing state. If no `GoogleIdentity` exists, `_google_link_branch` creates one. Otherwise it updates `identity.email`. When the Google email matches the owner's email, it sets `owner.email_verified_at`. It then deletes the current `AuthSession`. `google_unlink` deletes the `GoogleIdentity`.

Sources: [core/auth/routes.py:981-983](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L981-L983) [core/auth/routes.py:985-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L985-L985) [core/auth/routes.py:988-988](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L988-L988) [core/auth/routes.py:991-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L991-L991) [core/auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148)

Account deletion is staged across the operation record and the account. `accept_account_deletion` creates an `AccountDeletionOperation`, sets `owner.account_state` to `"disabled"`, and deletes the `AuthSession` rows. `process_account_deletion` updates the operation and commits each step. `recover_account_deletions` reads pending operations and deletes stale ones. During erasure, `_erase_database_stage` processes up to 16 inventory tables per call, using one session and one commit per table. Its checkpoint is stored in `cursor["table"]`. `finalize_account_erasure` clears `owner.default_workspace_id`, deletes the `AuthSession` and `GoogleIdentity` rows, and finally deletes the `Owner`.

Sources: [core/auth/deletion_routes.py:126-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L128) [core/auth/deletion_routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L127-L127) [core/auth/deletion_worker.py:123-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L123-L125) [core/auth/deletion_worker.py:136-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L136-L152) [core/auth/deletion_worker.py:182-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L182-L184) [core/auth/deletion_worker.py:187-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L187-L195) [core/auth/deletion_cleanup.py:115-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L115-L151) [core/auth/deletion_worker.py:37-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L37-L49)

## Error Handling

Login attempts are rate-limited by `_allow_attempt`, which throws and exits by raising when a single address has more than 5 attempts, or when any non-login action exceeds a global count of 20. `_login_precheck` also raises while a login lockout remains active, so a locked-out client is rejected before credentials are checked.
Sources: [core/auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) [core/auth/routes.py:200-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L200-L205)

CSRF protection has two paths. `_csrf_signature` raises when no signing secret is configured. `_valid_csrf` returns early, without raising, when the cookie or the submitted token is missing, and when the token's `expires_at` is already past or lies beyond `CSRF_MAX_AGE_SECONDS` from now.
Sources: [core/auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) [core/auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66) [core/auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74)

Session guards reject stale or unauthorized state. `_current_session` raises when the session row does not belong to an instance operator. `_account_session` raises when the account no longer exists, or when the session has been idle longer than `idle_hours`.
Sources: [core/auth/dependencies.py:104-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L104-L105) [core/auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130) [core/auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140)

Account deletion is guarded at each step. `accept_account_deletion` raises when the deletion token is missing, when `verify_password` rejects the supplied current password, when blockers prevent deletion, or when a deletion request already exists. `process_account_deletion` raises when the operation is missing or its phase, cursor, or status does not match the expected running state, when the operation lacks an account or workspace identifier, and when the database backend PID does not match the recorded one.
Sources: [core/auth/deletion_routes.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L100-L101) [core/auth/deletion_routes.py:104-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L104-L110) [core/auth/deletion_routes.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L112-L113) [core/auth/deletion_routes.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L115-L116) [core/auth/deletion_worker.py:87-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L87-L90) [core/auth/deletion_worker.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L102-L103) [core/auth/deletion_worker.py:113-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L113-L119)

`normalize_account_email` validates identifier syntax before any lookup. It raises `ValueError` for identifiers longer than 320 characters, identifiers without exactly one `@`, identifiers containing whitespace, and identifiers with an empty or over-long local part (more than 64 characters). It checks syntax only and does not verify mailbox ownership.
Sources: [core/auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)

Google OAuth callbacks have their own guards. `_consume_google_state` raises an HTTP 503 when Redis fails or does not answer within 2 seconds, so a lost state is not mistaken for a replay. It returns `None`, without raising, when the state is absent, longer than 256 characters, or malformed.
Sources: [core/auth/routes.py:996-1015](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L996-L1015)

It also requires recent password reauthentication, and this check may raise an `HTTPException`.
Sources: [core/auth/routes.py:925-993](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L925-L993)
