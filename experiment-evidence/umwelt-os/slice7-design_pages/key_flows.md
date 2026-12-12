# Key Flows

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [modules/goals/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py)
- [core/auth/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py)
- [modules/tasks/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py)
- [core/auth/dependencies.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py)
- [apps/web/src/modules/account/preferences-dialog.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx)
- [core/auth/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py)
- [apps/web/src/modules/goals/proposal-review.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx)
- [apps/web/src/modules/account/change-password-dialog.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx)
- [core/auth/deletion_cleanup.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py)
- [core/auth/deletion_service.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py)
- [modules/goals/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py)
- [core/auth/deletion_routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py)
- [modules/tasks/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py)
- [modules/goals/tools.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py)
- [modules/tasks/tools.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py)
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
- [apps/web/src/modules/account/account-deletion.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx)
- [apps/web/src/modules/account/deletion-api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts)
</details>

## Purpose and Scope

This page summarizes the main runtime flows. Owners create, edit, and complete goals and tasks, and review and accept AI-proposed goal plans [apps/web/src/modules/goals/proposal-review.tsx:1-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L1-L436). The system also handles sign-in, session control, and resumable account deletion [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277) [core/auth/deletion_worker.py:1-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L1-L202).

Sources: [apps/web/src/modules/goals/proposal-review.tsx:1-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L1-L436) [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277) [core/auth/deletion_worker.py:1-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L1-L202)

The flows cover goal and task management, AI plan review and acceptance, sign-in and session control, Google linking, and resumable account deletion. Flows start in three places: HTTP routes exposed by the auth, goals, and tasks modules, web UI actions that call those routes, and the deletion sweep job that resumes account erasure.

Sources: [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277) [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185) [apps/web/src/modules/account/account-deletion.tsx:1-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L1-L196) [core/auth/deletion_worker.py:1-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L1-L202)

Each flow is described in the order it runs: where it starts, the steps it takes and what it changes, the guards and messages that stop it, and the state transitions and calculations along the way. Read the sections in that order to follow a flow from its trigger to its results.

Sources: [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262) [core/auth/deletion_cleanup.py:1-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L1-L240) [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218) [core/auth/deletion_worker.py:1-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L1-L202)

## Entry Points

Flows start in three places: HTTP routes that the auth, goals, and tasks modules expose, web UI actions that call those routes, and the deletion sweep job that resumes account erasure. The auth routes cover setup, login, CSRF, sessions, Google, password change, and account deletion. The goal and task routes cover CRUD and plan acceptance.

Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235); [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242); [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295); [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287); [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154); [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63); [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64); [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59); [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85); [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)

The table below lists the account and session endpoints.

| Flow | Method and path | Handler |
|---|---|---|
| Owner setup status | GET `/api/v1/auth/setup-status` | `setup_status` |
| Owner creation | POST `/api/v1/auth/setup` | `create_owner` |
| CSRF token | GET `/api/v1/auth/csrf` | `csrf` |
| Password login | POST `/api/v1/auth/login` | `login` |
| Session check | GET `/api/v1/auth/session` | `auth_session` |
| List sessions | GET `/api/v1/auth/sessions` | `list_sessions` |
| Revoke one session | DELETE `/api/v1/auth/sessions/{session_id}` | `revoke_session` |
| Revoke other sessions | POST `/api/v1/auth/sessions/revoke-others` | `revoke_other_sessions` |
| Logout | POST `/api/v1/auth/logout` | `logout` |
| Reauthenticate | POST `/api/v1/auth/reauthenticate` | `reauthenticate` |
| Change password | POST `/api/v1/auth/password` | `change_password` |
| Google status | GET `/api/v1/auth/google/status` | `google_status` |
| Google start | POST `/api/v1/auth/google/start` | `google_start` |
| Google callback | GET `/api/v1/auth/google/callback` | `google_callback` |
| Google unlink | POST `/api/v1/auth/google/unlink` | `google_unlink` |
| Deletion preview | GET `/api/v1/auth/account/deletion-preview` | `preview_account_deletion` |
| Accept deletion | POST `/api/v1/auth/account/deletion` | `accept_account_deletion` |
| Deletion status | GET `/api/v1/auth/account/deletion-status` | `account_deletion_status` |

Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235); [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242); [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287); [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295); [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154); [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209); [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257); [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238); [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187); [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631); [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651); [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618); [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699); [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032); [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134); [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59); [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85); [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)

The goal and task endpoints follow the same pattern. Plan acceptance starts at `accept_plan`, and task completion and editing start at `update_task`.

| Flow | Method and path | Handler |
|---|---|---|
| List goals | GET `/api/v1/goals` | `list_goals` |
| Create goal | POST `/api/v1/goals` | `create_goal` |
| Get goal | GET `/api/v1/goals/{goal_id}` | `get_goal` |
| Update goal | PATCH `/api/v1/goals/{goal_id}` | `update_goal` |
| Delete goal | DELETE `/api/v1/goals/{goal_id}` | `delete_goal` |
| Accept AI plan | POST `/api/v1/goals/{goal_id}/accept-plan` | `accept_plan` |
| List tasks | GET `/api/v1/tasks` | `list_tasks` |
| Create task | POST `/api/v1/tasks` | `create_task` |
| Get task | GET `/api/v1/tasks/{task_id}` | `get_task` |
| Update task | PATCH `/api/v1/tasks/{task_id}` | `update_task` |
| Delete task | DELETE `/api/v1/tasks/{task_id}` | `delete_task` |

## Main Flows

**Goal create and edit.** The goal form calls `createGoal` to create a goal and `updateGoal` to change one. On the backend, `create_goal` adds a new `Goal` row, and the goal tool `_create` delegates to `public.create_goal` in the same way. Editing goes through `_update` and `public.update_goal`.

Sources: [apps/web/src/modules/goals/goal-form.tsx:277-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L277-L287), [modules/goals/public.py:564-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L564-L581), [modules/goals/tools.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L115-L115), [modules/goals/tools.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L127-L127)

**Goal view and delete.** The goal detail controller loads the goal with `getGoal`, and `refreshCurrentGoal` reloads it after changes. `useGoalWriteMutations` calls `updateGoal` for edits and `deleteGoal` for removal. The backend `delete_goal` calls `session.delete` on the `Goal` row.

Sources: [apps/web/src/modules/goals/goal-detail.tsx:289-360](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L289-L360), [modules/goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829)

**AI plan review and acceptance.** `ProposalReview` reads the goal with `getGoal` and refreshes it through `refreshCurrentGoal`. When a plan is accepted, `accept_plan` replaces `goal.milestones` with the new milestone values, which updates the `Goal` row.

Sources: [apps/web/src/modules/goals/proposal-review.tsx:358-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L358-L371), [modules/goals/public.py:1089-1089](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1089-L1089)

**Task create, update, and delete.** `create_task_in_uow` first checks for an existing `Task` with `session.scalar`, then adds the new task. `update_task` increments `task.revision`, which is the fence used to detect stale edits. `delete_task` reads the task, then marks it through attribute assignment before the change is saved. The task tools `_create`, `_update`, `_delete`, and `_list` call `public.create_task`, `public.update_task`, `public.delete_task`, and `public.list_tasks`. `_task_goal_locator` resolves the owning goal for a task.

Sources: [modules/tasks/public.py:416-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L416-L443), [modules/tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639), [modules/tasks/public.py:788-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L788-L832), [modules/tasks/public.py:530-543](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L530-L543), [modules/tasks/tools.py:45-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L45-L125)

**Task completion updates the goal.** `reconcile_task_milestone` runs for up to two goals that are already locked. For each goal, it recalculates the linked milestone's completion, recomputes progress unless progress is set manually, and increments `goal.revision` only when something changed. If the revision has reached `MAX_REVISION`, it raises `GoalConflict` with `revision_exhausted`.

Sources: [modules/goals/public.py:486-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L486-L537)

**Password sign-in and session admission.** `_login_verify` reads the `Owner` record and then creates an `AuthSession`. Before admission, `lock_account_admission` locks the owner and session rows. On each request, `auth_session` reads the `AuthSession`, and its CSRF hash is updated. `_account_session` refreshes `last_seen_at` only when the stored value is older than `_LAST_SEEN_TOUCH_SECONDS`. `logout` deletes the `AuthSession`.

Sources: [core/auth/routes.py:355-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L355-L414), [core/auth/public.py:250-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L263), [core/auth/routes.py:1160-1196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1160-L1196), [core/auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132)

**Password change and reauthentication.** `reauthenticate` sets `reauthenticated_at` on the current session. `change_password` hashes the new password into `owner.password_hash`, deletes the existing `AuthSession` rows, and creates a fresh `AuthSession`.

Sources: [core/auth/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L646-L646), [core/auth/routes.py:676-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L676-L688)

**Google sign-in and linking.** The login branch looks up a `GoogleIdentity` for the incoming account. The link branch reads the identity first. If none exists, it creates one. If it exists, it updates `identity.email`. When the Google email matches the owner's email, it sets `owner.email_verified_at`. The link branch then deletes the current auth session. `google_unlink` deletes the identity. For invited accounts, `provision_invited_account_in_uow` creates both the `Owner` and the `GoogleIdentity`.

Sources: [core/auth/routes.py:899-904](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L899-L904), [core/auth/routes.py:945-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L945-L991), [core/auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148), [core/auth/public.py:386-397](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L386-L397)

**First-run owner setup.** `provision_bootstrap_account_in_uow` creates the first `Owner`. Recovery reads the same owner through `recover_bootstrap_account_in_uow` and flushes the updated state.

Sources: [core/auth/public.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L50-L51), [core/auth/recovery.py:34-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L34-L81)

**Account deletion request.** The client calls `acceptAccountDeletion` with password confirmation and falls back to `readAccountDeletionStatus` when the response is unclear. On the server, `accept_account_deletion` creates an `AccountDeletionOperation`, sets the owner's `account_state` to `"disabled"`, and deletes all of that owner's `AuthSession` rows.

```mermaid
sequenceDiagram
    participant C as Signed-in user
    participant API as deletion_routes
    participant DB as Database
    participant W as deletion_worker
    C->>API: Accept deletion (password confirmed)
    API->>DB: Create AccountDeletionOperation
    API->>DB: Set Owner.account_state = disabled
    API->>DB: Delete AuthSession rows
    W->>DB: process_account_deletion (read and commit)
    W->>DB: finalize_account_erasure (delete sessions, identities, Owner)
    C->>API: Read deletion status
```

Sources: [apps/web/src/modules/account/deletion-api.ts:27-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L27-L74), [core/auth/deletion_routes.py:126-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L128), [core/auth/deletion_worker.py:84-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L84-L152)

**Resumable erasure and sweep recovery.** `process_account_deletion` reads the operation and commits its progress, so a run can be resumed. `recover_account_deletions` finds operations that were left unfinished and removes them once they are complete. `finalize_account_erasure` deletes the `AuthSession` and `GoogleIdentity` rows, clears `owner.default_workspace_id`, and deletes the `Owner`. `erase_auxiliary_data` reads any remaining `GoogleIdentity` records before they are removed.

## Error Handling

Requests fail closed at several points. Missing, expired, idle, or incomplete sessions stop before any data access. Revision fences and ownership checks stop writes. Routes translate domain exceptions into HTTP responses with stable codes.

`_account_session` rejects a request with 401 "Authentication required" when the token is missing, the session row is absent or expired, the session has been idle longer than `session_idle_hours`, or `get_active_account` returns no account.
Sources: [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146) [core/auth/public.py:57-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L57-L109)

`get_active_account` returns no identity for a disabled or incomplete account. Account 1 keeps legacy login. Every other account also needs the `multi_workspace_enabled` rollout flag, a normalized email, a password hash, and an owner membership in its default workspace.
Sources: [core/auth/public.py:57-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L57-L109)

`_require_recent_reauthentication` returns 403 "Reauthentication required" when the last owner password check is missing, is in the future, or is more than five minutes old.
Sources: [core/auth/routes.py:425-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L425-L430)

`_lock_auth_session` takes a no-wait row lock. If the lock is busy, `_raise_if_owner_lock_busy` returns 409 "Authentication state changed; retry the request". The same function returns 401 when the session is missing, belongs to a different owner, or has expired.
Sources: [core/auth/routes.py:433-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L433-L441) [core/auth/routes.py:475-493](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L475-L493)

`_csrf_signature` returns 503 "CSRF protection is not configured" when no signing secret is set, so unsigned CSRF tokens are never issued.
Sources: [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60)

`authorize_account_erasure` raises `PermissionError` before any owner cleanup write. The stop conditions are: the operation is not `queued`, `running`, or `failed`; the owner is not `disabled`; or the blocking workspace does not match the scope's workspace. A failed operation stays retryable.
Sources: [core/auth/deletion_service.py:15-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L15-L39)

Task routes map domain errors through `_call`:

| Domain error | HTTP status | Code or detail |
|---|---|---|
| `TaskMissing` | 404 | `task_not_found` |
| `TaskConflict` | 409 | Original code, plus `current_revision` when known |
| `ValueError` | 422 | `invalid_task_request` |

Sources: [modules/tasks/routes.py:39-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L39-L60)

`update_task` and `delete_task` stop on a stale `expected_revision` (`stale_revision`) and on a revision at `MAX_REVISION` (`revision_exhausted`). `update_task` also rejects a request that sets both `due_date` and `due_at`, clears `title`, or sets `completed_at` on a task that is not `done`. A `GoalConflict` raised during milestone reconciliation rolls back the session and is re-raised as `TaskConflict`. Entity references that cannot be resolved for write become a `ValueError` with the message "entity_ids must identify current canonical entities".
Sources: [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665) [modules/tasks/public.py:776-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L776-L853) [modules/tasks/public.py:340-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L340-L365)

Goal operations apply similar guards. `update_goal` and `delete_goal` raise `GoalConflict` with `stale_revision` or `revision_exhausted`. `update_goal` also rejects clearing `title` or `status`, and rejects more than 100 combined milestone, task, and entity references. `get_goal` raises `GoalMissing` when no goal in the caller's workspace matches the ID.
Sources: [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726) [modules/goals/public.py:794-836](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L794-L836) [modules/goals/public.py:729-748](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L729-L748)

Two input checks also stop a flow. `list_tasks` raises `ValueError` for an invalid IANA timezone. `create_task_in_uow` rejects an invalid idempotency scope (a mismatched goal, an empty or over-128-character key, or a position outside 0–99). It raises `TaskConflict` with `task_id_conflict` when the derived task ID is already taken.
Sources: [modules/tasks/public.py:736-773](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L736-L773) [modules/tasks/public.py:390-445](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L390-L445)

In the web UI, `AcceptError` shows a conflict message when a plan acceptance fails on a stale goal. It offers a button to load the current goal and states that the proposal must be refreshed before it can be accepted again.
Sources: [apps/web/src/modules/goals/proposal-review.tsx:99-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L99-L144)

## State Changes

Goal progress is calculated, not entered by hand. `_calculate_progress` returns 0.0 when a goal has no milestones. Otherwise it counts the completed milestones, divides by the total, multiplies by 100, and rounds to one decimal place.

Sources: [modules/goals/public.py:296-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L296-L302)

Goal writes begin by taking an owner-scoped row lock. `_lock_goal` selects the goal by id and workspace with `with_for_update`, which makes it the first domain lock in the flow. If no row matches, it raises `GoalMissing`.

Sources: [modules/goals/public.py:383-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L383-L402)

Task writes also change goal links. `create_task_in_uow` and the update path validate entity and goal references and reconcile the linked goals. Deletion is a soft delete guarded by revision fencing.

Sources: [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208); [modules/tasks/public.py:211-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L211-L262)

Agent write tools are approval-gated. The goal and task write handlers run through the approved-write lifecycle before they call the public services.

Sources: [modules/goals/tools.py:156-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L156-L253); [modules/tasks/tools.py:135-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L135-L234)

Account erasure is staged. Before any cleanup write, `authorize_account_erasure` checks the durable operation scope and confirms that the owner is disabled.

Sources: [core/auth/deletion_service.py:15-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L15-L39)

The erasure finalizer runs in a fixed order. It clears `owner.default_workspace_id` and flushes, then finalizes workspace erasure. It then deletes the owner's `AuthSession` and `GoogleIdentity` rows.

Sources: [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57)

The final owner change depends on the account. For account 1, the owner row is kept as a disabled bootstrap tombstone. Its `password_hash` is set to an empty string, its email and email-verification fields are cleared, and `created_at` is reset to 1970-01-01 UTC. Any other owner row is deleted.

Sources: [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57)

When erasure completes, the operation drops its personal references. `account_id` and `workspace_id` are set to None, and `cursor` is set to `{}`. The status becomes `"succeeded"`, the phase becomes `"complete"`, and `error_code` is cleared. `completed_at` is set to the current time, and `expires_at` is set to seven days later.

Sources: [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57)

Deletion receipts remain visible only while they are unexpired. Status lookups project progress without exposing raw identifiers.

Sources: [core/auth/deletion_service.py:42-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L42-L49); [core/auth/deletion_service.py:52-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L52-L56)

```mermaid
graph TD
A[Authorize erasure scope and disabled owner] --> B[Clear owner default workspace pointer]
B --> C[Finalize workspace erasure]
C --> D[Delete owner sessions and Google identities]
D --> E{Account id is 1?}
E -->|Yes| F[Keep disabled bootstrap tombstone]
E -->|No| G[Delete owner row]
F --> H[Operation succeeded and phase complete, expires in 7 days]
G --> H
```

Sources: [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57)
