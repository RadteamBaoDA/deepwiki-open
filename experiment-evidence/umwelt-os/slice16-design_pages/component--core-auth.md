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

The Core Auth Package sits in the backend under `core/auth`, separate from the domain modules for goals and tasks. It handles owner bootstrap and first-run setup, password and Google OAuth sign-in, session and CSRF handling, and account deletion. Deletion is resumable and authorized. Its HTTP interface is served under `/api/v1/auth`.

Sources: [core/auth/routes.py:242-283](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L242-L283); [core/auth/deletion_routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py)

The package sets up the bootstrap owner identity during first-run setup, through `setup_status` and `create_owner`. The owner, session, and Google identity records it manages are what the goal and task features rely on for owner-scoped access.

Sources: [core/auth/routes.py:242-283](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L242-L283); [core/auth/deletion_auxiliary.py:1-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L1-L109); [core/auth/deletion_auxiliary.py:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L19-L19); [core/auth/deletion_auxiliary.py:54-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L54-L109)

## Responsibilities

- Runs owner bootstrap and first-run setup through `setup_status` and `create_owner`.
  Sources: [core/auth/routes.py:242-283](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L242-L283)

- Handles password login through `login`, `_login_verify`, and `_login_precheck`, with per-address attempt throttling (`_allow_attempt`) and per-account backoff in Redis (`_login_keys`).
  Sources: [core/auth/routes.py:294-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L332); [core/auth/routes.py:181-181](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L181-L181)

- Hashes and verifies passwords with Argon2 via `hash_password` and `verify_login_password`. Login always runs one Argon2 check, using a dummy hash when the account is missing, to reduce timing differences.
  Sources: [core/auth/service.py:1-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/service.py#L1-L32)

- Supports Google OpenID Connect sign-in, account linking, and invitation enrollment through `google_start` and the `/google/callback` route, using a PKCE S256 client built by `google_client`.
  Sources: [core/auth/routes.py:335-417](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L335-L417); [core/auth/routes.py:699-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L699-L699); [core/auth/routes.py:1031-1031](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1031); [core/auth/google.py:1-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google.py#L1-L25)

- Manages sessions and CSRF. It issues sessions with `_issue_auth_session`, checks them with `_account_session` (including the idle timeout), issues CSRF tokens with `_new_csrf`, and ends sessions through `logout`.
  Sources: [core/auth/routes.py:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L800-L800); [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146); [core/auth/routes.py:92-92](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L92-L92); [core/auth/routes.py:1187-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1187-L1187)

- Requires recent reauthentication for sensitive changes. `_require_recent_reauthentication` demands a successful owner password check within five minutes before `change_password` runs.
  Sources: [core/auth/routes.py:425-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L425-L430); [core/auth/routes.py:631-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L631-L631); [core/auth/routes.py:651-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L651-L651)

- Provides password-confirmed account deletion. `preview_account_deletion` and `accept_account_deletion` handle the request, and `account_deletion_status` lets the client poll progress through a browser-bound receipt cookie.
  Sources: [core/auth/deletion_routes.py:1-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L1-L156); [core/auth/deletion_routes.py:36-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L36-L39); [core/auth/deletion_routes.py:42-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L42-L42)

- Performs resumable, authorized erasure. `authorize_account_erasure` checks the durable scope, `process_account_deletion` advances one stage under an advisory lock, `recover_account_deletions` sweeps pending operations, and `finalize_account_erasure` removes sessions, Google identities, and the owner record, or keeps account 1 as a tombstone.
  Sources: [core/auth/deletion_service.py:15-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L15-L39); [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57); [core/auth/deletion_worker.py:60-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L60-L163); [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202)

- Exposes account checks to other modules through `get_active_account`, `revalidate_owner_session`, and `lock_account_lifecycle`. These checks fail closed on disabled or incomplete accounts.
  Sources: [core/auth/public.py:57-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L57-L109); [core/auth/public.py:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L112-L112); [core/auth/public.py:300-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L300-L349)

## Key Files and Symbols

`core/auth/deletion_auxiliary.py` erases account-owned Redis caches, OAuth cleanup state, and in-process discovery hints in bounded pages, after a PostgreSQL checkpoint phase. Its key symbols are `erase_auxiliary_data`, which runs the paged erasure, and `_owned_cache_key`, which decides whether a cache key belongs to the account's erasure scope. The continuation cursor it returns holds only numeric SCAN progress and a checkpoint marker.
Sources: [core/auth/deletion_auxiliary.py:1-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L1-L109); [core/auth/deletion_auxiliary.py:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L19-L19); [core/auth/deletion_auxiliary.py:54-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L54-L109)

`core/auth/deletion_worker.py` contains `recover_account_deletions`, a sweep that runs at startup and every thirty seconds. Each sweep runs at most four stages. It recovers lost enqueues and purges expired receipts. Failed operations keep their status and original authority, and only terminal records expire, after seven days.
Sources: [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202)

`core/auth/recovery.py` contains `recover_bootstrap_account_in_uow`, which performs host-only recovery of the sanitized bootstrap owner tombstone (account 1). It stages a new password and default workspace in the caller's unit of work, and it refuses to proceed if the tombstone or cleanup checks fail.
Sources: [core/auth/recovery.py:1-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L1-L81); [core/auth/recovery.py:16-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L16-L81)

`core/auth/models.py` defines the SQLAlchemy ORM models for owner accounts, persisted owner sessions, and Google identity links. Its constraints and indexes enforce normalized emails, valid account states, and workspace ownership.
Sources: [core/auth/models.py:1-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L1-L100)

`core/auth/deletion_models.py` defines the SQLAlchemy model for account deletion operations. Each operation binds an opaque receipt to the original account and workspace scope until erasure. After completion, only the status is retained.
Sources: [core/auth/deletion_models.py:1-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L1-L46)

`core/auth/google_schemas.py` defines the Pydantic request and response schemas for Google OAuth start, status, and password reauthentication. Field constraints on the request models act as API-layer validation.
Sources: [core/auth/google_schemas.py:1-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L1-L27)

`core/auth/deletion_cleanup.py` contains `_table_owner`, which resolves the registered module contract that owns a given table without importing that module's private models. If no owner is registered for the table, it raises `ValueError`.
Sources: [core/auth/deletion_cleanup.py:63-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L63-L68)

`core/auth/public.py` contains `authenticated_session_ref`, which detaches the exact actor and session locator set by `require_account` on the current request. The reference carries no bearer token and does not prove later validity. Protected publications pass it to `lock_access_fence(auth_sessions=(ref,))` before taking workspace and resource locks. Missing or mismatched authentication returns 401.
Sources: [core/auth/public.py:183-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L183-L204)

`core/auth/__init__.py` is the package initializer.
Sources: [core/auth/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/__init__.py#L1-L1)

## Interfaces and Dependencies

The package exposes its HTTP interface under `/api/v1/auth`. Most endpoints are in `core/auth/routes.py`, and the account-deletion endpoints are in `core/auth/deletion_routes.py`. The table lists each provided endpoint with its method, path, and handler.

| Contract | Method | Path | Handler |
|---|---|---|---|
| `create_owner` | POST | `/api/v1/auth/setup` | `create_owner` |
| `setup_status` | GET | `/api/v1/auth/setup-status` | `setup_status` |
| `csrf` | GET | `/api/v1/auth/csrf` | `csrf` |
| `login` | POST | `/api/v1/auth/login` | `login` |
| `logout` | POST | `/api/v1/auth/logout` | `logout` |
| `reauthenticate` | POST | `/api/v1/auth/reauthenticate` | `reauthenticate` |
| `auth_session` | GET | `/api/v1/auth/session` | `auth_session` |
| `change_password` | POST | `/api/v1/auth/password` | `change_password` |
| `google_start` | POST | `/api/v1/auth/google/start` | `google_start` |
| `google_callback` | GET | `/api/v1/auth/google/callback` | `google_callback` |
| `google_status` | GET | `/api/v1/auth/google/status` | `google_status` |
| `google_unlink` | POST | `/api/v1/auth/google/unlink` | `google_unlink` |
| `list_sessions` | GET | `/api/v1/auth/sessions` | `list_sessions` |
| `revoke_session` | DELETE | `/api/v1/auth/sessions/{session_id}` | `revoke_session` |
| `revoke_other_sessions` | POST | `/api/v1/auth/sessions/revoke-others` | `revoke_other_sessions` |
| `preview_account_deletion` | GET | `/api/v1/auth/account/deletion-preview` | `preview_account_deletion` |
| `accept_account_deletion` | POST | `/api/v1/auth/account/deletion` | `accept_account_deletion` |
| `account_deletion_status` | GET | `/api/v1/auth/account/deletion-status` | `account_deletion_status` |

Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235), [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242), [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287), [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295), [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187), [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631), [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154), [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651), [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699), [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032), [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618), [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134), [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209), [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257), [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238), [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59), [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85), [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)

The package consumes FastAPI dependencies from `core/auth/dependencies.py`. These include `require_owner`, `require_account`, `require_owner_write`, and `require_account_write`, which return the authenticated `AuthSession` or raise an `HTTPException`.

Sources: [core/auth/dependencies.py:25-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L25-L25), [core/auth/dependencies.py:88-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L88-L88), [core/auth/dependencies.py:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L149-L149), [core/auth/dependencies.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L157-L157), [core/auth/dependencies.py:189-189](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L189-L189)

Write requests are guarded by origin and CSRF checks. `_authorize_owner_write` rejects disallowed origins with a 403 and checks the owner session, then validates the session-bound CSRF proof. `_csrf_signature` fails closed with a 503 when `csrf_signing_secret` is not configured. `_valid_csrf` checks the cookie shape, the expiry window, and the signature using constant-time comparison.

Sources: [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60), [core/auth/dependencies.py:63-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L63-L77), [core/auth/dependencies.py:199-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L199-L218)

`require_account_write` applies the same origin and CSRF checks to account-scoped writes. It carries no instance privilege, so it only requires an account-bound CSRF proof before scoped write operations.

Sources: [core/auth/dependencies.py:165-186](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L165-L186)

`_current_session` is a legacy resolver for unconverted bootstrap-only paths. It returns the session only when the identity is the bootstrap operator, and otherwise raises a 401. Account-scoped endpoints must use `require_account` instead.

Sources: [core/auth/dependencies.py:93-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L93-L106)

## Data and State

The component persists four entities: `Owner` (table `owner`), `AuthSession` (table `auth_session`), `GoogleIdentity` (table `google_identity`), and `AccountDeletionOperation` (table `account_deletion_operations`). Each `Owner` row holds the password hash, the account state (default `active`), and the default workspace pointer. Each `AuthSession` row holds hashed token and CSRF values, the expiry, and reauthentication and last-seen timestamps. Each `GoogleIdentity` row links an owner to an issuer and subject, along with the email.

Sources: [core/auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62); [core/auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82); [core/auth/models.py:85-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L85-L100); [core/auth/deletion_models.py:14-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L14-L46)

| Entity | Table | Key fields | Relations |
|---|---|---|---|
| `Owner` | `owner` | `password_hash`, `email`, `account_state` (default `active`), `default_workspace_id`, `email_verified_at` | workspaces |
| `AuthSession` | `auth_session` | `token_hash`, `owner_id`, `csrf_hash`, `reauthenticated_at`, `expires_at`, `last_seen_at` | owner |
| `GoogleIdentity` | `google_identity` | `owner_id`, `issuer`, `subject`, `email` | owner |
| `AccountDeletionOperation` | `account_deletion_operations` | `receipt_hash`, `account_id`, `workspace_id`, `status` (default `queued`), `phase`, `cursor`, `error_code`, `next_attempt_at`, `expires_at` | none |

Sources: [core/auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62); [core/auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82); [core/auth/models.py:85-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L85-L100); [core/auth/deletion_models.py:14-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L14-L46)

Bootstrap owner state is written inside a caller-owned unit of work. `provision_bootstrap_account_in_uow` adds `Owner` with id 1, flushes it, provisions the default workspace, and then sets `owner.default_workspace_id`. The helper commits nothing, so the caller can roll back the whole unit if setup competes. `recover_bootstrap_account_in_uow` reads the owner with `session.get` and updates it on flush.

Sources: [core/auth/public.py:41-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L41-L54); [core/auth/recovery.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L34-L34); [core/auth/recovery.py:77-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L77-L81)

Session state changes along the sign-in lifecycle. `_login_verify` adds an `AuthSession` row. The `auth_session` dependency updates `csrf_hash`, and `_account_session` refreshes `last_seen_at` only after the touch interval has elapsed. `reauthenticate` sets `reauthenticated_at`. `change_password` deletes existing sessions and adds a new one. `logout`, `revoke_other_sessions`, and `revoke_session` delete session rows.

Sources: [core/auth/routes.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L414-L414); [core/auth/routes.py:1160-1160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1160-L1160); [core/auth/routes.py:1180-1180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1180-L1180); [core/auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132); [core/auth/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L646-L646); [core/auth/routes.py:677-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L677-L688); [core/auth/routes.py:1196-1196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1196-L1196); [core/auth/routes.py:1244-1249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1244-L1249); [core/auth/routes.py:1268-1273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1268-L1273)

Google linking writes identity and owner fields. `_google_link_branch` adds a `GoogleIdentity` only when none exists, updates its email, and sets `email_verified_at` when the owner's email matches. It then deletes the current auth session. `google_unlink` deletes the identity. `provision_invited_account_in_uow` adds both an `Owner` and a `GoogleIdentity`.

Sources: [core/auth/routes.py:981-983](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L981-L983); [core/auth/routes.py:985-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L985-L985); [core/auth/routes.py:988-988](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L988-L988); [core/auth/routes.py:991-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L991-L991); [core/auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148); [core/auth/public.py:386-397](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L386-L397)

Account deletion is resumable. `accept_account_deletion` adds an `AccountDeletionOperation`, sets the owner's `account_state` to `disabled`, and deletes that owner's `AuthSession` rows. `process_account_deletion` advances the operation and commits each step, and `erase_account_data` stores its progress in the operation's `cursor`. `finalize_account_erasure` deletes `AuthSession` and `GoogleIdentity` rows, clears `owner.default_workspace_id`, and deletes the `Owner`. `recover_account_deletions` reads pending operations and deletes operations that are no longer needed.

Sources: [core/auth/deletion_routes.py:126-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L128); [core/auth/deletion_routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L127-L127); [core/auth/deletion_worker.py:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L84-L84); [core/auth/deletion_worker.py:123-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L123-L125); [core/auth/deletion_worker.py:136-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L136-L152); [core/auth/deletion_worker.py:37-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L37-L49); [core/auth/deletion_worker.py:182-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L182-L184); [core/auth/deletion_worker.py:187-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L187-L195); [core/auth/deletion_cleanup.py:115-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L115-L151)

## Error Handling

Login attempts are rate-limited by `_allow_attempt`, which raises when one address exceeds 5 attempts or when a non-login action exceeds 20 global attempts. `_login_precheck` also raises when a positive integer `remaining` value is present.
Sources: [core/auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) [core/auth/routes.py:200-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L200-L205)

Session checks raise on invalid state. `_current_session` raises when the row is not an instance operator. `_account_session` raises when the account is missing or when the session has been idle for longer than `idle_hours`.
Sources: [core/auth/dependencies.py:104-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L104-L105) [core/auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140) [core/auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130)

CSRF handling has two kinds of rejection. `_csrf_signature` raises when no secret is configured. `_valid_csrf` does not raise. It takes its return exit when the cookie or submitted token is missing, or when the token has expired or its expiry is beyond `CSRF_MAX_AGE_SECONDS`.
Sources: [core/auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) [core/auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66) [core/auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74)

`accept_account_deletion` raises in four cases: when blockers are present, when `token` is `None`, when `verify_password` does not confirm `body.current_password`, and when an existing deletion request is found.
Sources: [core/auth/deletion_routes.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L100-L101) [core/auth/deletion_routes.py:104-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L104-L110) [core/auth/deletion_routes.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L112-L113) [core/auth/deletion_routes.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L115-L116)


`normalize_account_email` rejects bad identifiers with `ValueError`. It rejects empty values, values over 320 characters, values containing whitespace, values without exactly one `@`, and local parts that are empty or longer than 64 characters. This check is syntax only and does not verify mailbox ownership. `account_id_for_email` depends on this normalization and adds no guard of its own.
Sources: [core/auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38) [core/auth/public.py:283-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L283-L287)

`_consume_google_state` raises HTTP 503 when Redis raises a `RedisError` or the 2-second timeout expires, so a lost state is not treated as a replay. An absent or malformed state returns `None` rather than raising.
Sources: [core/auth/routes.py:996-1015](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L996-L1015), [core/auth/routes.py:925-993](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L925-L993)
