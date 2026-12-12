# Key Flows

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
- [core/auth/deletion_service.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py)
- [apps/web/src/modules/goals/goal-form.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx)
- [apps/web/src/modules/tasks/task-form.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx)
- [apps/web/src/modules/account/account-deletion.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx)
- [apps/web/src/modules/account/deletion-api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts)
</details>

## Purpose and Scope

Each flow can be traced from where it starts, through the steps it runs, to the state it changes.


The page follows the order of a flow's lifecycle. Entry points are the HTTP endpoints, web UI actions, and background jobs that start a flow. Main flows show the call path, for example how the web goal form calls `createGoal` and `updateGoal`, and how `create_goal` adds a `Goal` row to the session. Error handling covers the auth-layer guards that run before any domain work and stop a request that lacks a live session, passes an invalid CSRF proof, or lacks recent reauthentication. State changes explain how values are derived, such as goal progress, which `_calculate_progress` computes from milestone completion.

Sources: [apps/web/src/modules/goals/goal-form.tsx:1-435](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L1-L435), [apps/web/src/modules/goals/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L17-L17), [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185), [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262), [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218)

## Entry Points

Each flow starts at one of the HTTP endpoints below, at a web UI action that calls them, or at a background job.

| Flow | Method and path | Handler |
|---|---|---|
| Owner setup | GET `/api/v1/auth/setup-status`, POST `/api/v1/auth/setup` | `setup_status`, `create_owner` |
| Login and CSRF | POST `/api/v1/auth/login`, GET `/api/v1/auth/csrf` | `login`, `csrf` |
| Sessions | GET `/api/v1/auth/session`, GET `/api/v1/auth/sessions`, POST `/api/v1/auth/logout` | `auth_session`, `list_sessions`, `logout` |
| Reauthentication and password | POST `/api/v1/auth/reauthenticate`, POST `/api/v1/auth/password` | `reauthenticate`, `change_password` |
| Google linking | GET `/api/v1/auth/google/status`, POST `/api/v1/auth/google/start`, GET `/api/v1/auth/google/callback`, POST `/api/v1/auth/google/unlink` | `google_status`, `google_start`, `google_callback`, `google_unlink` |
| Goal operations | GET/POST `/api/v1/goals`, GET/PATCH/DELETE `/api/v1/goals/{goal_id}` | `list_goals`, `create_goal`, `get_goal`, `update_goal`, `delete_goal` |
| Plan acceptance | POST `/api/v1/goals/{goal_id}/accept-plan` | `accept_plan` |
| Task operations | GET/POST `/api/v1/tasks`, GET/PATCH/DELETE `/api/v1/tasks/{task_id}` | `list_tasks`, `create_task`, `get_task`, `update_task`, `delete_task` |
| Account deletion | GET `/api/v1/auth/account/deletion-preview`, POST `/api/v1/auth/account/deletion`, GET `/api/v1/auth/account/deletion-status` | `preview_account_deletion`, `accept_account_deletion`, `account_deletion_status` |

Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651) [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63) [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87) [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107) [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123) [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145) [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167) [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64) [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119) [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139) [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155) [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177) [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85) [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)

The web UI starts goal and task writes from the goal and task forms. The goal form's save action calls the goal create or update path, and the task form's mutation calls `createTask` or `updateTask` with a CSRF token. The account deletion section calls `acceptAccountDeletion` and reads status through `readAccountDeletionStatus`.

## Main Flows

### Goal Create, Update, and Delete

The web goal form calls `createGoal` and `updateGoal`. On the backend, `create_goal` adds a `Goal` row to the session.

Sources: [apps/web/src/modules/goals/goal-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L287-L287), [apps/web/src/modules/goals/goal-form.tsx:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L277-L277), [modules/goals/public.py:564-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L564-L581)

In the goal detail view, `useGoalWriteMutations` calls `updateGoal` and `deleteGoal`. `useGoalDetailController` and `refreshCurrentGoal` re-read the goal with `getGoal`. The backend `delete_goal` removes the `Goal` with `session.delete`.

Sources: [apps/web/src/modules/goals/goal-detail.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L307-L307), [apps/web/src/modules/goals/goal-detail.tsx:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L289-L289), [apps/web/src/modules/goals/goal-detail.tsx:328-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L328-L328), [apps/web/src/modules/goals/goal-detail.tsx:360-360](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L360-L360), [modules/goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829)

### Plan Review and Acceptance

`ProposalReview` reads the goal with `getGoal`, and `ProposalReview.refreshCurrentGoal` re-reads it after changes. When a plan is accepted, `accept_plan` replaces `goal.milestones` with the accepted milestone values.

Sources: [apps/web/src/modules/goals/proposal-review.tsx:358-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L358-L358), [apps/web/src/modules/goals/proposal-review.tsx:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L371-L371), [modules/goals/public.py:1089-1089](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1089-L1089)

### Task Create, List, Update, and Delete

`create_task_in_uow` first checks for an existing matching task and then adds the new `Task` to the session. `update_task` increments `task.revision`. `delete_task` reads the task, then updates its attributes before removal.

Sources: [modules/tasks/public.py:416-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L416-L421), [modules/tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443), [modules/tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639), [modules/tasks/public.py:788-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L788-L794), [modules/tasks/public.py:831-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L832)

The REST routes under `/api/v1/tasks` validate input, apply workspace dependencies, and delegate to the tasks public service. Domain exceptions are translated to HTTP errors.

Sources: [modules/tasks/routes.py:1-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L1-L195)

The agent tools `_list`, `_create`, `_update`, and `_delete` in the tasks module call `list_tasks`, `create_task`, `update_task`, and `delete_task` from the public service. Their writes pass through the approval gate described in the other pages.

Sources: [modules/tasks/tools.py:45-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L45-L45), [modules/tasks/tools.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L82-L82), [modules/tasks/tools.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L94-L94), [modules/tasks/tools.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L125-L125)

### Task Progress Reconciliation

When a task changes, `reconcile_task_milestone` recalculates each affected goal. It loads at most two goals scoped to the workspace, updates the matching milestone `completed` values, and recalculates progress unless the goal uses manual progress. If anything changed, it writes the milestones and progress and increments `goal.revision`. If the revision has reached `MAX_REVISION`, it raises `GoalConflict` with `revision_exhausted`.

Sources: [modules/goals/public.py:486-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L486-L537)

### Owner Login and Session Admission

`_login_verify` reads the `Owner` record and, for a valid password, creates an `AuthSession`.

## Error Handling

Guards in the auth layer run before any domain work. A request that lacks a live session, passes an invalid CSRF proof, or lacks recent reauthentication stops with an HTTP status and a fixed message.

- Session resolution (`_account_session`) returns 401 with "Authentication required" when the token is missing, the session row is absent or expired, the session has been idle longer than `session_idle_hours`, or the account is missing, disabled, or incomplete. Activity is recorded only when the last-seen timestamp is older than the touch interval.
- `_current_session` returns the same 401 for any non-bootstrap identity, even when the rollout flag is enabled. Account-scoped endpoints must use `require_account` instead.

Sources: [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146) ; [core/auth/dependencies.py:93-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L93-L106)

Owner writes (`_authorize_owner_write`) apply two checks in order. A disallowed origin returns 403 "Origin is not allowed". An invalid CSRF token, or one that does not match the session's stored CSRF hash, returns 403 "CSRF token is invalid" with the header `X-CSRF-Error: invalid`. If CSRF signing is not configured, `_csrf_signature` fails closed with 503 "CSRF protection is not configured".

Sources: [core/auth/dependencies.py:199-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L199-L218) ; [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60)

Sensitive account actions also require a recent password check. `_require_recent_reauthentication` returns 403 "Reauthentication required" when the reauthentication timestamp is missing, lies in the future, or is more than five minutes old. Session row locking (`_lock_auth_session`) uses `NOWAIT`. If PostgreSQL reports lock contention (`55P03`), `_raise_if_owner_lock_busy` returns 409 "Authentication state changed; retry the request". A session that is missing, belongs to another owner, or has expired returns 401.

Sources: [core/auth/routes.py:425-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L425-L430) ; [core/auth/routes.py:433-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L433-L441) ; [core/auth/routes.py:475-493](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L475-L493)

Account erasure is guarded by `authorize_account_erasure`. It raises `PermissionError` with "Account erasure scope is not authorized" when the deletion operation is not `queued`, `running`, or `failed`, when the owner is not `disabled`, or when the workspace owner check fails. Failed operations stay retryable. During the database stage, an invalid checkpoint raises `ValueError` ("Invalid account erasure table checkpoint"). Any exception while erasing a table is wrapped as `AccountErasureStageError("data_cleanup_failed")`.

Sources: [core/auth/deletion_service.py:15-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L15-L39) ; [core/auth/deletion_cleanup.py:115-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L115-L151)

Domain exceptions are translated to HTTP responses in the task routes (`_call`):

| Exception | HTTP status | Code or message |
|---|---|---|
| `TaskMissing` | 404 | `task_not_found` |
| `TaskConflict` | 409 | Exception code, with `current_revision` in details when set |
| `ValueError` | 422 | `invalid_task_request` |

Sources: [modules/tasks/routes.py:39-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L39-L60)

Several service-level guards raise these exceptions before a write commits:

- **Entity references:** `validate_entity_references_for_write` converts a `LookupError` into `ValueError` ("entity_ids must identify current canonical entities").
- **Goal updates:** `update_goal` raises `GoalConflict` for `stale_revision` and for `revision_exhausted` at `MAX_REVISION`. It rejects clearing `title` or `status`, and rejects more than 100 combined milestone, task, and entity references.
- **Goal deletion:** `delete_goal` applies the same revision checks. A `TaskConflict` from detaching tasks is re-raised as `GoalConflict`.
- **Task updates:** `update_task` rejects `due_date` and `due_at` set together, clearing `title`, and `completed_at` on a task that is not `done`. A `GoalConflict` during milestone reconciliation rolls back the session and raises `TaskConflict`.
- **Task deletion:** `delete_task` raises `TaskMissing` when no live task matches, and `TaskConflict` for `stale_revision` or `revision_exhausted`. A `GoalConflict` during reconciliation rolls back and raises `TaskConflict`.
- **Accepted-plan task creation:** `create_task_in_uow` raises `ValueError` for an invalid idempotency scope and `TaskConflict` (`task_id_conflict`) when the server-generated task ID is already taken.
- **Task listing:** `list_tasks` raises `ValueError` ("timezone must be a valid IANA timezone") for an unknown timezone.
- **Goal reads:** `get_goal` raises `GoalMissing` when the goal is not found in the caller's workspace scope.

Sources: [modules/tasks/public.py:340-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L340-L365) ; [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726) ; [modules/goals/public.py:794-836](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L794-L836) ; [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665) ; [modules/tasks/public.py:776-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L776-L853) ; [modules/tasks/public.py:390-445](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L390-L445) ; [modules/tasks/public.py:736-773](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L736-L773) ; [modules/goals/public.py:729-748](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L729-L748)

In the web app, the goal and task forms catch failures from their refresh actions. Each stores a refresh error, chosen by `ownerFailureKey` as either a missing-owner message (`goal.ownerMissing` or `task.ownerMissing`) or a read-failure message (`goal.readFailed` or `task.readFailed`). The current record is cleared before each refresh request.

Sources: [apps/web/src/modules/goals/goal-form.tsx:375-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L375-L387) ; [apps/web/src/modules/tasks/task-form.tsx:269-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L269-L281)

## State Changes

`_calculate_progress` returns `0.0` when a goal has no milestones. Otherwise it counts the milestones whose `completed` value is `True`, divides by the total milestone count, multiplies by 100, and rounds the result to one decimal place.

Sources: [modules/goals/public.py:296-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L296-L302)

Goal writes begin with an owner-scoped row lock. `_lock_goal` selects the `Goal` row matching both `goal_id` and the caller's `workspace_id`, applies `FOR UPDATE`, and sets `populate_existing`. It is the first domain lock taken in a goal flow. If no row matches, it raises `GoalMissing`, so the flow stops before any goal state changes.

Sources: [modules/goals/public.py:383-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L383-L402)

Task writes can change goal state. Task create and update run goal reconciliation, and the write paths validate entity and goal references before they persist. Task deletion is a soft delete guarded by revision fencing, so the task is marked as deleted rather than removed. The `TaskService` wrapper and the `list_due_within` helper read from the same task state.

Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125)

Account erasure changes state only after a check passes. `authorize_account_erasure` verifies the durable operation scope and confirms that the owner is in a disabled state before any cleanup writes run. Deletion progress is read through `deletion_status`, which looks up only unexpired deletion receipts and reports progress without exposing raw identifiers.

Sources: [core/auth/deletion_service.py:1-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L1-L56)

Session checks do not change stored state. The FastAPI dependencies in `core/auth/dependencies.py` authenticate the session token and enforce account or owner access. On success, they return the authenticated `AuthSession`. On failure, they raise an `HTTPException` with status 401 or 403. CSRF and origin checks apply to write requests before the write proceeds.

Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218)
