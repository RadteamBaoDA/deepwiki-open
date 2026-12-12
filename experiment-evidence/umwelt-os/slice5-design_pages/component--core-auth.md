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

The `core/auth` component provides authentication, session management, and authorization for the core auth package. It also handles resumable account deletion and erasure, with receipt-based status polling. It covers owner bootstrap setup, password and Google OAuth login, password change, reauthentication, and session handling, and it authenticates live session tokens. Accounts must be complete and active, and the component fails closed on disabled or incomplete identities.

Sources: [core/auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173)

The component sits in the shared `core` package of the repository, and it exposes its HTTP interface under `/api/v1/auth`. Feature modules in the wider application rely on this shared auth layer, and the web frontend calls it through per-module client API wrappers.

Sources: [core/auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173)

In scope for this page are the auth routes, the deletion pipeline, and the persisted auth state. The page covers `Owner`, `AuthSession`, `GoogleIdentity`, and `AccountDeletionOperation`, which are the relational entities behind these flows. Auxiliary cleanup of Redis caches, OAuth state, and discovery hints is handled in `core/auth/deletion_auxiliary.py`, which runs after the PostgreSQL checkpoint phase.

Sources: [core/auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62); [core/auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82); [core/auth/models.py:85-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L85-L100)

## Responsibilities

- Handles owner bootstrap setup, password login, Google OAuth login and linking, password change, reauthentication, and session management in the auth API routes.
- Authenticates live session tokens and requires a complete, active account, failing closed on disabled or incomplete identities.
- Hashes and verifies passwords with Argon2, running a dummy check for missing accounts to reduce timing differences.
- Accepts password-confirmed account deletion and issues a browser-bound receipt cookie so the client can poll deletion progress.
- Authorizes each erasure scope against the durable deletion operation and disabled owner state before any cleanup writes.
- Advances account erasure one stage at a time under a per-operation advisory lock, and recovers pending or failed operations at sweep time.
- Locks accounts and sessions in a fixed order, rechecking identity and CSRF state before lifecycle changes.

Sources: [core/auth/summary:core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/summary%3Acore/auth/routes.py#L1-L1277); [core/auth/routes.py:235-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L235-L238); [core/auth/routes.py:242-283](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L242-L283); [core/auth/routes.py:294-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L332); [core/auth/routes.py:335-417](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L335-L417); [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146); [core/auth/service.py:1-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/service.py#L1-L32); [core/auth/service.py:11-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/service.py#L11-L13); [core/auth/service.py:16-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/service.py#L16-L21); [core/auth/service.py:24-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/service.py#L24-L32); [core/auth/deletion_routes.py:1-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L1-L156); [core/auth/deletion_routes.py:84-133](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L133); [core/auth/deletion_routes.py:58-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L81); [core/auth/deletion_service.py:15-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L15-L39); [core/auth/deletion_worker.py:1-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L1-L202); [core/auth/deletion_worker.py:60-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L60-L73); [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202); [core/auth/routes.py:496-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L496-L542); [core/auth/public.py:300-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L300-L349)

## Key Files and Symbols

The deletion pipeline's auxiliary cleanup lives in `core/auth/deletion_auxiliary.py`. `erase_auxiliary_data` erases account-owned Redis caches, OAuth cleanup state, and in-process discovery hints in bounded pages, and it runs only after a PostgreSQL checkpoint phase. It returns a continuation cursor that holds only numeric SCAN progress and a checkpoint marker. The helper `_owned_cache_key` decides whether a given cache key belongs to the account's scope and mailboxes.

Sources: [core/auth/deletion_auxiliary.py:1-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L1-L109); [core/auth/deletion_auxiliary.py:54-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L54-L109); [core/auth/deletion_auxiliary.py:19-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L19-L51)

Sources: [core/auth/deletion_auxiliary.py:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L19-L19)

The persistent data model is in `core/auth/models.py`, which defines the SQLAlchemy ORM models for owner accounts, persisted owner sessions, and Google identity links. Its constraints and indexes enforce normalized emails, valid account states, and workspace ownership.

Sources: [core/auth/models.py:1-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L1-L100)

Account deletion state is modeled in `core/auth/deletion_models.py`. The SQLAlchemy model there binds an opaque receipt to the original account and workspace scope until erasure completes. After completion, only the status is retained.

Sources: [core/auth/deletion_models.py:1-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L1-L46)

The worker that drives deletion is `recover_account_deletions` in `core/auth/deletion_worker.py`. It scans at startup and every thirty seconds to recover lost enqueues and purge expired receipts. At most four stages run per sweep. Failed operations keep their status and original authority, and only terminal records expire, after seven days.

Sources: [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202)

Erasure table ownership is resolved by `_table_owner` in `core/auth/deletion_cleanup.py`. It finds the registered module contract for a table without importing that module's private models, and it raises `ValueError` when a table has no owner.

Sources: [core/auth/deletion_cleanup.py:63-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L63-L68)

Bootstrap recovery is handled by `recover_bootstrap_account_in_uow` in `core/auth/recovery.py`. This host-only path restores the sanitized bootstrap owner tombstone (account 1). It stages a new password and default workspace in the caller's unit of work, and it refuses to proceed if the tombstone or cleanup checks fail.

Sources: [core/auth/recovery.py:1-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L1-L81); [core/auth/recovery.py:16-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L16-L81)

Google OAuth request and response shapes are defined in `core/auth/google_schemas.py`. The Pydantic schemas cover OAuth start, status, and password reauthentication. Their field constraints act as API-layer validation.

Sources: [core/auth/google_schemas.py:1-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L1-L27)

Request authentication state is exposed by `authenticated_session_ref` in `core/auth/public.py`. It detaches the exact actor and session locator that `require_account` established for the current request. The returned reference carries no bearer token and does not prove that the session is still valid later. Protected publications pass it to `lock_access_fence` before taking workspace and resource locks. If authentication is missing or mismatched, the function returns HTTP 401.

Sources: [core/auth/public.py:183-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L183-L204)

## Interfaces and Dependencies

The component exposes its HTTP interface under `/api/v1/auth`. Most routes are defined in `core/auth/routes.py`, and the account deletion routes are in `core/auth/deletion_routes.py`.

| Method | Path | Handler | Source |
|---|---|---|---|
| GET | /api/v1/auth/csrf | `csrf` | [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) |
| GET | /api/v1/auth/setup-status | `setup_status` | [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) |
| POST | /api/v1/auth/setup | `create_owner` | [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) |
| POST | /api/v1/auth/login | `login` | [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) |
| POST | /api/v1/auth/logout | `logout` | [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) |
| GET | /api/v1/auth/session | `auth_session` | [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) |
| POST | /api/v1/auth/reauthenticate | `reauthenticate` | [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) |
| POST | /api/v1/auth/password | `change_password` | [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651) |
| GET | /api/v1/auth/google/status | `google_status` | [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) |
| POST | /api/v1/auth/google/start | `google_start` | [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) |
| GET | /api/v1/auth/google/callback | `google_callback` | [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) |
| POST | /api/v1/auth/google/unlink | `google_unlink` | [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) |
| GET | /api/v1/auth/sessions | `list_sessions` | [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) |
| POST | /api/v1/auth/sessions/revoke-others | `revoke_other_sessions` | [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) |
| DELETE | /api/v1/auth/sessions/{session_id} | `revoke_session` | [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) |
| GET | /api/v1/auth/account/deletion-preview | `preview_account_deletion` | [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) |
| POST | /api/v1/auth/account/deletion | `accept_account_deletion` | [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85) |
| GET | /api/v1/auth/account/deletion-status | `account_deletion_status` | [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) |

Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651) [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85) [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)

The route handlers depend on FastAPI dependencies in `core/auth/dependencies.py`. These dependencies authenticate session tokens and enforce account or owner access. `require_owner`, `require_account`, `require_owner_write`, and `require_account_write` each return the authenticated `AuthSession` or raise an `HTTPException` with status 401 or 403. Write requests go through `_authorize_owner_write` or `require_account_write`, which check the origin and the session-bound CSRF token before the write proceeds. Settings are read from `request.app.state.settings`, and the database session is injected through `get_session`.

Sources: [core/auth/dependencies.py:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L149-L149) [core/auth/dependencies.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L157-L157) [core/auth/dependencies.py:165-186](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L165-L186) [core/auth/dependencies.py:189-189](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L189-L189) [core/auth/dependencies.py:199-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L199-L218)

The following diagram shows how an owner write request is validated:

```mermaid
graph TD
    A[Owner write route] --> B[require_owner_write]
    B --> C[_authorize_owner_write]
    C --> D[_origin_allowed]
    C --> E[require_owner]
    C --> F[_valid_csrf]
    F --> G[_csrf_signature]
    G --> H[derive_key]
```

Sources: [core/auth/dependencies.py:189-189](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L189-L189) [core/auth/dependencies.py:199-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L199-L218) [core/auth/dependencies.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L49-L49) [core/auth/dependencies.py:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L149-L149) [core/auth/dependencies.py:63-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L63-L77) [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60) [core/auth/dependencies.py:25-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L25-L25)

## Data and State

The component persists its state in four relational entities: `Owner`, `AuthSession`, `GoogleIdentity`, and `AccountDeletionOperation`. `Owner` is the `owner` table, with `password_hash`, `email`, `account_state` (default `active`), `default_workspace_id`, and email verification fields. `AuthSession` maps to `auth_session` and holds `token_hash`, `csrf_hash`, `expires_at`, `reauthenticated_at`, and `last_seen_at`. `GoogleIdentity` maps to `google_identity` and stores the `issuer`, `subject`, and `email` for each linked Google account, related to an owner.
Sources: [core/auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62); [core/auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82); [core/auth/models.py:85-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L85-L100)

Deletion progress is tracked in `AccountDeletionOperation` (`account_deletion_operations`). It stores a `receipt_hash` for status polling, the target `account_id` and `workspace_id`, a `status` and `phase` (both default `queued`), a JSON `cursor` checkpoint, an `error_code`, and the timestamps `next_attempt_at`, `completed_at`, and `expires_at`.
Sources: [core/auth/deletion_models.py:14-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L14-L46)

Setup creates the first account. `provision_bootstrap_account_in_uow` adds `Owner` with id 1 and flushes it, then provisions the default workspace and sets `default_workspace_id`. The helper does not commit, so the caller can roll back the whole unit if setup races with another request.
Sources: [core/auth/public.py:41-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L41-L54)

Sessions change in several places. Each request updates `last_seen_at` on the active `AuthSession`. Logout deletes the session row, and revoking one session or all other sessions runs a bulk `delete` on `AuthSession`. Changing a password deletes existing sessions and creates a new one. Google linking creates or updates a `GoogleIdentity`, and unlinking deletes it.
Sources: [core/auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132); [core/auth/routes.py:1196-1196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1196-L1196); [core/auth/routes.py:1244-1273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1244-L1273); [core/auth/routes.py:677-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L677-L688); [core/auth/routes.py:981-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L981-L985); [core/auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148)

Account deletion is a resumable state machine. The `accept` route creates an `AccountDeletionOperation` and deletes the account's `AuthSession` rows in the same request. The worker scans pending operations, reads each one by id, and commits a checkpoint after every advance. On failure it records an `error_code` and the next attempt time. Expired operations are purged. Erasure runs through named stages (auxiliary, remote, graph, storage, shared, database, references, verify), and each stage returns an `ErasureProgress` checkpoint. The database stage erases up to 16 inventory tables per call, with one session and commit per table, and its cursor is an index into `account_erasure_tables()`. Finalization clears `default_workspace_id`, deletes the `GoogleIdentity` and `AuthSession` rows, and then deletes the `Owner`.
Sources: [core/auth/deletion_routes.py:126-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L128); [core/auth/deletion_worker.py:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L84-L84); [core/auth/deletion_worker.py:123-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L123-L125); [core/auth/deletion_worker.py:136-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L136-L152); [core/auth/deletion_worker.py:182-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L182-L195); [core/auth/deletion_cleanup.py:115-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L115-L151); [core/auth/deletion_worker.py:37-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L37-L49)

Reads that decide admission or session validity use locks. Account lifecycle and session lookups run locked queries in the public auth layer, and `_lock_auth_session` locks the session row in the routes. Login attempt counters and backoff keys are not stored in the relational database. They live in Redis as per-minute and per-account keys.
Sources: [core/auth/public.py:319-325](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L319-L325); [core/auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263); [core/auth/routes.py:478-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L478-L483); [core/auth/routes.py:148-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L148-L173); [core/auth/routes.py:191-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L191-L205)

## Error Handling

The auth package rejects bad input and invalid state with guards that either throw an error or return an error result. Login attempts are throttled before credentials are checked. `_allow_attempt` throws when a single address exceeds 5 attempts, or when a non-login action exceeds 20 requests globally.
Sources: [core/auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173)

`_login_precheck` throws when an account lock is still active, meaning the remaining lock time is a positive integer.
Sources: [core/auth/routes.py:200-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L200-L205)

CSRF validation has two layers. `_csrf_signature` throws when the signing secret is missing. `_valid_csrf` returns an error when the cookie or the submitted token is absent, or when `expires_at` is already past or further ahead than `CSRF_MAX_AGE_SECONDS`.
Sources: [core/auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)
Sources: [core/auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66)
Sources: [core/auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74)

Owner write requests also require a matching CSRF hash.
Sources: [core/auth/dependencies.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L210-L217)

Session resolution is guarded at each step. `_current_session` throws when the row does not belong to an instance operator. The session check throws when the token is missing, when the row is missing or expired, when the session has been idle longer than the configured idle hours, or when the owning account is inactive.
Sources: [core/auth/dependencies.py:104-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L104-L105)
Sources: [core/auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118)
Sources: [core/auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122)
Sources: [core/auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130)
Sources: [core/auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140)

The auth route also rejects a session that is missing, belongs to a different owner, or has expired.
Sources: [core/auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492)

Public auth helpers apply the same kind of checks to actors and lock sets.
Sources: [core/auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269)
Sources: [core/auth/public.py:278-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L278-L279)
Sources: [core/auth/public.py:317-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L317-L318)

Input identifiers are validated before use. `normalize_account_email` rejects values that are empty, longer than 320 characters, contain whitespace, or do not contain exactly one `@`. It also rejects a local part that is empty or longer than 64 characters, or a missing domain. It raises `ValueError` with the message "Invalid email identifier". It performs syntax checks only and does not verify mailbox ownership.
Sources: [core/auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)

Account deletion has its own guards at acceptance time. `accept` throws when the deletion receipt token is missing, when the supplied current password does not verify, when the account still has deletion blockers, or when the receipt is already bound to another operation.
Sources: [core/auth/deletion_routes.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L100-L101)
Sources: [core/auth/deletion_routes.py:104-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L104-L110)
Sources: [core/auth/deletion_routes.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L112-L113)
Sources: [core/auth/deletion_routes.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L115-L116)

The deletion worker guards against inconsistent state while it runs. It throws when the operation has no account or workspace ID, when the database lock connection's PID no longer matches the recorded backend PID, or when the operation's status, phase, or cursor has changed since the checkpoint was taken.
Sources: [core/auth/deletion_worker.py:87-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L87-L90)
Sources: [core/auth/deletion_worker.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L102-L103)
Sources: [core/auth/deletion_worker.py:113-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L113-L119)

The Google sign-in flow handles failures in two ways. `_consume_google_state` raises HTTP 503 when Redis errors or takes longer than 2 seconds, so a lost state is not mistaken for a replay. States longer than 256 characters are treated as absent, and malformed stored JSON returns `None` instead of raising.
Sources: [core/auth/routes.py:996-1015](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L996-L1015)

`_google_link_branch` rolls back and returns `None` when the owner ID is malformed, when the Google subject is already linked to a different owner, when the owner or session cannot be locked, or when the session hash no longer matches the transaction. It also returns `None` when the account is inactive or the identity conflicts with the subject. Recent password reauthentication is required, and a failed check there can raise `HTTPException`.
Sources: [core/auth/routes.py:925-993](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L925-L993)
