# Core auth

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

This component authenticates requests by checking that a session token is live and unexpired and that the owning account is complete and active. That check is subject to the multi-workspace rollout gate, and account 1 keeps its legacy login path. The component also enforces CSRF checks, throttles login attempts per client address and per account, and writes redacted audit logs. It additionally covers password-confirmed account deletion and the resumable erasure that follows it.
Sources: [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146) [core/auth/public.py:57-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L57-L109) [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277)

Within the repository, this component sits in the `core/` package, under `core/auth/`. Shared authentication lives in this separate core package, while feature modules under `modules/` (goals and tasks) and the web UI modules under `apps/web/src/modules/` depend on it for admission checks. This page covers only the `auth` folder of `core/`, which is one of nine folders in that package.
Sources: [core/auth/public.py:129-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L129-L156) [core/auth/routes.py:496-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L496-L542)

## Responsibilities

- Authenticates each request by checking a live, unexpired session token and a complete active account. The check is gated by the multi-workspace rollout flag, and account 1 keeps legacy login. Sources: [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146) [core/auth/public.py:57-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L57-L109)
- Revalidates a detached account session (token, expiry, rollout gate, and active identity) before later admission checks. Sources: [core/auth/public.py:129-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L129-L156)
- Locks the owner and session rows in a fixed order, then rechecks the active account and the CSRF token. This applies to reauthentication, logout, and token rotation. Sources: [core/auth/routes.py:496-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L496-L542)
- Requires a successful owner password check within the previous five minutes before sensitive account actions. Sources: [core/auth/routes.py:425-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L425-L430)
- Verifies passwords with Argon2 and always runs one hash check, using a dummy hash for missing accounts, to reduce timing differences. Sources: [core/auth/service.py:24-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/service.py#L24-L32)
- Throttles login attempts per client address and per account in Redis, resolves client IPs, issues CSRF tokens and cookies, and writes redacted audit logs. Sources: [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277) [core/auth/routes.py:113-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L113-L113) [core/auth/routes.py:181-181](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L181-L181)
- Authorizes account-erasure operations. The check requires the durable operation scope, a disabled owner, and the original workspace before any cleanup write. Sources: [core/auth/deletion_service.py:15-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L15-L39)
- Provides password-confirmed account deletion and a status receipt in an HTTP-only cookie that the client can poll. Sources: [core/auth/deletion_routes.py:36-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L36-L39)
- Runs resumable, staged account erasure under a per-operation advisory lock, then removes sessions, Google identities, and the owner record (or resets account 1 to a tombstone). Sources: [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57) [core/auth/deletion_worker.py:60-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L60-L163)
- Configures the Google OpenID Connect client with PKCE S256 and bounded HTTP timeouts for sign-in. Sources: [core/auth/google.py:1-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google.py#L1-L25)

## Key Files and Symbols

The deletion pipeline is the largest part of this component. `core/auth/deletion_auxiliary.py` erases account-owned Redis caches, OAuth cleanup state, and in-process discovery hints in bounded pages. It runs after a PostgreSQL checkpoint phase and returns a continuation cursor that holds only numeric SCAN progress and a checkpoint marker. The key symbols are `erase_auxiliary_data` and `_owned_cache_key`, which returns a `bool` for a given key, erasure scope, and mailbox set.
Sources: [core/auth/deletion_auxiliary.py:1-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L1-L109); [core/auth/deletion_auxiliary.py:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L19-L19)

`core/auth/deletion_cleanup.py` contains `_table_owner`, which maps a table name to its registered erasure owner. It checks the core owner first, then each module's `ERASURE_OWNER`, and raises `ValueError` when a table has no owner. This lets the cleanup code resolve ownership without importing private module models.
Sources: [core/auth/deletion_cleanup.py:63-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L63-L68)

`core/auth/deletion_worker.py` contains `recover_account_deletions`, the sweep that runs at startup and every thirty seconds. Each sweep purges expired succeeded operations, selects up to four unfinished operations whose next attempt is due, and runs them through `process_account_deletion`. Failed operations keep their status and original authority. Only terminal records expire, after seven days.
Sources: [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202)

`core/auth/public.py` contains `authenticated_session_ref`, which builds an `AccountSessionRef` from the actor and session values that `require_account` captured for the current request. It carries no bearer token and does not prove later validity. Protected publication paths pass this reference to `lock_access_fence`. If authentication is missing or the account and session do not match, it raises HTTP 401 with "Authentication required".
Sources: [core/auth/public.py:183-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L183-L204)

`core/auth/models.py` defines the SQLAlchemy ORM models for owner accounts, persisted owner sessions, and Google identity links. Its constraints and indexes enforce normalized emails, valid account states, and workspace ownership.
Sources: [core/auth/models.py:1-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L1-L100)

`core/auth/deletion_models.py` defines the SQLAlchemy model for account deletion operations. Each operation binds an opaque receipt to the original account and workspace scope until erasure. After completion, only the status is kept.
Sources: [core/auth/deletion_models.py:1-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L1-L46)

`core/auth/recovery.py` contains `recover_bootstrap_account_in_uow`, which restores the sanitized bootstrap owner tombstone (account 1). It is host-only. It stages a new password and default workspace in the caller's unit of work, and it refuses to proceed if the tombstone or cleanup checks fail.
Sources: [core/auth/recovery.py:1-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L1-L81); [core/auth/recovery.py:16-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L16-L81)

`core/auth/google_schemas.py` defines the Pydantic request and response schemas for Google OAuth start, status, and password reauthentication. Field constraints on the request models provide API-layer validation.
Sources: [core/auth/google_schemas.py:1-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L1-L27)

`core/auth/__init__.py` has a single line and defines no exported symbols of its own.
Sources: [core/auth/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/__init__.py#L1-L1)

## Interfaces and Dependencies

The component exposes the following HTTP endpoints under `/api/v1/auth`. Each row gives the method, path, and handler.

| Method | Path | Handler |
|---|---|---|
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
| DELETE | /api/v1/auth/sessions/{session_id} | `revoke_session` |

Sources: [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85) [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651) [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242)

The module in `core/auth/dependencies.py` provides the FastAPI dependencies that other routes call to authenticate requests. `require_account`, `require_owner`, and `require_owner_write` each return the authenticated `AuthSession` or raise an `HTTPException` with status 401 or 403. `require_account_write` applies the same account check to write requests and adds origin and CSRF checks. `_current_session` resolves only complete active bootstrap sessions for unconverted legacy paths and rejects other identities with 401.

Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218) [core/auth/dependencies.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L157-L157) [core/auth/dependencies.py:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L149-L149) [core/auth/dependencies.py:189-189](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L189-L189) [core/auth/dependencies.py:93-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L93-L106)

Write requests that are scoped to an account go through `require_account_write`. It first checks the `Origin` header with `_origin_allowed`. It then calls `require_account`, validates the CSRF cookie and the `X-CSRF-Token` header with `_valid_csrf`, and compares the submitted token hash with `auth_session.csrf_hash`. Failed origin checks and failed CSRF checks both return 403. The CSRF signature is produced by `_csrf_signature` from `settings.csrf_signing_secret`. If that secret is not configured, `_csrf_signature` fails closed with 503.

Sources: [core/auth/dependencies.py:165-186](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L165-L186) [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60) [core/auth/dependencies.py:63-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L63-L77)

The module depends on several internal helpers and external inputs. It reads `Settings` from `request.app.state.settings` and takes an `AsyncSession` from `get_session`. `derive_key` supplies HKDF-style key derivation for the CSRF HMAC, and `compare_digest` provides constant-time comparison. `_hash` produces the token hash that is checked against the session's `csrf_hash`.

Sources: [core/auth/dependencies.py:25-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L25-L34) [core/auth/dependencies.py:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L44-L44) [core/auth/dependencies.py:165-186](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L165-L186) [core/auth/dependencies.py:199-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L199-L218)

## Data and State

The component keeps its durable state in four entities. `Owner` holds the `password_hash`, `account_state` (default `active`), `default_workspace_id`, and email verification fields. `AuthSession` holds the hashed token and CSRF values, `expires_at`, `reauthenticated_at`, and `last_seen_at`. `GoogleIdentity` links an `issuer` and `subject` to an owner. `AccountDeletionOperation` tracks a resumable erasure through `status`, `phase`, `cursor`, `error_code`, and `next_attempt_at`.

Sources: [core/auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62) [core/auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82) [core/auth/models.py:85-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L85-L100) [core/auth/deletion_models.py:14-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L14-L46)

Session state changes in a few places. `_login_verify` creates an `AuthSession` and reads the `Owner`. `auth_session` refreshes `csrf_hash`, and `_account_session` writes `last_seen_at` only when the gap since the last write exceeds `_LAST_SEEN_TOUCH_SECONDS`. `reauthenticate` sets `reauthenticated_at`. `logout`, `revoke_other_sessions`, and `revoke_session` delete sessions. `change_password` updates `password_hash`, deletes existing sessions, and creates a new one.

| Change | Where | Effect |
|---|---|---|
| Create session | `_login_verify` | Adds `AuthSession` |
| Throttled touch | `_account_session` | Updates `last_seen_at` |
| Re-authentication | `reauthenticate` | Sets `reauthenticated_at` |
| Password change | `change_password` | Updates `Owner.password_hash`, deletes and recreates sessions |
| Logout and revocation | `logout`, `revoke_other_sessions`, `revoke_session` | Deletes `AuthSession` rows |

Sources: [core/auth/routes.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L414-L414) [core/auth/routes.py:1160-1180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1160-L1180) [core/auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132) [core/auth/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L646-L646) [core/auth/routes.py:676-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L676-L688) [core/auth/routes.py:1196-1196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1196-L1196) [core/auth/routes.py:1244-1273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1244-L1273)

Google linking writes to `GoogleIdentity`. `_google_link_branch` adds an identity when none exists, updates its `email`, and sets `Owner.email_verified_at` when the owner's email matches. It also deletes the current auth session. `google_unlink` deletes the identity. The login branch only reads the identity.

Sources: [core/auth/routes.py:899-904](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L899-L904) [core/auth/routes.py:945-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L945-L991) [core/auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148)

Account provisioning writes `Owner` and related rows inside a caller-owned unit of work. `provision_bootstrap_account_in_uow` adds owner `id=1`, flushes it, then sets `default_workspace_id`, and it commits nothing. `recover_bootstrap_account_in_uow` reads the owner and then updates it. `provision_invited_account_in_uow` creates an `Owner` and a `GoogleIdentity`.

Sources: [core/auth/public.py:41-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L41-L54) [core/auth/public.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L50-L51) [core/auth/recovery.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L34-L34) [core/auth/recovery.py:77-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L77-L81) [core/auth/public.py:386-397](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L386-L397)

Account deletion is staged and resumable. `accept_account_deletion` creates an `AccountDeletionOperation`, sets the owner's `account_state` to `disabled`, and deletes all `AuthSession` rows. `process_account_deletion` commits status updates to the operation. `recover_account_deletions` reads and deletes operations. `_erase_database_stage` processes up to 16 inventory tables per call, committing once per table, and stores its progress as `{"table": index}` in `cursor`. `finalize_account_erasure` clears `default_workspace_id`, deletes `AuthSession` and `GoogleIdentity` rows, and finally deletes the `Owner`.

Sources: [core/auth/deletion_routes.py:126-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L128) [core/auth/deletion_worker.py:123-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L123-L125) [core/auth/deletion_worker.py:136-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L136-L152) [core/auth/deletion_worker.py:182-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L182-L195) [core/auth/deletion_cleanup.py:115-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L115-L151) [core/auth/deletion_worker.py:37-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L37-L49)

Rate-limit and backoff counters are not stored in the database. `_allow_attempt` increments per-address and global minute counters in Redis, with a 120-second expiry, and fails closed with HTTP 503 on a Redis error. `_login_precheck` reads the TTL of the login lock key to enforce per-account backoff.

Sources: [core/auth/routes.py:148-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L148-L173) [core/auth/routes.py:191-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L191-L205)

## Error Handling

Guards in the core auth layer reject bad input or state by raising, or by returning early without an error. The following guards raise.

- `_allow_attempt` raises when the per-address count exceeds 5, or when a non-login action exceeds the global count of 20.

Sources: [core/auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173)

- `_login_precheck` raises when a remaining lockout value is a positive integer.

Sources: [core/auth/routes.py:200-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L200-L205)

- `_csrf_signature` raises when no signing secret is configured.

Sources: [core/auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)

- `_current_session` raises when the loaded session row fails the `is_instance_operator` check.

Sources: [core/auth/dependencies.py:104-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L104-L105)

- `_account_session` raises when the account is missing, and when the session has been idle longer than the configured `idle_hours`.

Sources: [core/auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140) and [core/auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130)

- `accept_account_deletion` raises when the deletion token is missing, when `verify_password` rejects `body.current_password`, when blockers are present, and when a deletion request already exists.

Sources: [core/auth/deletion_routes.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L100-L101) and [core/auth/deletion_routes.py:104-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L104-L110) and [core/auth/deletion_routes.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L112-L113) and [core/auth/deletion_routes.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L115-L116)

- `process_account_deletion` raises when the operation is missing, or when its phase, cursor, or status does not match the expected values. It also raises when `account_id` or `workspace_id` is missing, and when the database backend PID does not match.

Sources: [core/auth/deletion_worker.py:113-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L113-L119) and [core/auth/deletion_worker.py:87-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L87-L90) and [core/auth/deletion_worker.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L102-L103)

- `normalize_account_email` raises `ValueError("Invalid email identifier")` for empty, oversized, whitespace-containing, or malformed single-`@` input. `account_id_for_email` calls it first, so invalid input is rejected before any lookup.

Sources: [core/auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38) and [core/auth/public.py:283-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L283-L287)

- `_consume_google_state` raises an HTTP 503 when Redis raises a `RedisError` or the 2-second timeout expires. It returns `None`, without raising, when the state is absent, too long, or holds malformed JSON, so a lost state is not treated as a replay.

Sources: [core/auth/routes.py:996-1015](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L996-L1015)

- `_require_recent_reauthentication` can raise an `HTTPException`, which the caller handles through rollback.

Sources: [core/auth/routes.py:925-993](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L925-L993)

- `_valid_csrf` returns early without raising in two cases: when the cookie or submitted token is missing, and when the token has expired or its expiry exceeds `CSRF_MAX_AGE_SECONDS`.

Sources: [core/auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66) and [core/auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74)
