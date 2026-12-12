# Core Authentication and Session Layer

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

This component provides the authentication, session, and authorization layer for owner and account access. It lives in the `core/auth` slice of the repository, under `core/`. This run covers only that slice, so the other `core/` folders are outside the scope of this page.

It handles first-run setup status and bootstrap owner creation through `setup_status` and `create_owner`. Its HTTP surface is exposed under `/api/v1/auth`. Feature modules such as goals and tasks, along with the web UI modules, sit outside this component and reach account and session data only through the public facade in `core/auth/public.py`.

Sources: [core/auth/routes.py:242-283](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L242-L283)

## Responsibilities

- Checks first-run setup status and creates the bootstrap owner, as implemented by `setup_status` and `create_owner`.
  Sources: [core/auth/routes.py:242-283](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L242-L283)

- Handles password login through `login` and `_login_verify`, with per-address throttling and per-account backoff keyed by `_login_keys`.
  Sources: [core/auth/routes.py:294-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L332); [core/auth/routes.py:181-181](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L181-L181)

- Hashes and verifies passwords with Argon2 in `hash_password`, `verify_password`, and `verify_login_password`. Login always runs one Argon2 check, using a dummy hash when the account is missing.
  Sources: [core/auth/service.py:1-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/service.py#L1-L32)

- Runs Google OpenID Connect sign-in through the `google_client` OAuth client, which uses PKCE S256 and bounded timeouts. It also handles the `/google/callback` route, `google_unlink`, and account-linking checks in `_google_userinfo_valid`.
  Sources: [core/auth/google.py:1-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google.py#L1-L25); [core/auth/routes.py:1031-1031](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1031); [core/auth/routes.py:1134-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1134-L1134); [core/auth/routes.py:1018-1028](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1018-L1028)

- Authenticates live session tokens in `_account_session`, enforces idle timeouts, and revalidates accounts with `get_active_account`. It also protects state-changing requests with CSRF checks in `_lock_owner_session`, and requires a recent password check through `_require_recent_reauthentication`.
  Sources: [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146); [core/auth/public.py:57-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L57-L109); [core/auth/routes.py:496-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L496-L542); [core/auth/routes.py:425-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L425-L430); [core/auth/routes.py:92-92](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L92-L92)

- Accepts password-confirmed account deletion and exposes progress through a browser-bound receipt cookie, handled by `accept_account_deletion`, `account_deletion_status`, and `set_receipt_cookie`.
  Sources: [core/auth/deletion_routes.py:1-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L1-L156); [core/auth/deletion_routes.py:42-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L42-L42)

- Drives resumable account erasure. `process_account_deletion` advances one stage under a session advisory lock, and `finalize_account_erasure` removes sessions, Google identities, and the owner record only after cleanup finishes. `authorize_account_erasure` checks each cleanup write against the durable operation scope and the disabled account state.
  Sources: [core/auth/deletion_worker.py:60-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L60-L163); [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57); [core/auth/deletion_service.py:15-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L15-L39)

## Key Files and Symbols

The table below lists the files in this run's `core/auth` slice that matter most, with their key symbols and roles.

| File | Key symbols | Role |
|---|---|---|
| `core/auth/deletion_auxiliary.py` | `erase_auxiliary_data`, `_owned_cache_key` | Erases account-owned auxiliary state in bounded pages after the PostgreSQL checkpoint phase |
| `core/auth/deletion_worker.py` | `recover_account_deletions` | Sweeps pending account deletion operations and retries them |
| `core/auth/public.py` | `authenticated_session_ref` | Builds the session reference used to fence protected publications |
| `core/auth/deletion_cleanup.py` | `_table_owner` | Resolves which registered owner contract owns a table |
| `core/auth/recovery.py` | `recover_bootstrap_account_in_uow` | Host-only recovery of the bootstrap owner tombstone |
| `core/auth/models.py` | none listed | SQLAlchemy models for owner accounts, owner sessions, and Google identity links |
| `core/auth/deletion_models.py` | none listed | SQLAlchemy model for account deletion operations |
| `core/auth/google_schemas.py` | none listed | Pydantic schemas for Google OAuth start, status, and password reauthentication |
| `core/auth/__init__.py` | none listed | Package initializer |

Sources: [core/auth/deletion_auxiliary.py:1-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L1-L109); [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202); [core/auth/public.py:183-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L183-L204); [core/auth/deletion_cleanup.py:63-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L63-L68); [core/auth/recovery.py:1-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L1-L81); [core/auth/models.py:1-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L1-L100); [core/auth/deletion_models.py:1-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L1-L46); [core/auth/google_schemas.py:1-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L1-L27); [core/auth/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/__init__.py#L1-L1)

`erase_auxiliary_data` in `core/auth/deletion_auxiliary.py` erases account-owned Redis caches, OAuth cleanup state, and in-process discovery hints in bounded pages, after a PostgreSQL checkpoint phase. It returns a continuation cursor that holds only numeric SCAN progress and a checkpoint marker. The private helper `_owned_cache_key` decides whether a cache key belongs to the account being erased.

Sources: [core/auth/deletion_auxiliary.py:1-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L1-L109); [core/auth/deletion_auxiliary.py:54-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L54-L109); [core/auth/deletion_auxiliary.py:19-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L19-L51)

`recover_account_deletions` in `core/auth/deletion_worker.py` runs at startup and every thirty seconds. It recovers lost enqueues and purges expired receipts. At most four stages run per sweep. Failed operations keep their status and original authority, so they do not silently disappear. Only terminal records expire, and only after seven days.

Sources: [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202)

`authenticated_session_ref` in `core/auth/public.py` detaches the exact actor and session locator that `require_account` established for the current request. It carries no bearer token and does not prove that the session is still valid later. The caller W4 passes the result to `lock_access_fence(auth_sessions=(ref,))` before taking workspace or resource locks. If authentication is missing or mismatched, it raises a 401 `Authentication required`.

Sources: [core/auth/public.py:183-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L183-L204)

`_table_owner` in `core/auth/deletion_cleanup.py` resolves which registered module contract owns a table without importing that module's private models. It raises `ValueError` when a table has no owner.

Sources: [core/auth/deletion_cleanup.py:63-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L63-L68)

`recover_bootstrap_account_in_uow` in `core/auth/recovery.py` is a host-only recovery path for the sanitized bootstrap owner tombstone (account 1). It stages a new password and default workspace in the caller's unit of work. It refuses to proceed if the tombstone or cleanup checks fail.

Sources: [core/auth/recovery.py:1-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L1-L81); [core/auth/recovery.py:16-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L16-L81)

## Interfaces and Dependencies

The component exposes 17 HTTP endpoints under `/api/v1/auth`. Each route maps to a handler in `core/auth/routes.py` or `core/auth/deletion_routes.py`.

| Handler | Method | Path |
|---|---|---|
| `create_owner` | POST | `/api/v1/auth/setup` |
| `setup_status` | GET | `/api/v1/auth/setup-status` |
| `csrf` | GET | `/api/v1/auth/csrf` |
| `login` | POST | `/api/v1/auth/login` |
| `reauthenticate` | POST | `/api/v1/auth/reauthenticate` |
| `google_status` | GET | `/api/v1/auth/google/status` |
| `google_start` | POST | `/api/v1/auth/google/start` |
| `change_password` | POST | `/api/v1/auth/password` |
| `auth_session` | GET | `/api/v1/auth/session` |
| `logout` | POST | `/api/v1/auth/logout` |
| `list_sessions` | GET | `/api/v1/auth/sessions` |
| `revoke_session` | DELETE | `/api/v1/auth/sessions/{session_id}` |
| `revoke_other_sessions` | POST | `/api/v1/auth/sessions/revoke-others` |
| `google_callback` | GET | `/api/v1/auth/google/callback` |
| `google_unlink` | POST | `/api/v1/auth/google/unlink` |
| `preview_account_deletion` | GET | `/api/v1/auth/account/deletion-preview` |
| `accept_account_deletion` | POST | `/api/v1/auth/account/deletion` |
| `account_deletion_status` | GET | `/api/v1/auth/account/deletion-status` |

Sources: [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85) [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651) [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242)

The component's FastAPI dependencies in `core/auth/dependencies.py` are used by these routes and by other modules. They return the authenticated `AuthSession` or raise an `HTTPException` with status 401 or 403.

- `require_owner` and `require_owner_write` gate owner-only access. The write variant also applies origin and CSRF checks.
- `require_account` and `require_account_write` gate account-scoped access. The write variant applies the same origin and CSRF checks without granting instance privilege.
- `_current_session` resolves only complete, active bootstrap sessions for legacy auth paths. Non-bootstrap identities are rejected there even when the rollout flag is enabled.

Sources: [core/auth/dependencies.py:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L149-L149) [core/auth/dependencies.py:189-189](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L189-L189) [core/auth/dependencies.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L157-L157) [core/auth/dependencies.py:165-186](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L165-L186) [core/auth/dependencies.py:93-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L93-L106)

The helpers below sit under those dependencies.

- `derive_key(secret, purpose)` derives purpose-specific keys from the configured secret, including the CSRF HMAC key.
- `_csrf_signature` signs the token and expiry using `settings.csrf_signing_secret`. It raises HTTP 503 when the secret is not configured.
- `_valid_csrf` checks the cookie shape, expiry window, submitted token, and signature using constant-time comparison.
- `_origin_allowed` checks the request origin against the configured settings.
- `is_instance_operator` identifies bootstrap operator sessions.
- `_authorize_owner_write` combines the origin check, owner session lookup, and session-bound CSRF proof for owner writes.

Sources: [core/auth/dependencies.py:25-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L25-L25) [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60) [core/auth/dependencies.py:63-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L63-L77) [core/auth/dependencies.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L49-L49) [core/auth/dependencies.py:88-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L88-L88) [core/auth/dependencies.py:199-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L199-L218)

The component depends on the application `Settings` object, read from `request.app.state.settings`, for CSRF signing secrets and origin rules. It also depends on an `AsyncSession` supplied by `get_session`, which the dependency signatures receive.

Sources: [core/auth/dependencies.py:199-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L199-L218) [core/auth/dependencies.py:165-186](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L165-L186)

## Data and State

The component persists four entities: `Owner`, `AuthSession`, `GoogleIdentity`, and `AccountDeletionOperation`.

| Entity | Table | Key fields |
|---|---|---|
| `Owner` | `owner` | `id`, `password_hash`, `email`, `account_state` (default `active`), `default_workspace_id`, `email_verified_at` |
| `AuthSession` | `auth_session` | `token_hash`, `owner_id`, `csrf_hash`, `reauthenticated_at`, `expires_at`, `last_seen_at` |
| `GoogleIdentity` | `google_identity` | `owner_id`, `issuer`, `subject`, `email` |
| `AccountDeletionOperation` | `account_deletion_operations` | `id`, `receipt_hash`, `account_id`, `status`, `phase`, `cursor`, `error_code`, `next_attempt_at`, `expires_at` |

Sources: [core/auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62); [core/auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82); [core/auth/models.py:85-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L85-L100); [core/auth/deletion_models.py:14-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L14-L46)

First-run setup creates `Owner` with `id=1`. `provision_bootstrap_account_in_uow` flushes the owner first, then provisions the default workspace and membership, and sets `default_workspace_id` last. The helper commits nothing, so the caller can roll back the whole unit if setup races with another request.

Sources: [core/auth/public.py:41-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L41-L54)

`AuthSession` stores hashes (`token_hash`, `csrf_hash`) rather than raw token values. Session rows change in these ways:

- `logout` deletes the current row.
- `revoke_other_sessions` and `revoke_session` delete rows in bulk or by identifier.
- `reauthenticate` sets `reauthenticated_at`.
- `_account_session` writes `last_seen_at` only when more than `_LAST_SEEN_TOUCH_SECONDS` have passed since the last touch, which limits write volume.

Sources: [core/auth/routes.py:1196-1196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1196-L1196); [core/auth/routes.py:1244-1249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1244-L1249); [core/auth/routes.py:1268-1273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1268-L1273); [core/auth/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L646-L646); [core/auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132)

Password change updates `owner.password_hash`, deletes the existing sessions, and creates a new session for the caller.

Sources: [core/auth/routes.py:676-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L676-L677); [core/auth/routes.py:680-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L680-L688)

Google linking writes to `GoogleIdentity` and `Owner`. It creates an identity when none exists and updates the stored email on an existing one. It sets `email_verified_at` when the Google email matches the owner's email, and it deletes the caller's session during the link step. Unlinking deletes the identity row.

Sources: [core/auth/routes.py:981-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L981-L985); [core/auth/routes.py:988-988](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L988-L988); [core/auth/routes.py:991-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L991-L991); [core/auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148)

Account deletion starts in `accept_account_deletion`. It creates an `AccountDeletionOperation`, deletes every `AuthSession` for the owner, and sets `owner.account_state` to `"disabled"`. The background worker then drives the operation.

## Error Handling

Rate limiting in `_allow_attempt` rejects a login attempt when the per-address count is above 5, or when a non-login action occurs while the global count is above 20. The guard raises.
Sources: [core/auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173)

`_login_precheck` raises when `remaining` is an integer greater than zero, so a login is refused while that remaining value is still positive.
Sources: [core/auth/routes.py:200-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L200-L205)

`_csrf_signature` raises when no signing secret is configured, so a CSRF token cannot be signed without one.
Sources: [core/auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)

`_valid_csrf` does not raise. When the cookie or the submitted token is missing, it returns an error result. It also returns an error result when the token's `expires_at` is in the past or is later than `now + CSRF_MAX_AGE_SECONDS`.
Sources: [core/auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66), [core/auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74)

`_current_session` raises when the session row does not pass `is_instance_operator`, so a non-operator row is rejected.
Sources: [core/auth/dependencies.py:104-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L104-L105)

`_account_session` raises when no account matches the session, and it raises when the session has been idle for longer than `idle_hours`.
Sources: [core/auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140), [core/auth/dependencies.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L129-L130)

`accept_account_deletion` checks four conditions before a deletion is accepted, and each one raises:
- A missing token.
- A `current_password` that fails `verify_password` against the owner's `password_hash`.
- Any remaining blockers.
- An existing deletion request.

Sources: [core/auth/deletion_routes.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L100-L101), [core/auth/deletion_routes.py:104-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L104-L110), [core/auth/deletion_routes.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L112-L113), [core/auth/deletion_routes.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L115-L116)

`process_account_deletion` guards the resumable erasure run. It raises when the operation is missing, or when its phase, cursor, or status (which must be `"running"`) does not match the expected state. It also raises when `account_id` or `workspace_id` is missing, and when the database backend PID does not match the expected `backend_pid`.
Sources: [core/auth/deletion_worker.py:113-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L113-L119), [core/auth/deletion_worker.py:87-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L87-L90), [core/auth/deletion_worker.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L102-L103)

`normalize_account_email` in `core/auth/public.py` raises `ValueError("Invalid email identifier")`. It rejects empty or oversized input (over 320 characters), input containing whitespace, and input without exactly one `@`. It also rejects an empty local or domain part, or a local part longer than 64 characters. This check covers syntax only and does not verify mailbox ownership.
Sources: [core/auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)

`_consume_google_state` raises an HTTP 503 when Redis raises a `RedisError` or the 2-second bound times out. This keeps a lost state from being mistaken for a replay. A missing, oversized, or malformed state, or JSON that fails to decode, returns `None` and does not raise.
Sources: [core/auth/routes.py:996-1015](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L996-L1015)

The recent-reauthentication check can also raise `HTTPException`, which the caller handles through its rollback.
Sources: [core/auth/routes.py:925-993](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L925-L993)
