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

The core auth package handles owner bootstrap, sign-in, session admission, and resumable account erasure. It sits behind a public interface, so other parts of the system reach authentication through that interface rather than its internals.

Sources: [core/auth/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py)

In the repository, the package lives at `core/auth/`. Its main route module is `core/auth/routes.py`, and `core/auth/public.py` is the public interface. Sign-in session persistence stays private to the package: `core/auth/public.py` is the only place that reads or writes sign-in sessions. The package sits alongside the modular feature packages on the web and backend, which each have their own UI, service facade, REST routes, DTOs, and agent tools.

Sources: [core/auth/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py), [core/auth/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py)

## Responsibilities

The component handles owner bootstrap, sign-in, session admission, and resumable account erasure behind a public interface. It covers these duties:

- Reports whether first-run owner setup is complete and creates the owner (`setup_status`, `create_owner`).
- Verifies password logins with throttling and per-account backoff, and always runs one Argon2 check to reduce timing differences (`login`, `_login_precheck`, `_allow_attempt`, `verify_login_password`).
- Runs Google OpenID Connect sign-in, account linking, and invitation enrollment, and checks the returned userinfo (`google_start`, `google_unlink`, `google_callback`, `_google_userinfo_valid`).
- Requires a recent owner password check before sensitive changes, and handles password change and reauthentication (`_require_recent_reauthentication`, `reauthenticate`, `change_password`).
- Admits requests only when the session token is live, not idle-expired, and tied to a complete active account (`_account_session`, `get_active_account`).
- Locks accounts and sessions in a fixed order so lifecycle changes stay consistent (`lock_account_lifecycle`, `_lock_owner_session`).
- Previews and accepts password-confirmed account deletion, and exposes progress through a browser-bound receipt cookie (`preview_account_deletion`, `accept_account_deletion`, `account_deletion_status`, `set_receipt_cookie`).
- Authorizes each erasure step against the durable operation scope and a disabled owner, then advances erasure stage by stage and recovers pending operations at sweep time (`authorize_account_erasure`, `process_account_deletion`, `recover_account_deletions`, `finalize_account_erasure`).

Sources: [core/auth/routes.py:242-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L242-L332) [core/auth/routes.py:425-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L425-L430) [core/auth/routes.py:496-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L496-L542) [core/auth/routes.py:631-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L631-L651) [core/auth/routes.py:699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L699) [core/auth/routes.py:1018-1031](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1018-L1031) [core/auth/routes.py:1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1134) [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146) [core/auth/public.py:57-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L57-L109) [core/auth/public.py:300-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L300-L349) [core/auth/deletion_routes.py:36-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L36-L39) [core/auth/deletion_routes.py:84-133](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L133) [core/auth/deletion_service.py:15-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L15-L39) [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57) [core/auth/deletion_worker.py:60-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L60-L163) [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202) [core/auth/service.py:16-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/service.py#L16-L32) [core/auth/google.py:11-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google.py#L11-L25)

## Key Files and Symbols

**`core/auth/routes.py`** is the main route module. Its key symbols include `setup_status`, `create_owner`, `login`, `require_account`, `is_instance_operator`, `derive_key`, `normalize_account_email`, `revalidate_account_session`, `revalidate_owner_session`, `lock_account_admission`, `erase_account_data`, `authorize_account_erasure`, `verify_login_password`, `accept_account_deletion`, `account_deletion_status`, `process_account_deletion`, `recover_account_deletions`, `google_client`, `recover_bootstrap_account_in_uow`, and `AccountSessionRef.__post_init__`.

Sources: [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277) [core/auth/routes.py:235-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L235-L238) [core/auth/routes.py:242-283](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L242-L283) [core/auth/routes.py:294-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L332) [core/auth/routes.py:335-417](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L335-L417)

**`core/auth/deletion_auxiliary.py`** erases account-owned Redis caches, OAuth cleanup state, and in-process discovery hints. It works in bounded pages and runs after a PostgreSQL checkpoint phase. The key symbols are `erase_auxiliary_data` and `_owned_cache_key`. The continuation cursor it returns holds only numeric SCAN progress and a checkpoint marker.

Sources: [core/auth/deletion_auxiliary.py:1-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L1-L109) [core/auth/deletion_auxiliary.py:54-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L54-L109) [core/auth/deletion_auxiliary.py:19-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L19-L51) [core/auth/deletion_auxiliary.py:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L19-L19)

**`core/auth/deletion_cleanup.py`** contains `_table_owner`. It resolves which registered module contract owns a table, without importing that module's private models. It raises an error when a table has no owner.

Sources: [core/auth/deletion_cleanup.py:63-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L63-L68)

**`core/auth/deletion_worker.py`** contains `recover_account_deletions`, which runs at startup and every thirty seconds. Each sweep runs at most four stages. Failed operations keep their status and original authority. Only terminal records expire, after seven days.

Sources: [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202)

**`core/auth/models.py`** defines the SQLAlchemy ORM models for owner accounts, persisted owner sessions, and Google identity links. Its constraints and indexes enforce normalized emails, valid account states, and workspace ownership.

Sources: [core/auth/models.py:1-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L1-L100)

**`core/auth/deletion_models.py`** defines the SQLAlchemy model for account deletion operations. Each operation binds an opaque receipt to the original account and workspace scope until erasure. After completion, only the status is kept.

Sources: [core/auth/deletion_models.py:1-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L1-L46)

**`core/auth/recovery.py`** provides host-only recovery of the sanitized bootstrap owner tombstone (account 1) through `recover_bootstrap_account_in_uow`. It stages a new password and default workspace in the caller's unit of work, and it refuses to proceed if the tombstone or cleanup checks fail.

Sources: [core/auth/recovery.py:1-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L1-L81) [core/auth/recovery.py:16-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L16-L81)

**`core/auth/google_schemas.py`** defines the Pydantic request and response schemas for Google OAuth start, status, and password reauthentication. Field constraints on the request models act as API-layer validation.

Sources: [core/auth/google_schemas.py:1-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L1-L27)

**`core/auth/public.py`** contains `authenticated_session_ref`. It returns an `AccountSessionRef` for the actor and session that `require_account` established on the current request. The reference carries no bearer token and does not prove later validity. Missing or mismatched authentication returns 401.

Sources: [core/auth/public.py:183-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L183-L204)


Sources: [core/auth/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/__init__.py#L1-L1)

## Interfaces and Dependencies

The package exposes 18 HTTP routes under `/api/v1/auth`. They cover CSRF issuance, password login, session inspection and revocation, first-run owner setup, password change, reauthentication, Google OAuth start, callback, status and unlink, and the account deletion preview, acceptance and status endpoints.

| Method | Path | Handler |
|---|---|---|
| GET | /api/v1/auth/csrf | `csrf` |
| GET | /api/v1/auth/setup-status | `setup_status` |
| POST | /api/v1/auth/setup | `create_owner` |
| POST | /api/v1/auth/login | `login` |
| POST | /api/v1/auth/reauthenticate | `reauthenticate` |
| POST | /api/v1/auth/password | `change_password` |
| GET | /api/v1/auth/google/status | `google_status` |
| POST | /api/v1/auth/google/start | `google_start` |
| GET | /api/v1/auth/google/callback | `google_callback` |
| POST | /api/v1/auth/google/unlink | `google_unlink` |
| GET | /api/v1/auth/session | `auth_session` |
| GET | /api/v1/auth/sessions | `list_sessions` |
| DELETE | /api/v1/auth/sessions/{session_id} | `revoke_session` |
| POST | /api/v1/auth/sessions/revoke-others | `revoke_other_sessions` |
| POST | /api/v1/auth/logout | `logout` |
| GET | /api/v1/auth/account/deletion-preview | `preview_account_deletion` |
| POST | /api/v1/auth/account/deletion | `accept_account_deletion` |
| GET | /api/v1/auth/account/deletion-status | `account_deletion_status` |

Sources: [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85) [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651) [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242)

Protected routes reach the package's dependency layer in `core/auth/dependencies.py`. `require_owner` and `require_account` resolve the authenticated `AuthSession`. `require_owner_write` and `require_account_write` add the write-path checks. `is_instance_operator` decides whether a session belongs to the bootstrap operator, and `_current_session` is kept only for unconverted legacy paths. Nonbootstrap identities are rejected there, so account-scoped endpoints must select `require_account` explicitly.

Sources: [core/auth/dependencies.py:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L149-L149) [core/auth/dependencies.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L157-L157) [core/auth/dependencies.py:189-189](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L189-L189) [core/auth/dependencies.py:165-186](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L165-L186) [core/auth/dependencies.py:88-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L88-L88) [core/auth/dependencies.py:93-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L93-L106)

The dependencies read `Settings` from `request.app.state.settings` and use a database session. Key derivation goes through `derive_key`, which feeds the CSRF signing path. `_csrf_signature` signs the token and expiry with `csrf_signing_secret` and fails closed with HTTP 503 when that secret is not configured.

Sources: [core/auth/dependencies.py:25-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L25-L25) [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60)

Write requests pass two checks before any state change. `_origin_allowed` rejects disallowed origins with HTTP 403. `_valid_csrf` checks the CSRF cookie, its expiry window and the submitted token with a constant-time comparison. `_authorize_owner_write` applies the same origin and CSRF checks to owner writes and also binds the CSRF proof to the session through `_hash`.

Sources: [core/auth/dependencies.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L49-L49) [core/auth/dependencies.py:63-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L63-L77) [core/auth/dependencies.py:199-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L199-L218) [core/auth/dependencies.py:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L44-L44)

## Data and State

The component persists its state in four tables: `owner`, `auth_session`, `google_identity`, and `account_deletion_operations`. Each entity is mapped in a model module, and the public interface in `core/auth/public.py` is the only place that reads or writes sign-in sessions.

| Entity | Table | Key fields | Relations |
|---|---|---|---|
| Owner | `owner` | `password_hash`, `email`, `account_state` (default `active`), `default_workspace_id`, `email_verified_at` | workspaces (association) |
| AuthSession | `auth_session` | `token_hash`, `csrf_hash`, `expires_at`, `reauthenticated_at`, `last_seen_at` | owner (association) |
| GoogleIdentity | `google_identity` | `owner_id`, `issuer`, `subject`, `email` | owner (association) |
| AccountDeletionOperation | `account_deletion_operations` | `receipt_hash`, `status`, `phase`, `cursor`, `error_code`, `next_attempt_at`, `expires_at` | none |

Sources: [core/auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62) [core/auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82) [core/auth/models.py:85-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L85-L100) [core/auth/deletion_models.py:14-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L14-L46)

Owner bootstrap is a single caller-owned unit of work. `provision_bootstrap_account_in_uow` adds the owner with `account_state="active"` and flushes it. It then provisions the default workspace and sets `owner.default_workspace_id`, flushing in that order. The helper commits nothing, so the caller can roll back the whole unit if setup races with another request. `recover_bootstrap_account_in_uow` reads the owner by id and updates it in the same style.

Sources: [core/auth/public.py:41-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L41-L54) [core/auth/recovery.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L34-L34) [core/auth/recovery.py:77-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L77-L81)

Session rows change in several places. Login adds an `AuthSession`. `_account_session` refreshes `last_seen_at` only when the stored value is older than `_LAST_SEEN_TOUCH_SECONDS`, which limits writes. `reauthenticate` sets `reauthenticated_at`. `logout` deletes the current session. `change_password` updates `owner.password_hash`, deletes existing sessions, and adds a new session. The `revoke_other_sessions` and `revoke_session` routes delete sessions in bulk or by id.

Sources: [core/auth/routes.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L414-L414) [core/auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132) [core/auth/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L646-L646) [core/auth/routes.py:1196-1196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1196-L1196) [core/auth/routes.py:676-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L676-L688) [core/auth/routes.py:1244-1249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1244-L1249) [core/auth/routes.py:1268-1273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1268-L1273)

Google sign-in links are managed by the route branches. `_google_login_branch` reads `GoogleIdentity` to find an existing link. `_google_link_branch` creates an identity only when none exists, and updates `identity.email` when it differs. It sets `owner.email_verified_at` only when the owner's email matches the Google email. It then deletes the current session cookie's session. `google_unlink` deletes the identity.

Sources: [core/auth/routes.py:899-904](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L899-L904) [core/auth/routes.py:981-983](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L981-L983) [core/auth/routes.py:985-988](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L985-L988) [core/auth/routes.py:991-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L991-L991) [core/auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148)

Account deletion is staged and resumable. The diagram below shows the path through the deletion operation.

```mermaid
graph TD
    A[accept_account_deletion] --> B[AccountDeletionOperation queued]
    B --> C[process_account_deletion]
    C --> D[erase_account_data stages]
    D --> E{More work?}
    E -- yes --> C
    E -- no --> F[finalize_account_erasure]
    G[recover_account_deletions] --> C
```

Sources: [core/auth/deletion_routes.py:126-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L128) [core/auth/deletion_worker.py:123-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L123-L125) [core/auth/deletion_cleanup.py:1-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L1-L240) [core/auth/deletion_worker.py:37-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L37-L49) [core/auth/deletion_worker.py:182-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L182-L195)

Accepting a deletion adds an `AccountDeletionOperation`, deletes all `AuthSession` rows, and sets `owner.account_state` to `"disabled"`. The worker advances `phase` and `cursor` and commits after each step. Erasure runs through named stages, each returning an `ErasureProgress` checkpoint. The database stage erases up to 16 inventory tables per call, and its checkpoint is `{"table": index}`. Finalization deletes sessions and Google identities, clears `owner.default_workspace_id`, and deletes the owner. Recovery reads pending operations with `session.scalars` and deletes operations that have expired.

Sources: [core/auth/deletion_routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L127-L127) [core/auth/deletion_worker.py:136-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L136-L152) [core/auth/deletion_cleanup.py:115-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L115-L151) [core/auth/deletion_worker.py:40-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L40-L41) [core/auth/deletion_worker.py:187-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L187-L195)

## Error Handling

Login attempts are rate-limited. `_allow_attempt` throws when the per-address count exceeds 5, or when the action is not `login` and the global count exceeds 20 [core/auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173).
Sources: [core/auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173)

`_login_precheck` throws when `remaining` is an integer greater than zero, which blocks a login before the password is checked [core/auth/routes.py:200-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L200-L205).
Sources: [core/auth/routes.py:200-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L200-L205)

CSRF checks reject requests in two places. `_csrf_signature` throws when no secret is configured [core/auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58). `_valid_csrf` returns an error when the cookie or the submitted token is missing [core/auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66), and when the token's `expires_at` is at or before now, or later than now plus `CSRF_MAX_AGE_SECONDS` [core/auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74).
Sources: [core/auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58), [core/auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66), [core/auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74)

Session admission is guarded in `_account_session`, which throws when the token is empty, when no session row exists or the row has expired, when the session has been idle longer than the configured idle hours, or when the account no longer exists [core/auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118), [core/auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122), [core/auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130), [core/auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140). `_current_session` also throws when the row fails the `is_instance_operator` check [core/auth/dependencies.py:104-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L104-L105).
Sources: [core/auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118), [core/auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122), [core/auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130), [core/auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140), [core/auth/dependencies.py:104-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L104-L105)

Email identifiers are validated by `normalize_account_email`. It rejects values that are empty, longer than 320 characters, contain whitespace, or do not contain exactly one `@`. It also rejects an empty local part or a local part longer than 64 characters. This check is syntax only and does not verify mailbox ownership [core/auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38).
Sources: [core/auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)

Google OAuth state is consumed by `_consume_google_state`. A state longer than 256 characters is treated as absent. The call is bounded to 2 seconds, and a Redis error or timeout raises a 503 so that a lost state is not mistaken for a replay. Malformed stored JSON returns `None` [core/auth/routes.py:996-1015](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L996-L1015).
Sources: [core/auth/routes.py:996-1015](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L996-L1015)

Google account linking in `_google_link_branch` is guarded by several ownership checks. It returns `None` and rolls back when the transaction's `owner_id` is not an integer, when the Google subject is already linked to a different owner, when the owner lock cannot be taken, when the session hash does not match or no active account exists, or when the subject or owner identity belongs to someone else. It also requires recent password reauthentication through `_require_recent_reauthentication`. Verified-mailbox evidence is recorded only when the owner email equals the Google email [core/auth/routes.py:925-993](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L925-L993).
Sources: [core/auth/routes.py:925-993](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L925-L993)

Account deletion is guarded in `accept_account_deletion`. It throws when the deletion token is `None`, when `verify_password` fails for `current_password`, when blockers are present, and when an existing deletion request is already on file [core/auth/deletion_routes.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L100-L101), [core/auth/deletion_routes.py:104-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L104-L110), [core/auth/deletion_routes.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L112-L113), [core/auth/deletion_routes.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L115-L116).
Sources: [core/auth/deletion_routes.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L100-L101), [core/auth/deletion_routes.py:104-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L104-L110), [core/auth/deletion_routes.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L112-L113), [core/auth/deletion_routes.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L115-L116)

During erasure, `process_account_deletion` checks the operation before each step. It throws when the operation is missing, or when its phase, cursor, or status does not match the expected running state [core/auth/deletion_worker.py:113-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L113-L119). It also throws when `account_id` or `workspace_id` is missing [core/auth/deletion_worker.py:87-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L87-L90), and when the database backend PID does not match the worker's PID [core/auth/deletion_worker.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L102-L103).
Sources: [core/auth/deletion_worker.py:113-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L113-L119), [core/auth/deletion_worker.py:87-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L87-L90), [core/auth/deletion_worker.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L102-L103)
