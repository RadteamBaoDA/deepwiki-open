# Key User and System Flows

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [modules/goals/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py)
- [core/auth/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py)
- [modules/tasks/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py)
- [core/auth/dependencies.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py)
- [modules/goals/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py)
- [modules/tasks/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py)
- [core/auth/deletion_routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py)
- [core/auth/deletion_cleanup.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py)
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
- [apps/web/src/modules/goals/goal-form.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx)
- [apps/web/src/modules/goals/proposal-review.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx)
- [apps/web/src/modules/tasks/task-form.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx)
- [apps/web/src/modules/account/change-password-dialog.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx)
- [apps/web/src/modules/account/account-deletion.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx)
- [apps/web/src/modules/account/deletion-api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts)
</details>

## Purpose and Scope

The flows span the core auth layer, the goals and tasks feature modules, and the web app.

Read each flow in four parts. Entry Points shows where the flow starts. Main Flows shows the steps it runs and what it changes. Error Handling shows the guards and messages that stop a flow before state changes. State Changes shows the transitions and calculations along the way, such as how goal progress is derived from milestone completion. For runtime settings that affect these flows, see [Configuration Settings](configuration).

Sources: [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277) [core/auth/deletion_routes.py:1-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L1-L156) [core/auth/deletion_worker.py:1-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L1-L202) [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185) [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262) [apps/web/src/modules/account/account-deletion.tsx:1-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L1-L196)

## Entry Points

Flows start in one of three places: a UI action in the web app, an HTTP endpoint under `/api/v1`, or a background job that sweeps pending work.

Authentication bootstrap and sign-in begin with `setup_status` and `create_owner` for first-time setup, and `login` for password sign-in. `google_status` reports link state and `google_unlink` removes a linked identity. `csrf` issues the token that state-changing requests must send.

Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287)

| Entry | Method and path | Handler |
|---|---|---|
| Owner setup status | GET `/api/v1/auth/setup-status` | `setup_status` |
| Owner bootstrap | POST `/api/v1/auth/setup` | `create_owner` |
| Password login | POST `/api/v1/auth/login` | `login` |
| Current session | GET `/api/v1/auth/session` | `auth_session` |
| Session list | GET `/api/v1/auth/sessions` | `list_sessions` |
| Logout | POST `/api/v1/auth/logout` | `logout` |
| Revoke other sessions | POST `/api/v1/auth/sessions/revoke-others` | `revoke_other_sessions` |
| Revoke one session | DELETE `/api/v1/auth/sessions/{session_id}` | `revoke_session` |
| Reauthenticate | POST `/api/v1/auth/reauthenticate` | `reauthenticate` |
| Change password | POST `/api/v1/auth/password` | `change_password` |

Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651)

Account erasure has two entry points. The first is the account settings screen: `AccountDeletionSection` hosts the flow, and `readAccountDeletionStatus` and `acceptAccountDeletion` call the status and acceptance endpoints. The second is the HTTP route set: `preview_account_deletion` (GET `/api/v1/auth/account/deletion-preview`), `accept_account_deletion` (POST `/api/v1/auth/account/deletion`), and `account_deletion_status` (GET `/api/v1/auth/account/deletion-status`).

Sources: [apps/web/src/modules/account/account-deletion.tsx:138-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L138-L196) [apps/web/src/modules/account/deletion-api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L17-L21) [apps/web/src/modules/account/deletion-api.ts:27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L27) [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85) [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)

Resumed erasure is driven by a job rather than a request. `recover_account_deletions` runs at sweep time and advances up to four pending operations through `process_account_deletion`. A status poll from the UI, through `useAccountDeletionStatusController`, reads progress without advancing it.

Sources: [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202) [core/auth/deletion_worker.py:60-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L60-L73) [apps/web/src/modules/account/deletion-status.tsx:88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L88)

Goal and task entry points follow the same pattern: REST routes for list, read, create, update, and delete, plus the goal plan acceptance route. Goal create and edit start in `GoalForm`, and the plan review starts from `AcceptPlanButton` in `ProposalReview`. Task create and edit start in `TaskForm` and call `createTask` or `updateTask`.

Sources: [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63) [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87) [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107) [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123) [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145) [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167) [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64) [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119) [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139) [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155) [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177)

```mermaid
graph TD
  UI[Web UI modules] --> API[REST routes under /api/v1]
  UI --> Forms[goal-form, task-form, account-deletion]
  API --> Auth[core/auth routes]
  API --> Goals[modules/goals routes]
  API --> Tasks[modules/tasks routes]
  Job[deletion_worker sweep] --> Erasure[process_account_deletion]
```

Sources: [apps/web/src/modules/goals/goal-form.tsx:300-324](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L300-L324) [apps/web/src/modules/tasks/task-form.tsx:184-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L184-L226) [apps/web/src/modules/account/account-deletion.tsx:138-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L138-L196) [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63) [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64) [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202) [core/auth/deletion_worker.py:60-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L60-L73)

## Main Flows

### Bootstrap and Owner Recovery

`provision_bootstrap_account_in_uow` creates the Owner row with `session.add`. `recover_bootstrap_account_in_uow` reads the Owner with `session.get`, then updates it and calls `session.flush`. `get_demo_owner_id` and `get_active_account` read the Owner with `session.scalar`. Demo seeding reads and creates Task rows through `ensure_demo_tasks`.

Sources: [core/auth/public.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L50-L51) [core/auth/recovery.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L34-L34) [core/auth/recovery.py:77-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L77-L81) [core/auth/public.py:161-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L161-L161) [core/auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) [modules/tasks/seed.py:123-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L123-L128) [modules/tasks/seed.py:132-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L132-L147)

### Login and Session Handling

`_login_verify` reads the Owner with `session.scalar` when the session supports it, and otherwise with `session.execute`. On success it creates an AuthSession with `session.add`. `lock_account_admission` locks the Owner row and then reads AuthSession rows. `auth_session` reads the current AuthSession and updates `row.csrf_hash`. `_account_session` writes `row.last_seen_at = now` only when the stored value is older than `_LAST_SEEN_TOUCH_SECONDS`, so it does not write on every request. `revalidate_account_session` reads AuthSession. `logout` deletes the AuthSession.

Sources: [core/auth/routes.py:355-355](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L355-L355) [core/auth/routes.py:366-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L366-L366) [core/auth/routes.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L414-L414) [core/auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [core/auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263) [core/auth/routes.py:1160-1160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1160-L1160) [core/auth/routes.py:1180-1180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1180-L1180) [core/auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132) [core/auth/public.py:141-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L141-L147) [core/auth/routes.py:1196-1196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1196-L1196)

### Password Change and Reauthentication

`reauthenticate` sets `auth_session.reauthenticated_at` to the current UTC time. `change_password` replaces `owner.password_hash` with a value produced by `hash_password` run in a worker thread. It then deletes AuthSession rows with `session.execute` and creates a new AuthSession row.

Sources: [core/auth/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L646-L646) [core/auth/routes.py:676-676](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L676-L676) [core/auth/routes.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L677-L677) [core/auth/routes.py:680-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L680-L688)

### Google Link and Unlink

`_google_login_branch` reads GoogleIdentity during sign-in. `_google_link_branch` reads GoogleIdentity and creates one only when none exists. When a linked identity already exists, it updates `identity.email`.

## Error Handling

Guards run at the start of each request or operation and stop the flow before any state changes. Authentication and session guards return HTTP statuses directly. Owner-scoped domain operations raise typed exceptions, which the routes translate into HTTP responses.

| Guard | Stops the flow when | Response |
| --- | --- | --- |
| `_account_session` | Token is missing, the session is unknown or expired, the idle limit is exceeded, or no active account exists | 401 "Authentication required" |
| `_require_recent_reauthentication` | The owner password check is absent or older than five minutes | 403 "Reauthentication required" |
| `_lock_auth_session` | The session is missing, belongs to another owner, or has expired | 401 "Authentication required" |
| `_raise_if_owner_lock_busy` | PostgreSQL nowait lock contention (SQLSTATE 55P03) | 409 "Authentication state changed; retry the request" |
| `_csrf_signature` | The CSRF signing secret is not configured | 503 "CSRF protection is not configured" |

Sources: [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146); [core/auth/routes.py:425-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L425-L430); [core/auth/routes.py:475-493](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L475-L493); [core/auth/routes.py:433-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L433-L441); [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60)

The task routes pass each operation through `_call`, which maps domain exceptions to HTTP statuses. `TaskMissing` becomes 404 with code `task_not_found`. `TaskConflict` becomes 409 and includes `current_revision` in details when it is set. A `ValueError` becomes 422 with code `invalid_task_request`.

Sources: [modules/tasks/routes.py:39-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L39-L60)

Revision fences protect goal and task writes. `update_goal` and `delete_goal` raise `GoalConflict` with code `stale_revision` when the expected revision does not match the stored revision. Both also raise `GoalConflict` with code `revision_exhausted` when the revision has reached `MAX_REVISION`. `update_task` and `delete_task` apply the same checks and raise `TaskConflict` with the same codes. `delete_goal` converts a task-side `TaskConflict` into a `GoalConflict`.

Sources: [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726); [modules/goals/public.py:794-836](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L794-L836); [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665); [modules/tasks/public.py:776-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L776-L853)

Validation guards reject invalid payloads with `ValueError`, which the routes return as 422. Examples include clearing `title` on a goal or task, sending `status` as null on a goal, sending both `due_date` and `due_at`, setting `completed_at` on a task that is not `done`, and exceeding 100 combined milestone, task, and entity references on a goal. Invalid timezones in `list_tasks` also raise `ValueError`. Entity references that are missing or not writable fail in `validate_entity_references_for_write`, which raises `ValueError` with the message "entity_ids must identify current canonical entities".

Sources: [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726); [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665); [modules/tasks/public.py:340-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L340-L365); [modules/tasks/public.py:736-773](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L736-L773)

Accepted-plan writes add their own guards. `create_task_in_uow` raises `ValueError` when the idempotency scope is invalid. The scope requires a matching goal ID, a non-empty key of at most 128 characters, and a position from 0 to 99. It raises `TaskConflict` with code `task_id_conflict` when the server-generated accepted task ID is already occupied. When `update_task` hits a `GoalConflict` during milestone reconciliation, it rolls back the session and raises `TaskConflict`.

Sources: [modules/tasks/public.py:390-445](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L390-L445); [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665)

Account erasure has its own guard. `_erase_database_stage` raises `ValueError` when the erasure checkpoint is not a valid integer index into the inventory of tables. Any exception raised while erasing a table is wrapped in `AccountErasureStageError` with the reason `data_cleanup_failed`.

Sources: [core/auth/deletion_cleanup.py:115-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L115-L151)

The web app maps these failures to user-facing messages. `AcceptError` in the proposal review shows a conflict message and a button to reload the current goal when the conflict flag is set. Other failures are translated through `ownerFailureKey`. `GoalReadStatus` shows a retry action when the goal read fails. `refreshCurrentGoal` in the goal form and `refreshCurrentTask` in the task form each show a refresh error when their reads fail.

Sources: [apps/web/src/modules/goals/proposal-review.tsx:99-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L99-L144); [apps/web/src/modules/goals/proposal-review.tsx:282-301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L282-L301); [apps/web/src/modules/goals/proposal-review.tsx:366-377](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L366-L377); [apps/web/src/modules/goals/goal-form.tsx:375-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L375-L387); [apps/web/src/modules/tasks/task-form.tsx:269-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L269-L281)

## State Changes

`_calculate_progress` returns `0.0` when a goal has no milestones. Otherwise it counts the milestones whose `completed` field is exactly `True`, divides by the total number of milestones, multiplies by 100, and rounds to one decimal place. The docstring says the calculation includes task links, but the expression reads only each milestone's `completed` flag.

Sources: [modules/goals/public.py:296-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L296-L302)

Goal mutations take a row lock before they change state. `_lock_goal` selects the `Goal` row by `goal_id` and `workspace_id` from the caller's scope, applies `with_for_update()`, and sets `populate_existing=True`, so the in-memory row reflects the locked database state. If no row matches, it raises `GoalMissing` and the flow stops before any change is written. The lock is the first domain lock in these flows, so later writes run against the locked goal.

Sources: [modules/goals/public.py:383-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L383-L402)

Task state is written through the tasks facade. `create_task_in_uow` and the create/update path reconcile each task with its goal and validate the referenced entities and goals before writing. Deletion is a soft delete guarded by revision fencing, which means a stale revision is rejected rather than overwriting newer task state. Linked and accepted task lookups, and the goal task detach path, also change task-to-goal association without removing the task record. The `list_due_within` helper only reads tasks for the automations sweep and does not change their state.

Sources: [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208); [modules/tasks/public.py:211-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L211-L262); [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114); [modules/tasks/public.py:132-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L132-L139)
