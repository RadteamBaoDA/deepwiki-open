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
- [core/auth/deletion_routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py)
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
- [modules/goals/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py)
- [modules/tasks/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py)
- [modules/goals/tools.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py)
- [modules/tasks/tools.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py)
- [apps/web/src/modules/account/account-deletion.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx)
- [apps/web/src/modules/goals/proposal-review.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx)
</details>

## Purpose and Scope



Each flow is read in the same order: where it starts, the steps it runs and what it changes, the guards and messages that can stop it, and the state transitions and calculations along the way. Flows can start from an HTTP route under `/api/v1`, a web UI action that calls those routes, or a background worker that runs at sweep time. The contract table lists representative routes only, so it is not a complete list of entry points. For related settings, see [Configuration](configuration).

Sources: [modules/goals/public.py:296-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L296-L302)

## Entry Points

Flows start in one of three places: an HTTP route under `/api/v1`, a web UI action that calls those routes, or a background worker that runs at sweep time. The table lists representative routes from the generated contract table. That table has more rows than are shown here, so it is not a complete list.

| Flow | Entry | Method and path | Handler |
|---|---|---|---|
| Setup status | Endpoint | GET `/api/v1/auth/setup-status` | `setup_status` |
| Owner bootstrap | Endpoint | POST `/api/v1/auth/setup` | `create_owner` |
| Password login | Endpoint | POST `/api/v1/auth/login` | `login` |
| CSRF token | Endpoint | GET `/api/v1/auth/csrf` | `csrf` |
| Google sign-in | Endpoint | POST `/api/v1/auth/google/start` | `google_start` |
| Google callback | Endpoint | GET `/api/v1/auth/google/callback` | `google_callback` |
| Google unlink | Endpoint | POST `/api/v1/auth/google/unlink` | `google_unlink` |
| Password change | Endpoint | POST `/api/v1/auth/password` | `change_password` |
| Session list and logout | Endpoint | GET `/api/v1/auth/sessions`, POST `/api/v1/auth/logout` | `list_sessions`, `logout` |
| Deletion preview and status | Endpoint | GET `/api/v1/auth/account/deletion-preview`, GET `/api/v1/auth/account/deletion-status` | `preview_account_deletion`, `account_deletion_status` |
| Deletion request | Endpoint | POST `/api/v1/auth/account/deletion` | `accept_account_deletion` |
| Goal read, create, update, delete | Endpoint | GET, POST, PATCH, DELETE `/api/v1/goals` and `/api/v1/goals/{goal_id}` | `list_goals`, `create_goal`, `update_goal`, `delete_goal` |
| Accept AI plan | Endpoint | POST `/api/v1/goals/{goal_id}/accept-plan` | `accept_plan` |
| Task read, create, update, delete | Endpoint | GET, POST, PATCH, DELETE `/api/v1/tasks` and `/api/v1/tasks/{task_id}` | `list_tasks`, `create_task`, `update_task`, `delete_task` |

Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651) [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85) [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63) [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87) [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107) [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123) [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145) [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167) [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64) [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119) [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139) [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155) [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177)

**Web UI entry points.** The account deletion section (`AccountDeletionSection`) opens a destructive-action dialog. Its controller hook (`useAccountDeletionController`) runs the blocker preview query and the deletion mutation through `submit`. On the goal side, the owner starts plan acceptance from `AcceptPlanButton`, which opens `ConfirmAcceptDialog`. The dialog's confirm action is the only path that submits the acceptance. Goal removal in the goal detail view is triggered by `onConfirm`, which calls `vm.remove.mutate`.

Sources: [apps/web/src/modules/account/account-deletion.tsx:1-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L1-L196) [apps/web/src/modules/goals/proposal-review.tsx:312-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L312-L319) [apps/web/src/modules/goals/proposal-review.tsx:160-222](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L160-L222) [apps/web/src/modules/goals/goal-detail.tsx:572-572](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L572-L572)

**Background consumers.** Account erasure does not run inline with the request. `recover_account_deletions` runs at sweep time, purges expired succeeded operations, and runs up to four pending operations through `process_account_deletion`, which advances one stage under a session advisory lock. Each stage is executed by `erase_account_data`, which resolves the stage from the persisted phase.

Sources: [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202) [core/auth/deletion_worker.py:60-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L60-L73) [core/auth/deletion_cleanup.py:181-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L181-L240)

```mermaid
graph TD
  UI["Web UI accept button and confirm dialog"] --> EP["POST goals accept-plan"]
  EP --> AP["accept_plan"]
  AP --> CP["_create_plan_tasks_and_milestones"]
  SW["Sweep time recover_account_deletions"] --> PD["process_account_deletion"]
  PD --> EA["erase_account_data"]
```

## Main Flows

**Password login.** `_login_verify` reads the `Owner` record, checking it through `session.scalar` when the session supports it and through `session.execute` otherwise. On success it adds a new `AuthSession`.

Sources: [core/auth/routes.py:355-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L355-L366) [core/auth/routes.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L414-L414)

**Session validation.** `_account_session` refreshes `AuthSession.last_seen_at` only when the stored value is older than `_LAST_SEEN_TOUCH_SECONDS`. The `auth_session` route reads the `AuthSession` and updates `csrf_hash`. `logout` deletes the `AuthSession`.

Sources: [core/auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132) [core/auth/routes.py:1160-1160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1160-L1160) [core/auth/routes.py:1180-1180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1180-L1180) [core/auth/routes.py:1196-1196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1196-L1196)

**Google sign-in.** `_google_login_branch` looks up a `GoogleIdentity` to find the account that is signing in.

Sources: [core/auth/routes.py:899-904](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L899-L904)

**Google account linking.** `_google_link_branch` looks up an existing `GoogleIdentity`. If none exists, it creates one. It then sets `identity.email`. When the linked email matches `owner.email`, it sets `owner.email_verified_at`. The branch also deletes the auth record through `session.delete(auth)`.

Sources: [core/auth/routes.py:945-950](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L945-L950) [core/auth/routes.py:981-983](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L981-L983) [core/auth/routes.py:985-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L985-L985) [core/auth/routes.py:988-988](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L988-L988) [core/auth/routes.py:991-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L991-L991)

**Invited account provisioning.** `provision_invited_account_in_uow` creates an `Owner` and a linked `GoogleIdentity`.

Sources: [core/auth/public.py:386-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L386-L386) [core/auth/public.py:389-397](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L389-L397)

**Password change and reauthentication.** `reauthenticate` sets `auth_session.reauthenticated_at` to the current UTC time. `change_password` replaces `owner.password_hash` with a hash computed in a worker thread. It then deletes the existing `AuthSession` rows and creates a new `AuthSession`. `google_unlink` deletes the `GoogleIdentity`.

Sources: [core/auth/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L646-L646) [core/auth/routes.py:676-676](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L676-L676) [core/auth/routes.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L677-L677) [core/auth/routes.py:680-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L680-L688) [core/auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148)

**Account deletion request.** `accept_account_deletion` creates an `AccountDeletionOperation`, deletes the `AuthSession` rows, and sets `owner.account_state` to `"disabled"`.

Sources: [core/auth/deletion_routes.py:126-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L128)

**Resumable erasure.** `process_account_deletion` reads the `AccountDeletionOperation` and commits updates to it as it progresses. `recover_account_deletions` reads pending operations and deletes completed ones. `finalize_account_erasure` clears `owner.default_workspace_id`, deletes the `AuthSession` and `GoogleIdentity` rows, and finally deletes the `Owner`.

```mermaid
graph TD
  A["accept_account_deletion: create operation, disable owner"] --> B["process_account_deletion: update and commit"]
  B --> C["recover_account_deletions: resume pending operations"]
  C --> B
  B --> D["finalize_account_erasure: delete sessions, identities, owner"]
```

Sources: [core/auth/deletion_routes.py:126-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L128) [core/auth/deletion_worker.py:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L84-L84) [core/auth/deletion_worker.py:123-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L123-L125) [core/auth/deletion_worker.py:136-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L136-L152) [core/auth/deletion_worker.py:182-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L182-L195) [core/auth/deletion_worker.py:37-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L37-L49)

**Bootstrap recovery.** `recover_bootstrap_account_in_uow` reads the `Owner` and flushes the updated record. `provision_bootstrap_account_in_uow` creates the initial `Owner`.

Sources: [core/auth/recovery.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L34-L34) [core/auth/recovery.py:77-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L77-L81) [core/auth/public.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L50-L51)

**Goal lifecycle.** `create_goal` adds a `Goal`. `update_goal` and `delete_goal` modify or remove it. The web UI calls `createGoal` and `updateGoal` from the goal form. The goal detail controller reads the goal with `getGoal`, updates it with `updateGoal`, and removes it with `deleteGoal`. `refreshCurrentGoal` re-reads the goal after changes.

Sources: [modules/goals/public.py:564-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L564-L581) [modules/goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829) [apps/web/src/modules/goals/goal-form.tsx:277-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L277-L287) [apps/web/src/modules/goals/goal-detail.tsx:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L289-L289) [apps/web/src/modules/goals/goal-detail.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L307-L307) [apps/web/src/modules/goals/goal-detail.tsx:328-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L328-L328) [apps/web/src/modules/goals/goal-detail.tsx:360-360](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L360-L360)

**Accepting an AI-proposed plan.** `accept_plan` replaces `goal.milestones` with the accepted milestone values. The proposal review screen reads the goal with `getGoal` and refreshes it through `refreshCurrentGoal`.

## Error Handling

Requests fail closed at several layers. Authentication stops a request before any owner data is read. Domain modules raise typed exceptions that the routes translate into HTTP responses. The web UI shows the result in an alert.

Authentication guards reject a request with 401 `Authentication required` when no token is present, when the session row is missing or expired, when the session has been idle longer than `session_idle_hours`, or when `get_active_account` returns no account. Account 1 keeps legacy login; other accounts also need the rollout flag, a normalized email, a password hash, and a default workspace with owner membership.

Sources: [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146) [core/auth/public.py:57-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L57-L109)

Other guards in the auth layer:

| Guard | Trigger | Response |
|---|---|---|
| `_csrf_signature` | CSRF signing secret is not configured | 503 `CSRF protection is not configured` |
| `_require_recent_reauthentication` | Owner password check is missing or older than five minutes | 403 `Reauthentication required` |
| `_raise_if_owner_lock_busy` | PostgreSQL reports SQLSTATE `55P03` during a nowait lock | 409 `Authentication state changed; retry the request` |
| `_lock_auth_session` | Session is missing, belongs to another owner, or has expired | 401 `Authentication required` |
| `authorize_account_erasure` | Operation is not queued, running, or failed; owner is not disabled; or the workspace does not match | `PermissionError` `Account erasure scope is not authorized` |

Failed erasure operations stay retryable because the erasure guard accepts the `failed` status.

Sources: [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60) [core/auth/routes.py:425-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L425-L430) [core/auth/routes.py:433-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L433-L441) [core/auth/routes.py:475-493](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L475-L493) [core/auth/deletion_service.py:15-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L15-L39)

Task and goal guards are revision-fenced. A stale `expected_revision` raises `GoalConflict` or `TaskConflict` with `stale_revision`, and a counter at `MAX_REVISION` raises `revision_exhausted`. Goal updates also reject clearing `title` or `status`, and reject a combined count of milestones, linked tasks, and entities above 100. Task updates reject simultaneous `due_date` and `due_at`, clearing `title`, and `completed_at` on a task that is not `done`. Missing goals raise `GoalMissing`, and missing or deleted tasks raise `TaskMissing`. A goal conflict raised during task reconciliation rolls the session back and surfaces as a `TaskConflict`.

Sources: [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726) [modules/goals/public.py:729-748](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L729-L748) [modules/goals/public.py:794-836](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L794-L836) [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665) [modules/tasks/public.py:776-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L776-L853)

Entity and task-creation guards also stop a write. A missing, deleted, redirected, or unwriteable entity reference becomes `ValueError` `entity_ids must identify current canonical entities`. Accepted-plan task creation rejects an invalid idempotency scope with `ValueError`, and raises `TaskConflict` `task_id_conflict` when the server-derived task ID is already taken. An invalid IANA timezone in a task listing raises `ValueError` `timezone must be a valid IANA timezone`.

Sources: [modules/tasks/public.py:340-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L340-L365) [modules/tasks/public.py:390-445](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L390-L445) [modules/tasks/public.py:736-773](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L736-L773)

The task routes translate domain exceptions into HTTP responses. `TaskMissing` becomes 404 `task_not_found`. `TaskConflict` becomes 409 with its code and, when available, `current_revision`. `ValueError` becomes 422 `invalid_task_request`.

Sources: [modules/tasks/routes.py:39-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L39-L60)

In the web UI, `AcceptError` shows a `role="alert"` message. It displays a conflict message with a refresh button when the accept request hits a revision conflict, and otherwise shows a mapped failure message. The refresh action reloads the current goal. If that reload fails, the UI shows the read error and the goal stays unchanged.

Sources: [apps/web/src/modules/goals/proposal-review.tsx:99-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L99-L144) [apps/web/src/modules/goals/proposal-review.tsx:366-377](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L366-L377)

## State Changes

Goal progress is calculated from milestones rather than entered by hand. `_calculate_progress` returns `0.0` when a goal has no milestones. Otherwise it counts milestones whose `completed` value is `True`, divides by the total, multiplies by 100, and rounds to one decimal place. For example, 3 completed milestones out of 4 gives 75.0.
Sources: [modules/goals/public.py:296-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L296-L302)

Goal writes start by locking the goal row. `_lock_goal` selects the `Goal` matching the goal id and the scope's `workspace_id` with `FOR UPDATE`, then refreshes the loaded object. If no row matches, it raises `GoalMissing`. This lock is the first domain lock taken in the goal flow, so later changes to the goal happen while the row is held.
Sources: [modules/goals/public.py:383-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L383-L402)

Task changes run through the tasks facade. Create and update reconcile goal links, and task deletion is a soft delete guarded by revision fencing, so the row is not removed outright. Export pages are scoped to the owner and paginated with cursors.
Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125)

Goal and task writes that come from agent tools do not change state directly. The write tools are approval-gated, and their handlers run through the approved-write lifecycle before they call the public service.
Sources: [modules/goals/tools.py:156-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L156-L253); [modules/tasks/tools.py:135-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L135-L234)

Account erasure starts with an authorization check. `authorize_account_erasure` confirms the durable operation scope and that the owner is disabled before any cleanup writes happen. `deletion_status` looks up unexpired deletion receipts and reports progress without exposing raw identifiers.
Sources: [core/auth/deletion_service.py:15-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L15-L39); [core/auth/deletion_service.py:42-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L42-L49)

`finalize_account_erasure` then applies the cleanup in order. It clears the owner's `default_workspace_id` and flushes that change before the workspace erasure runs. It then deletes the owner's `AuthSession` and `GoogleIdentity` rows.
Sources: [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57)

The final owner state depends on the account. Account 1 is kept as a disabled bootstrap tombstone: `password_hash` is set to an empty string, `email`, `email_verified_at`, and `email_verification_source` are cleared, and `created_at` is reset to `1970-01-01` UTC. Any other owner row is deleted.
Sources: [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57)

When erasure completes, the operation's `account_id` and `workspace_id` are set to `None`, and `cursor` is set to `{}`. The status becomes `succeeded`, the phase becomes `complete`, `error_code` is cleared, and `completed_at` is set to the current UTC time. `expires_at` is set to `completed_at` plus seven days, which is how long the receipt remains valid for status lookups.
Sources: [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57)
