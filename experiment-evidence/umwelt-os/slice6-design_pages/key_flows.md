# Key Flows

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [modules/goals/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py)
- [core/auth/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py)
- [modules/tasks/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py)
- [core/auth/dependencies.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py)
- [core/auth/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py)
- [modules/goals/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py)
- [modules/tasks/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py)
- [core/auth/deletion_routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py)
- [core/auth/deletion_cleanup.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py)
- [core/auth/deletion_service.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py)
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
- [apps/web/src/modules/account/account-deletion.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx)
- [apps/web/src/modules/account/deletion-api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts)
- [apps/web/src/modules/account/change-password-dialog.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx)
- [apps/web/src/modules/goals/proposal-review.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx)
- [apps/web/src/modules/goals/goal-form.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx)
- [apps/web/src/modules/tasks/task-form.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx)
</details>

## Purpose and Scope

The Entry Points section lists the HTTP routes used by the main flows. The Main Flows section covers the steps each flow runs. For example, the account deletion flow begins when the client submits a password-confirmed request through `acceptAccountDeletion`. If that submit response is ambiguous or fails, the client falls back to the status receipt read by `readAccountDeletionStatus`. Error Handling and State Changes describe the guards that stop a flow and the transitions that follow from it.

Sources: [apps/web/src/modules/account/deletion-api.ts:1-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L1-L74)

## Entry Points

Flows start from HTTP endpoints, UI actions, or background jobs. The table lists the HTTP routes used by the main flows.

| Flow | Method and path | Handler |
|---|---|---|
| Password login | POST /api/v1/auth/login | `login` |
| CSRF check | GET /api/v1/auth/csrf | `csrf` |
| Session check | GET /api/v1/auth/session | `auth_session` |
| Reauthentication | POST /api/v1/auth/reauthenticate | `reauthenticate` |
| Password change | POST /api/v1/auth/password | `change_password` |
| Session listing | GET /api/v1/auth/sessions | `list_sessions` |
| Session revoke | DELETE /api/v1/auth/sessions/{session_id} | `revoke_session` |
| Google start | POST /api/v1/auth/google/start | `google_start` |
| Google callback | GET /api/v1/auth/google/callback | `google_callback` |
| Deletion preview | GET /api/v1/auth/account/deletion-preview | `preview_account_deletion` |
| Deletion request | POST /api/v1/auth/account/deletion | `accept_account_deletion` |
| Deletion status | GET /api/v1/auth/account/deletion-status | `account_deletion_status` |
| Goal create | POST /api/v1/goals | `create_goal` |
| Goal update | PATCH /api/v1/goals/{goal_id} | `update_goal` |
| Plan acceptance | POST /api/v1/goals/{goal_id}/accept-plan | `accept_plan` |
| Task create | POST /api/v1/tasks | `create_task` |
| Task update | PATCH /api/v1/tasks/{task_id} | `update_task` |

Sources: [core/auth/routes.py:286-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L295) ; [core/auth/routes.py:630-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L651); [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154); [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209); [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257); [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699); [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032); [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59); [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85); [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137); [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87); [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123); [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167); [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119); [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155)

UI actions start several flows. The account deletion section hosts the deletion dialog and its preview query. The password dialog starts password changes. The goal proposal review and the goal and task forms start plan acceptance and saves.

## Main Flows

The account deletion flow starts when the client submits a password-confirmed request through `acceptAccountDeletion`. If the submit response is ambiguous or fails, the client falls back to the status receipt read by `readAccountDeletionStatus`.
Sources: [apps/web/src/modules/account/deletion-api.ts:1-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L1-L74)

On accept, the server creates an `AccountDeletionOperation` row, deletes every `AuthSession` for the account, and sets the owner's `account_state` to "disabled".
Sources: [core/auth/deletion_routes.py:126-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L128) [core/auth/deletion_routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L127-L127)

```mermaid
graph TD
    A["Accept deletion request"] --> B["Create AccountDeletionOperation"]
    B --> C["Delete AuthSession rows, set owner disabled"]
    C --> D["Worker scans pending operations"]
    D --> E["Checkpoint update and commit"]
    E --> F["Finalize erasure: clear workspace, delete sessions and identities, delete owner"]
    E --> G["Failure update and commit"]
    D --> H["Expired operations purged"]
```
Sources: [core/auth/deletion_routes.py:126-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L128) [core/auth/deletion_worker.py:123-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L123-L125) [core/auth/deletion_worker.py:136-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L136-L152) [core/auth/deletion_worker.py:182-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L182-L195) [core/auth/deletion_worker.py:37-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L37-L49)

The deletion worker loads an operation by id, scans for pending operations, and commits checkpoints as it advances. A failure path writes an update to the operation and commits it. Expired operations are removed by a purge step.
Sources: [core/auth/deletion_worker.py:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L84-L84) [core/auth/deletion_worker.py:187-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L187-L195) [core/auth/deletion_worker.py:123-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L123-L125) [core/auth/deletion_worker.py:136-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L136-L152) [core/auth/deletion_worker.py:182-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L182-L184)

Finalizing erasure clears the owner's `default_workspace_id`, deletes `AuthSession` and `GoogleIdentity` rows, and then deletes the `Owner`. Auxiliary erasure reads the owner and any linked Google identity first.
Sources: [core/auth/deletion_worker.py:37-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L37-L41) [core/auth/deletion_worker.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L49-L49) [core/auth/deletion_auxiliary.py:73-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L73-L76)

For a password change, the route updates `password_hash`, deletes the existing `AuthSession` rows, and creates a new `AuthSession`. Password reauthentication sets `reauthenticated_at` on the current session.
Sources: [core/auth/routes.py:676-676](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L676-L676) [core/auth/routes.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L677-L677) [core/auth/routes.py:680-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L680-L688) [core/auth/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L646-L646)

Google sign-in reads a `GoogleIdentity` for the login branch and for the link branch. A new link creates a `GoogleIdentity` and can update its stored email. Unlinking deletes the identity.
Sources: [core/auth/routes.py:899-904](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L899-L904) [core/auth/routes.py:945-950](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L945-L950) [core/auth/routes.py:981-983](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L981-L983) [core/auth/routes.py:985-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L985-L985) [core/auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148)

Session checks resolve the current `AuthSession` in the routes and update its `csrf_hash`. Request authentication updates `last_seen_at`, and logout deletes the session. Revalidation and lookup use row locks.
Sources: [core/auth/routes.py:1160-1160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1160-L1160) [core/auth/routes.py:1180-1180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1180-L1180) [core/auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132) [core/auth/routes.py:1196-1196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1196-L1196) [core/auth/public.py:141-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L141-L147) [core/auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263)

Goal screens load a goal with `getGoal`, then update it with `updateGoal` or remove it with `deleteGoal`. Creation inserts a new `Goal` row. Proposal review reloads the goal after a plan is accepted.
Sources: [apps/web/src/modules/goals/goal-detail.tsx:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L289-L289) [apps/web/src/modules/goals/goal-detail.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L307-L307) [apps/web/src/modules/goals/goal-detail.tsx:328-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L328-L328) [apps/web/src/modules/goals/goal-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L287-L287) [modules/goals/public.py:564-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L564-L581) [apps/web/src/modules/goals/proposal-review.tsx:358-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L358-L371)

Task reconciliation runs against goals that are already locked. For each affected goal, it recomputes the linked task's completion state, updates matching milestones, and recalculates progress unless `manual_progress` is set. It increments `revision` only when something changed.
Sources: [modules/goals/public.py:486-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L486-L537)

Deleting a task reads its goal id, then soft-deletes the task by assigning to its attributes. Task edits increment `task.revision`.
Sources: [modules/tasks/public.py:788-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L788-L794) [modules/tasks/public.py:831-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L832) [modules/tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639)

Bootstrap creates the first `Owner` through `provision_bootstrap_account_in_uow`, and the demo owner is read by the same auth public module.
Sources: [core/auth/public.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L50-L51) [core/auth/public.py:161-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L161-L161)

## Error Handling

Requests are stopped at several layers: session authentication, reauthentication, lock contention, CSRF configuration, account erasure scope, and revision fences on goal and task writes. Each layer fails closed and returns a fixed message.

Session checks in `_account_session` run first. A missing token, an unknown or expired session row, or a session idle longer than the configured limit returns 401 "Authentication required". The same 401 is returned when `get_active_account` finds the account disabled or incomplete, or when the rollout gate is off for an account other than 1.

Sources: [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146); [core/auth/public.py:57-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L57-L109)

Sensitive account actions also require a recent password check. `_require_recent_reauthentication` returns 403 "Reauthentication required" when there is no successful owner password check in the last five minutes, or when the timestamp is missing or in the future. Lock contention on the auth session is treated differently. `_lock_auth_session` takes a `nowait` row lock, and a PostgreSQL `55P03` error becomes a 409 "Authentication state changed; retry the request". A missing session, an owner mismatch, or an expired session returns 401.

Sources: [core/auth/routes.py:425-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L425-L430); [core/auth/routes.py:433-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L433-L441); [core/auth/routes.py:475-493](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L475-L493)

CSRF checks fail closed when signing is not configured. `_csrf_signature` returns 503 "CSRF protection is not configured" when the signing secret is empty.

Sources: [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60)

Account erasure is blocked unless the stored operation is still `queued`, `running`, or `failed`, the account is `disabled`, and the workspace matches the original scope. Otherwise `authorize_account_erasure` raises `PermissionError` with "Account erasure scope is not authorized". Failed erasures stay retryable.

Sources: [core/auth/deletion_service.py:15-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L15-L39)

Task and goal writes share a set of guards, and the HTTP layer maps them to status codes:

| Condition | Raised by | HTTP result |
|---|---|---|
| Task not found or deleted | `TaskMissing` | 404 `task_not_found` |
| Goal not found | `GoalMissing` | Not found in goal reads |
| Stale revision on a task or goal | `TaskConflict` or `GoalConflict` | 409 with `current_revision` |
| Revision counter at maximum | `TaskConflict` or `GoalConflict` | 409 `revision_exhausted` |
| Invalid input (`ValueError`) | Domain service | 422 `invalid_task_request` |

Sources: [modules/tasks/routes.py:39-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L39-L60); [modules/goals/public.py:729-748](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L729-L748); [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726); [modules/tasks/public.py:776-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L776-L853)

Several field-level rules raise `ValueError`. Clearing `title` or goal `status` is rejected. A task cannot set both `due_date` and `due_at`. `completed_at` is valid only for a `done` task. A goal may hold at most 100 milestone, task, and entity references. Invalid IANA timezones in task lists are rejected, and invalid or reused idempotency scopes in accepted-plan task creation are rejected too (`task_id_conflict`).

Sources: [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665); [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726); [modules/tasks/public.py:736-773](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L736-L773); [modules/tasks/public.py:390-445](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L390-L445)

When a task update touches goal reconciliation and hits a `GoalConflict`, the transaction is rolled back and re-raised as a `TaskConflict`. Entity references that are missing, deleted, or not writable are turned into the stable message "entity_ids must identify current canonical entities".

Sources: [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665); [modules/tasks/public.py:340-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L340-L365)

In the web app, a proposal acceptance conflict shows a conflict message and a refresh control. The refreshed goal is shown with the note that the proposal must be refreshed before it can be accepted. Other failures show a generic accept-failure message. A failed refresh shows its own error text.

Sources: [apps/web/src/modules/goals/proposal-review.tsx:99-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L99-L144); [apps/web/src/modules/goals/goal-form.tsx:375-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L375-L387)

## State Changes

Goal progress is derived, not entered by hand. `_calculate_progress` returns `0.0` when a goal has no milestones. Otherwise it counts the milestones whose `completed` value is `True`, divides by the total, multiplies by 100, and rounds to one decimal place. The docstring notes that milestone state includes task links.

Sources: [modules/goals/public.py:296-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L296-L302)

Before a goal changes, `_lock_goal` takes an owner-scoped row lock on the `Goal` row, filtered by goal ID and `scope.workspace_id`. It uses `with_for_update()` and `populate_existing`, and it runs as the first domain lock. If no row matches, it raises `GoalMissing` and the flow stops before any write.

Sources: [modules/goals/public.py:383-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L383-L402)

Task writes run through the tasks facade. `create_task_in_uow` and the task update path validate entity and goal references and reconcile the task with its goal. Deleting a task is a soft delete that is checked against a revision fence, so a stale revision cannot overwrite a newer state. Goal task detach is a separate write path that removes the link between a goal and its tasks.

Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125)

Export snapshots move through fence checks. `export_page` returns one owner-scoped page, and `validate_export_fences` confirms the fences before a page is served. `_admit` gates the request, and the cursor is encoded and decoded by `_encode_task_export_cursor` and `_decode_task_export_cursor`. Each page therefore depends on the fence state at the time it is requested.

Sources: [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208)

Account erasure is gated by a state check. `authorize_account_erasure` confirms the durable operation scope and that the owner is disabled before any cleanup write runs. Only after that check passes can erasure modify data. The deletion flow then moves forward through the stored operation.

Sources: [core/auth/deletion_service.py:15-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L15-L39)

Erasure progress is read from receipts. `deletion_status` looks up deletion receipts that have not expired, using `receipt_operation`, and projects their progress without exposing raw identifiers. The status is therefore a read-only view of the stored receipts, and it does not change them.

Sources: [core/auth/deletion_service.py:42-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L42-L56)

Request authentication controls session state. `_current_session` and `_account_session` resolve the session token. CSRF checks through `_valid_csrf` and `_csrf_signature` are applied to write requests. A request that fails authentication or access checks in `require_account` raises a 401 or 403 and does not change state. A successful check returns the `AuthSession`, and the request proceeds.

Sources: [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60)

Sources: [core/auth/dependencies.py:63-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L63-L77)
