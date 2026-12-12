# Flows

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
- [apps/web/src/modules/goals/proposal-review.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx)
- [apps/web/src/modules/account/account-deletion.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx)
- [apps/web/src/modules/account/deletion-api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts)
- [apps/web/src/modules/account/deletion-status.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx)
</details>

## Purpose and Scope

The flows cover goal and task operations [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262), review and acceptance of AI-proposed goal plans [apps/web/src/modules/goals/proposal-review.tsx:1-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L1-L436), and agent tool access to goal and task operations [modules/goals/tools.py:1-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L1-L253). They also cover sign-in with password or Google and session control [core/auth/public.py:1-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L1-L405), and account deletion for signed-in users [apps/web/src/modules/account/account-deletion.tsx:1-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L1-L196).

Sources: [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262) [apps/web/src/modules/goals/proposal-review.tsx:1-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L1-L436) [modules/goals/tools.py:1-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L1-L253) [core/auth/public.py:1-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L1-L405) [apps/web/src/modules/account/account-deletion.tsx:1-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L1-L196)

The later sections describe the steps each flow runs, the guards and messages that stop a flow, and the state transitions and calculations along the way. Read the sections in order to follow a flow from its starting point to its state changes. Settings that affect these flows, such as the session idle window, are covered on the [Configuration](configuration) page.

Sources: [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262) [core/auth/public.py:1-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L1-L405)

## Entry Points

Each flow starts from one of three places: an HTTP endpoint under `/api/v1`, a UI action in the web app, or a background job. The table lists the HTTP endpoints and their handlers.

| Flow | Method and path | Handler |
|---|---|---|
| Owner bootstrap | GET /api/v1/auth/setup-status, POST /api/v1/auth/setup | `setup_status`, `create_owner` |
| Password login | POST /api/v1/auth/login | `login` |
| Google sign-in and linking | POST /api/v1/auth/google/start, GET /api/v1/auth/google/callback, GET /api/v1/auth/google/status, POST /api/v1/auth/google/unlink | `google_start`, `google_callback`, `google_status`, `google_unlink` |
| CSRF and session view | GET /api/v1/auth/csrf, GET /api/v1/auth/session | `csrf`, `auth_session` |
| Session control | GET /api/v1/auth/sessions, DELETE /api/v1/auth/sessions/{session_id}, POST /api/v1/auth/sessions/revoke-others, POST /api/v1/auth/logout | `list_sessions`, `revoke_session`, `revoke_other_sessions`, `logout` |
| Password change and reauthentication | POST /api/v1/auth/password, POST /api/v1/auth/reauthenticate | `change_password`, `reauthenticate` |
| Account deletion | GET /api/v1/auth/account/deletion-preview, POST /api/v1/auth/account/deletion, GET /api/v1/auth/account/deletion-status | `preview_account_deletion`, `accept_account_deletion`, `account_deletion_status` |
| Goals | GET and POST /api/v1/goals; GET, PATCH and DELETE /api/v1/goals/{goal_id}; POST /api/v1/goals/{goal_id}/accept-plan | `list_goals`, `create_goal`, `get_goal`, `update_goal`, `delete_goal`, `accept_plan` |

Sources: [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277), [core/auth/deletion_routes.py:1-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L1-L156), [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185)

## Main Flows

The goal create flow starts in the web goal form, which calls `createGoal`. The API path persists a new `Goal` row with `session.add` in `create_goal`. The goal edit flow calls `updateGoal` from the same form, and the agent tool `_update` reaches `update_goal` for the same change.

Sources: [apps/web/src/modules/goals/goal-form.tsx:277-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L277-L287), [modules/goals/public.py:564-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L564-L581), [modules/goals/tools.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L127-L127)

The goal detail screen loads its data through `useGoalDetailController`, which calls `getGoal`, and `refreshCurrentGoal` reloads the goal after a change. The delete flow runs through `useGoalWriteMutations`, which calls `deleteGoal`. In the service, `delete_goal` removes the `Goal` row with `session.delete`.

Sources: [apps/web/src/modules/goals/goal-detail.tsx:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L289-L289), [apps/web/src/modules/goals/goal-detail.tsx:328-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L328-L328), [apps/web/src/modules/goals/goal-detail.tsx:360-360](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L360-L360), [modules/goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829)

AI goal plan review starts in `ProposalReview`, which reads the goal with `getGoal` and reloads it through `ProposalReview.refreshCurrentGoal`. Acceptance calls `accept_plan`, which replaces `goal.milestones` with the accepted milestone values. The reconciliation step `reconcile_task_milestone` then updates each affected goal that is already locked. It sets each milestone's `completed` value from the linked task state, recalculates `progress` unless `manual_progress` is set, and increments `goal.revision` only when something changed. It is bounded to two goals and raises `GoalConflict` with `revision_exhausted` when the revision counter reaches its maximum.

Sources: [apps/web/src/modules/goals/proposal-review.tsx:358-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L358-L358), [apps/web/src/modules/goals/proposal-review.tsx:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L371-L371), [modules/goals/public.py:1089-1089](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1089-L1089), [modules/goals/public.py:486-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L486-L537)

Task creation calls `create_task_in_uow`, which first checks for an existing matching `Task` with `session.scalar` and then adds the new row with `session.add(task)`. Task updates increment `task.revision`, which is the value that revision-aware conflict handling depends on. Task deletion reads the `Task` and then sets its attributes before the delete is committed. The task locator `_task_goal_locator` resolves the owning goal with a scoped `select` on `Task`.

Sources: [modules/tasks/public.py:416-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L416-L421), [modules/tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443), [modules/tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639), [modules/tasks/public.py:788-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L788-L794), [modules/tasks/public.py:831-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L832), [modules/tasks/public.py:530-543](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L530-L543)

Agent tools reach the same services. `_list`, `_create`, `_update`, and `_delete` in the task tools call `list_tasks`, `create_task`, `update_task`, and `delete_task`. The goal tools `_list`, `_get`, `_create`, `_update`, and `_delete` call the matching goal service functions. The tools write only through these service calls.

Sources: [modules/tasks/tools.py:45-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L45-L45), [modules/tasks/tools.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L82-L82), [modules/tasks/tools.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L94-L94), [modules/tasks/tools.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L125-L125), [modules/goals/tools.py:63-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L63-L146)

Password login runs through `_login_verify`. It reads the `Owner` with `session.execute` or `session.scalar`, then creates an `AuthSession` with `session.add`. Google login uses `_google_login_branch`, which reads the `GoogleIdentity` linked to the sign-in. Google account linking uses `_google_link_branch`. It reads an existing `GoogleIdentity`, creates one only when none exists, and may update the identity email. It sets `owner.email_verified_at` only when the owner's email matches, and deletes the current `SESSION_COOKIE` session.

Sources: [core/auth/routes.py:355-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L355-L366), [core/auth/routes.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L414-L414), [core/auth/routes.py:899-904](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L899-L904), [core/auth/routes.py:945-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L945-L991)

Session handling uses `_account_session`, `auth_session`, `logout`, and `reauthenticate`. `_account_session` updates `row.last_seen_at` only when the stored value is older than `_LAST_SEEN_TOUCH_SECONDS`. `auth_session` reads the session and rotates `row.csrf_hash`. `logout` deletes the `AuthSession`. `reauthenticate` sets `auth_session.reauthenticated_at` to the current time.

Sources: [core/auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132), [core/auth/routes.py:1160-1180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1160-L1180), [core/auth/routes.py:1196-1196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1196-L1196), [core/auth/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L646-L646)

Password change updates `owner.password_hash` with `hash_password`, deletes existing `AuthSession` rows, and then creates a new `AuthSession`. Google unlink deletes the `GoogleIdentity` with `session.delete`.

Sources: [core/auth/routes.py:676-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L676-L688), [core/auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148)

Owner bootstrap provisions the owner account with `provision_bootstrap_account_in_uow`, which adds an `Owner` row. `recover_bootstrap_account_in_uow` reads the owner's session state and flushes the owner update during recovery. `get_demo_owner_id` and `ensure_demo_tasks` read the demo owner and add demo `Task` rows when they are missing.

## Error Handling

Protected requests pass through `_account_session` before any scoped work runs. It rejects a missing token, an unknown or expired session row, a session idle longer than the configured idle window, and an account that is not admitted. Each case raises HTTP 401 with the detail "Authentication required". The session is also touched only when its last-seen time is stale, so the guard itself does not generate writes on every request.

Sources: [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146)

`get_active_account` fails closed. It returns no identity when a non-owner account is used without the rollout flag, when the owner is not `active`, lacks a password hash or default workspace, has an email that does not normalize to itself, has inconsistent email verification fields, or lacks an owner membership in its default workspace. The caller then sees the same 401 as above.

Sources: [core/auth/public.py:57-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L57-L109)

CSRF signing is also fail-closed. `_csrf_signature` raises HTTP 503 with "CSRF protection is not configured" when the signing secret is empty, so no token can be issued or verified without configuration.

Sources: [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60)

Sensitive account changes need a recent password check. `_require_recent_reauthentication` raises HTTP 403 with "Reauthentication required" when the last successful owner password check is missing, more than five minutes old, or dated in the future.

Sources: [core/auth/routes.py:425-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L425-L430)

Session locking uses a no-wait lock. `_lock_auth_session` returns HTTP 401 when the session is missing, belongs to a different owner, or has expired. When PostgreSQL reports lock contention (`55P03`), `_raise_if_owner_lock_busy` converts it to HTTP 409 with "Authentication state changed; retry the request", which tells the client the failure is retryable.

Sources: [core/auth/routes.py:475-493](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L475-L493), [core/auth/routes.py:433-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L433-L441)

Account erasure has its own authorization gate. `authorize_account_erasure` raises `PermissionError` with "Account erasure scope is not authorized" when the deletion operation is not `queued`, `running`, or `failed`, when the account is not `disabled`, or when the blocking workspace differs from the scope. Failed operations remain retryable because `failed` is an admitted status. The status panel shows "noReceipt" when the receipt lookup returns 404 and "status.unavailable" for other failures, and it hides the retry button once the deletion has `succeeded`.

Sources: [core/auth/deletion_service.py:15-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L15-L39), [apps/web/src/modules/account/deletion-status.tsx:66-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L66-L85)

The task routes translate domain exceptions through `_call`:

| Raised exception | HTTP status | Code or detail |
|---|---|---|
| `TaskMissing` | 404 | `task_not_found` |
| `TaskConflict` | 409 | Its own `code`, with `current_revision` in details when known |
| `ValueError` | 422 | `invalid_task_request` |

Sources: [modules/tasks/routes.py:39-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L39-L60)

Task writes raise specific guards before persisting.

## State Changes

Goal progress is derived, not entered by hand. `_calculate_progress` returns 0.0 when a goal has no milestones. Otherwise it counts the milestones whose `completed` value is `True`, divides by the total milestone count, scales to a percentage, and rounds to one decimal place. Task links feed into milestone state before this calculation runs.

Sources: [modules/goals/public.py:296-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L296-L302)

Goal writes start with a row lock. `_lock_goal` selects the goal by `id` and the owner's `workspace_id` with `FOR UPDATE` and `populate_existing`, making it the first domain lock in a write flow. If no row matches, it raises `GoalMissing`, so the flow stops before any goal or task state changes.

Sources: [modules/goals/public.py:383-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L383-L402)

Task writes reconcile goal state. Task create and update paths validate entity and goal references and reconcile the linked goal. Task deletion is a soft delete guarded by revision fencing, so a stale revision cannot remove a task that has changed since it was read. Goal task detach is a separate transition that unlinks a task from its goal without deleting it.

Paginated exports are checked against fences before they return data. `export_page` runs `validate_export_fences` and encodes and decodes its cursor through `_encode_task_export_cursor` and `_decode_task_export_cursor`. The export state therefore moves page by page, and a page is rejected if its fence does not match.

Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125), [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208)

Account erasure advances only through authorized steps. `authorize_account_erasure` checks the durable operation scope and the disabled owner state before any cleanup write runs. Deletion progress is then reported through `deletion_status` without raw identifiers. Unexpired deletion receipts are looked up to resume erasure.

Sources: [core/auth/deletion_service.py:1-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L1-L56)

Agent write tools move through an approval gate. The goal and task write tools (`goals.create`, `goals.update`, `goals.delete`, and the task create, update, complete, and delete tools) run through the approved-write lifecycle before they call the public service. Reads such as `goals.list`, `goals.get`, and the task list tool do not change state.

Sources: [modules/goals/tools.py:1-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L1-L253), [modules/tasks/tools.py:1-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L1-L234)
