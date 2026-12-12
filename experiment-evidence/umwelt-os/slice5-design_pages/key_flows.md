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
- [core/auth/deletion_routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py)
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
- [modules/goals/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py)
- [modules/tasks/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py)
- [apps/web/src/modules/account/account-deletion.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx)
- [apps/web/src/modules/account/deletion-status.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx)
- [apps/web/src/modules/account/deletion-api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts)
- [apps/web/src/modules/goals/proposal-review.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx)
- [apps/web/src/modules/goals/goal-form.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx)
- [apps/web/src/modules/tasks/task-form.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx)
</details>

## Purpose and Scope

It covers how each flow starts, the steps it runs, the guards and messages that can stop it, and how goal and task state changes along the way. The Entry Points section identifies which of these starts each flow.

Read the page in the order of its sections. Entry Points names the trigger for each flow. Main Flows lists the steps each flow runs and the data it changes. Error Handling explains which checks reject a request, such as the authentication guard that returns HTTP 401 with "Authentication required" for a missing, expired, or idle session or an inactive owner account. State Changes explains how values such as goal progress are derived rather than set by hand. For configuration values referenced here, such as `session_idle_hours`, see [Configuration](configuration).

Sources: [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146)

## Entry Points

Each flow starts in one of three places: an HTTP endpoint, a web UI action, or a background job.

**Auth endpoints.** `GET /api/v1/auth/setup-status` runs `setup_status`, `POST /api/v1/auth/setup` runs `create_owner`, and `POST /api/v1/auth/login` runs `login`. Session routes include `GET /api/v1/auth/session` (`auth_session`), `GET /api/v1/auth/sessions` (`list_sessions`), `POST /api/v1/auth/logout` (`logout`), and `DELETE /api/v1/auth/sessions/{session_id}` (`revoke_session`).

Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235); [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242); [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295); [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154); [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209); [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187); [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257)

**Account deletion endpoints.** `GET /api/v1/auth/account/deletion-preview` runs `preview_account_deletion`, `POST /api/v1/auth/account/deletion` runs `accept_account_deletion`, and `GET /api/v1/auth/account/deletion-status` runs `account_deletion_status`.

Sources: [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59); [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85); [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)

**Goal and task endpoints.** Goals use `POST /api/v1/goals` (`create_goal`), `PATCH /api/v1/goals/{goal_id}` (`update_goal`), `DELETE /api/v1/goals/{goal_id}` (`delete_goal`), and `POST /api/v1/goals/{goal_id}/accept-plan` (`accept_plan`). Tasks use `POST /api/v1/tasks` (`create_task`), `PATCH /api/v1/tasks/{task_id}` (`update_task`), and `DELETE /api/v1/tasks/{task_id}` (`delete_task`).

Sources: [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87); [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123); [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145); [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167); [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119); [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155); [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177)


## Main Flows

This section lists the steps each main flow runs and the data it changes. Each paragraph, table, or diagram cites the code locations it was drawn from.

### Account deletion and staged erasure

The web client calls `acceptAccountDeletion`, which submits a password-confirmed request. If the submit response is ambiguous or fails, the client falls back to reading the status receipt through `readAccountDeletionStatus`.

Sources: [apps/web/src/modules/account/deletion-api.ts:1-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L1-L74) [apps/web/src/modules/account/deletion-api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L17-L21) [apps/web/src/modules/account/deletion-api.ts:27-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L27-L74)

On accept, the server creates an `AccountDeletionOperation` and deletes all `AuthSession` rows for the account, so the signed-in session ends.

Sources: [core/auth/deletion_routes.py:126-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L126) [core/auth/deletion_routes.py:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L128-L128) [core/auth/deletion_service.py:44-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L44-L46)

The deletion worker reads the operation by id, scans for pending operations, and writes a checkpoint after each stage. A failure writes the failure state back to the operation. Expired operations are purged.

Sources: [core/auth/deletion_worker.py:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L84-L84) [core/auth/deletion_worker.py:187-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L187-L195) [core/auth/deletion_worker.py:123-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L123-L125) [core/auth/deletion_worker.py:136-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L136-L152) [core/auth/deletion_worker.py:182-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L182-L184)

Auxiliary erasure reads the `Owner` and `GoogleIdentity` rows before they are removed. `finalize_account_erasure` then clears the owner's default workspace, deletes the Google identities and auth sessions, and deletes the `Owner`.

Sources: [core/auth/deletion_auxiliary.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L73-L73) [core/auth/deletion_auxiliary.py:74-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L74-L76) [core/auth/deletion_worker.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L37-L37) [core/auth/deletion_worker.py:40-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L40-L41) [core/auth/deletion_worker.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L49-L49)

```mermaid
sequenceDiagram
    participant UI as Account settings UI
    participant API as deletion_routes
    participant DB as Database
    participant W as deletion_worker
    UI->>API: accept deletion (password)
    API->>DB: create AccountDeletionOperation
    API->>DB: delete AuthSession rows
    W->>DB: scan pending operations
    W->>DB: checkpoint update (commit)
    W->>DB: finalize erasure, delete Owner
```

Sources: [core/auth/deletion_routes.py:126-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L128) [core/auth/deletion_worker.py:123-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L123-L125) [core/auth/deletion_worker.py:187-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L187-L195) [core/auth/deletion_worker.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L49-L49)

### Session lookup, logout, and password change

Each protected request locks and reads its `AuthSession`, then revalidates it. Requests update `last_seen_at` and the CSRF hash on the session row.

Sources: [core/auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263) [core/auth/public.py:141-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L141-L147) [core/auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132) [core/auth/routes.py:1180-1180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1180-L1180)

Logout deletes the `AuthSession` and then removes the session cookie. A password change deletes the existing sessions and creates a new `AuthSession`.

Sources: [core/auth/routes.py:1196-1196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1196-L1196) [core/auth/routes.py:991-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L991-L991) [core/auth/routes.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L677-L677) [core/auth/routes.py:680-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L680-L688)

Google linking reads any existing `GoogleIdentity` for the account. It then either creates the identity or updates its email. Unlinking deletes the identity.

Sources: [core/auth/routes.py:945-950](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L945-L950) [core/auth/routes.py:981-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L981-L985) [core/auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148)

### Goal create, edit, view, and delete

The goal form calls `createGoal` or `updateGoal`. On the server, `create_goal` inserts a `Goal`. Updates run through `update_goal`, which bumps the goal revision.

Sources: [apps/web/src/modules/goals/goal-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L287-L287) [apps/web/src/modules/goals/goal-form.tsx:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L277-L277) [modules/goals/public.py:564-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L564-L581) [modules/goals/tools.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L127-L127)

The goal detail page loads the goal with `getGoal`, reloads it after changes, and calls `deleteGoal` to remove it. Deleting a goal removes the `Goal` row.

Sources: [apps/web/src/modules/goals/goal-detail.tsx:328-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L328-L328) [apps/web/src/modules/goals/goal-detail.tsx:360-360](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L360-L360) [apps/web/src/modules/goals/goal-detail.tsx:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L289-L289) [modules/goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829)

Reads for the goal list, the single goal, and deadlines are served by `list_goals`, `get_goal`, and `list_deadlines_within`. The AI proposal review loads the goal before and after review.

Sources: [modules/goals/public.py:770-770](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L770-L770) [modules/goals/public.py:734-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L734-L736) [modules/goals/public.py:1240-1251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1240-L1251) [apps/web/src/modules/goals/proposal-review.tsx:358-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L358-L358) [apps/web/src/modules/goals/proposal-review.tsx:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L371-L371)

### Task create, edit, and delete

`create_task_in_uow` looks up the task, adds the new `Task`, and the list route reads tasks through `list_tasks`. Edits increment `task.revision`.

Sources: [modules/tasks/public.py:416-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L416-L421) [modules/tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443) [modules/tasks/public.py:760-760](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L760-L760) [modules/tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639)

Deleting a task first reads its `goal_id`. It then soft-deletes the task by assigning to the task attribute rather than removing the row.

Sources: [modules/tasks/public.py:788-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L788-L794) [modules/tasks/public.py:831-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L832)

The agent tools expose the same operations through `list_tasks`, `create_task`, `update_task`, and `delete_task`.

Sources: [modules/tasks/tools.py:45-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L45-L45) [modules/tasks/tools.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L82-L82) [modules/tasks/tools.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L94-L94) [modules/tasks/tools.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L125-L125)

### Goal-task reconciliation

When a task changes, `reconcile_task_milestone` runs for each linked goal. It accepts at most two locked goals. For each goal it recomputes the milestone completion from the linked task state. It then recalculates progress, unless the goal uses manual progress. If anything changed, it writes the milestones and progress and increments `goal.revision`. If the revision has reached its maximum, it raises `GoalConflict` with `revision_exhausted`.

Sources: [modules/goals/public.py:486-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L486-L537)


## Error Handling

Authentication guards in `_account_session` reject a request with HTTP 401 and the message "Authentication required" when the token is missing, the session row is absent or expired, the session has been idle longer than `session_idle_hours`, or the owner account is no longer active. A successful check does not grant data access; it only attaches the account identity for later scoped dependencies.
Sources: [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146)

`_lock_auth_session` takes a row lock with `nowait`. It returns 401 when the session is missing, belongs to a different owner, or has expired. If PostgreSQL reports lock contention (SQLSTATE `55P03`), `_raise_if_owner_lock_busy` converts the error to HTTP 409 with "Authentication state changed; retry the request", so the client can retry.
Sources: [core/auth/routes.py:475-493](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L475-L493)
Sources: [core/auth/routes.py:433-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L433-L441)

Sensitive owner operations require a recent password check. `_require_recent_reauthentication` returns HTTP 403 with "Reauthentication required" when the last successful check is missing, lies in the future, or is more than five minutes old.
Sources: [core/auth/routes.py:425-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L425-L430)

CSRF validation fails closed. `_csrf_signature` returns HTTP 503 with "CSRF protection is not configured" when the signing secret is empty, so no token can be issued or checked without a configured secret.
Sources: [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60)

Account erasure has its own guard. `authorize_account_erasure` raises `PermissionError` with "Account erasure scope is not authorized" when the deletion operation is not in `queued`, `running`, or `failed` state, when the owner is not `disabled`, or when the workspace owner check does not match the scope. Failed operations stay retryable. Deletion receipts are held in an HTTP-only cookie, and the status view maps a 404 to a "no receipt" message.
Sources: [core/auth/deletion_service.py:15-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L15-L39)
Sources: [core/auth/deletion_routes.py:84-133](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L133)

The task routes translate domain exceptions in `_call`:
- `TaskMissing` returns 404 with `task_not_found`.
- `TaskConflict` returns 409 with its `code` and, when available, `current_revision`.
- `ValueError` returns 422 with `invalid_task_request`.

Sources: [modules/tasks/routes.py:39-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L39-L60)

Writes that reference entities are checked before they are applied. `validate_entity_references_for_write` converts a `LookupError` from the entity owner into `ValueError` with "entity_ids must identify current canonical entities", which then becomes a 422. Missing, deleted, redirected, or unwritable references are rejected this way.
Sources: [modules/tasks/public.py:340-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L340-L365)

Task updates stop on several validation rules, all raised as `ValueError`:
- `due_date` and `due_at` are mutually exclusive.
- `title` cannot be cleared.
- `completed_at` is only valid when the status is `done`.

If the goal reconciliation step raises `GoalConflict`, the transaction is rolled back and the error is re-raised as `TaskConflict`. The patch itself is revision-fenced.
Sources: [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665)

Task deletion is also revision-fenced. It stops with `TaskMissing` when no live task matches, with a `stale_revision` `TaskConflict` when the expected revision differs, and with `revision_exhausted` at the maximum safe revision. A goal reconciliation conflict rolls back the transaction and surfaces as `TaskConflict`.
Sources: [modules/tasks/public.py:776-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L776-L853)

Task creation for accepted plans stops on two conditions. An invalid materialization idempotency scope (wrong goal, empty or overlong key, or position outside 0–99) raises `ValueError`. A server-generated task ID that is already occupied raises `TaskConflict` with `task_id_conflict`. Task listing rejects an unknown timezone with "timezone must be a valid IANA timezone".
Sources: [modules/tasks/public.py:390-445](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L390-L445)
Sources: [modules/tasks/public.py:736-773](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L736-L773)

Goal updates use the same revision pattern. A stale `expected_revision` raises `GoalConflict` with `stale_revision`, and a goal at the maximum safe revision raises `revision_exhausted`. Clearing `title` or `status` raises `ValueError`. A goal may hold at most 100 combined milestone, task, and entity references, and exceeding that limit raises `ValueError`. Goal reads raise `GoalMissing` when no goal matches the owner's workspace.
Sources: [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726)
Sources: [modules/goals/public.py:729-748](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L729-L748)

Goal deletion stops on a stale or exhausted revision with `GoalConflict`. Task-owner conflicts during detach are re-raised as `GoalConflict`, and the goal is not deleted.
Sources: [modules/goals/public.py:794-836](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L794-L836)

In the web app, a stale-revision conflict while accepting a plan shows the `proposal.conflict` message and a button that reloads the current goal. The reloaded goal states that the proposal must be refreshed before it can be accepted. Other accept failures use `ownerFailureKey` to choose between a missing-owner message and a generic accept-failure message.
Sources: [apps/web/src/modules/goals/proposal-review.tsx:99-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L99-L144)

When goal detail fails to load in the proposal review, the page shows an alert with an owner-missing or read-failed message and a retry button, which is disabled while a fetch is in progress. Refreshing the current goal from the goal form or the proposal review follows the same pattern: the previous view is cleared, the refresh error is shown on failure, and the loading state is reset in `finally`.
Sources: [apps/web/src/modules/goals/proposal-review.tsx:282-301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L282-L301)
Sources: [apps/web/src/modules/goals/proposal-review.tsx:366-377](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L366-L377)
Sources: [apps/web/src/modules/goals/goal-form.tsx:375-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L375-L387)

The task form uses the same refresh approach. A failed reload shows a task-owner-missing or task-read-failed message, chosen by `ownerFailureKey`.
Sources: [apps/web/src/modules/tasks/task-form.tsx:269-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L269-L281)

On the account deletion status page, a 404 shows the "no receipt" message, and any other query error shows the "status unavailable" message. A retry button appears until the status reaches `succeeded`, and the button is disabled while the query is fetching.
Sources: [apps/web/src/modules/account/deletion-status.tsx:66-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L66-L85)

## State Changes

Goal progress is calculated, not set by hand. `_calculate_progress` returns `0.0` when a goal has no milestones. Otherwise it counts milestones whose `completed` value is `True`, divides by the total, multiplies by 100, and rounds to one decimal place. Task links are part of the milestone state that feeds this calculation.

Sources: [modules/goals/public.py:296-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L296-L302)

Goal writes start with a row lock. `_lock_goal` selects the goal by `id` and `workspace_id` with `FOR UPDATE` and `populate_existing`, and uses it as the first domain lock. If no row matches, it raises `GoalMissing`, so the flow stops before any goal state changes.

Sources: [modules/goals/public.py:383-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L383-L402)

Task create and update run goal reconciliation, so a task change can also change the goal it belongs to. The tasks facade validates entity and goal references before writing. Deletion is a soft delete guarded by revision fencing, which rejects stale writes. Due-task sweeps read through `list_due_within`, which the automations sweep uses.

Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125)

Goal REST routes map domain exceptions to HTTP error responses through a shared helper. Accepting a plan is an idempotent state change: repeating an accepted plan request does not apply it again.

Sources: [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185)

Account erasure is staged and gated by state. `authorize_account_erasure` checks the durable operation scope and the disabled owner state before any cleanup write runs. Only after that check passes can cleanup change data.

Sources: [core/auth/deletion_service.py:15-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L15-L39)

Deletion progress is read from receipts. `receipt_operation` looks up deletion receipts that have not expired, and `deletion_status` reports progress without raw identifiers, so progress can be observed without exposing internal IDs.

Sources: [core/auth/deletion_service.py:42-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L42-L49)

Sources: [core/auth/deletion_service.py:52-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L52-L56)

Session state gates every protected write. The auth dependencies return an `AuthSession` when the session token and CSRF/origin checks pass. Otherwise they raise `HTTPException` with 401 or 403, and the request never reaches a state-changing step.

Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218)


Sources: [core/auth/deletion_service.py:1-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L1-L56)
