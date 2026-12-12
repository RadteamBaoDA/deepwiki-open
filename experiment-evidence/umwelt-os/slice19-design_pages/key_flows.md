# Key Flows

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [modules/goals/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py)
- [core/auth/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py)
- [modules/tasks/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py)
- [core/auth/dependencies.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py)
- [core/auth/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py)
- [core/auth/deletion_routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py)
- [core/auth/deletion_cleanup.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py)
- [core/auth/deletion_service.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py)
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
- [core/auth/deletion_auxiliary.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py)
- [modules/goals/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py)
- [modules/tasks/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py)
</details>

## Purpose and Scope

This page summarizes the main flows of the goal and task workspace. It covers owner bootstrap and login, goal and task management, and the authentication guards that protect owner data. Each flow is described in four parts: Entry Points, Main Flows, Error Handling, and State Changes. To read a flow, start at its entry point, follow the steps through the named functions, then check the guards and the state changes.

Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) [modules/goals/tools.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py)

This run covers the `goals` and `tasks` modules, the `account` module in the web app, and the `auth` package in `core`. Other folders are not described here. Scheduled jobs and messaging appear in the page summary, but this run includes no source material for them. For settings used by these flows, see [Configuration](configuration).

Sources: [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146) [core/auth/public.py:57-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L57-L109)

## Entry Points

Owner bootstrap starts with the `setup_status` check (GET `/api/v1/auth/setup-status`), which a visitor uses to see whether first-run setup is complete. Setup itself runs through `create_owner` (POST `/api/v1/auth/setup`).
Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242)

Password sign-in starts at `login` (POST `/api/v1/auth/login`). Google sign-in starts at `google_start` (POST `/api/v1/auth/google/start`) and returns through `google_callback` (GET `/api/v1/auth/google/callback`). The `google_status` endpoint (GET `/api/v1/auth/google/status`) reports the linked state.
Sources: [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618)

Session flows start from the following endpoints:

| Flow step | Handler | Method and path |
|---|---|---|
| Check session | `auth_session` | GET `/api/v1/auth/session` |
| Reauthenticate | `reauthenticate` | POST `/api/v1/auth/reauthenticate` |
| List sessions | `list_sessions` | GET `/api/v1/auth/sessions` |
| Revoke one session | `revoke_session` | DELETE `/api/v1/auth/sessions/{session_id}` |
| Revoke other sessions | `revoke_other_sessions` | POST `/api/v1/auth/sessions/revoke-others` |
| Log out | `logout` | POST `/api/v1/auth/logout` |

Sources: [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187)

Goal flows start at these endpoints: `create_goal` (POST `/api/v1/goals`), `list_goals` (GET `/api/v1/goals`), `get_goal` (GET `/api/v1/goals/{goal_id}`), `update_goal` (PATCH `/api/v1/goals/{goal_id}`), `delete_goal` (DELETE `/api/v1/goals/{goal_id}`), and `accept_plan` (POST `/api/v1/goals/{goal_id}/accept-plan`), which accepts an AI-proposed plan.
Sources: [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87) [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63) [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107) [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123) [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145) [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167)

Task flows start at these endpoints: `create_task` (POST `/api/v1/tasks`), `list_tasks` (GET `/api/v1/tasks`), `get_task` (GET `/api/v1/tasks/{task_id}`), `update_task` (PATCH `/api/v1/tasks/{task_id}`), and `delete_task` (DELETE `/api/v1/tasks/{task_id}`).
Sources: [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119) [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64) [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139) [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155) [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177)

Account changes start at `change_password` (POST `/api/v1/auth/password`) and `google_unlink` (POST `/api/v1/auth/google/unlink`).
Sources: [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651) [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)

Account deletion has three HTTP entry points. `preview_account_deletion` (GET `/api/v1/auth/account/deletion-preview`) shows what will be removed. `accept_account_deletion` (POST `/api/v1/auth/account/deletion`) confirms the deletion. `account_deletion_status` (GET `/api/v1/auth/account/deletion-status`) reports progress.
Sources: [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85) [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)

Background entry points handle erasure after confirmation. `recover_account_deletions` runs at sweep time. It purges expired succeeded operations and runs up to four pending operations through `process_account_deletion`. The page's actor list includes a Timer, which is consistent with a scheduled sweep. Each stage is then advanced by `erase_account_data`, which is invoked once per durable stage.
Sources: [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202) [core/auth/deletion_cleanup.py:181-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L181-L240)

## Main Flows

### Goal management

The goal flow is owner-scoped. The web UI reads a goal with `getGoal` in `useGoalDetailController`, then refreshes it through `refreshCurrentGoal` after changes. Edits call `updateGoal` from `useGoalWriteMutations`, and deletion calls `deleteGoal`. On the server, `create_goal` adds a new `Goal` row, and `delete_goal` removes it with `session.delete`. Agent tools in `modules/goals/tools.py` map to the same public service functions (`_list`, `_get`, `_create`, `_update`, `_delete`).

Sources: [apps/web/src/modules/goals/goal-detail.tsx:328-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L328-L328) [apps/web/src/modules/goals/goal-detail.tsx:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L289-L289) [apps/web/src/modules/goals/goal-detail.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L307-L307) [apps/web/src/modules/goals/goal-detail.tsx:360-360](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L360-L360) [modules/goals/public.py:564-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L564-L581) [modules/goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829) [modules/goals/tools.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L63-L63) [modules/goals/tools.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L76-L76) [modules/goals/tools.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L115-L115) [modules/goals/tools.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L127-L127) [modules/goals/tools.py:146-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L146-L146)

### AI plan proposal review

When a user reviews a proposal, `ProposalReview` reads the goal with `getGoal`, and `ProposalReview.refreshCurrentGoal` reloads it afterward. Accepting a plan (`accept_plan`) replaces the goal's `milestones` with the accepted values. The goal form (`goal-form.tsx`) also issues `createGoal` and `updateGoal` calls.

Sources: [apps/web/src/modules/goals/proposal-review.tsx:358-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L358-L358) [apps/web/src/modules/goals/proposal-review.tsx:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L371-L371) [modules/goals/public.py:1089-1089](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1089-L1089) [apps/web/src/modules/goals/goal-form.tsx:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L277-L277) [apps/web/src/modules/goals/goal-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L287-L287)

### Task management

`create_task_in_uow` first checks for an existing task under the given conditions, then adds a new `Task`. `update_task` increments `task.revision` on each change. `delete_task` loads the task and updates it through attribute assignment. Agent tools in `modules/tasks/tools.py` (`_list`, `_create`, `_update`, `_delete`) delegate to `list_tasks`, `create_task`, `update_task`, and `delete_task`. The REST routes in `modules/tasks/routes.py` use the same service.

Sources: [modules/tasks/public.py:416-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L416-L421) [modules/tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443) [modules/tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639) [modules/tasks/public.py:788-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L788-L794) [modules/tasks/public.py:831-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L832) [modules/tasks/tools.py:45-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L45-L45) [modules/tasks/tools.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L82-L82) [modules/tasks/tools.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L94-L94) [modules/tasks/tools.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L125-L125) [modules/tasks/routes.py:1-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L1-L195)

When a task changes, `reconcile_task_milestone` in `modules/goals/public.py` updates each affected goal that is already locked. It recalculates the milestone completion state and the goal's progress, and it increments `goal.revision` only when something changed. The function accepts at most two goals per call.

Sources: [modules/goals/public.py:486-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L486-L537)

### Owner bootstrap and password login

`provision_bootstrap_account_in_uow` creates the first `Owner`. `recover_bootstrap_account_in_uow` reads that owner and flushes updates when recovery is needed. During login, `_login_verify` reads the `Owner` and creates an `AuthSession`. Before the session is issued, `lock_account_admission` reads the owner and any existing session. On later requests, `revalidate_account_session` reads the `AuthSession`, and `_account_session` updates `last_seen_at` only after the touch interval has passed.

Sources: [core/auth/public.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L50-L51) [core/auth/recovery.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L34-L34) [core/auth/recovery.py:77-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L77-L81) [core/auth/routes.py:355-355](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L355-L355) [core/auth/routes.py:366-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L366-L366) [core/auth/routes.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L414-L414) [core/auth/public.py:250-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L263) [core/auth/public.py:141-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L141-L147) [core/auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132)

## Error Handling

Authentication guards reject requests before any owner data is read. `_account_session` in `core/auth/dependencies.py` returns HTTP 401 with "Authentication required" when the token is missing, the session row is absent or expired, the session has been idle longer than `session_idle_hours`, or `get_active_account` returns no account. `get_active_account` fails closed for disabled or incomplete accounts, and for accounts other than account 1 when the multi-workspace rollout flag is off.
Sources: [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146); [core/auth/public.py:57-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L57-L109)

`_lock_auth_session` in `core/auth/routes.py` locks the session row with `nowait`. If another transaction holds the lock, `_raise_if_owner_lock_busy` translates PostgreSQL SQLSTATE `55P03` into HTTP 409 with "Authentication state changed; retry the request". The client should retry. A missing session, a session owned by a different owner, or an expired session returns HTTP 401.
Sources: [core/auth/routes.py:433-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L433-L441); [core/auth/routes.py:475-493](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L475-L493)

Sensitive owner actions require a recent password check. `_require_recent_reauthentication` returns HTTP 403 with "Reauthentication required" when `reauthenticated_at` is missing, lies in the future, or is more than five minutes old.
Sources: [core/auth/routes.py:425-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L425-L430)

Owner writes pass two checks in `_authorize_owner_write`. A disallowed origin returns HTTP 403 with "Origin is not allowed". An invalid CSRF token, or one that does not match the session's `csrf_hash`, returns HTTP 403 with "CSRF token is invalid" and the header `X-CSRF-Error: invalid`. If `_csrf_signature` has no signing secret configured, it fails closed with HTTP 503 and "CSRF protection is not configured".
Sources: [core/auth/dependencies.py:199-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L199-L218); [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60)

Account erasure is gated by `authorize_account_erasure`. It raises `PermissionError` ("Account erasure scope is not authorized") when the durable operation is missing or not in the `queued`, `running`, or `failed` state, when the owner is not `disabled`, or when the workspace blocker check does not match the scope's workspace. Failed operations stay retryable, and the check does not commit or lock anything.
Sources: [core/auth/deletion_service.py:15-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L15-L39)

The task routes translate domain exceptions into HTTP responses in `_call`. `TaskMissing` becomes HTTP 404 with `task_not_found`. `TaskConflict` becomes HTTP 409 with its code, and includes `current_revision` when one is available. A `ValueError` becomes HTTP 422 with `invalid_task_request`.
Sources: [modules/tasks/routes.py:39-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L39-L60)

Task writes stop with `ValueError` when the input is inconsistent. `update_task` rejects a task that sets both `due_date` and `due_at`, clears `title`, or sets `completed_at` on a task that is not `done`. It also rejects a stale `expected_revision`. When a goal reconciliation raises `GoalConflict`, the task update rolls back and raises `TaskConflict`. `validate_entity_references_for_write` converts a `LookupError` into a `ValueError` with "entity_ids must identify current canonical entities". `create_task_in_uow` rejects an invalid idempotency scope, and raises `TaskConflict` with `task_id_conflict` when the server-generated accepted-task ID is already in use. `list_tasks` rejects an invalid IANA timezone.
Sources: [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665); [modules/tasks/public.py:340-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L340-L365); [modules/tasks/public.py:390-445](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L390-L445); [modules/tasks/public.py:736-773](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L736-L773)

Goal and task writes check revisions and limits before they change anything. `update_goal` raises `GoalConflict` with `stale_revision` when `expected_revision` does not match, and with `revision_exhausted` when the revision has reached `MAX_REVISION`. It also rejects clearing `title` or `status`, and rejects more than 100 combined milestone, task, and entity references. `delete_goal` applies the same two revision checks, and re-raises a task-owner `TaskConflict` as `GoalConflict`. `delete_task` raises `TaskMissing` for a live task that cannot be found, and `TaskConflict` for `stale_revision` or `revision_exhausted`. `get_goal` raises `GoalMissing` when the goal is not in the caller's workspace.
Sources: [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726); [modules/goals/public.py:794-836](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L794-L836); [modules/goals/public.py:729-748](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L729-L748); [modules/tasks/public.py:776-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L776-L853)

## State Changes

Goal progress is calculated from milestone completion. `_calculate_progress` returns `0.0` when a goal has no milestones. Otherwise it counts milestones whose `completed` value is `True`, divides by the total number of milestones, multiplies by 100, and rounds to one decimal place.

Sources: [modules/goals/public.py:296-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L296-L302)

Goal updates start by acquiring an owner-scoped row lock. `_lock_goal` selects the goal by `id` and `workspace_id` with `FOR UPDATE` and `populate_existing`, which makes it the first domain lock in the flow. If no row matches, it raises `GoalMissing` and the flow stops before any change.

Sources: [modules/goals/public.py:383-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L383-L402)

Task writes change state in the tasks facade. `create_task_in_uow` and the update path reconcile the task with its goal, and deletion is a soft delete guarded by revision fencing. Export pages are validated with fences and cursors before they are returned.

Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125), [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208)

Account erasure runs as an ordered state change inside a single transaction. The caller holds the per-operation advisory lock. `finalize_account_erasure` first checks that the operation is authorized for erasure. It then clears `default_workspace_id` on the owner before workspace deletion, flushes that change, and runs workspace erasure. After that it deletes the owner's `AuthSession` and `GoogleIdentity` rows.

Sources: [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57)

```mermaid
graph TD
    A[authorize_account_erasure] --> B[Clear owner default_workspace_id and flush]
    B --> C[finalize_account_workspace_erasure]
    C --> D[Delete AuthSession rows]
    D --> E[Delete GoogleIdentity rows]
    E --> F{account_id == 1?}
    F -- yes --> G[Keep disabled owner as tombstone]
    F -- no --> H[Delete owner]
    G --> I[Operation: succeeded, phase complete]
    H --> I
```

Sources: [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57)

For the bootstrap owner (`account_id == 1`), the owner row is kept as a disabled tombstone. The code clears `password_hash` to an empty string, sets `email`, `email_verified_at`, and `email_verification_source` to `None`, and resets `created_at` to `1970-01-01` UTC. For every other owner, the row is deleted.

Sources: [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57)

When erasure completes, the operation record changes as follows. `account_id` and `workspace_id` are set to `None`, `cursor` is reset to an empty dict, `status` becomes `"succeeded"`, `phase` becomes `"complete"`, and `error_code` is cleared. `completed_at` is set to the current UTC time, and `expires_at` is set seven days after that. The receipt therefore drops all personal scope and cursor fields and remains only until it expires.

Sources: [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57)

Auxiliary erasure runs after the PostgreSQL checkpoint phase. It erases account-owned Redis caches, OAuth cleanup state, and in-process discovery hints in bounded pages. Its continuation cursor holds only numeric SCAN progress and a checkpoint marker, so progress carries no personal identifiers between pages.

Sources: [core/auth/deletion_auxiliary.py:1-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L1-L109), [core/auth/deletion_auxiliary.py:54-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L54-L109)

Deletion progress is read-only. `deletion_status` projects progress from unexpired deletion receipts without exposing raw identifiers. `authorize_account_erasure` checks the durable operation scope and the disabled owner state before any cleanup write.

Sources: [core/auth/deletion_service.py:1-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L1-L56), [core/auth/deletion_service.py:15-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L15-L39)
