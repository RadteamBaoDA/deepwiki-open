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

The core auth component is the authentication and account-lifecycle layer of the repository. It covers owner bootstrap and first-run setup, password and Google OAuth login, session and CSRF handling, password changes, and account deletion support. It bootstraps the singleton owner account and reports whether first-run setup is complete. It also verifies password logins, applies attempt throttling, and issues sessions. Google OpenID Connect login and account linking are handled here as well.
Sources: [core/auth/routes.py:242-283](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L242-L283); [core/auth/routes.py:335-417](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L335-L417); [core/auth/google.py:11-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google.py#L11-L25)

The component sits in the `core/auth` package. Its HTTP interface is exposed under `/api/v1/auth`, and its routes cover setup, login, sessions, CSRF, password changes, Google linking, and account deletion. Account deletion is split across `core/auth/deletion_routes.py`, `core/auth/deletion_service.py`, and `core/auth/deletion_worker.py`. Other modules reach this layer through its public entry point, `core/auth/public.py`, which provides account email normalization and lookup.
Sources: [core/auth/deletion_routes.py:58-133](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L133); [core/auth/deletion_service.py:15-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L15-L39); [core/auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)

The component does not cover goal and task management, which belongs to the owner-scoped goal and task modules, or the wider system wiring described in the related pages: [Key Flows](key_flows), [System Architecture](architecture), [Repository Overview](overview), and [Configuration](configuration). Its scope is limited to the identity, session, and account-lifecycle concerns listed above.
Sources: [core/auth/routes.py:496-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L496-L542); [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146)

## Responsibilities

- Bootstraps the singleton owner account and reports first-run setup status. Sources: [core/auth/routes.py:242-283](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L242-L283)
- Verifies password logins outside the owner row lock, applies per-address attempt throttling and per-account backoff, and issues sessions. Sources: [core/auth/routes.py:335-417](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L335-L417); [core/auth/routes.py:181-181](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L181-L181)
- Runs Google OpenID Connect login, account linking, and invitation enrollment, and validates the returned userinfo. Sources: [core/auth/google.py:11-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google.py#L11-L25); [core/auth/routes.py:820-883](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L820-L883); [core/auth/routes.py:1018-1028](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1018-L1028)
- Issues, rotates, and validates session and CSRF state, and checks that the account is still active on each request. Sources: [core/auth/routes.py:496-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L496-L542); [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146)
- Requires a successful password check within the previous five minutes before sensitive account changes. Sources: [core/auth/routes.py:425-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L425-L430)
- Hashes and verifies passwords with Argon2, using a dummy hash for missing accounts to reduce timing differences. Sources: [core/auth/service.py:1-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/service.py#L1-L32)
- Provides password-confirmed account deletion, with a preview step and a browser-bound status receipt. Sources: [core/auth/deletion_routes.py:58-133](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L133)
- Authorizes erasure scope and runs durable, resumable erasure stages that finish by removing sessions, Google identities, and the owner record. Sources: [core/auth/deletion_service.py:15-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L15-L39); [core/auth/deletion_worker.py:1-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L1-L202)

## Key Files and Symbols

The most important files in this component handle account erasure, deletion recovery, ORM persistence, bootstrap recovery, session references, and API-layer validation.

| File | Role | Key symbols |
|---|---|---|
| `core/auth/deletion_auxiliary.py` | Erases account-owned Redis caches, OAuth cleanup state, and in-process discovery hints in bounded pages, after a PostgreSQL checkpoint phase. It returns a continuation cursor that holds only numeric SCAN progress and a checkpoint marker. | `erase_auxiliary_data`, `_owned_cache_key` (decides whether a cache key belongs to the account being erased) |
| `core/auth/deletion_worker.py` | Periodic sweep, run at startup and every thirty seconds. It recovers lost enqueues and purges expired receipts. At most four stages run per sweep, and failed operations keep their status and original authority. | `recover_account_deletions` |
| `core/auth/deletion_cleanup.py` | Resolves which registered module owns a table's erasure contract, without importing that module's private models. | `_table_owner` (raises `ValueError` when a table has no owner) |
| `core/auth/deletion_models.py` | Defines the ORM model for account deletion operations. Each one binds an opaque receipt to the original account and workspace scope until erasure. After completion, only the status is kept. | `AccountDeletionOperation` |
| `core/auth/models.py` | Defines ORM models for owner accounts, persisted owner sessions, and Google identity links. Constraints and indexes enforce normalized emails, valid account states, and workspace ownership. | Owner account, owner session, and Google identity link models |
| `core/auth/recovery.py` | Host-only recovery of the sanitized bootstrap owner tombstone (account 1). It stages a new password and default workspace in the caller's unit of work, and refuses to proceed if the tombstone or cleanup checks fail. | `recover_bootstrap_account_in_uow` |
| `core/auth/public.py` | Builds a detached reference to the exact actor and session that `require_account` established on the request. Auth does not use it to prove later validity. Protected publications pass it to `lock_access_fence`. Missing or mismatched authentication returns 401. | `authenticated_session_ref` |
| `core/auth/google_schemas.py` | Pydantic request and response schemas for Google OAuth start, status, and password reauthentication. Field constraints on the request models provide API-layer validation. | Google OAuth start, status, and reauthentication request and response schemas |
| `core/auth/__init__.py` | Package marker with a single line and no symbols of its own. | None |

Sources: [core/auth/deletion_auxiliary.py:1-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L1-L109), [core/auth/deletion_auxiliary.py:54-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L54-L109), [core/auth/deletion_auxiliary.py:19-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L19-L51), [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202), [core/auth/deletion_cleanup.py:63-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L63-L68), [core/auth/deletion_models.py:1-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L1-L46), [core/auth/models.py:1-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L1-L100), [core/auth/recovery.py:1-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L1-L81), [core/auth/recovery.py:16-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L16-L81), [core/auth/public.py:183-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L183-L204), [core/auth/google_schemas.py:1-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L1-L27), [core/auth/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/__init__.py#L1-L1)

## Interfaces and Dependencies

This component exposes its HTTP interface under `/api/v1/auth`. The routes cover setup, login, sessions, CSRF, password changes, Google linking, and account deletion.

| Method and path | Handler | Location |
|---|---|---|
| GET `/api/v1/auth/setup-status` | `setup_status` | core/auth/routes.py:234-235 |
| POST `/api/v1/auth/setup` | `create_owner` | core/auth/routes.py:241-242 |
| GET `/api/v1/auth/csrf` | `csrf` | core/auth/routes.py:286-287 |
| POST `/api/v1/auth/login` | `login` | core/auth/routes.py:294-295 |
| POST `/api/v1/auth/reauthenticate` | `reauthenticate` | core/auth/routes.py:630-631 |
| POST `/api/v1/auth/password` | `change_password` | core/auth/routes.py:650-651 |
| GET `/api/v1/auth/google/status` | `google_status` | core/auth/routes.py:617-618 |
| POST `/api/v1/auth/google/start` | `google_start` | core/auth/routes.py:698-699 |
| GET `/api/v1/auth/google/callback` | `google_callback` | core/auth/routes.py:1031-1032 |
| POST `/api/v1/auth/google/unlink` | `google_unlink` | core/auth/routes.py:1133-1134 |
| GET `/api/v1/auth/session` | `auth_session` | core/auth/routes.py:1153-1154 |
| POST `/api/v1/auth/logout` | `logout` | core/auth/routes.py:1186-1187 |
| GET `/api/v1/auth/sessions` | `list_sessions` | core/auth/routes.py:1208-1209 |
| POST `/api/v1/auth/sessions/revoke-others` | `revoke_other_sessions` | core/auth/routes.py:1237-1238 |
| DELETE `/api/v1/auth/sessions/{session_id}` | `revoke_session` | core/auth/routes.py:1256-1257 |
| GET `/api/v1/auth/account/deletion-preview` | `preview_account_deletion` | core/auth/deletion_routes.py:58-59 |
| POST `/api/v1/auth/account/deletion` | `accept_account_deletion` | core/auth/deletion_routes.py:84-85 |
| GET `/api/v1/auth/account/deletion-status` | `account_deletion_status` | core/auth/deletion_routes.py:136-137 |

Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651) [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85) [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)

The component relies on shared authentication dependencies in `core/auth/dependencies.py`. The FastAPI dependencies `require_account`, `require_owner`, `require_owner_write`, and `require_account_write` authenticate session tokens and return an `AuthSession` or raise a 401 or 403. Write dependencies also apply origin and CSRF checks. Helper functions include `derive_key`, `_csrf_signature`, `_valid_csrf`, `_current_session`, and `is_instance_operator`.

Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218) [core/auth/dependencies.py:25-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L25-L34) [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60) [core/auth/dependencies.py:63-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L63-L77) [core/auth/dependencies.py:93-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L93-L106) [core/auth/dependencies.py:149-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L149-L157) [core/auth/dependencies.py:189-189](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L189-L189) [core/auth/dependencies.py:165-186](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L165-L186) [core/auth/dependencies.py:199-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L199-L218)

```mermaid
graph TD
    R[core/auth/routes.py] --> D1[require_account]
    R --> D2[require_owner]
    DR[core/auth/deletion_routes.py] --> D1
    D3[require_account_write] --> D1
    D4[require_owner_write] --> D2
    D4 --> AO[_authorize_owner_write]
    AO --> VC[_valid_csrf]
    D3 --> VC
    VC --> CS[_csrf_signature]
    CS --> DK[derive_key]
```

Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218) [core/auth/dependencies.py:25-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L25-L34) [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60) [core/auth/dependencies.py:63-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L63-L77) [core/auth/dependencies.py:149-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L149-L157) [core/auth/dependencies.py:165-186](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L165-L186) [core/auth/dependencies.py:189-189](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L189-L189) [core/auth/dependencies.py:199-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L199-L218) [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59)

The provided context does not show this component publishing or consuming events. The external event names `task.created`, `task.updated`, and `task.deleted` are not attributed to it here.

Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218)

## Data and State

The component persists its state in four main entities: the `Owner` account, the `AuthSession` record, the `GoogleIdentity` link, and the `AccountDeletionOperation` record that tracks account erasure. The `owner` table holds the account row with `password_hash`, optional `email`, `account_state` (default `active`), and `default_workspace_id`.
Sources: [core/auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62)

`AuthSession` maps to the `auth_session` table. It stores hashed values (`token_hash`, `csrf_hash`), the owning `owner_id`, and timestamps for `created_at`, `reauthenticated_at`, `expires_at`, and `last_seen_at`. Each session is associated with its owner.
Sources: [core/auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82)

`GoogleIdentity` maps to the `google_identity` table. It links an owner to an external Google account through `owner_id`, `issuer`, `subject`, and `email`.
Sources: [core/auth/models.py:85-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L85-L100)

`AccountDeletionOperation` maps to `account_deletion_operations`. It holds a UUID `id`, a `receipt_hash`, the `account_id` and `workspace_id` being erased, and the lifecycle fields `status` and `phase` (both default `queued`). Its resumable `cursor` is a dict, and it also records `error_code`, `next_attempt_at`, `created_at`, `completed_at`, and `expires_at`.
Sources: [core/auth/deletion_models.py:14-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L14-L46)

Bootstrap creates the first account in a caller-owned unit of work. `provision_bootstrap_account_in_uow` adds `Owner` with id 1 and flushes it. It then provisions the default workspace and sets `default_workspace_id`, flushing in that order. The helper commits nothing, so the caller can roll back the whole unit if a competing setup wins.
Sources: [core/auth/public.py:41-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L41-L54)

Login and password changes create and remove sessions. Login creates an `AuthSession`. Password change deletes the existing sessions and creates a new one within the same flow. Logout deletes the current session row. Revoke-one and revoke-other operations delete `AuthSession` rows through `session.execute`. Requests touching a session update `last_seen_at`, and the CSRF endpoint updates `csrf_hash`.
Sources: [core/auth/routes.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L414-L414), [core/auth/routes.py:677-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L677-L688), [core/auth/routes.py:1160-1196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1160-L1196), [core/auth/routes.py:1244-1273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1244-L1273), [core/auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132)

Google linking writes to `GoogleIdentity`. A link creates a new identity row and can update its `email`. Unlink deletes the identity row. Google login and link branches read the identity by `scalar` before deciding which path to take.
Sources: [core/auth/routes.py:899-904](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L899-L904), [core/auth/routes.py:945-950](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L945-L950), [core/auth/routes.py:981-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L981-L985), [core/auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148)

Account deletion moves through persisted stages. Accepting a deletion creates an `AccountDeletionOperation` and deletes the account's `AuthSession` rows. The worker reads pending operations, saves a checkpoint after each step with a commit, and records failures on the same row. It purges expired operations as well.
Sources: [core/auth/deletion_routes.py:126-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L128), [core/auth/deletion_worker.py:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L84-L84), [core/auth/deletion_worker.py:123-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L123-L152), [core/auth/deletion_worker.py:182-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L182-L195)

Final erasure removes the account's data in a fixed order. The worker clears `default_workspace_id`, deletes the `AuthSession` and `GoogleIdentity` rows, and then deletes the `Owner`. Database erasure works through the inventory table list. Each call handles up to 16 tables, opening one session and one commit per table. The checkpoint is the table index, and an invalid index raises `ValueError`.
Sources: [core/auth/deletion_worker.py:37-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L37-L49), [core/auth/deletion_cleanup.py:115-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L115-L151)

Lifecycle locks guard concurrent changes. Reads of the owner and session during admission and lifecycle checks use row locks, which keeps account-state transitions from racing with session revalidation.
Sources: [core/auth/public.py:250-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L263), [core/auth/public.py:319-325](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L319-L325)

The erasure pipeline advances through named stages, and each stage returns an `ErasureProgress` checkpoint that the worker stores before moving on.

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

Account email identifiers are checked before they are used. `normalize_account_email` strips and lowercases the value, then raises `ValueError("Invalid email identifier")` if it is longer than 320 characters, does not contain exactly one `@`, contains whitespace, has an empty or over-long local part (more than 64 characters), or has an empty domain. This is syntax normalization only and does not verify mailbox ownership. `account_id_for_email` applies the same normalization before it queries the owner table.
Sources: [core/auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)

Sources: [core/auth/public.py:283-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L283-L287)

Login attempts are throttled in `_allow_attempt`. It throws when the per-address count exceeds 5, or when a non-login action has a global count above 20. Before a login proceeds, `_login_precheck` throws when the lock remaining time is a positive integer, which blocks the attempt while the lock is active.
Sources: [core/auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173)

Sources: [core/auth/routes.py:200-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L200-L205)

CSRF checks reject incomplete or stale tokens. `_valid_csrf` returns an error when the cookie or the submitted token is missing, and when `expires_at` is already past or later than `now + CSRF_MAX_AGE_SECONDS`. `_csrf_signature` throws when no secret is configured. For owner writes, `authorize_owner_write` throws when the CSRF check fails or when the stored `csrf_hash` does not match the submitted token under a constant-time comparison.
Sources: [core/auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66)

Sources: [core/auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74)

Sources: [core/auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)

Sources: [core/auth/dependencies.py:210-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L210-L217)

Session resolution rejects sessions that are missing, expired, idle too long, or tied to an inactive account. `_current_session` throws when the operator row is not a bootstrap instance operator. The account-session path throws when the token is missing, when the row is missing or expired, when the idle time exceeds the configured `idle_hours`, and when the account is `None`. The route-level `auth_session_invalid` guard throws when the auth session is missing, belongs to a different owner, or has expired.
Sources: [core/auth/dependencies.py:104-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L104-L105)

Sources: [core/auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118)

Sources: [core/auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122)

Sources: [core/auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130)

Sources: [core/auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140)

Sources: [core/auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492)

Accepting an account deletion checks the receipt, the password, and any blockers before it proceeds. The accept flow throws when the receipt token is `None`, when the receipt is already bound to another record (`existing is not None`), when `verify_password` rejects `body.current_password`, and when deletion blockers remain.
Sources: [core/auth/deletion_routes.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L100-L101)

Sources: [core/auth/deletion_routes.py:104-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L104-L110)

Sources: [core/auth/deletion_routes.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L112-L113)

Sources: [core/auth/deletion_routes.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L115-L116)

The deletion worker checks its own state at each step. `account_deletion.invariant_account_workspace` throws when the operation has no account or workspace. `account_deletion.lock_connection_changed` throws when the database backend PID no longer matches the one that holds the lock. `account_deletion.checkpoint_changed` throws when the operation is missing, its phase or cursor has moved, or its status is no longer `"running"`. These guards stop a resumed job from continuing on stale state.
Sources: [core/auth/deletion_worker.py:87-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L87-L90)

Sources: [core/auth/deletion_worker.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L102-L103)

Sources: [core/auth/deletion_worker.py:113-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L113-L119)

Lock-set and session checks in `public.py` throw when the actor's account is missing, when the actor is not in the set of locked IDs, or when the session reference is no longer current (missing, owned by another account, or expired). These checks prevent a caller from acting on an account it has not locked or on a session that is no longer valid.
Sources: [core/auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269)

Sources: [core/auth/public.py:278-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L278-L279)

Sources: [core/auth/public.py:317-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L317-L318)

Google OAuth linking rejects ownership conflicts and returns no result. `_google_link_branch` returns `None` and rolls back when the transaction's `owner_id` is not an integer, when the Google subject is already linked to a different owner, when the owner cannot be locked, when the session hash differs from the transaction, when the account is not active, or when the identity or subject belongs to another owner. It also requires recent password reauthentication, and it applies verified-mailbox evidence only when the owner email matches the Google email.
Sources: [core/auth/routes.py:925-993](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L925-L993)

The OAuth state is consumed once. `_consume_google_state` raises an HTTP 503 with "Authentication is temporarily unavailable" when Redis raises an error or does not respond within 2 seconds, so a lost state is not treated as a replay. A state value longer than 256 characters, or one that does not parse as JSON, is treated as absent and returns `None`.
Sources: [core/auth/routes.py:996-1015](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L996-L1015)
