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

The `core/auth` package is a core package in the server-side layer of the repository. It handles owner bootstrap, password and Google OAuth login, session and CSRF handling, password reauthentication, and resumable account-data erasure. Owner bootstrap runs through `setup_status` and `create_owner`.
Sources: [core/auth/routes.py:242-283](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L242-L283)

Account erasure is handled by `core/auth/deletion_worker.py`. This worker drives resumable erasure, recovers lost enqueues, and purges expired receipts, so an interrupted deletion can continue rather than start over.
Sources: [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202)

Within the repository, the package sits alongside the client-side web app in `apps/web` and the other feature and core modules. It exposes its HTTP endpoints under `/api/v1/auth`, and the account deletion routes are defined in a separate module, `core/auth/deletion_routes.py`.
Sources: [core/auth/deletion_routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py)

## Responsibilities

- Bootstraps the owner account and creates owners through `setup_status` and `create_owner`.
Sources: [core/auth/routes.py:242-283](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L242-L283)

- Handles password login through `login`, `_login_verify`, and `_login_precheck`, with per-address attempt throttling (`_allow_attempt`) and per-account backoff in Redis (`_login_keys`).
Sources: [core/auth/routes.py:294-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L332); [core/auth/routes.py:181-181](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L181-L181)

- Runs Google OAuth login, account linking, and invitation enrollment, and validates OIDC userinfo through `_google_userinfo_valid`.
Sources: [core/auth/routes.py:335-417](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L335-L417); [core/auth/routes.py:1018-1028](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1018-L1028)

- Hashes and verifies passwords with Argon2 via `hash_password` and `verify_password`. `verify_login_password` runs a dummy check for missing accounts to reduce timing differences.
Sources: [core/auth/service.py:1-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/service.py#L1-L32)

- Manages sessions and CSRF protection. It issues tokens with `_new_csrf`, authenticates live sessions with `_account_session`, and locks session and owner rows in `_lock_owner_session`.
Sources: [core/auth/routes.py:92-92](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L92-L92); [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146); [core/auth/routes.py:496-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L496-L542)

- Requires password reauthentication for sensitive actions. `_require_recent_reauthentication` allows only a check made within the preceding five minutes.
Sources: [core/auth/routes.py:425-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L425-L430)

- Provides password-confirmed account deletion, with preview, acceptance, and status polling through a browser-bound receipt cookie (`receipt_token`, `set_receipt_cookie`).
Sources: [core/auth/deletion_routes.py:1-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L1-L156); [core/auth/deletion_routes.py:36-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L36-L39)

- Authorizes erasure and reports progress. `authorize_account_erasure` checks the operation scope and disabled owner state before cleanup writes, and `deletion_status` projects progress without raw identifiers.
Sources: [core/auth/deletion_service.py:15-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L15-L39); [core/auth/deletion_service.py:52-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L52-L56)

- Resumes account erasure durably. `process_account_deletion` advances one stage under an advisory lock, `recover_account_deletions` retries pending operations, and `finalize_account_erasure` removes sessions, Google identities, and the owner record.
Sources: [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57); [core/auth/deletion_worker.py:60-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L60-L73); [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202)

## Key Files and Symbols

`core/auth/deletion_worker.py` drives resumable account erasure. `recover_account_deletions` runs at startup and every thirty seconds. It recovers lost enqueues and purges expired receipts. At most four stages run per sweep. A failed stage keeps its status and original authority, and only terminal records expire, after seven days.
Sources: [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202)

`core/auth/deletion_auxiliary.py` erases account-owned Redis caches, OAuth cleanup state, and in-process discovery hints in bounded pages, after a PostgreSQL checkpoint phase. Its key symbols are `erase_auxiliary_data`, which runs this work, and `_owned_cache_key`, which decides whether a cache key belongs to the account being erased. The continuation cursor holds only numeric SCAN progress and a checkpoint marker.
Sources: [core/auth/deletion_auxiliary.py:1-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L1-L109)

`_owned_cache_key` takes a key, an `AccountErasureScope`, and a set of mailboxes, and returns a boolean.
Sources: [core/auth/deletion_auxiliary.py:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L19-L19)

`core/auth/deletion_auxiliary.py` also contains the page-level erasure logic that `erase_auxiliary_data` uses.
Sources: [core/auth/deletion_auxiliary.py:54-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L54-L109)

`core/auth/deletion_auxiliary.py` contains the helper section that supports the erasure pages.
Sources: [core/auth/deletion_auxiliary.py:19-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L19-L51)

`core/auth/deletion_cleanup.py` defines `_table_owner`, which resolves the registered module contract for a table without importing that module's private models. It raises `ValueError` when a table has no owner.
Sources: [core/auth/deletion_cleanup.py:63-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L63-L68)

`core/auth/deletion_models.py` defines the SQLAlchemy model for account deletion operations. Each operation binds an opaque receipt to the original account and workspace scope until erasure. After completion, only the status is retained.
Sources: [core/auth/deletion_models.py:1-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L1-L46)

`core/auth/models.py` defines the SQLAlchemy ORM models for owner accounts, persisted owner sessions, and Google identity links. Its constraints and indexes enforce normalized emails, valid account states, and workspace ownership.
Sources: [core/auth/models.py:1-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L1-L100)

`core/auth/recovery.py` defines `recover_bootstrap_account_in_uow`, which performs host-only recovery of the sanitized bootstrap owner tombstone (account 1). It stages a new password and default workspace in the caller's unit of work. It refuses to proceed if the tombstone or cleanup checks fail.
Sources: [core/auth/recovery.py:1-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L1-L81)

`recover_bootstrap_account_in_uow` is the recovery entry point within that module.
Sources: [core/auth/recovery.py:16-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L16-L81)

`core/auth/google_schemas.py` defines Pydantic request and response schemas for Google OAuth start, status, and password reauthentication. Field constraints on the request models act as API-layer validation.
Sources: [core/auth/google_schemas.py:1-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L1-L27)

`core/auth/public.py` defines `authenticated_session_ref`, which detaches the exact actor and session locator that `require_account` established for the request. It carries no bearer token and does not prove later validity. W4 passes the returned reference to `lock_access_fence` before taking workspace or resource locks for protected publications. A missing or mismatched authentication returns 401.
Sources: [core/auth/public.py:183-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L183-L204)

`core/auth/__init__.py` is the package initializer and defines no key symbols.
Sources: [core/auth/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/__init__.py#L1-L1)

## Interfaces and Dependencies

The package exposes 18 HTTP endpoints under `/api/v1/auth`. They cover setup, login and logout, sessions, CSRF, password changes, Google OAuth, and account deletion. Account deletion routes are defined in a separate module, `core/auth/deletion_routes.py`. The table lists each endpoint with its handler.

| Method | Path | Handler | Source |
|---|---|---|---|
| GET | /api/v1/auth/setup-status | `setup_status` | core/auth/routes.py:234-235 |
| POST | /api/v1/auth/setup | `create_owner` | core/auth/routes.py:241-242 |
| GET | /api/v1/auth/csrf | `csrf` | core/auth/routes.py:286-287 |
| POST | /api/v1/auth/login | `login` | core/auth/routes.py:294-295 |
| POST | /api/v1/auth/reauthenticate | `reauthenticate` | core/auth/routes.py:630-631 |
| POST | /api/v1/auth/password | `change_password` | core/auth/routes.py:650-651 |
| GET | /api/v1/auth/google/status | `google_status` | core/auth/routes.py:617-618 |
| POST | /api/v1/auth/google/start | `google_start` | core/auth/routes.py:698-699 |
| GET | /api/v1/auth/google/callback | `google_callback` | core/auth/routes.py:1031-1032 |
| POST | /api/v1/auth/google/unlink | `google_unlink` | core/auth/routes.py:1133-1134 |
| GET | /api/v1/auth/session | `auth_session` | core/auth/routes.py:1153-1154 |
| POST | /api/v1/auth/logout | `logout` | core/auth/routes.py:1186-1187 |
| GET | /api/v1/auth/sessions | `list_sessions` | core/auth/routes.py:1208-1209 |
| POST | /api/v1/auth/sessions/revoke-others | `revoke_other_sessions` | core/auth/routes.py:1237-1238 |
| DELETE | /api/v1/auth/sessions/{session_id} | `revoke_session` | core/auth/routes.py:1256-1257 |
| GET | /api/v1/auth/account/deletion-preview | `preview_account_deletion` | core/auth/deletion_routes.py:58-59 |
| POST | /api/v1/auth/account/deletion | `accept_account_deletion` | core/auth/deletion_routes.py:84-85 |
| GET | /api/v1/auth/account/deletion-status | `account_deletion_status` | core/auth/deletion_routes.py:136-137 |

Sources: core/auth/routes.py:234-1257; core/auth/deletion_routes.py:58-137

Its main internal dependencies are the FastAPI dependencies in `core/auth/dependencies.py`. These include `require_owner`, `require_account`, `require_owner_write`, and `require_account_write`, which authenticate sessions and enforce access. They also apply the origin and CSRF checks on write requests. Each returns the authenticated `AuthSession` or raises an HTTP 401 or 403. The write dependencies also depend on `get_session` for the database session and on `Settings` for the CSRF signing secret and origin configuration.

Sources: core/auth/dependencies.py:1-218; core/auth/dependencies.py:149-149; core/auth/dependencies.py:157-157; core/auth/dependencies.py:165-186; core/auth/dependencies.py:189-189; core/auth/dependencies.py:199-218

Key helpers used by these dependencies include `derive_key`, which derives keys with an HKDF-style approach. `_csrf_signature` signs the CSRF token with HMAC-SHA256. It fails closed with HTTP 503 when no signing secret is configured. `_valid_csrf` checks the cookie shape, expiry window, and submitted token using constant-time comparison. `_origin_allowed` checks the request origin.

## Data and State

The component keeps its persistent state in four SQL-backed entities: `Owner`, `AuthSession`, `GoogleIdentity`, and `AccountDeletionOperation`. `Owner` stores the password hash, account state (default `active`), email, email verification timestamp, and default workspace pointer. `AuthSession` stores hashed token and CSRF values, owner link, expiry, last-seen time, and the time of the last password reauthentication. `GoogleIdentity` links an owner to an external issuer and subject with an email. `AccountDeletionOperation` tracks a resumable erasure job, including its receipt hash, status, phase, JSON cursor, error code, retry time, and expiry.

Sources: [core/auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62) [core/auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82) [core/auth/models.py:85-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L85-L100) [core/auth/deletion_models.py:14-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L14-L46)

Accounts are created during bootstrap. `provision_bootstrap_account_in_uow` adds the owner with id 1, flushes it, then creates the default workspace and sets `default_workspace_id`. It does not commit, so the caller controls the transaction and can roll back on a competing setup.

Sources: [core/auth/public.py:41-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L41-L54) [core/auth/public.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L50-L51)

Session and credential state changes happen in the request handlers:

- A password change in `change_password` updates `password_hash`, deletes existing `AuthSession` rows, and creates a new session.
- Reauthentication sets `reauthenticated_at` on the current session.
- Each authenticated request refreshes `last_seen_at`, and CSRF rotation updates `csrf_hash`.
- Logout deletes the current session.
- Email verification sets `email_verified_at` on the owner.

Sources: [core/auth/routes.py:676-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L676-L688) [core/auth/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L646-L646) [core/auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132) [core/auth/routes.py:1180-1180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1180-L1180) [core/auth/routes.py:1196-1196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1196-L1196) [core/auth/routes.py:988-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L988-L991)

Google linking writes to `GoogleIdentity`. The link branch creates the identity and copies the email onto an existing identity. Unlinking deletes the identity. Login and link branches read identities with `session.scalar`.

Sources: [core/auth/routes.py:899-904](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L899-L904) [core/auth/routes.py:945-950](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L945-L950) [core/auth/routes.py:981-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L981-L985) [core/auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148) [core/auth/public.py:389-397](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L389-L397)

Concurrency is handled with row locks.

Sources: [core/auth/routes.py:478-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L478-L483) [core/auth/public.py:319-325](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L319-L325)

Account deletion is a staged, persisted workflow. Accepting a request creates an `AccountDeletionOperation`, disables the owner (`account_state = "disabled"`), and deletes the owner's sessions. A background worker then scans pending operations, updates the checkpoint and failure fields, and commits after each step. Expired operations are purged.

Sources: [core/auth/deletion_routes.py:126-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L128) [core/auth/deletion_routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L127-L127) [core/auth/deletion_worker.py:187-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L187-L195) [core/auth/deletion_worker.py:123-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L123-L125) [core/auth/deletion_worker.py:136-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L136-L152) [core/auth/deletion_worker.py:182-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L182-L184)

Erasure progresses through stages. The database stage uses a checkpoint that is an index into the erasure table inventory. Each call handles up to 16 tables, with one session and commit per table. Invalid checkpoints raise `ValueError`. When erasure finishes, `finalize_account_erasure` clears the owner's default workspace, deletes its sessions and Google identities, and deletes the owner row.

Sources: [core/auth/deletion_cleanup.py:115-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L115-L151) [core/auth/deletion_worker.py:37-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L37-L49)

Rate-limit and login-backoff counters are not stored in the SQL entities. They are kept as keyed counters in Redis, with a 120-second expiry on each key.

Sources: [core/auth/routes.py:148-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L148-L173) [core/auth/routes.py:191-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L191-L205)

## Error Handling

Login attempts are rejected before credentials are checked. `_allow_attempt` throws when one address exceeds 5 attempts, or when a non-login action exceeds a global count of 20. `_login_precheck` throws while an account lock still has time remaining.

Sources: [core/auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) [core/auth/routes.py:200-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L200-L205)

CSRF validation returns an error rather than raising. `_valid_csrf` rejects a request when the cookie or the submitted token is missing, and when the token's `expires_at` is already past or lies beyond `CSRF_MAX_AGE_SECONDS` from now. `_csrf_signature` throws when no signing secret is configured.

Sources: [core/auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66) [core/auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74) [core/auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)

Session checks run in sequence in `_current_session`, and each failure throws. A request is rejected when:

- the row does not belong to an instance operator (`_current_session:not-bootstrap`).

Sources: [core/auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118) [core/auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122) [core/auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130) [core/auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140) [core/auth/dependencies.py:104-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L104-L105)

| Guard | Rejects when | Outcome |
|---|---|---|
| `_login_precheck:lock` | Account lock is still active | Throw |
| `_valid_csrf:missing-input` | Cookie or submitted token is absent | Return error |
| `_valid_csrf:expiry-window` | Token is expired or expires too far ahead | Return error |
| `_csrf_signature:secret-missing` | No signing secret | Throw |

Sources: [core/auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) [core/auth/routes.py:200-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L200-L205) [core/auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66) [core/auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74) [core/auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)

Email identifiers are validated by `normalize_account_email`, which raises `ValueError` for empty, oversized (over 320 characters), whitespace-containing, or malformed single-`@` values. It normalizes syntax only and does not verify mailbox ownership. `account_id_for_email` calls it and returns the owner ID or `None` without revealing credentials or account state.

Sources: [core/auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38) [core/auth/public.py:283-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L283-L287)

Google OAuth state is consumed atomically. `_consume_google_state` returns `None` for a state that is absent, oversized, or malformed. It raises HTTP 503 when Redis is unavailable or does not respond within 2 seconds, so an infrastructure failure is not mistaken for a replayed state.

Sources: [core/auth/routes.py:996-1015](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L996-L1015)

Linking a Google identity to an owner is guarded by `_google_link_branch`. It rolls back and returns `None` when:

- the Google subject is already linked to a different owner;
- the owner cannot be locked or the auth session does not match the transaction's `session_hash`;
- the account is no longer active;
- the owner's identity or subject conflicts with the existing binding.

Recent password reauthentication is also required, and the verified-email flag is set only when the owner's email equals the Google email. Malformed owner IDs are rejected without opening locks.

Sources: [core/auth/routes.py:925-993](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L925-L993)

Account deletion requests are checked before any state change. `accept` throws when the receipt token is missing, when the supplied current password does not verify, when the account still has deletion blockers, or when the receipt is already bound to another request.

Sources: [core/auth/deletion_routes.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L100-L101) [core/auth/deletion_routes.py:104-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L104-L110) [core/auth/deletion_routes.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L112-L113) [core/auth/deletion_routes.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L115-L116)

The resumable erasure worker stops when its state no longer matches what it expects. It throws when the operation has no account or workspace ID, when the database lock connection differs from the recorded `backend_pid`, or when the operation's phase, cursor, or status has changed since the checkpoint.

Sources: [core/auth/deletion_worker.py:87-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L87-L90) [core/auth/deletion_worker.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L102-L103) [core/auth/deletion_worker.py:113-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L113-L119)
