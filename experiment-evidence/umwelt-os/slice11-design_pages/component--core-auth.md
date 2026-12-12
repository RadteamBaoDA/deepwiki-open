# Core Authentication (core/auth)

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

This page covers `core/auth`, the core platform layer of the repository. It handles owner bootstrap and first-run setup, password and Google OpenID Connect login, session and CSRF handling, and resumable, authorized account deletion.

Sources: [core/auth/deletion_auxiliary.py:1-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L1-L109)

In the repository's modular structure, `core/auth` sits beside the feature modules `modules/goals` and `modules/tasks`. Each of those modules exposes a facade, REST routes under `/api/v1`, and agent tools. 

Sources: [core/auth/deletion_auxiliary.py:1-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L1-L109)

## Responsibilities

- Report whether first-run owner setup is complete, and create the owner (`setup_status`, `create_owner`).
- Authenticate with a password (`login`) and with Google OpenID Connect, including account linking and invitation enrollment.
- Issue sessions and CSRF tokens, and check them on state-changing requests (`_issue_auth_session`, `_lock_owner_session`).
- Require a successful password check within the previous five minutes for sensitive actions (`_require_recent_reauthentication`).
- Throttle login attempts per client address and per account in Redis (`_allow_attempt`, `_login_keys`).
- Run password-confirmed self-service account deletion, expose a browser-bound status receipt, and resume erasure durably after failures.

Sources: [core/auth/routes.py:242-283](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L242-L283); [core/auth/routes.py:294-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L332); [core/auth/routes.py:335-417](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L335-L417); [core/auth/routes.py:425-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L425-L430); [core/auth/routes.py:181-181](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L181-L181); [core/auth/deletion_routes.py:1-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L1-L156); [core/auth/deletion_worker.py:1-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L1-L202)

## Key Files and Symbols

`core/auth/deletion_auxiliary.py` erases account-owned Redis caches, OAuth cleanup state, and in-process discovery hints. It runs in bounded pages after a PostgreSQL checkpoint phase. Its continuation cursor holds only numeric SCAN progress and a checkpoint marker. Key symbols are `erase_auxiliary_data` and `_owned_cache_key`, which decides whether a cache key belongs to the erased account.
Sources: [core/auth/deletion_auxiliary.py:1-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L1-L109); [core/auth/deletion_auxiliary.py:54-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L54-L109); [core/auth/deletion_auxiliary.py:19-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L19-L51)

`core/auth/models.py` defines the SQLAlchemy ORM models for owner accounts, persisted owner sessions, and Google identity links. Its constraints and indexes enforce normalized emails, valid account states, and workspace ownership.
Sources: [core/auth/models.py:1-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L1-L100)

`core/auth/recovery.py` provides host-only recovery of the sanitized bootstrap owner tombstone (account 1). The key symbol is `recover_bootstrap_account_in_uow`, which stages a new password and default workspace in the caller's unit of work. It refuses to proceed if the tombstone or cleanup checks fail.
Sources: [core/auth/recovery.py:1-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L1-L81); [core/auth/recovery.py:16-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L16-L81)

`core/auth/deletion_models.py` defines the SQLAlchemy model for account deletion operations. Each operation binds an opaque receipt to the original account and workspace scope until erasure finishes. After completion, only the status is kept.
Sources: [core/auth/deletion_models.py:1-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L1-L46)

`core/auth/google_schemas.py` defines the Pydantic request and response schemas for Google OAuth start, status, and password reauthentication. Field constraints on the request models act as API-layer validation.
Sources: [core/auth/google_schemas.py:1-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L1-L27)

`core/auth/deletion_cleanup.py` contains `_table_owner`, which resolves the registered erasure contract for a table from the core owner or a feature module's `ERASURE_OWNER`, without importing that module's private models. It raises `ValueError` for a table with no registered owner.
Sources: [core/auth/deletion_cleanup.py:63-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L63-L68)

`core/auth/deletion_worker.py` contains `recover_account_deletions`, the periodic sweep that runs at startup and every thirty seconds. It processes at most four stages per sweep and purges expired succeeded records. Failed operations keep their status and original authority, so they are not silently dropped.
Sources: [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202)

`core/auth/public.py` contains `authenticated_session_ref`, which captures the actor and session locator established by `require_account` on the current request. Callers pass the result to the access fence before taking workspace or resource locks for protected publications. It raises a 401 when authentication is missing or mismatched.
Sources: [core/auth/public.py:183-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L183-L204)

`core/auth/__init__.py` is the package initializer. The excerpt contains no symbols.
Sources: [core/auth/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/__init__.py#L1-L1)

## Interfaces and Dependencies

The component exposes its HTTP interface under `/api/v1/auth`. The routes cover first-run owner setup, login and session control, CSRF token retrieval, password changes, Google OAuth, and resumable account deletion.

| Method | Path | Handler |
|---|---|---|
| GET | /api/v1/auth/setup-status | `setup_status` |
| POST | /api/v1/auth/setup | `create_owner` |
| POST | /api/v1/auth/login | `login` |
| POST | /api/v1/auth/logout | `logout` |
| POST | /api/v1/auth/reauthenticate | `reauthenticate` |
| GET | /api/v1/auth/session | `auth_session` |
| GET | /api/v1/auth/csrf | `csrf` |
| GET | /api/v1/auth/sessions | `list_sessions` |
| DELETE | /api/v1/auth/sessions/{session_id} | `revoke_session` |
| POST | /api/v1/auth/sessions/revoke-others | `revoke_other_sessions` |
| POST | /api/v1/auth/password | `change_password` |
| POST | /api/v1/auth/google/start | `google_start` |
| GET | /api/v1/auth/google/callback | `google_callback` |
| GET | /api/v1/auth/google/status | `google_status` |
| POST | /api/v1/auth/google/unlink | `google_unlink` |
| GET | /api/v1/auth/account/deletion-preview | `preview_account_deletion` |
| POST | /api/v1/auth/account/deletion | `accept_account_deletion` |
| GET | /api/v1/auth/account/deletion-status | `account_deletion_status` |

Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651) [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85) [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)

The package's dependency layer provides the FastAPI dependencies that protect these routes. `require_account` and `require_owner` authenticate session tokens and return the `AuthSession`. `require_account_write` and `require_owner_write` add origin checks and CSRF validation for write requests. `_current_session` is a legacy resolver that accepts only complete active bootstrap sessions. `is_instance_operator` identifies bootstrap operators. Key derivation uses `derive_key`, and CSRF signing reads the configured `csrf_signing_secret` from `Settings`.

Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218) [core/auth/dependencies.py:25-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L25-L25) [core/auth/dependencies.py:88-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L88-L88) [core/auth/dependencies.py:93-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L93-L106) [core/auth/dependencies.py:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L149-L149) [core/auth/dependencies.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L157-L157) [core/auth/dependencies.py:165-186](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L165-L186) [core/auth/dependencies.py:189-189](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L189-L189) [core/auth/dependencies.py:199-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L199-L218) [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60)

## Data and State

The component persists four kinds of records: the owner account, login sessions, Google sign-in links, and account deletion operations. The `Owner` entity maps to the `owner` table. It holds the password hash, an optional email, `account_state` (default `active`), `default_workspace_id`, and email verification fields. `AuthSession` maps to `auth_session` and stores hashed token and CSRF values, the owner link, creation and expiry times, an optional reauthentication time, and a last-seen time. `GoogleIdentity` maps to `google_identity` and links an owner to an external issuer and subject with an email. `AccountDeletionOperation` maps to `account_deletion_operations` and tracks a deletion through a receipt hash, `status`, `phase`, a resumable `cursor`, an `error_code`, a `next_attempt_at` retry time, and an `expires_at` time.

Sources: [core/auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62) [core/auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82) [core/auth/models.py:85-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L85-L100) [core/auth/deletion_models.py:14-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L14-L46)

The table below lists the main state changes by operation.

| Operation | State change | Where |
|---|---|---|
| Bootstrap owner provisioning (`provision_bootstrap_account_in_uow`) | Adds `Owner` id 1 as `active`, flushes, then sets `default_workspace_id` | [core/auth/public.py:41-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L41-L54) |
| Password login (`_login_verify`) | Adds an `AuthSession`; reads `Owner` | [core/auth/routes.py:355-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L355-L366) [core/auth/routes.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L414-L414) |
| Session use (`_account_session`, `auth_session`) | Updates `last_seen_at` only after the touch interval; updates `csrf_hash` | [core/auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132) [core/auth/routes.py:1180-1180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1180-L1180) |
| Reauthentication (`reauthenticate`) | Sets `reauthenticated_at` | [core/auth/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L646-L646) |
| Password change (`change_password`) | Updates `password_hash`, deletes existing sessions, adds a new session | [core/auth/routes.py:676-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L676-L688) |
| Google link (`_google_link_branch`) | Creates or updates `GoogleIdentity`; sets `email_verified_at`; deletes the session | [core/auth/routes.py:981-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L981-L991) |
| Google unlink (`google_unlink`) | Deletes the `GoogleIdentity` | [core/auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148) |
| Logout and session revocation | Deletes `AuthSession` rows | [core/auth/routes.py:1196-1196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1196-L1196) [core/auth/routes.py:1244-1273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1244-L1273) |
| Deletion accepted (`accept_account_deletion`) | Creates an `AccountDeletionOperation`, deletes the owner's `AuthSession` rows, sets `account_state` to `disabled` | [core/auth/deletion_routes.py:126-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L128) |
| Deletion processing (`process_account_deletion`) | Commits operation progress and cursor per stage; each table is erased in its own commit | [core/auth/deletion_worker.py:123-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L123-L152) [core/auth/deletion_cleanup.py:115-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L115-L151) |
| Recovery (`recover_account_deletions`, `recover_bootstrap_account_in_uow`) | Reads and deletes stale operations; updates `Owner` during bootstrap recovery | [core/auth/deletion_worker.py:182-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L182-L195) [core/auth/recovery.py:34-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L34-L81) |
| Finalization (`finalize_account_erasure`) | Deletes `AuthSession` and `GoogleIdentity` rows, clears `default_workspace_id`, deletes `Owner` | [core/auth/deletion_worker.py:37-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L37-L49) |

Sources: [core/auth/public.py:41-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L41-L54) [core/auth/routes.py:355-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L355-L414) [core/auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132) [core/auth/routes.py:646-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L646-L688) [core/auth/routes.py:981-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L981-L1148) [core/auth/routes.py:1196-1273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1196-L1273) [core/auth/deletion_routes.py:126-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L128) [core/auth/deletion_worker.py:37-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L37-L195) [core/auth/recovery.py:34-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L34-L81)

Rate-limit and lockout state is kept outside the database. `_allow_attempt` increments per-minute Redis counters that expire after 120 seconds, and `_login_precheck` reads the TTL of a login lock key to decide whether to reject an attempt.

Sources: [core/auth/routes.py:148-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L148-L173) [core/auth/routes.py:191-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L191-L205)

Erasure runs in named stages, and each stage returns a checkpoint that the worker stores in the operation's cursor. This lets a run resume after an interruption.

```mermaid
graph TD
  A[auxiliary] --> B[remote]
  B --> C[graph]
  C --> D[storage]
  D --> E[shared]
  E --> F[database]
  F --> G[references]
  G --> H[verify]
```

Sources: [core/auth/deletion_cleanup.py:1-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L1-L240)

## Error Handling

The auth module rejects bad input and invalid state through guards. Most guards raise an exception. The CSRF guards in `_valid_csrf` exit by returning early instead of raising.

| Symbol | Condition (abridged) | Outcome |
|---|---|---|
| `_allow_attempt` | Per-address count above 5, or non-login action with global count above 20 | Raises |
| `_login_precheck` | Remaining lockout value is a positive integer | Raises |
| `_current_session` | Session row is not an instance operator | Raises |
| `_account_session` | Account is missing, or session idle time exceeds the idle limit | Raises |
| `_csrf_signature` | No signing secret configured | Raises |
| `_valid_csrf` | Cookie or submitted token is missing | Returns early |
| `_valid_csrf` | Token expiry is in the past or beyond `CSRF_MAX_AGE_SECONDS` | Returns early |
| `accept_account_deletion` | Current password does not verify | Raises |
| `accept_account_deletion` | Deletion token is `None` | Raises |
| `accept_account_deletion` | Blockers are present, or a deletion request already exists | Raises |
| `process_account_deletion` | Operation is missing, or its phase, cursor, or status does not match the expected running state | Raises |
| `process_account_deletion` | Account or workspace ID is missing on the operation | Raises |
| `process_account_deletion` | Backend PID does not match the connection | Raises |

Sources: [core/auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) [core/auth/routes.py:200-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L200-L205) [core/auth/dependencies.py:104-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L104-L105) [core/auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140) [core/auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130) [core/auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) [core/auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74) [core/auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66) [core/auth/deletion_routes.py:104-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L104-L110) [core/auth/deletion_routes.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L100-L101) [core/auth/deletion_routes.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L112-L113) [core/auth/deletion_routes.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L115-L116) [core/auth/deletion_worker.py:113-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L113-L119) [core/auth/deletion_worker.py:87-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L87-L90) [core/auth/deletion_worker.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L102-L103)

Identifier validation happens in `normalize_account_email`. It rejects empty, oversized (over 320 characters), whitespace-containing, or malformed single-@ identifiers, and it also rejects local parts that are empty or longer than 64 characters. It raises `ValueError("Invalid email identifier")`. This is syntax normalization only and does not verify mailbox ownership. `account_id_for_email` calls this normalization before its lookup, so invalid identifiers fail before any query runs.

Sources: [core/auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38) [core/auth/public.py:283-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L283-L287)

`_consume_google_state` takes the OAuth state with a get-and-delete under a 2-second timeout. If Redis raises an error or times out, it raises an HTTP 503 with "Authentication is temporarily unavailable". This keeps a lost state from looking like a replay. If the state is absent, too long (over 256 characters), or holds malformed JSON, the function returns `None` instead.

Sources: [core/auth/routes.py:996-1015](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L996-L1015)

`_google_link_branch` validates ownership before it links a Google identity. It returns `None` and rolls back the session when the owner ID is malformed (no lock is open in this case), when the owner cannot be locked, when the auth session hash does not match the transaction, when the account is not active, or when the Google subject or identity is bound to a different owner. Verified-mailbox evidence is applied only when the owner email equals the Google email. Recent password reauthentication is required and is enforced by `_require_recent_reauthentication`, which may raise `HTTPException`.

Sources: [core/auth/routes.py:925-993](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L925-L993)
