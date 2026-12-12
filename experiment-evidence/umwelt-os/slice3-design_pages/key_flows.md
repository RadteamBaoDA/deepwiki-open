# Key Flows

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [core/auth/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py)
- [core/auth/deletion_routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py)
- [modules/goals/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py)
- [modules/goals/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py)
- [modules/tasks/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py)
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
- [core/auth/deletion_cleanup.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py)
- [apps/web/src/modules/goals/proposal-review.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx)
- [apps/web/src/modules/account/account-deletion.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx)
- [apps/web/src/modules/account/deletion-api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts)
- [apps/web/src/modules/account/deletion-status.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx)
- [apps/web/src/modules/tasks/task-form.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx)
</details>

## Purpose and Scope

This page collects the principal end-to-end behaviors of the system. It covers goal and task create, view, update, and delete; review and acceptance of AI-proposed goal plans; authentication and session handling; account deletion preview and resumable erasure; and paginated export snapshots with digest validation [modules/goals/routes.py:1-185] [apps/web/src/modules/account/account-deletion.tsx:1-196] [core/auth/routes.py:1-1277].

Sources: [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185) [apps/web/src/modules/account/account-deletion.tsx:1-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L1-L196) [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277)

Read the page in the order of its sections. Entry Points shows where each flow starts: a UI action in a web module, an HTTP endpoint under `/api/v1`, or a background job that advances account erasure. The endpoint list there is partial, so not every route is shown [core/auth/deletion_routes.py:1-156] [core/auth/deletion_worker.py:1-202].

Sources: [core/auth/deletion_routes.py:1-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L1-L156) [core/auth/deletion_worker.py:1-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L1-L202)

Main Flows lists the steps each flow runs and what it changes. Error Handling describes the guards that stop a flow and how they surface as status codes or messages. State Changes covers state transitions and calculations, including goal progress, which is derived from milestone completion rather than stored as a manual value [modules/goals/public.py:1-1262]. For the system's structure, see [Architecture](architecture).

Sources: [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262)

## Entry Points

Flows start in three ways: a UI action in a web module, an HTTP endpoint under `/api/v1`, or a background job that advances account erasure. The endpoint list below is partial, because the provided contract table has more rows than are shown.

Authentication flows begin at these endpoints: `login` (`POST /api/v1/auth/login`), `csrf` (`GET /api/v1/auth/csrf`), `auth_session` (`GET /api/v1/auth/session`), and `logout` (`POST /api/v1/auth/logout`). Owner bootstrap starts at `create_owner` (`POST /api/v1/auth/setup`), and `setup_status` (`GET /api/v1/auth/setup-status`) lets clients check whether setup is still pending.

Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187)

Session management starts at `list_sessions` (`GET /api/v1/auth/sessions`), `revoke_session` (`DELETE /api/v1/auth/sessions/{session_id}`), and `revoke_other_sessions` (`POST /api/v1/auth/sessions/revoke-others`). Password and reauthentication flows start at `change_password` (`POST /api/v1/auth/password`) and `reauthenticate` (`POST /api/v1/auth/reauthenticate`). Google account linking starts at `google_start`, `google_callback`, `google_status`, and `google_unlink`.

Sources: [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651) [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)

Goal flows start at `list_goals`, `create_goal`, `get_goal`, `update_goal` (`PATCH`), `delete_goal` (`DELETE`), and `accept_plan` (`POST /api/v1/goals/{goal_id}/accept-plan`). Task flows start at `list_tasks`, `create_task`, `get_task`, `update_task` (`PATCH`), and `delete_task` (`DELETE`).

Sources: [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63) [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87) [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107) [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123) [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145) [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167) [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64) [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119) [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139) [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155) [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177)

Account deletion has three endpoints. `preview_account_deletion` (`GET /api/v1/auth/account/deletion-preview`) starts the preview. `accept_account_deletion` (`POST /api/v1/auth/account/deletion`) accepts the deletion. `account_deletion_status` (`GET /api/v1/auth/account/deletion-status`) returns progress.

Sources: [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85) [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)

UI actions start flows in the web modules. In goal plan review, `AcceptPlanButton` opens `ConfirmAcceptDialog`, and the owner confirms acceptance there. On the goal detail screen, the confirm handler calls `vm.remove.mutate` to delete a goal. Task create and edit submit through `useTaskSaveMutation`, which calls `createTask` or `updateTask` and passes the expected revision.

Sources: [apps/web/src/modules/goals/proposal-review.tsx:312-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L312-L319) [apps/web/src/modules/goals/proposal-review.tsx:160-222](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L160-L222) [apps/web/src/modules/goals/goal-detail.tsx:572-572](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L572-L572) [apps/web/src/modules/tasks/task-form.tsx:184-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L184-L226) [apps/web/src/modules/tasks/api.ts:59-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L59-L59) [apps/web/src/modules/tasks/api.ts:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L71-L71)

The account deletion UI starts in `AccountDeletionSection`, which uses `useAccountDeletionController` to load the blocker preview and submit the deletion. The status page starts in `useAccountDeletionStatusController`, which polls `readAccountDeletionStatus` on `/api/v1/auth/account/deletion-status`.

Sources: [apps/web/src/modules/account/account-deletion.tsx:138-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L138-L196) [apps/web/src/modules/account/account-deletion.tsx:61-135](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L61-L135) [apps/web/src/modules/account/deletion-status.tsx:88-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L88-L115) [apps/web/src/modules/account/deletion-api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L17-L21) [apps/web/src/modules/account/deletion-api.ts:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L27-L27)

Background jobs drive resumable erasure. `recover_account_deletions` runs at sweep time and runs up to four pending operations through `process_account_deletion`, which advances one stage under a session advisory lock. Each stage is run by `erase_account_data`, which receives the current `phase` and `cursor`.

Sources: [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202) [core/auth/deletion_worker.py:60-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L60-L73) [core/auth/deletion_cleanup.py:181-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L181-L240)

## Main Flows

Goal creation starts in the web goal form, which calls `createGoal` on submit. The goal module then inserts a new `Goal` row with `session.add`, and the agent tool path for goals reaches the same behavior through `public.create_goal`.

Sources: [apps/web/src/modules/goals/goal-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L287-L287) [modules/goals/public.py:564-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L564-L581) [modules/goals/tools.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L115-L115)

Goal editing and viewing run from the goal detail screen. The screen loads the goal with `getGoal` and reloads it after changes, updates it with `updateGoal`, and deletes it with `deleteGoal`. On the service side, `delete_goal` removes the `Goal` row with `session.delete`, and `get_goal` reads the goal by id. Goal edits from the form go through `updateGoal` in the same way.

Sources: [apps/web/src/modules/goals/goal-detail.tsx:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L289-L289) [apps/web/src/modules/goals/goal-detail.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L307-L307) [apps/web/src/modules/goals/goal-detail.tsx:328-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L328-L328) [apps/web/src/modules/goals/goal-detail.tsx:360-360](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L360-L360) [modules/goals/public.py:734-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L734-L736) [modules/goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829) [apps/web/src/modules/goals/goal-form.tsx:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L277-L277)

Task management runs through the protected REST routes under `/api/v1/tasks`. Each route validates input, applies workspace dependencies, and delegates to the tasks public service. Listing reads tasks with `session.scalars`. Creation first checks the lookup and then adds a `Task`. Updates increment `task.revision`. Deletion reads the task's `goal_id` and then soft-deletes the task by assigning to its attribute rather than removing the row.

Sources: [modules/tasks/routes.py:1-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L1-L195) [modules/tasks/public.py:760-760](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L760-L760) [modules/tasks/public.py:416-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L416-L421) [modules/tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443) [modules/tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639) [modules/tasks/public.py:788-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L788-L794) [modules/tasks/public.py:831-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L832)

When a task changes, `reconcile_task_milestone` updates each affected goal that is already locked. It is bounded to two goals. For each goal, it sets milestone `completed` values from the linked task state and recalculates `progress` unless the goal uses manual progress. If anything changed, it increments `goal.revision`. If the revision has reached the maximum safe limit, it raises `GoalConflict` with reason `revision_exhausted` instead.

Sources: [modules/goals/public.py:486-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L486-L537)

Account deletion follows a preview-then-accept path. The client `acceptAccountDeletion` submits a password-confirmed request, and if the submit response is ambiguous or fails, it reads the deletion status from the receipt. The accept route creates an `AccountDeletionOperation` and deletes all of the account's `AuthSession` rows. The deletion worker then scans for pending operations, reads each one by id, and saves checkpoints as it progresses. If a step fails, it records the failure. Erasure removes the sessions and Google identities, clears the owner's default workspace, and deletes the owner. Expired operations are purged later.

```mermaid
sequenceDiagram
    participant U as Signed-in user
    participant R as deletion_routes
    participant W as deletion_worker
    participant DB as Database
    U->>R: Accept deletion (password confirmed)
    R->>DB: Create AccountDeletionOperation
    R->>DB: Delete AuthSession rows
    W->>DB: Scan pending operations
    W->>DB: Read operation by id
    W->>DB: Commit checkpoint
    W->>DB: Delete sessions, Google identities
    W->>DB: Clear default workspace, delete Owner
    W->>DB: Record failure or purge expired operation
```

Sources: [core/auth/deletion_routes.py:126-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L128) [core/auth/deletion_worker.py:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L84-L84) [core/auth/deletion_worker.py:123-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L123-L125) [core/auth/deletion_worker.py:136-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L136-L152) [core/auth/deletion_worker.py:40-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L40-L49) [core/auth/deletion_worker.py:182-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L182-L195) [core/auth/deletion_service.py:44-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L44-L46) [apps/web/src/modules/account/deletion-api.ts:27-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L27-L74)

Session handling reads the session row under a lock and revalidates it on use. Each use updates `last_seen_at`, and logout deletes the session. Recording the CSRF hash also updates the session row. Changing the password deletes the existing sessions and creates a new one.

Sources: [core/auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263) [core/auth/public.py:141-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L141-L147) [core/auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132) [core/auth/routes.py:1160-1160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1160-L1160) [core/auth/routes.py:1180-1180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1180-L1180) [core/auth/routes.py:1196-1196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1196-L1196) [core/auth/routes.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L677-L677) [core/auth/routes.py:680-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L680-L688)

Google account linking has two branches. The login branch reads the `GoogleIdentity` by Google subject and signs in the matching owner. The link branch performs the same lookup for the signed-in owner. When no identity exists, the flow creates one and can update its stored email. Unlinking deletes the identity row.

Sources: [core/auth/routes.py:899-904](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L899-L904) [core/auth/routes.py:945-950](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L945-L950) [core/auth/routes.py:981-983](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L981-L983) [core/auth/routes.py:985-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L985-L985) [core/auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148)

Export snapshots are built page by page.

## Error Handling

Guards stop a flow by raising an exception that a route or worker turns into a status code, a message, or a durable failure record. Task routes map domain exceptions to HTTP responses in `_call`. A missing task returns 404 with `task_not_found`, a `TaskConflict` returns 409 with the `current_revision` in `details`, and a `ValueError` returns 422 with `invalid_task_request`.

Sources: [modules/tasks/routes.py:39-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L39-L60)

Goal writes are revision-fenced. `update_goal` and `delete_goal` raise `GoalConflict` with `stale_revision` when the caller's `expected_revision` does not match the stored revision. They also raise `revision_exhausted` once the revision reaches `MAX_REVISION`. `update_goal` rejects attempts to clear `title` or `status` with a `ValueError`, and it rejects goals that would hold more than 100 milestone, task, and entity references. In `delete_goal`, a `TaskConflict` from detaching linked tasks is re-raised as a `GoalConflict`, so the goal is not deleted. `get_goal` raises `GoalMissing` when no goal matches both the ID and the caller's workspace.

Sources: [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726) [modules/goals/public.py:794-836](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L794-L836) [modules/goals/public.py:729-748](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L729-L748)

Authentication guards run before sensitive account actions. `_require_recent_reauthentication` returns 403 with "Reauthentication required" unless the owner's password check happened within the last five minutes. `_lock_auth_session` takes a non-waiting row lock on the session. If the session is missing, belongs to another owner, or has expired, it returns 401 with "Authentication required". If PostgreSQL reports lock contention (SQLSTATE `55P03`), `_raise_if_owner_lock_busy` returns 409 with "Authentication state changed; retry the request".

Sources: [core/auth/routes.py:425-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L425-L430) [core/auth/routes.py:475-493](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L475-L493) [core/auth/routes.py:433-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L433-L441)

| Guard | Response | Source |
|---|---|---|
| Task not found | 404 `task_not_found` | modules/tasks/routes.py:39-60 |
| Task revision conflict | 409, `current_revision` in details | modules/tasks/routes.py:39-60 |
| Invalid task request | 422 `invalid_task_request` | modules/tasks/routes.py:39-60 |
| Stale or exhausted goal revision | `GoalConflict` | modules/goals/public.py:637-726, 794-836 |
| Reauthentication stale | 403 "Reauthentication required" | core/auth/routes.py:425-430 |
| Session invalid or expired | 401 "Authentication required" | core/auth/routes.py:475-493 |
| Session lock busy | 409 "retry the request" | core/auth/routes.py:433-441 |

Sources: [modules/tasks/routes.py:39-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L39-L60) [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726) [modules/goals/public.py:794-836](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L794-L836) [core/auth/routes.py:425-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L425-L430) [core/auth/routes.py:475-493](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L475-L493) [core/auth/routes.py:433-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L433-L441)

The web app shows conflicts and read failures in place. In the goal proposal review, `AcceptError` shows a conflict message and a refresh control when acceptance hits a revision conflict. `refreshCurrentGoal` then reloads the goal and displays its current revision, milestones, and links, with the note that the proposal must be refreshed. Failed reads and missing owners are translated through `ownerFailureKey`. The task form uses the same refresh pattern through `refreshCurrentTask`.

Sources: [apps/web/src/modules/goals/proposal-review.tsx:99-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L99-L144) [apps/web/src/modules/goals/proposal-review.tsx:282-301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L282-L301) [apps/web/src/modules/goals/proposal-review.tsx:366-377](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L366-L377) [apps/web/src/modules/tasks/task-form.tsx:269-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L269-L281)

The deletion status panel handles a missing receipt separately. A 404 from the status query shows `noReceipt`, and other query errors show `status.unavailable`. A retry button stays visible until the status is `succeeded`.

Sources: [apps/web/src/modules/account/deletion-status.tsx:66-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L66-L85)

The deletion worker stops without changing state in several cases. If the advisory lock is not acquired, or the operation is missing or already `succeeded`, `process_account_deletion` returns `False`. A broken invariant on `account_id` or `workspace_id` raises a `RuntimeError`. If the lock connection's backend PID changes during cleanup, or the checkpoint changed, the worker raises a `RuntimeError` instead of advancing the operation.

Sources: [core/auth/deletion_worker.py:60-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L60-L163)

Any other failure during a stage is recorded on the operation. The worker sets `status` to `failed` and stores a `safe_code` such as `data_cleanup_failed` or `remote_cleanup_failed`. Unrecognized failures are stored as `cleanup_retry_required`. The next attempt is scheduled one minute later. Cleanup stages enforce their own checkpoint rules. `_erase_database_stage` raises `ValueError` for an invalid table checkpoint and wraps any table-level exception in `AccountErasureStageError("data_cleanup_failed")`.

Sources: [core/auth/deletion_worker.py:60-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L60-L163) [core/auth/deletion_cleanup.py:115-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L115-L151)

## State Changes

Goal progress is derived, not stored as a manual value. `_calculate_progress` returns 0.0 when a goal has no milestones. Otherwise it counts milestones whose `completed` flag is `True`, divides by the total, multiplies by 100, and rounds to one decimal place. Task links are mentioned in the docstring, but the calculation itself only reads milestone state.

Sources: [modules/goals/public.py:296-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L296-L302)

Goal mutations start by locking the row. `_lock_goal` selects the `Goal` matching both the goal id and the caller's `workspace_id` with `with_for_update()`, and it refreshes the loaded object with `populate_existing`. It is described as the first domain lock, so later changes in the same flow run after this lock is held. If no row matches, it raises `GoalMissing` and the flow stops before any change is made.

Sources: [modules/goals/public.py:383-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L383-L402)

The REST layer exposes the goal state changes through `list_goals`, `create_goal`, `get_goal`, `update_goal`, `delete_goal`, and `accept_plan`. Domain exceptions are converted to HTTP error responses by the shared `_call` helper, so a rejected transition leaves the goal's state unchanged.

Sources: [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185)

Account erasure is the most involved state change. `finalize_account_erasure` runs only after all required cleanup has finished. The caller owns the per-operation advisory lock and the transaction. The function first checks that `account_id` and `workspace_id` on the operation are not `None`, and raises a `RuntimeError` if either is missing. It then authorizes the erasure scope and clears `owner.default_workspace_id` before the workspace is erased. After that it deletes the owner's `AuthSession` and `GoogleIdentity` rows.

Sources: [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57)

The owner record's end state depends on the account. For account `1`, the bootstrap account, the owner is kept as a disabled tombstone: `password_hash` is set to an empty string, `email`, `email_verified_at`, and `email_verification_source` are cleared, and `created_at` is reset to 1970-01-01 UTC. For every other account, the `Owner` row is deleted.

Sources: [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57)

When erasure completes, the operation record is set to its final values:

| Field | Value after completion |
|---|---|
| `account_id` | `None` |
| `workspace_id` | `None` |
| `cursor` | `{}` (all personal scope and cursor fields dropped) |
| `status` | `"succeeded"` |
| `phase` | `"complete"` |
| `error_code` | `None` |
| `completed_at` | current UTC time |
| `expires_at` | `completed_at` + 7 days |

Sources: [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57)
