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

The `core/auth` package is the shared authentication, session, account-identity, and account-erasure layer of the repository. It handles owner bootstrap through `setup_status` and `create_owner`, password login through `login`, and the protections around sign-in. It sits in the core package, which holds shared services that the feature modules under `modules/goals` and `modules/tasks` and the web app build on.
Sources: [core/auth/routes.py:242-283](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L242-L283); [core/auth/routes.py:294-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L332)

The package also covers resumable account erasure. `erase_auxiliary_data` clears account-owned Redis caches, OAuth cleanup state, and in-process discovery hints in bounded pages after the PostgreSQL checkpoint phase. Input normalization for account identifiers starts in `normalize_account_email`. This page describes the package's responsibilities, key files, interfaces, data and state, and error handling.
Sources: [core/auth/deletion_auxiliary.py:1-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L1-L109); [core/auth/deletion_auxiliary.py:54-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L54-L109); [core/auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)

## Responsibilities

- Provides owner bootstrap through `setup_status` and `create_owner`, and handles password login through `login`.
  Sources: [core/auth/routes.py:242-283](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L242-L283)
  Sources: [core/auth/routes.py:294-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L332)

- Throttles login attempts per client address and per account using `_allow_attempt`, `_login_keys`, and Redis-backed backoff.
  Sources: [core/auth/routes.py:181-181](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L181-L181)

- Requires a recent owner password check for sensitive changes via `_require_recent_reauthentication`, and enforces CSRF validation and ordered row locking through `_lock_owner_session`.
  Sources: [core/auth/routes.py:425-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L425-L430)
  Sources: [core/auth/routes.py:496-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L496-L542)

- Verifies that an account is active and complete before a session is accepted, through `get_active_account` and `_account_session`.
  Sources: [core/auth/public.py:57-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L57-L109)
  Sources: [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146)

- Hashes and verifies passwords with Argon2 in `hash_password` and `verify_login_password`, running a dummy check for missing accounts to reduce timing differences.
  Sources: [core/auth/service.py:1-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/service.py#L1-L32)

- Builds the Google OpenID Connect client with PKCE in `google_client`, and validates Google userinfo in `_google_userinfo_valid`.
  Sources: [core/auth/google.py:1-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google.py#L1-L25)
  Sources: [core/auth/routes.py:1018-1028](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1018-L1028)

- Handles password-confirmed account deletion and a browser-bound status receipt through `accept_account_deletion`, `preview_account_deletion`, `account_deletion_status`, and `receipt_token`.
  Sources: [core/auth/deletion_routes.py:1-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L1-L156)

- Authorizes erasure scope with `authorize_account_erasure` and runs resumable deletion stages with `process_account_deletion`, `finalize_account_erasure`, and `recover_account_deletions`.
  Sources: [core/auth/deletion_service.py:15-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L15-L39)
  Sources: [core/auth/deletion_worker.py:18-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L163)

## Key Files and Symbols

`core/auth/deletion_auxiliary.py` erases account-owned Redis caches, OAuth cleanup state, and in-process discovery hints in bounded pages. It runs after a PostgreSQL checkpoint phase and returns a continuation cursor that holds only numeric SCAN progress and a checkpoint marker. Key symbols are `erase_auxiliary_data` and `_owned_cache_key`, which decides whether a cache key belongs to the erased account scope.
Sources: [core/auth/deletion_auxiliary.py:1-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L1-L109); [core/auth/deletion_auxiliary.py:54-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L54-L109); [core/auth/deletion_auxiliary.py:19-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L19-L51); [core/auth/deletion_auxiliary.py:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L19-L19)

`core/auth/models.py` defines the SQLAlchemy ORM models for owner accounts, persisted owner sessions, and Google identity links. Its constraints and indexes enforce normalized emails, valid account states, and workspace ownership.
Sources: [core/auth/models.py:1-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L1-L100)

`core/auth/recovery.py` holds the host-only recovery path for the sanitized bootstrap owner tombstone (account 1). The symbol `recover_bootstrap_account_in_uow` stages a new password and default workspace in the caller's unit of work. It refuses to proceed if the tombstone or cleanup checks fail.
Sources: [core/auth/recovery.py:1-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L1-L81); [core/auth/recovery.py:16-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L16-L81)

`core/auth/deletion_models.py` defines the SQLAlchemy model for account deletion operations. Each operation binds an opaque receipt to the original account and workspace scope until erasure. After completion, only the status is retained.
Sources: [core/auth/deletion_models.py:1-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L1-L46)

`core/auth/google_schemas.py` defines the Pydantic request and response schemas for Google OAuth start, status, and password reauthentication. Field constraints on the request models act as API-layer validation.
Sources: [core/auth/google_schemas.py:1-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L1-L27)

`core/auth/__init__.py` is the package initializer and defines no key symbols.
Sources: [core/auth/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/__init__.py#L1-L1)

`core/auth/deletion_cleanup.py` contains `_table_owner`, which resolves the registered erasure contract for a table from the core owner and the registered module owners. It raises `ValueError` when a table has no owner.
Sources: [core/auth/deletion_cleanup.py:63-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L63-L68)

`core/auth/deletion_worker.py` contains `recover_account_deletions`, a sweep that runs at startup and every thirty seconds. Each sweep runs at most four stages. Failed operations keep their status and original authority, and only terminal records expire, after seven days.
Sources: [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202)

`core/auth/public.py` contains `authenticated_session_ref`, which detaches the exact actor and session locator set up by `require_account` on the current request. It carries no bearer token and proves no later validity. If authentication is missing or mismatched, it returns 401.
Sources: [core/auth/public.py:183-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L183-L204)

## Interfaces and Dependencies

The package exposes 18 HTTP endpoints under `/api/v1/auth`. They cover setup and login, CSRF token retrieval, session listing and revocation, password change and reauthentication, Google linking, and account deletion. Each row names the handler that serves the route.

| Method | Path | Handler |
|---|---|---|
| GET | /api/v1/auth/csrf | `csrf` |
| GET | /api/v1/auth/setup-status | `setup_status` |
| POST | /api/v1/auth/setup | `create_owner` |
| POST | /api/v1/auth/login | `login` |
| POST | /api/v1/auth/logout | `logout` |
| GET | /api/v1/auth/session | `auth_session` |
| POST | /api/v1/auth/reauthenticate | `reauthenticate` |
| POST | /api/v1/auth/password | `change_password` |
| GET | /api/v1/auth/google/status | `google_status` |
| POST | /api/v1/auth/google/start | `google_start` |
| GET | /api/v1/auth/google/callback | `google_callback` |
| POST | /api/v1/auth/google/unlink | `google_unlink` |
| GET | /api/v1/auth/sessions | `list_sessions` |
| POST | /api/v1/auth/sessions/revoke-others | `revoke_other_sessions` |
| DELETE | /api/v1/auth/sessions/{session_id} | `revoke_session` |
| GET | /api/v1/auth/account/deletion-preview | `preview_account_deletion` |
| POST | /api/v1/auth/account/deletion | `accept_account_deletion` |
| GET | /api/v1/auth/account/deletion-status | `account_deletion_status` |

Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235), [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242), [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287), [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295), [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618), [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631), [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651), [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699), [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032), [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134), [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154), [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187), [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209), [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238), [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257), [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59), [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85), [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)

The write paths rely on FastAPI dependencies in `core/auth/dependencies.py`. `require_owner` and `require_account` authenticate the session. `require_account_write` checks the request origin and the CSRF header against the account session, and `require_owner_write` applies the same checks to owner sessions through `_authorize_owner_write`. The dependencies read the `Settings` object from `request.app.state.settings` and the CSRF cookie named by `CSRF_COOKIE`. Each dependency returns the authenticated `AuthSession` or raises an HTTPException with status 401 or 403.

Sources: [core/auth/dependencies.py:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L149-L149), [core/auth/dependencies.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L157-L157), [core/auth/dependencies.py:165-186](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L165-L186), [core/auth/dependencies.py:189-189](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L189-L189), [core/auth/dependencies.py:199-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L199-L218)

The CSRF check depends on a chain of helpers. `_valid_csrf` validates the cookie and submitted token, and it calls `_csrf_signature` to recompute the signature. `_csrf_signature` derives its HMAC key with `derive_key` from the configured signing secret.

```mermaid
graph TD
    A["require_account_write"] --> B["require_account"]
    C["require_owner_write"] --> D["_authorize_owner_write"]
    D --> E["require_owner"]
    A --> F["_valid_csrf"]
    D --> F
    F --> G["_csrf_signature"]
    G --> H["derive_key"]
```

Sources: [core/auth/dependencies.py:25-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L25-L25), [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60), [core/auth/dependencies.py:63-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L63-L77), [core/auth/dependencies.py:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L149-L149), [core/auth/dependencies.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L157-L157), [core/auth/dependencies.py:165-186](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L165-L186), [core/auth/dependencies.py:189-189](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L189-L189), [core/auth/dependencies.py:199-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L199-L218)

## Data and State

The core auth package stores its data in four SQLAlchemy entities: `Owner`, `AuthSession`, `GoogleIdentity`, and `AccountDeletionOperation`. Each entity maps to its own table and carries the fields needed for sign-in, session tracking, Google linking, and resumable erasure.

Sources: [core/auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62); [core/auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82); [core/auth/models.py:85-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L85-L100); [core/auth/deletion_models.py:14-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L14-L46)

| Entity | Table | Key fields | Relations |
|---|---|---|---|
| `Owner` | `owner` | `id`, `password_hash`, `email`, `account_state` (default `active`), `default_workspace_id`, `email_verified_at` | workspaces |
| `AuthSession` | `auth_session` | `token_hash`, `owner_id`, `csrf_hash`, `expires_at`, `reauthenticated_at`, `last_seen_at` | owner |
| `GoogleIdentity` | `google_identity` | `owner_id`, `issuer`, `subject`, `email` | owner |
| `AccountDeletionOperation` | `account_deletion_operations` | `receipt_hash`, `account_id`, `status` (default `queued`), `phase`, `cursor`, `error_code`, `next_attempt_at`, `expires_at` | none |

Sources: [core/auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62); [core/auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82); [core/auth/models.py:85-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L85-L100); [core/auth/deletion_models.py:14-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L14-L46)

Owner records are created during bootstrap. `provision_bootstrap_account_in_uow` adds the `Owner` with id 1, flushes it, provisions the default workspace, and then sets `default_workspace_id`. The helper does not commit or issue a session, so the caller controls the transaction.

Sources: [core/auth/public.py:41-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L41-L54); [core/auth/public.py:57-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L57-L109); [core/auth/routes.py:237-237](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L237-L237); [core/auth/recovery.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L34-L34); [core/auth/recovery.py:77-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L77-L81)

Login sessions are created on sign-in and password change, read on each request, and deleted on logout or revocation. `change_password` deletes the old sessions and adds a new `AuthSession`. Each request updates `last_seen_at`, and CSRF state is held in `csrf_hash`. Session persistence is private to `core/auth/public.py`. Other modules reach sessions only through `revalidate_owner_session`, `revalidate_account_session`, and `authenticated_session_ref`.

Sources: [core/auth/routes.py:677-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L677-L688); [core/auth/routes.py:1160-1196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1160-L1196); [core/auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132); [core/auth/public.py:141-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L141-L147); [core/auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263)

Google links are created during Google login or link flows, updated when the email changes, and deleted on unlink. Owner deletion removes the Google identity along with the other account rows.

Sources: [core/auth/routes.py:899-904](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L899-L904); [core/auth/routes.py:945-950](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L945-L950); [core/auth/routes.py:981-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L981-L985); [core/auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148); [core/auth/deletion_worker.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L41-L41)

Account erasure is resumable. Accepting a deletion creates an `AccountDeletionOperation` and deletes the account's `AuthSession` rows in the same request. A background worker then reads pending operations and advances them through the erasure stages. Each stage stores a checkpoint in `cursor` and commits it. A failure updates the operation's status and `error_code` instead of leaving partial state unrecorded. Expired operations are purged.

Sources: [core/auth/deletion_routes.py:126-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L128); [core/auth/deletion_worker.py:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L84-L84); [core/auth/deletion_worker.py:123-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L123-L125); [core/auth/deletion_worker.py:136-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L136-L152); [core/auth/deletion_worker.py:182-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L182-L195)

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

The `database` stage erases up to 16 inventory tables per call, using one session and commit per table. Its checkpoint is the table index in `account_erasure_tables()`, and an invalid index raises `ValueError`. Once the stages finish, `finalize_account_erasure` clears `default_workspace_id`, deletes the `AuthSession` and `GoogleIdentity` rows, and deletes the `Owner`.

Sources: [core/auth/deletion_cleanup.py:115-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L115-L151); [core/auth/deletion_worker.py:37-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L37-L49)

## Error Handling

Input validation starts with `normalize_account_email` in `core/auth/public.py`. It strips and lowercases the identifier, then raises `ValueError("Invalid email identifier")` when the value is longer than 320 characters, contains whitespace, or does not have exactly one `@`. It also rejects an empty local or domain part and a local part longer than 64 characters. The function checks syntax only and does not verify mailbox ownership.
Sources: [core/auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)

Login and request throttling is enforced by `_allow_attempt` in `core/auth/routes.py`. It throws when the per-address count is above 5, or when the action is not `login` and the global count is above 20. `_login_precheck` separately throws when a lock is active, that is, when `remaining` is an integer greater than zero.
Sources: [core/auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173)
Sources: [core/auth/routes.py:200-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L200-L205)

CSRF checks are split across `core/auth/dependencies.py`. `_csrf_signature` throws when the secret is missing. `_valid_csrf` returns an error when either the cookie or the submitted token is missing, or when `expires_at` is already past or later than `now + CSRF_MAX_AGE_SECONDS`.
Sources: [core/auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)
Sources: [core/auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66)
Sources: [core/auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74)
Sources: [core/auth/dependencies.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L210-L217)

Session guards in `core/auth/dependencies.py` reject requests in a fixed order. A missing token throws first. A missing or expired session row throws next, followed by an idle timeout when the time since `seen` exceeds the configured idle hours. A missing account throws as inactive. `_current_session` also throws when the row is not an instance operator.
Sources: [core/auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118)
Sources: [core/auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122)
Sources: [core/auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130)
Sources: [core/auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140)
Sources: [core/auth/dependencies.py:104-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L104-L105)

Ownership checks in `core/auth/public.py` and `core/auth/routes.py` reject stale or mismatched state.
Sources: [core/auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269)
Sources: [core/auth/public.py:278-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L278-L279)
Sources: [core/auth/public.py:317-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L317-L318)
Sources: [core/auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492)

Google OAuth state handling in `_consume_google_state` raises HTTP 503 with "Authentication is temporarily unavailable" when Redis raises a `RedisError` or the 2-second timeout expires. This prevents a lost state from being treated as a replay. A missing, oversized (over 256 characters), or malformed state returns `None`.
Sources: [core/auth/routes.py:996-1015](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L996-L1015)

`_google_link_branch` rejects a Google link without changing ownership. It returns `None` and rolls back when the transaction owner ID is not a plain integer, when the Google subject is already linked to a different owner, when the owner or auth session cannot be locked, when the session hash no longer matches, or when the account is inactive. It also returns `None` when the subject or identity conflicts with the owner. `_require_recent_reauthentication` may raise `HTTPException`, which the caller handles through rollback.
Sources: [core/auth/routes.py:925-993](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L925-L993)

Account deletion requests are guarded in `core/auth/deletion_routes.py`. The accept step throws when the receipt token is missing, when the receipt is already bound to another request, when the password does not verify, and when deletion blockers exist.
Sources: [core/auth/deletion_routes.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L100-L101)
Sources: [core/auth/deletion_routes.py:104-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L104-L110)
Sources: [core/auth/deletion_routes.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L112-L113)
Sources: [core/auth/deletion_routes.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L115-L116)

The erasure worker in `core/auth/deletion_worker.py` checks invariants before and during each phase. It throws when the operation lacks an account or workspace ID, when the database connection's backend PID differs from the recorded `backend_pid`, or when the operation is missing, has changed phase or cursor, or is no longer `running`. These checks stop a resumed erasure from continuing on stale state.
Sources: [core/auth/deletion_worker.py:87-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L87-L90)
Sources: [core/auth/deletion_worker.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L102-L103)
Sources: [core/auth/deletion_worker.py:113-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L113-L119)
