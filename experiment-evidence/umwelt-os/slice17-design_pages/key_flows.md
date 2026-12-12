# Key Flows

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [modules/goals/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py)
- [core/auth/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py)
- [modules/tasks/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py)
- [core/auth/dependencies.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py)
- [apps/web/src/modules/goals/proposal-review.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx)
- [core/auth/deletion_cleanup.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py)
- [core/auth/deletion_service.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py)
- [core/auth/deletion_routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py)
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
- [modules/goals/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py)
- [modules/tasks/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py)
- [apps/web/src/modules/account/account-deletion.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx)
- [apps/web/src/modules/account/deletion-api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts)
</details>

## Purpose and Scope

The flows cover HTTP endpoints called by the web client or an external client, UI actions in the React modules, and a scheduled sweep that resumes account erasure.

Sources: [core/auth/public.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L50-L51); [core/auth/recovery.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L34-L34); [core/auth/recovery.py:77-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L77-L81)

Read each flow from its trigger to its effects. Later sections explain how guards stop a flow and how state, such as goal progress, is derived along the way.

Sources: [core/auth/public.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L50-L51); [core/auth/recovery.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L34-L34); [core/auth/recovery.py:77-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L77-L81)

## Entry Points

Flows start from three kinds of trigger: HTTP endpoints called by the web client or an external client, UI actions in the React modules, and a scheduled sweep that resumes account erasure. The endpoint list below is a subset of the full generated table.

| Trigger | Method and path | Handler |
|---|---|---|
| Owner setup | POST `/api/v1/auth/setup` | `create_owner` |
| Setup check | GET `/api/v1/auth/setup-status` | `setup_status` |
| Password login | POST `/api/v1/auth/login` | `login` |
| Google sign-in start | POST `/api/v1/auth/google/start` | `google_start` |
| Google callback | GET `/api/v1/auth/google/callback` | `google_callback` |
| Logout | POST `/api/v1/auth/logout` | `logout` |
| Session revoke | DELETE `/api/v1/auth/sessions/{session_id}` | `revoke_session` |
| Goal create | POST `/api/v1/goals` | `create_goal` |
| Goal update | PATCH `/api/v1/goals/{goal_id}` | `update_goal` |
| Goal plan accept | POST `/api/v1/goals/{goal_id}/accept-plan` | `accept_plan` |
| Goal delete | DELETE `/api/v1/goals/{goal_id}` | `delete_goal` |
| Task create | POST `/api/v1/tasks` | `create_task` |
| Task update | PATCH `/api/v1/tasks/{task_id}` | `update_task` |
| Task delete | DELETE `/api/v1/tasks/{task_id}` | `delete_task` |
| Deletion preview | GET `/api/v1/auth/account/deletion-preview` | `preview_account_deletion` |
| Deletion accept | POST `/api/v1/auth/account/deletion` | `accept_account_deletion` |
| Deletion status | GET `/api/v1/auth/account/deletion-status` | `account_deletion_status` |

Sources: [core/auth/routes.py:234-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L242) [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87) [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123) [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167) [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145) [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119) [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155) [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177) [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85) [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)

The UI starts several flows from the goal and account screens. In the goal plan review, `AcceptPlanButton` opens `ConfirmAcceptDialog`, and the owner's confirmation calls `onConfirm`. On the goal detail screen, the removal confirmation calls `vm.remove.mutate`. In account settings, `AccountDeletionSection` hosts the destructive-action dialog. Its submit path calls `acceptAccountDeletion`, which sends the POST, and the status view reads `/api/v1/auth/account/deletion-status` through `readAccountDeletionStatus`.

Sources: [apps/web/src/modules/goals/proposal-review.tsx:312-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L312-L319) [apps/web/src/modules/goals/proposal-review.tsx:160-222](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L160-L222) [apps/web/src/modules/goals/goal-detail.tsx:572-572](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L572-L572) [apps/web/src/modules/account/account-deletion.tsx:138-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L138-L196) [apps/web/src/modules/account/deletion-api.ts:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L27-L27) [apps/web/src/modules/account/deletion-api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L17-L21)

A background job also starts erasure. `recover_account_deletions` runs at sweep time, purges expired succeeded operations, and runs up to four pending operations through `process_account_deletion`. Each stage takes a per-operation advisory lock and then calls `erase_account_data` with the stored phase. Erasure begins in the `queued` phase, which moves to `auxiliary`.

Sources: [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202) [core/auth/deletion_worker.py:60-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L60-L73) [core/auth/deletion_cleanup.py:181-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L181-L240)

## Main Flows

Owner bootstrap and recovery start in `provision_bootstrap_account_in_uow`, which creates the Owner row. `recover_bootstrap_account_in_uow` reads the Owner by id, updates it, and flushes the change inside the same unit of work.
Sources: [core/auth/public.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L50-L51); [core/auth/recovery.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L34-L34); [core/auth/recovery.py:77-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L77-L81)

Password login runs through `_login_verify`. It reads the Owner, then creates a new AuthSession. Before admission, `lock_account_admission` reads the Owner and any existing AuthSession under lock. On later requests, `revalidate_account_session` reads the AuthSession, and `_account_session` updates `last_seen_at` only when the stored value is older than `_LAST_SEEN_TOUCH_SECONDS`. The `auth_session` route updates `csrf_hash`, and `logout` deletes the AuthSession.
Sources: [core/auth/routes.py:355-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L355-L366); [core/auth/routes.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L414-L414); [core/auth/public.py:250-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L263); [core/auth/public.py:141-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L141-L147); [core/auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132); [core/auth/routes.py:1160-1180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1160-L1180); [core/auth/routes.py:1196-1196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1196-L1196)

Password change updates the Owner's `password_hash`, deletes the account's AuthSession rows, and creates a new AuthSession. The `reauthenticate` step sets `reauthenticated_at` on the current AuthSession.
Sources: [core/auth/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L646-L646); [core/auth/routes.py:676-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L676-L688)

Google sign-in first reads the GoogleIdentity in `_google_login_branch`. For account linking, `_google_link_branch` reads the GoogleIdentity and creates one only when none exists. It then updates `identity.email`, sets `email_verified_at` on the Owner only when the owner's email matches, and deletes the current session cookie's AuthSession. For a Google-invited user, `provision_invited_account_in_uow` creates both the Owner and the GoogleIdentity. `google_unlink` deletes the identity.
Sources: [core/auth/routes.py:899-904](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L899-L904); [core/auth/routes.py:945-950](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L945-L950); [core/auth/routes.py:981-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L981-L991); [core/auth/public.py:386-397](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L386-L397); [core/auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148)

Account deletion starts in `accept_account_deletion`. It creates an AccountDeletionOperation, sets the Owner's `account_state` to `"disabled"`, and deletes the account's AuthSession rows. `process_account_deletion` reads the operation, updates it, and commits. `recover_account_deletions` reads pending operations and deletes completed ones. `finalize_account_erasure` deletes AuthSession and GoogleIdentity rows, clears `default_workspace_id` on the Owner, and deletes the Owner. `erase_auxiliary_data` reads the GoogleIdentity during cleanup.
Sources: [core/auth/deletion_routes.py:126-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L128); [core/auth/deletion_routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L127-L127); [core/auth/deletion_worker.py:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L84-L84); [core/auth/deletion_worker.py:123-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L123-L152); [core/auth/deletion_worker.py:182-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L182-L195); [core/auth/deletion_worker.py:37-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L37-L49); [core/auth/deletion_auxiliary.py:74-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L74-L76)

The client-side account deletion API, `acceptAccountDeletion` and `readAccountDeletionStatus`, submits the password-confirmed request and reads the deletion status. If the submit response is ambiguous or fails, it falls back to the status receipt.
Sources: [apps/web/src/modules/account/deletion-api.ts:1-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L1-L74); [apps/web/src/modules/account/deletion-api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L17-L21); [apps/web/src/modules/account/deletion-api.ts:27-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L27-L74)

Goal create and edit start in the UI. `goal-form.tsx` calls `createGoal` and `updateGoal`. On the server, `create_goal` adds a Goal, and `update_goal` writes the changes. The agent tools `_create`, `_update`, `_get`, and `_list` delegate to the same goal service functions.
Sources: [apps/web/src/modules/goals/goal-form.tsx:277-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L277-L287); [modules/goals/public.py:564-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L564-L581); [modules/goals/tools.py:63-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L63-L127)

Goal detail loads through `useGoalDetailController` and `refreshCurrentGoal`, which both read the Goal with `getGoal`. Goal deletion goes through `useGoalWriteMutations` and `deleteGoal`, and the service `delete_goal` removes the Goal with `session.delete`. The agent tool `_delete` calls the same service.
Sources: [apps/web/src/modules/goals/goal-detail.tsx:289-360](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L289-L360); [modules/goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829); [modules/goals/tools.py:146-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L146-L146)

AI plan review reads the Goal through `ProposalReview` and `refreshCurrentGoal`. On acceptance, `accept_plan` replaces `goal.milestones` with the accepted values. `list_deadlines_within` reads Goals by deadline.
Sources: [apps/web/src/modules/goals/proposal-review.tsx:358-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L358-L371); [modules/goals/public.py:1089-1089](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1089-L1089); [modules/goals/public.py:1240-1251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1240-L1251)

Task creation runs in `create_task_in_uow`. It checks for an existing Task under a condition, then adds the new Task. Task updates call `update_task`, which increments `task.revision`. The agent tools `_create`, `_update`, `_delete`, and `_list` delegate to `create_task`, `update_task`, `delete_task`, and `list_tasks`.

## Error Handling

Authentication guards in `core/auth/dependencies.py` stop a request before any scoped work runs. `_account_session` rejects a request with no token, an unknown or expired `AuthSession`, an idle session past the configured limit, or an account that is missing, disabled, or incomplete. Each case returns HTTP 401 with the detail "Authentication required". The guard does not grant membership or data access on success.

Sources: [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146)

`_csrf_signature` fails closed when `csrf_signing_secret` is empty. It returns HTTP 503 with the detail "CSRF protection is not configured", so no CSRF token is issued or checked without a configured secret.

Sources: [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60)

`_require_recent_reauthentication` guards password-confirmed actions. If `reauthenticated_at` is missing, in the future, or older than five minutes, it returns HTTP 403 with the detail "Reauthentication required".

Sources: [core/auth/routes.py:425-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L425-L430)

`_lock_auth_session` takes a `nowait` row lock on the session. If PostgreSQL reports SQLSTATE `55P03`, `_raise_if_owner_lock_busy` converts the contention into HTTP 409 with the detail "Authentication state changed; retry the request". If the locked row is missing, belongs to a different owner, or has expired, the function returns HTTP 401.

Sources: [core/auth/routes.py:433-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L433-L441); [core/auth/routes.py:475-493](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L475-L493)

Account erasure is gated by `authorize_account_erasure`. It raises `PermissionError` unless the deletion operation is in `queued`, `running`, or `failed` state for the same account and workspace, the owner's `account_state` is `disabled`, and the workspace check still matches after the default pointer is cleared. Failed operations stay retryable, and a foreign workspace fails closed.

Sources: [core/auth/deletion_service.py:15-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L15-L39)

The task routes translate domain exceptions through `_call`:

| Exception | HTTP status | Code or detail |
|---|---|---|
| `TaskMissing` | 404 | `task_not_found` |
| `TaskConflict` | 409 | `exc.code`, with `current_revision` when present |
| `ValueError` | 422 | `invalid_task_request` |

Sources: [modules/tasks/routes.py:39-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L39-L60)

`validate_entity_references_for_write` locks the referenced entities through the knowledge entities contract. A `LookupError` from that contract becomes `ValueError("entity_ids must identify current canonical entities")`, which surfaces as HTTP 422. Missing, deleted, redirected, or otherwise unwritable references stop the write this way.

Sources: [modules/tasks/public.py:340-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L340-L365)

`update_task` stops on several conditions before it persists a change. It raises `ValueError` when `due_date` and `due_at` are both set, when `title` is cleared, or when `completed_at` is set on a task that is not `done`. It also stops on a revision mismatch through `_require_update_revision`. If goal reconciliation raises `GoalConflict`, the function rolls back and re-raises it as `TaskConflict`.

Sources: [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665)

`delete_task` raises `TaskMissing` when no live task matches the ID and workspace. It raises `TaskConflict` with `stale_revision` when `expected_revision` differs from the stored revision, and with `revision_exhausted` when the revision has reached `MAX_REVISION`. A goal reconciliation conflict also rolls back and is re-raised as `TaskConflict`.

Sources: [modules/tasks/public.py:776-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L776-L853)

`list_tasks` raises `ValueError("timezone must be a valid IANA timezone")` when the filter timezone cannot be resolved. `create_task_in_uow` raises `ValueError` when the idempotency scope is invalid: the goal ID does not match, the key is empty or longer than 128 characters, or the position is outside 0 to 99. It raises `TaskConflict` with `task_id_conflict` when the server-generated accepted task ID is already in use.

Sources: [modules/tasks/public.py:736-773](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L736-L773); [modules/tasks/public.py:390-445](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L390-L445)

`update_goal` stops with `GoalConflict` for `stale_revision` when the expected revision differs, and for `revision_exhausted` at `MAX_REVISION`. It raises `ValueError` when `title` or `status` is cleared, or when the goal would hold more than 100 combined milestone, task, and entity references. `delete_goal` applies the same revision checks, and it re-raises a `TaskConflict` from `detach_goal_tasks` as `GoalConflict`. `get_goal` raises `GoalMissing` when no goal matches the ID inside the owner's workspace.

Sources: [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726); [modules/goals/public.py:794-836](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L794-L836); [modules/goals/public.py:729-748](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L729-L748)

In the proposal review UI, `AcceptError` shows a conflict message when the accept call hits a revision conflict. In that case it offers a refresh action and shows the current goal revision, with the note that the proposal must be refreshed. Other failures map to a message key through `ownerFailureKey`. `GoalReadStatus` shows a read failure with a retry button. `refreshCurrentGoal` reports a failed refresh in `refreshError`.

Sources: [apps/web/src/modules/goals/proposal-review.tsx:99-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L99-L144); [apps/web/src/modules/goals/proposal-review.tsx:282-301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L282-L301); [apps/web/src/modules/goals/proposal-review.tsx:366-377](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L366-L377)

## State Changes

`_calculate_progress` returns `0.0` when a goal has no milestones. Otherwise it counts milestones whose `completed` value is `True`, divides by the total milestone count, multiplies by 100, and rounds to one decimal place. Task links are part of the milestone state that feeds this calculation.

Sources: [modules/goals/public.py:296-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L296-L302)

Goal writes serialize on a row lock. `_lock_goal` selects the `Goal` row by `id` and `workspace_id` with `FOR UPDATE` and `populate_existing`, and it runs first as the goal domain lock. If no row matches, it raises `GoalMissing`, so the goal is not modified. The lock is held for the rest of the transaction, which keeps later goal and task changes ordered against it.

Sources: [modules/goals/public.py:383-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L383-L402)

Task writes are fenced by revision. Task create and update reconcile the linked goal, and delete is a soft delete that only applies when the supplied revision matches the stored one. Export pages are also fenced: `validate_export_fences` checks them before a page is returned.

Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125)

Account erasure runs as an ordered state transition in `finalize_account_erasure`, under a caller-held per-operation advisory lock and transaction:

1. The operation's `account_id` and `workspace_id` must both be set. If either is `None`, the function raises a `RuntimeError` invariant error.
2. `authorize_account_erasure` confirms the durable operation scope and the disabled owner state.
3. The owner's `default_workspace_id` is cleared and flushed before workspace deletion.
4. `finalize_account_workspace_erasure` removes workspace data.
5. All `AuthSession` and `GoogleIdentity` rows for the owner are deleted.
6. Owner identity handling depends on the account. For account `1`, the bootstrap owner, the row is kept as a disabled tombstone. Its `password_hash` becomes `""`, `email`, `email_verified_at`, and `email_verification_source` become `None`, and `created_at` becomes `1970-01-01 UTC`. For any other account, the `Owner` row is deleted.
7. The operation is marked complete. `account_id` and `workspace_id` are set to `None`, `cursor` is reset to `{}`, `status` becomes `"succeeded"`, `phase` becomes `"complete"`, `error_code` is cleared, `completed_at` is set to now, and `expires_at` is set to `completed_at` plus 7 days.

Sources: [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57)

The deletion receipt keeps only its status. `deletion_status` reports progress for unexpired receipts without exposing raw identifiers, and the receipt keeps no personal scope or cursor fields after completion.

Sources: [core/auth/deletion_service.py:1-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L1-L56)

```mermaid
graph TD
    A[Erasure operation in progress] --> B{authorize_account_erasure passes?}
    B -- no --> X[RuntimeError or authorization failure, no cleanup writes]
    B -- yes --> C[Clear default_workspace_id, delete workspace data]
    C --> D[Delete AuthSession and GoogleIdentity rows]
    D --> E{account_id == 1?}
    E -- yes --> F[Keep disabled bootstrap tombstone]
    E -- no --> G[Delete Owner row]
    F --> H[status succeeded, phase complete, expires_at = completed_at + 7 days]
    G --> H
```

Sources: [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57)
