# Key Flows

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [modules/goals/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py)
- [core/auth/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py)
- [modules/tasks/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py)
- [core/auth/dependencies.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py)
- [core/auth/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py)
- [core/auth/deletion_cleanup.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py)
- [core/auth/deletion_service.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py)
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
- [core/auth/deletion_routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py)
- [modules/goals/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py)
- [modules/tasks/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py)
- [modules/goals/tools.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py)
- [modules/tasks/tools.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py)
- [apps/web/src/modules/account/account-deletion.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx)
- [apps/web/src/modules/account/deletion-api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts)
</details>

## Purpose and Scope

This page summarizes the principal end-to-end flows in the owner-scoped goal and task workspace. It covers authentication and session handling, goal and task management, account deletion, and agent access. The workspace is built for one individual owner, and every flow runs in that owner's scope.

Each flow is described in the same way so it can be read and compared. Entry Points names where a flow starts, such as a UI action, an HTTP endpoint, a job, or a consumer. Main Flows lists the steps and what each step changes. Error Handling covers the guards and messages that stop a flow. State Changes covers state transitions and calculations. Most flows start at an HTTP endpoint under `/api/v1/auth`, `/api/v1/goals`, or `/api/v1/tasks`. For configuration values that these flows depend on, see [Configuration](configuration).

Sources: [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277) [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185) [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125) [apps/web/src/modules/account/account-deletion.tsx:1-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L1-L196)

## Entry Points

Most flows start at an HTTP endpoint. Auth routes sit under `/api/v1/auth`, goal routes under `/api/v1/goals`, and task routes under `/api/v1/tasks`. Each path maps to one handler function. The table below lists the entry points that start the main flows.

Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295)

| Flow | Method and path | Handler |
|---|---|---|
| Owner bootstrap check | GET `/api/v1/auth/setup-status` | `setup_status` |
| Owner creation | POST `/api/v1/auth/setup` | `create_owner` |
| Login | POST `/api/v1/auth/login` | `login` |
| Google sign-in start | POST `/api/v1/auth/google/start` | `google_start` |
| Google callback | GET `/api/v1/auth/google/callback` | `google_callback` |
| Session list and revoke | GET `/api/v1/auth/sessions`, DELETE `/api/v1/auth/sessions/{session_id}` | `list_sessions`, `revoke_session` |
| Goal create | POST `/api/v1/goals` | `create_goal` |
| Goal update and delete | PATCH and DELETE `/api/v1/goals/{goal_id}` | `update_goal`, `delete_goal` |
| Plan acceptance | POST `/api/v1/goals/{goal_id}/accept-plan` | `accept_plan` |
| Task create and update | POST `/api/v1/tasks`, PATCH `/api/v1/tasks/{task_id}` | `create_task`, `update_task` |
| Deletion preview and status | GET `/api/v1/auth/account/deletion-preview`, GET `/api/v1/auth/account/deletion-status` | `preview_account_deletion`, `account_deletion_status` |
| Deletion accept | POST `/api/v1/auth/account/deletion` | `accept_account_deletion` |

Sources: [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145) [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177) [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85) [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87) [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123) [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167) [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119) [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155) [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242)

Protected state-changing requests start with a CSRF token. The client fetches it from `GET /api/v1/auth/csrf`, and the token must match the CSRF cookie. Requests that fail this check are rejected before the handler runs.

Sources: [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) [core/auth/dependencies.py:63-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L63-L77)

The account deletion UI starts in `AccountDeletionSection`, which opens a destructive-action dialog. `useAccountDeletionController` loads the blocker preview and runs the deletion mutation. The web client reads status through `readAccountDeletionStatus`, which calls `/api/v1/auth/account/deletion-status`, and submits the accept request through `acceptAccountDeletion`. The status view uses `useAccountDeletionStatusController`.

Sources: [apps/web/src/modules/account/account-deletion.tsx:1-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L1-L196) [apps/web/src/modules/account/account-deletion.tsx:61-135](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L61-L135) [apps/web/src/modules/account/deletion-api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L17-L21) [apps/web/src/modules/account/deletion-api.ts:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L27-L27) [apps/web/src/modules/account/deletion-status.tsx:88-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L88-L88)

Background consumers continue deletion after the request returns. `recover_account_deletions` runs at sweep time. It purges expired succeeded operations and sends up to four pending operations through `process_account_deletion`, which advances one stage under a session advisory lock. Each stage is executed by `erase_account_data`, which dispatches on the persisted phase name.

Sources: [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202) [core/auth/deletion_worker.py:60-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L60-L73) [core/auth/deletion_cleanup.py:181-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L181-L240)

## Main Flows

### Account deletion

`accept_account_deletion` runs when the user accepts deletion. It creates an `AccountDeletionOperation` record, deletes the owner's `AuthSession` rows, and sets `owner.account_state` to `"disabled"`. [core/auth/deletion_routes.py:126-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L128)

Sources: [core/auth/deletion_routes.py:126-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L128), [core/auth/deletion_routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L127-L127)

`process_account_deletion` reads the `AccountDeletionOperation` by id, then updates it and commits the change in stages. [core/auth/deletion_worker.py:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L84-L84) [core/auth/deletion_worker.py:123-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L123-L125) [core/auth/deletion_worker.py:136-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L136-L152)

Sources: [core/auth/deletion_worker.py:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L84-L84), [core/auth/deletion_worker.py:123-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L123-L125), [core/auth/deletion_worker.py:136-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L136-L152)

`finalize_account_erasure` completes the erasure. It clears `owner.default_workspace_id`, deletes the owner's `AuthSession` and `GoogleIdentity` rows, and then deletes the `Owner` record. [core/auth/deletion_worker.py:37-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L37-L49)

Sources: [core/auth/deletion_worker.py:37-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L37-L49)

`recover_account_deletions` reads pending `AccountDeletionOperation` rows and deletes the ones it resolves, so an interrupted deletion can resume. [core/auth/deletion_worker.py:182-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L182-L184) [core/auth/deletion_worker.py:187-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L187-L195)

Sources: [core/auth/deletion_worker.py:182-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L182-L184), [core/auth/deletion_worker.py:187-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L187-L195)

```mermaid
sequenceDiagram
    participant U as Signed-in user
    participant R as accept_account_deletion
    participant W as process_account_deletion
    participant F as finalize_account_erasure
    U->>R: Accept deletion
    R->>R: Create AccountDeletionOperation, delete AuthSession rows, set account_state to disabled
    W->>W: Read operation, update, commit
    W->>F: Erase owner data
    F->>F: Delete AuthSession, GoogleIdentity, then Owner
```

Sources: [core/auth/deletion_routes.py:126-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L128), [core/auth/deletion_worker.py:84-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L84-L152), [core/auth/deletion_worker.py:37-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L37-L49)

### Login, session, and logout

`_login_verify` reads the `Owner` and then creates an `AuthSession` on successful verification. [core/auth/routes.py:355-355](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L355-L355) [core/auth/routes.py:366-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L366-L366) [core/auth/routes.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L414-L414)

Sources: [core/auth/routes.py:355-355](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L355-L355), [core/auth/routes.py:366-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L366-L366), [core/auth/routes.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L414-L414)

`auth_session` reads the session through `_account_session`. It updates `row.csrf_hash` when a CSRF token is issued. [core/auth/routes.py:1160-1160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1160-L1160) [core/auth/routes.py:1180-1180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1180-L1180)

Sources: [core/auth/routes.py:1160-1160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1160-L1160), [core/auth/routes.py:1180-1180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1180-L1180)

`_account_session` refreshes `row.last_seen_at` only when the time since the last touch exceeds `_LAST_SEEN_TOUCH_SECONDS`. [core/auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132)

Sources: [core/auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132)

`logout` deletes the current `AuthSession`. [core/auth/routes.py:1196-1196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1196-L1196)

Sources: [core/auth/routes.py:1196-1196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1196-L1196)

### Password change and reauthentication

`reauthenticate` sets `auth_session.reauthenticated_at` to the current UTC time. [core/auth/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L646-L646)

Sources: [core/auth/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L646-L646)

`change_password` replaces `owner.password_hash` with a hash computed off the event loop. It deletes existing `AuthSession` rows and then creates a new `AuthSession`. [core/auth/routes.py:676-676](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L676-L676) [core/auth/routes.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L677-L677) [core/auth/routes.py:680-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L680-L688)

Sources: [core/auth/routes.py:676-676](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L676-L676), [core/auth/routes.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L677-L677), [core/auth/routes.py:680-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L680-L688)

### Google sign-in and link

`_google_login_branch` reads the matching `GoogleIdentity`. [core/auth/routes.py:899-904](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L899-L904)

Sources: [core/auth/routes.py:899-904](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L899-L904)

`_google_link_branch` reads the `GoogleIdentity` for the email. If none exists, it creates one. Otherwise it updates `identity.email`. When `owner.email` matches the Google email, it sets `owner.email_verified_at`. It also deletes the `auth` session row. [core/auth/routes.py:945-950](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L945-L950) [core/auth/routes.py:981-983](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L981-L983) [core/auth/routes.py:985-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L985-L985) [core/auth/routes.py:988-988](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L988-L988) [core/auth/routes.py:991-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L991-L991)

Sources: [core/auth/routes.py:945-950](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L945-L950), [core/auth/routes.py:981-983](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L981-L983), [core/auth/routes.py:985-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L985-L985), [core/auth/routes.py:988-988](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L988-L988), [core/auth/routes.py:991-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L991-L991)

`google_unlink` deletes the `GoogleIdentity` row. [core/auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148)

Sources: [core/auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148)

### Bootstrap and invited accounts

`provision_bootstrap_account_in_uow` creates the first `Owner`. [core/auth/public.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L50-L51)

Sources: [core/auth/public.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L50-L51)

`recover_bootstrap_account_in_uow` reads the `Owner` and then updates and flushes it. [core/auth/recovery.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L34-L34) [core/auth/recovery.py:77-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L77-L81)

Sources: [core/auth/recovery.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L34-L34), [core/auth/recovery.py:77-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L77-L81)

`provision_invited_account_in_uow` creates an `Owner` and a `GoogleIdentity`. [core/auth/public.py:386-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L386-L386) [core/auth/public.py:389-397](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L389-L397)


## Error Handling

Session and account guards run before any goal or task work. `_account_session` rejects a request with HTTP 401 and the detail "Authentication required" when the token is missing, the `AuthSession` row is absent or expired, the row has been idle longer than `session_idle_hours`, or `get_active_account` returns no account.

Sources: [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146)

`get_active_account` fails closed. It returns no account when the account is not account 1 and the multi-workspace rollout flag is off. It also returns no account when the owner is not active, lacks a password hash or default workspace, has an unnormalized email, has inconsistent email verification fields, or lacks an owner membership in its default workspace. The caller then turns that result into the 401 above.

Sources: [core/auth/public.py:57-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L57-L109)

The owner-write guard `_authorize_owner_write` checks three things in order. A disallowed origin returns 403 "Origin is not allowed". An owner session that fails `require_owner` stops the request. A CSRF token that fails the cookie or session-hash comparison returns 403 "CSRF token is invalid" with the header `X-CSRF-Error: invalid`. `_csrf_signature` returns 503 "CSRF protection is not configured" when no signing secret is set.

Sources: [core/auth/dependencies.py:199-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L199-L218), [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60)

Two routes add further guards. `_require_recent_reauthentication` returns 403 "Reauthentication required" when the last owner password check is missing, is more than five minutes old, or is in the future. `_lock_auth_session` takes a `nowait` row lock. PostgreSQL lock contention (SQLSTATE `55P03`) becomes 409 "Authentication state changed; retry the request". A missing, mismatched, or expired session returns 401.

Sources: [core/auth/routes.py:425-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L425-L430), [core/auth/routes.py:433-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L433-L441), [core/auth/routes.py:475-493](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L475-L493)

Account erasure has its own guards. `authorize_account_erasure` raises `PermissionError` "Account erasure scope is not authorized" when the deletion operation is not in `queued`, `running`, or `failed`, when the owner is not `disabled`, or when the blocking workspace does not match the scope. Erasure stops on a bad checkpoint with `ValueError`. Any other failure in a database erasure step is wrapped as `AccountErasureStageError("data_cleanup_failed")`, and that step is retried.

Sources: [core/auth/deletion_service.py:15-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L15-L39), [core/auth/deletion_cleanup.py:115-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L115-L151)

The goal module uses `GoalMissing` for a goal outside the caller's workspace or absent. Revision fences in `update_goal` and `delete_goal` raise `GoalConflict` with `stale_revision` when the expected revision differs, or with `revision_exhausted` once the revision reaches `MAX_REVISION`. `update_goal` also raises `ValueError` when `title` or `status` is cleared, or when a goal would hold more than 100 milestone, task, and entity references. `delete_goal` converts a task-side `TaskConflict` from `detach_goal_tasks` into a `GoalConflict`.

Sources: [modules/goals/public.py:729-748](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L729-L748), [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726), [modules/goals/public.py:794-836](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L794-L836)

The task module applies similar checks. `update_task` raises `TaskMissing` when the task is absent or deleted and rejects a stale revision. It also raises `ValueError` for mutually exclusive `due_date` and `due_at`, a cleared `title`, or `completed_at` on a task that is not `done`. Invalid entity references become `ValueError`. `delete_task` applies the same revision fence. `list_tasks` rejects an invalid IANA timezone with `ValueError`. `create_task_in_uow` rejects a malformed idempotency scope and raises `TaskConflict` with `task_id_conflict` when the server-generated ID is already taken.

Sources: [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665), [modules/tasks/public.py:340-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L340-L365), [modules/tasks/public.py:776-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L776-L853), [modules/tasks/public.py:736-773](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L736-L773), [modules/tasks/public.py:390-445](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L390-L445)

The task routes translate these domain exceptions into HTTP responses. `TaskMissing` becomes 404 `task_not_found`. `TaskConflict` becomes 409 and includes `current_revision` when it is known. `ValueError` becomes 422 `invalid_task_request`.

| Guard | Trigger | Response |
|---|---|---|
| `_account_session` | Missing, expired, or idle session, or inactive account | 401 "Authentication required" |
| `_authorize_owner_write` | Disallowed origin | 403 "Origin is not allowed" |
| `_authorize_owner_write` | Invalid CSRF token | 403 "CSRF token is invalid" |
| `_csrf_signature` | No signing secret configured | 503 "CSRF protection is not configured" |
| `_require_recent_reauthentication` | No password check within five minutes | 403 "Reauthentication required" |
| `_lock_auth_session` | Lock contention (`55P03`) | 409 "Authentication state changed; retry the request" |
| `authorize_account_erasure` | Scope mismatch or owner not disabled | `PermissionError` "Account erasure scope is not authorized" |
| Task `_call` | `TaskMissing` | 404 `task_not_found` |
| Task `_call` | `TaskConflict` | 409 with `current_revision` |
| Task `_call` | `ValueError` | 422 `invalid_task_request` |

Sources: [modules/tasks/routes.py:39-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L39-L60)

## State Changes

`_calculate_progress` returns `0.0` when a goal has no milestones. Otherwise it counts the milestones whose `completed` value is `True`, multiplies by 100, divides by the total milestone count, and rounds to one decimal place. For example, 2 completed milestones out of 3 gives 66.7.

Sources: [modules/goals/public.py:296-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L296-L302)

Goal writes start by taking an owner-scoped row lock. `_lock_goal` selects the `Goal` row by `id` and `workspace_id` with `FOR UPDATE` and `populate_existing`, so the lock covers the owner's own goal only. If no row matches, it raises `GoalMissing` and the flow stops before any change is made.

Sources: [modules/goals/public.py:383-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L383-L402)

Task writes go through the tasks facade. `create_task_in_uow` and the update path reconcile the task with its goal, and validate entity and goal references before writing. Deletion is a soft delete that is fenced by revision. Export pages are owner-scoped, and their cursors are encoded and decoded with validated fences.

Sources: [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208), [modules/tasks/public.py:211-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L211-L262), [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114)

Account erasure is a resumable operation. Before any cleanup, `authorize_account_erasure` checks that the durable operation scope matches and that the owner is disabled. Unexpired deletion receipts are looked up, and progress is reported without raw identifiers.

Sources: [core/auth/deletion_service.py:15-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L15-L39), [core/auth/deletion_service.py:42-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L42-L49)

The finalization step changes state in a fixed order. The owner's `default_workspace_id` is cleared first. Workspace erasure runs next, followed by deletion of the owner's `AuthSession` rows and `GoogleIdentity` rows. The bootstrap account (`account_id == 1`) is kept as a disabled tombstone: its `password_hash` is set to an empty string, its `email` and `email_verified_at` are cleared, and `created_at` is reset to the Unix epoch. Any other owner row is deleted.

```mermaid
graph TD
    A["Operation in progress: account_id and workspace_id set"] --> B["Clear owner default_workspace_id"]
    B --> C["Finalize workspace erasure"]
    C --> D["Delete AuthSession and GoogleIdentity rows"]
    D --> E{"account_id == 1?"}
    E -- yes --> F["Keep disabled bootstrap tombstone"]
    E -- no --> G["Delete owner row"]
    F --> H["Operation complete"]
    G --> H
```

Sources: [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57)

When finalization succeeds, the operation record is updated. `account_id` and `workspace_id` become `None`, and `cursor` becomes `{}`, which removes all personal scope and cursor fields. `status` becomes `succeeded`, `phase` becomes `complete`, and `error_code` is cleared. `completed_at` is set to the current UTC time, and `expires_at` is set to seven days after that. The receipt is therefore kept for seven days and then stops matching unexpired lookups.

Sources: [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57)
