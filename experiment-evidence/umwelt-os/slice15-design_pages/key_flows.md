# Key Flows

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [modules/goals/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py)
- [core/auth/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py)
- [modules/tasks/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py)
- [core/auth/dependencies.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py)
- [core/auth/deletion_cleanup.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py)
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
- [modules/goals/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py)
- [modules/tasks/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py)
- [core/auth/deletion_routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py)
- [apps/web/src/modules/account/account-deletion.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx)
</details>

## Purpose and Scope

For each flow it covers the guards, state transitions, UI actions, messages, and any scheduled or messaging jobs that take part.

Read the page by flow. Each section names where the flow starts, the steps it runs and what those steps change, the guards and messages that can stop it, and how state moves along the way. The route table in Entry Points lists the routes that start the flows on this page. It is not the full route set.

Sources: [apps/web/src/modules/goals/goal-detail.tsx:328-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L328-L328) [apps/web/src/modules/goals/goal-detail.tsx:360-360](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L360-L360)

## Entry Points

Flows start in four ways: HTTP routes in the auth, goals, and tasks modules, the account deletion UI section, the deletion recovery job that runs at sweep time, and the per-stage erasure consumer. The table lists the routes that start the flows on this page. The full route set is larger, so it is not exhaustive.

| Flow | Entry point | Method and path |
| --- | --- | --- |
| Owner bootstrap | `setup_status`, `create_owner` | GET `/api/v1/auth/setup-status`, POST `/api/v1/auth/setup` |
| Sign-in and CSRF | `csrf`, `login`, `reauthenticate` | GET `/api/v1/auth/csrf`, POST `/api/v1/auth/login`, POST `/api/v1/auth/reauthenticate` |
| Google sign-in and linking | `google_start`, `google_callback`, `google_status`, `google_unlink` | POST `/api/v1/auth/google/start`, GET `/api/v1/auth/google/callback`, GET `/api/v1/auth/google/status`, POST `/api/v1/auth/google/unlink` |
| Session state and sign-out | `auth_session`, `list_sessions`, `logout`, `revoke_session`, `revoke_other_sessions` | GET `/api/v1/auth/session`, GET `/api/v1/auth/sessions`, POST `/api/v1/auth/logout`, DELETE `/api/v1/auth/sessions/{session_id}`, POST `/api/v1/auth/sessions/revoke-others` |
| Password change | `change_password` | POST `/api/v1/auth/password` |
| Goals | `list_goals`, `get_goal`, `create_goal`, `update_goal`, `accept_plan`, `delete_goal` | GET/POST `/api/v1/goals`, GET/PATCH/DELETE `/api/v1/goals/{goal_id}`, POST `/api/v1/goals/{goal_id}/accept-plan` |
| Tasks | `list_tasks`, `get_task`, `create_task`, `update_task`, `delete_task` | GET/POST `/api/v1/tasks`, GET/PATCH/DELETE `/api/v1/tasks/{task_id}` |
| Account deletion | `preview_account_deletion`, `accept_account_deletion`, `account_deletion_status` | GET `/api/v1/auth/account/deletion-preview`, POST `/api/v1/auth/account/deletion`, GET `/api/v1/auth/account/deletion-status` |

Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651) [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63) [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87) [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107) [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123) [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167) [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145) [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64) [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119) [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139) [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155) [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177) [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85) [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)

Mutating routes for signed-in owners pass through `_lock_owner_session`, which locks the owner and session rows, rechecks that the account is active, and validates the CSRF token before the handler runs. The login route is also guarded by `_allow_attempt`, which applies per-address minute counters in Redis.

Sources: [core/auth/routes.py:496-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L496-L542) [core/auth/routes.py:148-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L148-L173)

The account deletion UI starts from `AccountDeletionSection`, which renders an export link and a destructive-action dialog. `useAccountDeletionController` supplies the blocker preview query, the deletion mutation, and the submit gating. The password and receipt are kept out of persistent storage.

Sources: [apps/web/src/modules/account/account-deletion.tsx:1-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L1-L196)

Recovery of an accepted deletion is a sweep-time job. `recover_account_deletions` purges expired succeeded operations and runs up to four pending operations through `process_account_deletion`, which advances one stage under a session advisory lock.

Sources: [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202) [core/auth/deletion_worker.py:60-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L60-L73)

Each stage is driven by `erase_account_data`, which receives the persisted phase and cursor. A `queued` phase is treated as `auxiliary`, and the function dispatches to the matching stage handler.

Sources: [core/auth/deletion_cleanup.py:181-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L181-L240)

## Main Flows

### Goal management

The goal detail screen loads a goal through `useGoalDetailController`, which calls `getGoal`. After a write, `refreshCurrentGoal` calls `getGoal` again to reload the record. Sources: [apps/web/src/modules/goals/goal-detail.tsx:328-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L328-L328) [apps/web/src/modules/goals/goal-detail.tsx:360-360](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L360-L360)

`useGoalWriteMutations` runs the goal edits. It calls `updateGoal` to change a goal and `deleteGoal` to remove one. The goal form calls `createGoal` for new goals and `updateGoal` for existing ones. Sources: [apps/web/src/modules/goals/goal-detail.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L307-L307) [apps/web/src/modules/goals/goal-detail.tsx:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L289-L289) [apps/web/src/modules/goals/goal-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L287-L287) [apps/web/src/modules/goals/goal-form.tsx:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L277-L277)

On the backend, `create_goal` adds a `Goal` row to the session. `delete_goal` removes the row with `session.delete`. Sources: [modules/goals/public.py:564-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L564-L581) [modules/goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829)

The goal tools map agent calls to the same service functions. `_list` calls `list_goals`, `_get` calls `get_goal`, `_create` calls `create_goal`, `_update` calls `update_goal`, and `_delete` calls `delete_goal`. Agent writes of this kind go through approval. Sources: [modules/goals/tools.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L63-L63) [modules/goals/tools.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L76-L76) [modules/goals/tools.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L115-L115) [modules/goals/tools.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L127-L127) [modules/goals/tools.py:146-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L146-L146)

### Task management

The task REST routes under `/api/v1/tasks` validate input, apply workspace dependencies, and delegate to the tasks public service. Domain exceptions are translated to HTTP errors. Sources: [modules/tasks/routes.py:1-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L1-L195)

`create_task_in_uow` checks for an existing task before it adds a new `Task` row. Sources: [modules/tasks/public.py:416-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L416-L421) [modules/tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443)

`update_task` increments `task.revision` on every update. `delete_task` reads the task and then assigns attributes on it instead of issuing a hard delete. Sources: [modules/tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639) [modules/tasks/public.py:788-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L788-L794) [modules/tasks/public.py:831-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L832)

To find a task's linked goal, `_task_goal_locator` runs two lookups: one for `Task.goal_id` and one for `Task.id`. Sources: [modules/tasks/public.py:530-536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L530-L536) [modules/tasks/public.py:537-543](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L537-L543)

When a task changes, `reconcile_task_milestone` updates each affected goal. It handles at most two goals. For each one, it recomputes the milestone completion flags and the progress value, then increments `goal.revision`. If the revision has reached `MAX_REVISION`, it raises `GoalConflict` with the code `revision_exhausted`. Sources: [modules/goals/public.py:486-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L486-L537)

The task tools follow the same pattern. `_list` calls `list_tasks`, `_create` calls `create_task`, `_update` calls `update_task`, and `_delete` calls `delete_task`. Sources: [modules/tasks/tools.py:45-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L45-L45) [modules/tasks/tools.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L82-L82) [modules/tasks/tools.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L94-L94) [modules/tasks/tools.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L125-L125)

### AI plan proposal review

`ProposalReview` reads the goal through `getGoal`. `ProposalReview.refreshCurrentGoal` reads it again after a change. Sources: [apps/web/src/modules/goals/proposal-review.tsx:358-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L358-L358) [apps/web/src/modules/goals/proposal-review.tsx:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L371-L371)

Accepting a plan calls `accept_plan`, which replaces the goal's `milestones` with the accepted values. Sources: [modules/goals/public.py:1089-1089](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1089-L1089)

Deadline views use `list_deadlines_within`, which reads goals in a date window. Sources: [modules/goals/public.py:1240-1251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1240-L1251)

### Sign-in and session handling

`_login_verify` loads the owner and then creates an `AuthSession` row. It uses `session.scalar` when the session object exposes `scalar`, and otherwise uses `session.execute`. Sources: [core/auth/routes.py:355-355](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L355-L355) [core/auth/routes.py:366-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L366-L366) [core/auth/routes.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L414-L414)

## Error Handling

Authentication guards in `_account_session` reject a request with HTTP 401 and the detail "Authentication required" when the token is missing, the session row is absent or expired, the session has been idle longer than `session_idle_hours`, or the owning account is not active. The guard attaches the account and session to the request only after these checks pass.

Sources: [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146)

`_lock_auth_session` takes a `nowait` row lock on the session. If PostgreSQL reports lock contention, `_raise_if_owner_lock_busy` converts SQLSTATE `55P03` into HTTP 409 with the detail "Authentication state changed; retry the request". A missing session, a session owned by a different owner, or an expired session returns HTTP 401.

Sources: [core/auth/routes.py:475-493](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L475-L493) [core/auth/routes.py:433-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L433-L441)

`_require_recent_reauthentication` requires a successful owner password check within the previous five minutes. Otherwise it raises HTTP 403 with the detail "Reauthentication required". Sensitive account actions stop at this guard until the owner reauthenticates.

Sources: [core/auth/routes.py:425-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L425-L430)

`_csrf_signature` fails closed. If `csrf_signing_secret` is empty, it raises HTTP 503 with the detail "CSRF protection is not configured" and does not issue a signature.

Sources: [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60)

The task routes translate domain exceptions in `_call` into HTTP responses:

| Domain exception | HTTP status | Code or detail |
|---|---|---|
| `TaskMissing` | 404 | `task_not_found` |
| `TaskConflict` | 409 | `exc.code`, with `current_revision` when set |
| `ValueError` | 422 | `invalid_task_request` |

Sources: [modules/tasks/routes.py:39-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L39-L60)

Goal writes use revision fences. `update_goal` and `delete_goal` raise `GoalConflict` with code `stale_revision` when the expected revision differs from the stored revision. Both raise `revision_exhausted` when the revision has reached `MAX_REVISION`. `update_goal` also rejects clearing `title` or `status` with a `ValueError`. It rejects a goal whose combined milestone, linked task, and entity references exceed 100 with a `ValueError`. `delete_goal` converts a `TaskConflict` raised while detaching linked tasks into a `GoalConflict`.

Sources: [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726) [modules/goals/public.py:794-836](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L794-L836)

Task writes follow the same revision pattern. `update_task` raises `ValueError` when `due_date` and `due_at` are both set, when `title` is cleared, or when `completed_at` is set on a task that is not `done`. A `GoalConflict` raised during milestone reconciliation rolls back the session and is re-raised as `TaskConflict`. `delete_task` raises `TaskMissing` for a live task that does not exist in the scope, and `TaskConflict` with `stale_revision` or `revision_exhausted` under the same conditions as goal deletion.

Sources: [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665) [modules/tasks/public.py:776-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L776-L853)

Reference and input checks also stop writes. `validate_entity_references_for_write` converts a `LookupError` from the entity owner into `ValueError("entity_ids must identify current canonical entities")`, which the task routes return as HTTP 422. `list_tasks` rejects a timezone that is not a valid IANA name with a `ValueError`. `create_task_in_uow` rejects an invalid idempotency scope with a `ValueError`. It raises `TaskConflict` with code `task_id_conflict` when the server-generated accepted task ID already exists.

Sources: [modules/tasks/public.py:340-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L340-L365) [modules/tasks/public.py:736-773](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L736-L773) [modules/tasks/public.py:390-445](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L390-L445)

Account erasure stops on checkpoint and stage failures. `_erase_database_stage` raises `ValueError` for an invalid checkpoint index. Any exception raised while erasing a table is wrapped as `AccountErasureStageError("data_cleanup_failed")`.

Sources: [core/auth/deletion_cleanup.py:115-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L115-L151)

`process_account_deletion` handles failures in three ways:

- If the advisory lock is not acquired, or the operation is missing or already `succeeded`, it returns `False` without raising.
- If the lock connection's backend PID changes, or the operation checkpoint changes during cleanup, it raises `RuntimeError`. An invariant violation on a missing `account_id` or `workspace_id` also raises `RuntimeError`.
- Any other exception is recorded on the operation. Its status becomes `failed`, and `error_code` is set to the exception's safe code when it is one of the known cleanup codes, or to `cleanup_retry_required` otherwise. `next_attempt_at` is set one minute ahead, and the function returns `False`. The advisory lock is always released in `finally`.

Sources: [core/auth/deletion_worker.py:60-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L60-L163)

## State Changes

`_calculate_progress` returns `0.0` when a goal has no milestones. Otherwise it counts the milestones whose `completed` value is `True`, divides by the total number of milestones, multiplies by 100, and rounds to one decimal place. Task links feed into this milestone state.

Sources: [modules/goals/public.py:296-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L296-L302)

Goal changes start with a row lock. `_lock_goal` selects the `Goal` by `id` and `workspace_id` using `FOR UPDATE` and refreshes the loaded row. If no row matches, it raises `GoalMissing` before any state changes.

Sources: [modules/goals/public.py:383-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L383-L402)

Task state changes follow the same owner scope. `create_task_in_uow` and the task update path reconcile the linked goal, and task deletion is a soft delete that is fenced by revision. Export pages are validated against fences, and their cursors are encoded and decoded with `_encode_task_export_cursor` and `_decode_task_export_cursor`.

Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125)

Account erasure is the most involved transition. `finalize_account_erasure` runs inside a transaction that the caller owns, under a per-operation advisory lock. The following diagram shows the order of its steps.

```mermaid
graph TD
    A[Authorize erasure scope] --> B[Clear owner default_workspace_id]
    B --> C[finalize_account_workspace_erasure]
    C --> D[Delete AuthSession rows for owner]
    D --> E[Delete GoogleIdentity rows for owner]
    E --> F{account_id == 1?}
    F -- yes --> G[Keep disabled bootstrap tombstone: clear password_hash, email, verification fields; set created_at to 1970-01-01 UTC]
    F -- no --> H[Delete Owner row]
    G --> I[Operation: account_id and workspace_id None, cursor {}]
    H --> I
    I --> J[status succeeded, phase complete, error_code None, completed_at now, expires_at +7 days]
```

Sources: [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57)

The erasure code makes these changes in order. First, it clears `default_workspace_id` on the owner before workspace deletion. Next, it removes the account's `AuthSession` and `GoogleIdentity` rows. The bootstrap owner (`account_id == 1`) is kept as a disabled tombstone: its password hash and email fields are cleared and its `created_at` is set to 1970-01-01 UTC. Any other owner row is deleted. A completed receipt clears `account_id`, `workspace_id`, and `cursor`, sets `status` to `"succeeded"` and `phase` to `"complete"`, clears `error_code`, and sets `expires_at` to seven days after `completed_at`. If `account_id` or `workspace_id` is `None` at the start, the function raises a `RuntimeError` invariant error and stops.

Sources: [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57)

Session checks in the auth dependencies do not change stored state. They return the `AuthSession` or raise an `HTTPException` with status 401 or 403. Sessions are only removed as part of account erasure.

Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218)
