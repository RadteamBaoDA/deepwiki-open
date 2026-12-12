# Key Flows

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [modules/goals/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py)
- [core/auth/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py)
- [modules/tasks/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py)
- [core/auth/dependencies.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py)
- [core/auth/deletion_cleanup.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py)
- [core/auth/deletion_service.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py)
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
- [modules/goals/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py)
- [modules/tasks/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py)
- [core/auth/deletion_routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py)
- [modules/goals/tools.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py)
- [modules/tasks/tools.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py)
- [core/auth/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py)
- [core/auth/deletion_auxiliary.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py)
- [apps/web/src/modules/goals/api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts)
- [apps/web/src/modules/tasks/api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts)
- [apps/web/src/modules/account/account-deletion.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx)
- [apps/web/src/modules/account/deletion-api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts)
</details>

## Purpose and Scope

This page covers the main end-to-end flows in the application: owner bootstrap and password sign-in, owner-scoped goal and task operations, AI-proposed goal plans, and password-confirmed account deletion. Each flow can start in three places: a UI action in `apps/web`, an HTTP endpoint under `/api/v1`, or a background job that resumes work later.

Read the page in the order of its sections. Entry Points names where each flow starts. Main Flows lists the steps each flow runs and what it changes. Error Handling describes the guards that stop a flow, mainly the auth-layer checks that fail closed with HTTP 401. State Changes covers the transitions along the flows, including the durable steps of account erasure. The HTTP routes shown are a sample, since the context reports 317 more generated rows, so the route lists here are not exhaustive. For configuration values that the guards depend on, such as `session_idle_hours`, see the Configuration page.

Sources: [apps/web/src/modules/account/account-deletion.tsx:1-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L1-L196)
Sources: [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277)
Sources: [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185)
Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218)
Sources: [core/auth/deletion_worker.py:1-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L1-L202)
Sources: [core/auth/deletion_cleanup.py:1-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L1-L240)

## Entry Points

Flows start in three places: a UI action in `apps/web`, an HTTP endpoint under `/api/v1`, or a background job that resumes work later. The context also reports 317 more generated rows, so this list is not exhaustive.

Sources: [core/auth/routes.py:234-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L242), [core/auth/routes.py:286-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L295), [core/auth/routes.py:617-698](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L698), [core/auth/deletion_routes.py:58-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L137), [modules/goals/routes.py:62-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L167), [modules/tasks/routes.py:63-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L177)

| Flow | Entry point | Handler | Source |
|---|---|---|---|
| Owner bootstrap | `GET /api/v1/auth/setup-status`, `POST /api/v1/auth/setup` | `setup_status`, `create_owner` | [core/auth/routes.py:234-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L242) |
| Password login | `POST /api/v1/auth/login` | `login` | [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) |
| CSRF token | `GET /api/v1/auth/csrf` | `csrf` | [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) |
| Reauthentication and password change | `POST /api/v1/auth/reauthenticate`, `POST /api/v1/auth/password` | `reauthenticate`, `change_password` | [core/auth/routes.py:630-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L651) |
| Google linking | `GET /api/v1/auth/google/status`, `POST /api/v1/auth/google/start`, `GET /api/v1/auth/google/callback`, `POST /api/v1/auth/google/unlink` | `google_status`, `google_start`, `google_callback`, `google_unlink` | [core/auth/routes.py:617-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L1134) |
| Session management | `GET /api/v1/auth/session`, `GET /api/v1/auth/sessions`, `POST /api/v1/auth/sessions/revoke-others`, `DELETE /api/v1/auth/sessions/{session_id}`, `POST /api/v1/auth/logout` | `auth_session`, `list_sessions`, `revoke_other_sessions`, `revoke_session`, `logout` |  |
| Account deletion | `GET /api/v1/auth/account/deletion-preview`, `POST /api/v1/auth/account/deletion`, `GET /api/v1/auth/account/deletion-status` | `preview_account_deletion`, `accept_account_deletion`, `account_deletion_status` | [core/auth/deletion_routes.py:58-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L137) |
| Goals | `GET /api/v1/goals`, `GET /api/v1/goals/{goal_id}`, `POST /api/v1/goals`, `PATCH /api/v1/goals/{goal_id}`, `DELETE /api/v1/goals/{goal_id}`, `POST /api/v1/goals/{goal_id}/accept-plan` | `list_goals`, `get_goal`, `create_goal`, `update_goal`, `delete_goal`, `accept_plan` | [modules/goals/routes.py:62-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L167) |
| Tasks | `GET /api/v1/tasks`, `GET /api/v1/tasks/{task_id}`, `POST /api/v1/tasks`, `PATCH /api/v1/tasks/{task_id}`, `DELETE /api/v1/tasks/{task_id}` | `list_tasks`, `get_task`, `create_task`, `update_task`, `delete_task` | [modules/tasks/routes.py:63-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L177) |

Sources: [core/auth/routes.py:234-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L1134); [core/auth/deletion_routes.py:58-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L137); [modules/goals/routes.py:62-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L167); [modules/tasks/routes.py:63-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L177)

UI actions start in the web app's feature modules. The account section's `AccountDeletionSection` and its `useAccountDeletionController` hook drive the deletion preview, the deletion mutation, and submit gating. `readAccountDeletionStatus` polls `/api/v1/auth/account/deletion-status`, and `acceptAccountDeletion` submits the password-confirmed deletion. The task client in `apps/web/src/modules/tasks/api.ts` wraps the task CRUD routes through `apiRequest`.

Sources: [apps/web/src/modules/account/account-deletion.tsx:1-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L1-L196); [apps/web/src/modules/account/deletion-api.ts:17-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L17-L27); [apps/web/src/modules/account/deletion-status.tsx:88-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L88-L88); [apps/web/src/modules/tasks/api.ts:1-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L1-L91)

Background work has one job entry point. `recover_account_deletions` runs at sweep time, purges expired succeeded operations, and runs up to four pending operations through `process_account_deletion`. Each call advances one stage of `erase_account_data` under a per-operation advisory lock.

Sources: [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202); [core/auth/deletion_worker.py:18-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L73); [core/auth/deletion_cleanup.py:181-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L181-L240)

```mermaid
graph TD
    UI[Web UI action] --> API[REST endpoint under /api/v1]
    API --> Service[Auth, goals, or tasks service]
    Sweep[Sweep time] --> Recover[recover_account_deletions]
    Recover --> Process[process_account_deletion]
    Process --> Erase[erase_account_data stage]
```

Sources: [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202); [core/auth/deletion_worker.py:60-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L60-L73); [core/auth/deletion_cleanup.py:181-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L181-L240); [apps/web/src/modules/account/account-deletion.tsx:1-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L1-L196)

## Main Flows

### Owner bootstrap and password login

Owner bootstrap creates the single account owner record. `provision_bootstrap_account_in_uow` adds the `Owner` row, and the create step is repeated in the owner-create effect.

Sources: [core/auth/public.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L50-L51) [core/auth/public.py:386-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L386-L386)

Password login checks admission first. A successful login adds a new `AuthSession` row. The Google login branch reads any linked `GoogleIdentity` in the same request.

Sources: [core/auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [core/auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) [core/auth/routes.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L414-L414) [core/auth/routes.py:899-904](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L899-L904)

The dependency layer updates `last_seen_at` on the session row. Logout deletes the `AuthSession` row.

Sources: [core/auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263) [core/auth/public.py:141-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L141-L147) [core/auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132) [core/auth/routes.py:1196-1196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1196-L1196)

### Account preferences, password change, and session-scoped appearance

Password change reads the current `AuthSession` under lock, deletes the existing sessions, and creates a new `AuthSession`. The session-scoped CSRF value is written to the session row when it is refreshed.

Sources: [core/auth/routes.py:478-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L478-L483) [core/auth/routes.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L677-L677) [core/auth/routes.py:680-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L680-L688) [core/auth/routes.py:1180-1180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1180-L1180)

### Google account linking and unlinking

Linking reads any existing `GoogleIdentity` (`_google_link_branch`). If none exists, a new identity is created. If one exists, its email is updated. Unlinking deletes the identity row.

Sources: [core/auth/routes.py:945-950](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L945-L950) [core/auth/routes.py:981-983](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L981-L983) [core/auth/routes.py:985-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L985-L985) [core/auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148)

### Password-confirmed account deletion and status polling

The client submits a password-confirmed request and reads status through `readAccountDeletionStatus` and `acceptAccountDeletion`. If the submit response is ambiguous or fails, the client falls back to the status receipt.

Sources: [apps/web/src/modules/account/deletion-api.ts:1-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L1-L74) [apps/web/src/modules/account/deletion-api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L17-L21) [apps/web/src/modules/account/deletion-api.ts:27-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L27-L74)

Accepting the request creates an `AccountDeletionOperation` and deletes all `AuthSession` rows for the account. The status receipt is then read by receipt.

Sources: [core/auth/deletion_routes.py:126-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L126) [core/auth/deletion_routes.py:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L128-L128) [core/auth/deletion_service.py:44-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L44-L46)

The worker reads the operation by ID, then commits a checkpoint after each step so erasure can resume. Pending operations are scanned and expired ones are purged.

Sources: [core/auth/deletion_worker.py:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L84-L84) [core/auth/deletion_worker.py:123-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L123-L125) [core/auth/deletion_worker.py:187-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L187-L195) [core/auth/deletion_worker.py:182-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L182-L184)

Finalization clears the owner's default workspace, deletes the `AuthSession` and `GoogleIdentity` rows, and then deletes the `Owner`. Auxiliary erasure reads the owner and Google identity first.

Sources: [core/auth/deletion_worker.py:37-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L37-L41) [core/auth/deletion_worker.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L49-L49) [core/auth/deletion_auxiliary.py:73-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L73-L76)

```mermaid
sequenceDiagram
    participant C as Web client
    participant R as deletion_routes
    participant S as deletion_service
    participant W as deletion_worker
    C->>R: Submit password-confirmed deletion
    R->>R: Create AccountDeletionOperation, delete AuthSession rows
    C->>S: Poll status by receipt
    W->>W: Read operation, checkpoint, retry on failure
    W->>W: Finalize: clear workspace, delete identity, delete Owner
```

Sources: [core/auth/deletion_routes.py:126-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L128) [core/auth/deletion_service.py:44-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L44-L46) [core/auth/deletion_worker.py:84-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L84-L125) [core/auth/deletion_worker.py:37-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L37-L49)

### Goal list, detail, create, and edit

The goal web UI calls `createGoal` and `updateGoal` from the goal form. The goal detail page calls `getGoal` to load and refresh, and `updateGoal` or `deleteGoal` to change or remove the goal.

Sources: [apps/web/src/modules/goals/goal-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L287-L287) [apps/web/src/modules/goals/goal-form.tsx:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L277-L277) [apps/web/src/modules/goals/goal-detail.tsx:328-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L328-L328) [apps/web/src/modules/goals/goal-detail.tsx:360-360](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L360-L360) [apps/web/src/modules/goals/goal-detail.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L307-L307) [apps/web/src/modules/goals/goal-detail.tsx:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L289-L289)

`delete_goal` removes the goal, and `list_deadlines_within` reads goals due in a window.


## Error Handling

Guards in the auth layer fail closed. A request that cannot prove a live, complete, active account stops with HTTP 401 before any owner data is read. `_account_session` returns 401 "Authentication required" when the token is missing, the auth session row is absent or expired, the session has been idle longer than `session_idle_hours`, or `get_active_account` returns `None`. `get_active_account` returns `None` for disabled accounts, accounts without a password hash or default workspace, unnormalized emails, inconsistent email verification fields, and workspaces whose owner membership does not match the account. `_current_session` also rejects every non-bootstrap identity with 401, even when the rollout flag is enabled, so account-scoped endpoints must use `require_account`.

Sources: [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146) [core/auth/dependencies.py:93-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L93-L106) [core/auth/public.py:57-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L57-L109)

Sensitive account actions have additional guards. `_require_recent_reauthentication` returns 403 "Reauthentication required" when the owner's last password check is missing, in the future, or more than five minutes old. `_lock_auth_session` locks the session row with `nowait`; if PostgreSQL reports lock contention (SQLSTATE `55P03`), `_raise_if_owner_lock_busy` returns 409 "Authentication state changed; retry the request". `_lock_auth_session` also returns 401 when the session is missing, belongs to a different owner, or has expired. `_csrf_signature` returns 503 "CSRF protection is not configured" when no signing secret is set, so CSRF tokens are never issued unsigned.

Sources: [core/auth/routes.py:425-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L425-L430) [core/auth/routes.py:433-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L433-L441) [core/auth/routes.py:475-493](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L475-L493) [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60)

Account deletion stops at the erasure scope check. `authorize_account_erasure` raises `PermissionError("Account erasure scope is not authorized")` when the deletion operation is not in `queued`, `running`, or `failed` status, when the owner is missing or not `disabled`, or when the workspace blockers do not match the scope's workspace. Construction of a scope grants no authority by itself. A failed operation stays retryable. During database erasure, `_erase_database_stage` raises `ValueError("Invalid account erasure table checkpoint")` for an out-of-range checkpoint, and wraps any table-level exception in `AccountErasureStageError("data_cleanup_failed")`. Erasure runs up to 16 tables per call and returns early at the first table that still has rows.

Sources: [core/auth/deletion_service.py:15-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L15-L39) [core/auth/deletion_cleanup.py:115-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L115-L151) [core/auth/deletion_routes.py:1-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L1-L156)

Task routes translate domain exceptions into HTTP responses through `_call`. `TaskMissing` becomes 404 with code `task_not_found`. `TaskConflict` becomes 409 with its own code and, when present, `current_revision` in the details. A `ValueError` becomes 422 with code `invalid_task_request`. Writes that validate entity references stop with a `ValueError` ("entity_ids must identify current canonical entities") when a reference is missing, deleted, redirected, or not writable, which the route maps to 422.

Sources: [modules/tasks/routes.py:39-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L39-L60) [modules/tasks/public.py:340-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L340-L365)

Task writes check revisions and field rules before committing:

- `update_task` rejects a `due_date` and `due_at` set together, a cleared `title`, and a `completed_at` on a task that is not `done`. A goal conflict during milestone reconciliation rolls back the session and is re-raised as `TaskConflict`.
- `delete_task` raises `TaskMissing` for a missing or already deleted task. It raises `TaskConflict` with `stale_revision` when the expected revision differs, or `revision_exhausted` when the revision has reached `MAX_REVISION`.
- `create_task_in_uow` raises `ValueError("Invalid task materialization idempotency scope")` for a mismatched goal, an empty or oversized key, or a position outside 0–99. It raises `TaskConflict` with `task_id_conflict` when the derived accepted-task ID already exists.
- `list_tasks` raises `ValueError("timezone must be a valid IANA timezone")` for an unknown timezone.

Sources: [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665) [modules/tasks/public.py:776-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L776-L853) [modules/tasks/public.py:390-445](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L390-L445) [modules/tasks/public.py:736-773](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L736-L773)

Goal writes use the same pattern. `update_goal` raises `GoalConflict` with `stale_revision` or `revision_exhausted`, rejects cleared `title` or `status` values, and rejects a goal with more than 100 combined milestone, task, and entity references. `delete_goal` raises the same two `GoalConflict` codes and converts any `TaskConflict` from detaching linked tasks into a `GoalConflict`. `get_goal` raises `GoalMissing` when the goal is not found inside the caller's workspace scope.

Sources: [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726) [modules/goals/public.py:794-836](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L794-L836) [modules/goals/public.py:729-748](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L729-L748) [modules/goals/public.py:226-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L226-L279)

## State Changes

Account erasure runs as a sequence of durable steps. Cleanup writes happen only after the owner is confirmed as disabled, and the final step either deletes the owner or leaves a disabled tombstone.

Before any cleanup write, `authorize_account_erasure` checks the durable operation scope and confirms that the owner is disabled. `deletion_status` projects progress from unexpired receipts without exposing raw identifiers.

Sources: [core/auth/deletion_service.py:1-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L1-L56)

`erase_auxiliary_data` runs after the PostgreSQL checkpoint phase. It erases owned Redis caches, OAuth cleanup state, and in-process discovery hints in bounded pages. Its continuation cursor stores only numeric SCAN progress and a checkpoint marker, so each page can resume where the previous one stopped.

```mermaid
graph TD
A[Owner disabled, erasure operation in progress] --> B[PostgreSQL checkpoint phase]
B --> C[Auxiliary erasure in bounded pages]
C -->|cursor: SCAN progress and checkpoint marker| C
C --> D[finalize_account_erasure]
D --> E[Operation status succeeded, phase complete]
E --> F[Receipt expires 7 days after completion]
```

Sources: [core/auth/deletion_auxiliary.py:1-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L1-L109)

Sources: [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57)

`finalize_account_erasure` clears `default_workspace_id` before workspace erasure runs. It then deletes the owner's `AuthSession` and `GoogleIdentity` rows, which ends their sessions and Google links. For account 1, the owner row is kept as a disabled bootstrap tombstone: `password_hash` is set to empty, email and verification fields are cleared, and `created_at` is reset to 1970-01-01 UTC. Any other owner row is deleted.

On completion, the operation clears `account_id` and `workspace_id`, sets `cursor` to `{}`, sets `status` to "succeeded" and `phase` to "complete", clears `error_code`, records `completed_at`, and sets `expires_at` to `completed_at` plus 7 days.

Sources: [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57)

Goal progress is calculated automatically by `_calculate_progress`. It returns 0.0 when there are no milestones. Otherwise it counts the milestones whose `completed` value is `True`, multiplies by 100, divides by the total milestone count, and rounds to one decimal place.

Sources: [modules/goals/public.py:296-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L296-L302)

`_lock_goal` is the first domain lock in goal writes. It selects the goal by `id` and `workspace_id` with `FOR UPDATE` and `populate_existing`. If no row matches, it raises `GoalMissing` and the write stops.

Sources: [modules/goals/public.py:383-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L383-L402)

In the tasks facade, `create_task_in_uow` and the update path validate entity and goal references and reconcile goal links. Delete is a soft delete guarded by revision fencing. The `list_due_within` helper supplies due tasks to the automations sweep, and the facade's export paths validate fences before returning a page.

Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125)

Sources: [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208)

Sources: [modules/tasks/public.py:211-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L211-L262)

Agent write tools do not change state directly. `goals.create`, `goals.update`, and `goals.delete` run through the approved-write lifecycle before calling the public goals service. The task write tools (create, update, complete, delete) follow the same approval gate before delegating to the public tasks service. The read tools (`goals.list`, `goals.get`, and the task list tool) do not change state.

Sources: [modules/goals/tools.py:156-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L156-L253)

Sources: [modules/tasks/tools.py:135-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L135-L234)
