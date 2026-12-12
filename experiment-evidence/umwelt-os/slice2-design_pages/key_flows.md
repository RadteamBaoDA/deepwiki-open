# Key Flows

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [core/auth/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py)
- [core/auth/dependencies.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py)
- [core/auth/deletion_routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py)
- [core/auth/deletion_service.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py)
- [core/auth/deletion_cleanup.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py)
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
- [modules/goals/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py)
- [modules/tasks/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py)
- [modules/goals/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py)
- [modules/tasks/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py)
- [modules/goals/tools.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py)
- [apps/web/src/modules/goals/proposal-review.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx)
- [apps/web/src/modules/tasks/task-form.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx)
- [apps/web/src/modules/account/account-deletion.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx)
- [apps/web/src/modules/account/deletion-api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts)
- [apps/web/src/modules/account/deletion-status.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx)
</details>

## Purpose and Scope

This page describes the main flows in the repository, which covers a web app and backend modules for owner-scoped goal and task management. The flows cover account lifecycle, authentication, goal and task management, and the lifecycle of account deletion. Each flow is described by where it starts, the steps it runs, the guards and messages that stop it, and the state changes it produces.

Sources: [apps/web/src/modules/account/account-deletion.tsx:1-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L1-L196) [core/auth/deletion_routes.py:1-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L1-L156) [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185)

Flows start from three kinds of entry: HTTP endpoints under `/api/v1`, UI actions in the web app, and background jobs. The Entry Points section maps each route to its handler. Actors include the User, an External client, and a Timer. External task messaging events are `task.created`, `task.updated`, and `task.deleted`.

Sources: [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277) [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185)

To read this page, start with Entry Points to find where a flow begins. Then follow Main Flows for the steps and the data each step changes. Error Handling lists the guards and messages that stop a flow, and State Changes covers state transitions and calculations. The page does not state the repository's overall purpose explicitly, so this page limits itself to the flows it documents.

Sources: [core/auth/deletion_worker.py:1-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L1-L202) [core/auth/deletion_service.py:1-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L1-L56)

## Entry Points

Flows start from three kinds of entry: HTTP endpoints under `/api/v1`, UI actions in the web app, and background jobs. The HTTP entry points below map each route to its handler.

| Entry | Method and path | Handler | Flow |
|---|---|---|---|
| Auth | POST `/api/v1/auth/login` | `login` | Password login |
| Auth | GET `/api/v1/auth/session` | `auth_session` | Session state check |
| Auth | GET `/api/v1/auth/csrf` | `csrf` | CSRF token issue |
| Auth | POST `/api/v1/auth/logout` | `logout` | Sign-out |
| Auth | POST `/api/v1/auth/setup` | `create_owner` | Owner bootstrap |
| Auth | POST `/api/v1/auth/password` | `change_password` | Password change |
| Auth | POST `/api/v1/auth/google/start` | `google_start` | Google OAuth start |
| Auth | GET `/api/v1/auth/google/callback` | `google_callback` | Google OAuth return |
| Auth | POST `/api/v1/auth/google/unlink` | `google_unlink` | Google unlink |
| Auth | DELETE `/api/v1/auth/sessions/{session_id}` | `revoke_session` | Session revoke |
| Deletion | GET `/api/v1/auth/account/deletion-preview` | `preview_account_deletion` | Deletion preview |
| Deletion | POST `/api/v1/auth/account/deletion` | `accept_account_deletion` | Deletion accept |
| Deletion | GET `/api/v1/auth/account/deletion-status` | `account_deletion_status` | Deletion status |
| Goals | GET `/api/v1/goals` | `list_goals` | Goal list |
| Goals | POST `/api/v1/goals` | `create_goal` | Goal create |
| Goals | GET `/api/v1/goals/{goal_id}` | `get_goal` | Goal view |
| Goals | PATCH `/api/v1/goals/{goal_id}` | `update_goal` | Goal edit |
| Goals | DELETE `/api/v1/goals/{goal_id}` | `delete_goal` | Goal delete |
| Goals | POST `/api/v1/goals/{goal_id}/accept-plan` | `accept_plan` | AI plan acceptance |
| Tasks | GET `/api/v1/tasks` | `list_tasks` | Task list |
| Tasks | POST `/api/v1/tasks` | `create_task` | Task create |
| Tasks | GET `/api/v1/tasks/{task_id}` | `get_task` | Task detail |
| Tasks | PATCH `/api/v1/tasks/{task_id}` | `update_task` | Task edit |
| Tasks | DELETE `/api/v1/tasks/{task_id}` | `delete_task` | Task delete |

Sources: [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651) [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85) [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63) [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87) [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107) [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123) [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145) [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167) [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64) [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119) [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139) [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155) [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177)

The UI starts flows in the web app. The account deletion section runs a blocker preview query and submits the deletion through `acceptAccountDeletion`. The status page polls `readAccountDeletionStatus`. Goal deletion starts from the confirm handler in the goal detail view. Plan acceptance starts from `AcceptPlanButton` and then opens `ConfirmAcceptDialog`. Task create and edit both start from `useTaskSaveMutation`,

## Main Flows

The flows below show the steps each path runs and the data it changes. Each step is tied to the code location where the effect is recorded.

### Account Deletion Request and Recovery

Accepting a deletion creates an `AccountDeletionOperation` record and deletes every `AuthSession` for the account. Both effects happen in the accept handler in `core/auth/deletion_routes.py`.

Sources: [core/auth/deletion_routes.py:126-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L128)

The client side submits a password-confirmed deletion request through `acceptAccountDeletion` and reads status with `readAccountDeletionStatus`. If the submit response is ambiguous or fails, the client falls back to the status receipt.

Sources: [apps/web/src/modules/account/deletion-api.ts:27-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L27-L74)

The receipt lookup `read_deletion_operation_by_receipt` reads the operation by its receipt. `read_by_id` in the deletion worker loads the same record by its id.

Sources: [core/auth/deletion_service.py:44-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L44-L46), [core/auth/deletion_worker.py:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L84-L84)

The worker scans pending operations, saves checkpoints as it progresses, and writes failure state when a step fails. Expired operations are purged.

Sources: [core/auth/deletion_worker.py:123-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L123-L125), [core/auth/deletion_worker.py:136-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L136-L152), [core/auth/deletion_worker.py:182-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L182-L195)

Final erasure in `finalize_account_erasure` deletes the account's `AuthSession` and `GoogleIdentity` rows, clears the owner's default workspace, and deletes the `Owner`. Auxiliary data is read in `erase_auxiliary_data`.

Sources: [core/auth/deletion_worker.py:37-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L37-L49), [core/auth/deletion_auxiliary.py:73-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L73-L76)

Recovery reads the `Owner` record and then updates it and flushes the change.

Sources: [core/auth/recovery.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L34-L34), [core/auth/recovery.py:77-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L77-L81)

```mermaid
graph TD
  A[accept: create AccountDeletionOperation] --> B[delete AuthSession rows]
  B --> C[worker: pending scan and checkpoint update]
  C -->|failure| D[failure update]
  C -->|success| E[finalize_account_erasure]
  E --> F[delete GoogleIdentity and Owner]
  C -->|expired| G[expired purge]
```

Sources: [core/auth/deletion_routes.py:126-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L128), [core/auth/deletion_worker.py:37-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L37-L49), [core/auth/deletion_worker.py:123-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L123-L152), [core/auth/deletion_worker.py:182-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L182-L195)

### Password and Google OAuth Login with Session and CSRF Handling

Login resolves the Google identity in either the login branch or the link branch. Each branch reads `GoogleIdentity` by its own query.

Sources: [core/auth/routes.py:899-904](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L899-L904), [core/auth/routes.py:945-950](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L945-L950)

Linking a Google account creates a `GoogleIdentity` and updates its stored email when the email changes.

Sources: [core/auth/routes.py:981-983](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L981-L983), [core/auth/routes.py:985-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L985-L985)

When a session is created, the `AuthSession` is added to the database. Admission locks the owner, and the session lookup is run under a lock. The active account is then read, and the session is revalidated on reads.

Sources: [core/auth/routes.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L414-L414), [core/auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256), [core/auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263), [core/auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73), [core/auth/public.py:141-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L141-L147)

Each request reads the session row and updates `last_seen_at`. CSRF validation reads the stored `csrf_hash` and updates it when the session row changes.

Sources: [core/auth/routes.py:1160-1160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1160-L1160), [core/auth/routes.py:1180-1180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1180-L1180), [core/auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132)

Changing the password deletes the existing `AuthSession` rows and creates a new one. Logout deletes the `AuthSession` and removes the session cookie.

Sources: [core/auth/routes.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L677-L677), [core/auth/routes.py:680-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L680-L688), [core/auth/routes.py:1196-1196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1196-L1196), [core/auth/routes.py:991-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L991-L991)

### Google Account Link and Unlink

Linking writes a `GoogleIdentity` as described in the login section. Unlinking deletes the identity row.

Sources: [core/auth/routes.

## Error Handling

Authentication guards run first on protected requests. `_account_session` returns 401 with "Authentication required" when the token is missing, the session row is absent or expired, the session has been idle longer than the configured `session_idle_hours`, or no active account resolves for the session owner. It does not grant data access; scoped dependencies still apply afterward.
Sources: [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146)

`_lock_auth_session` also returns 401 when the locked session belongs to a different owner or has expired. If the non-waiting row lock fails because another request holds it, `_raise_if_owner_lock_busy` handles the database error before the request continues.
Sources: [core/auth/routes.py:475-493](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L475-L493)

`_require_recent_reauthentication` returns 403 with "Reauthentication required" when the last successful owner password check is missing, in the future, or more than five minutes old. `_csrf_signature` returns 503 with "CSRF protection is not configured" when the signing secret is empty, so CSRF checks fail closed.
Sources: [core/auth/routes.py:425-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L425-L430); [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60)

The task routes translate domain exceptions to HTTP responses in `_call`. `TaskMissing` becomes 404 `task_not_found`. `TaskConflict` becomes 409 with its code and, when available, `current_revision`. A `ValueError` becomes 422 `invalid_task_request`.

| Condition | Result |
|---|---|
| Task not found in scope | 404 `task_not_found` |
| Revision or conflict error | 409 with code and `current_revision` |
| Invalid input | 422 `invalid_task_request` |

Sources: [modules/tasks/routes.py:39-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L39-L60)

Task writes stop on several validation and revision guards. `update_task` rejects a stale `expected_revision` and a task at `MAX_REVISION`. It also rejects simultaneous `due_date` and `due_at`, clearing `title`, and `completed_at` on a task that is not `done`. A `GoalConflict` raised during milestone reconciliation rolls back the session and is re-raised as `TaskConflict`.
Sources: [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665)

`delete_task` stops with `TaskMissing` for a missing or already deleted task, `stale_revision` when the revision does not match, and `revision_exhausted` at the revision limit. Like `update_task`, it rolls back and re-raises a goal reconciliation conflict as `TaskConflict`.
Sources: [modules/tasks/public.py:776-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L776-L853)

Entity references are checked by `validate_entity_references_for_write`. A `LookupError` from the entities owner becomes `ValueError("entity_ids must identify current canonical entities")`, which the task routes return as 422.
Sources: [modules/tasks/public.py:340-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L340-L365)

`create_task_in_uow` stops with `ValueError` when the idempotency scope does not match the goal, the key is empty or longer than 128 characters, or the position is outside 0–99. It raises `TaskConflict` with `task_id_conflict` when the server-generated accepted task ID already exists.
Sources: [modules/tasks/public.py:390-445](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L390-L445)

`list_tasks` rejects an invalid IANA timezone with `ValueError`. This happens before any task rows are read.
Sources: [modules/tasks/public.py:736-773](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L736-L773)

Goal operations use the same revision pattern. `update_goal` raises `GoalConflict` for `stale_revision` and `revision_exhausted`. It rejects clearing `title` or `status`, and it rejects a goal with more than 100 combined milestone, task, and entity references. `delete_goal` raises `stale_revision` or `revision_exhausted`, and it converts a task-side `TaskConflict` into `GoalConflict`. `get_goal` raises `GoalMissing` when the goal is not in the caller's workspace.
Sources: [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726); [modules/goals/public.py:794-836](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L794-L836); [modules/goals/public.py:729-748](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L729-L748)

Account erasure is fenced by `authorize_account_erasure`. It raises `PermissionError` when the erasure operation is not in `queued`, `running`, or `failed` state, when the owner is not `disabled`, or when the workspace owner check fails. Failed operations remain retryable. In the database stage, an invalid checkpoint raises `ValueError`, and any cleanup exception becomes `AccountErasureStageError("data_cleanup_failed")`.
Sources: [core/auth/deletion_service.py:15-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L15-L39); [core/auth/deletion_cleanup.py:115-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L115-L151)

On the client, `AccountDeletionStatusDetails` shows a "no receipt" message for a 404 from the status query and a generic unavailable message for other errors. The retry control appears until the deletion status is `succeeded`.
Sources: [apps/web/src/modules/account/deletion-status.tsx:66-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L66-L85)

In goal proposal review, `AcceptError` shows a conflict message when acceptance hits a conflict. It offers a refresh action that loads the current goal and tells the user the proposal must be refreshed before retrying. Other failures map to owner-specific messages. `GoalReadStatus` shows a retry action when the goal read fails.
Sources: [apps/web/src/modules/goals/proposal-review.tsx:99-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L99-L144); [apps/web/src/modules/goals/proposal-review.tsx:282-301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L282-L301); [apps/web/src/modules/goals/proposal-review.tsx:366-377](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L366-L377)

The task form follows the same pattern. `refreshCurrentTask` reloads the task and shows an owner-specific or generic read-failure message if the reload fails.
Sources: [apps/web/src/modules/tasks/task-form.tsx:269-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L269-L281)

## State Changes

Goal progress is calculated from milestone completion. An empty milestone list gives `0.0`. Otherwise, the completed milestones (those with `completed` set to `True`) are divided by the total count, multiplied by 100, and rounded to one decimal place. Task links are part of the milestone state that feeds this calculation.

Sources: [modules/goals/public.py:296-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L296-L302)

Goal updates take a workspace-scoped row lock with `_lock_goal` before other domain work. The lock query filters on the goal ID and the scope's workspace ID, uses `FOR UPDATE`, and raises `GoalMissing` if no row matches. This lock is the first domain lock in the goal flow, so a goal outside the caller's workspace is never locked or changed.

Sources: [modules/goals/public.py:383-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L383-L402)

Task writes are revision-fenced. Task soft delete and updates check the task revision, and create and update also reconcile the linked goal. The facade's export paths validate fences before returning pages, so stale state is not exported as current.

Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125)

Account deletion has a durable operation record. `finalize_account_erasure` only runs after `authorize_account_erasure` confirms the operation scope and that the owner is disabled. The operation then moves through these changes:

- `default_workspace_id` on the owner is cleared before workspace deletion.
- All `AuthSession` rows and `GoogleIdentity` rows for the owner are deleted.
- The operation's `account_id` and `workspace_id` are set to `None`, and `cursor` is reset to `{}`, which removes personal scope and cursor data.
- `status` becomes `"succeeded"`, `phase` becomes `"complete"`, and `error_code` is cleared.
- `completed_at` is set to the current UTC time, and `expires_at` is set to `completed_at` plus 7 days.

Sources: [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57)

The final owner state depends on whether the owner is the bootstrap account (ID `1`):

| Owner case | Identity fields | Owner row |
|---|---|---|
| Bootstrap account (`account_id == 1`) | `password_hash` set to `""`; `email`, `email_verified_at`, and `email_verification_source` set to `None`; `created_at` set to 1970-01-01 UTC | Retained as a disabled tombstone |
| Any other account | Not applicable | Deleted with `session.delete(owner)` |

Sources: [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57)

Deletion progress is read from unexpired receipts. `deletion_status` reports progress without raw identifiers, so the status view shows state changes without exposing the underlying account or workspace IDs.

Sources: [core/auth/deletion_service.py:42-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L42-L56)

Session state changes on each request. The FastAPI dependencies return the authenticated `AuthSession` when the token and any required CSRF or origin checks pass. If they fail, the request stops with a 401 or 403 and the session is not used.

Sources: [core/auth/dependencies.py:25-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L25-L34)
