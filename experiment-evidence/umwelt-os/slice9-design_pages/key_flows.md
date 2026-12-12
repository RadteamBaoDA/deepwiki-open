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
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
- [core/auth/deletion_routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py)
- [modules/goals/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py)
- [modules/tasks/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py)
- [modules/goals/tools.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py)
- [modules/tasks/tools.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py)
- [apps/web/src/modules/goals/proposal-review.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx)
- [apps/web/src/modules/account/account-deletion.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx)
- [apps/web/src/modules/account/deletion-api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts)
</details>

## Purpose and Scope

As an example, owner login reads the Owner by email, adds an AuthSession row on success, and each later request rotates the session's CSRF hash.

Sources: [core/auth/routes.py:355-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L355-L414), [core/auth/dependencies.py:132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132)

Each flow is read in the same order. Its entry point comes first: an HTTP endpoint under `/api/v1`, a web UI action, or a background worker. The Main Flows section then lists the steps and what each one changes. Error Handling covers the guards and messages that stop a flow, and State Changes covers state transitions and calculations along the way.

Sources: [core/auth/public.py:141-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L141-L147)

## Entry Points

Flows start from HTTP endpoints under `/api/v1`, from web UI actions, or from a background worker. The table lists the HTTP entry points that appear in the source.

| Flow | Method and path | Handler |
|---|---|---|
| Owner bootstrap | GET `/api/v1/auth/setup-status` | `setup_status` |
| Owner bootstrap | POST `/api/v1/auth/setup` | `create_owner` |
| Login | POST `/api/v1/auth/login` | `login` |
| Google OAuth | GET `/api/v1/auth/google/status` | `google_status` |
| Google OAuth | POST `/api/v1/auth/google/start` | `google_start` |
| Google OAuth | GET `/api/v1/auth/google/callback` | `google_callback` |
| Google OAuth | POST `/api/v1/auth/google/unlink` | `google_unlink` |
| Session | GET `/api/v1/auth/session` | `auth_session` |
| Session | GET `/api/v1/auth/csrf` | `csrf` |
| Session | POST `/api/v1/auth/reauthenticate` | `reauthenticate` |
| Session | POST `/api/v1/auth/logout` | `logout` |
| Sessions | GET `/api/v1/auth/sessions` | `list_sessions` |
| Sessions | POST `/api/v1/auth/sessions/revoke-others` | `revoke_other_sessions` |
| Sessions | DELETE `/api/v1/auth/sessions/{session_id}` | `revoke_session` |
| Password | POST `/api/v1/auth/password` | `change_password` |
| Account deletion | GET `/api/v1/auth/account/deletion-preview` | `preview_account_deletion` |
| Account deletion | POST `/api/v1/auth/account/deletion` | `accept_account_deletion` |
| Account deletion | GET `/api/v1/auth/account/deletion-status` | `account_deletion_status` |
| Goals | GET `/api/v1/goals` | `list_goals` |
| Goals | POST `/api/v1/goals` | `create_goal` |
| Goals | GET `/api/v1/goals/{goal_id}` | `get_goal` |
| Goals | PATCH `/api/v1/goals/{goal_id}` | `update_goal` |
| Goals | DELETE `/api/v1/goals/{goal_id}` | `delete_goal` |
| Goals | POST `/api/v1/goals/{goal_id}/accept-plan` | `accept_plan` |
| Tasks | GET `/api/v1/tasks` | `list_tasks` |
| Tasks | POST `/api/v1/tasks` | `create_task` |
| Tasks | GET `/api/v1/tasks/{task_id}` | `get_task` |
| Tasks | PATCH `/api/v1/tasks/{task_id}` | `update_task` |
| Tasks | DELETE `/api/v1/tasks/{task_id}` | `delete_task` |

Sources: [core/auth/routes.py:234-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L1257); [core/auth/deletion_routes.py:58-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L137); [modules/goals/routes.py:62-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L167); [modules/tasks/routes.py:63-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L177)

UI actions also start flows. In the goal proposal review, `AcceptPlanButton` opens the acceptance path, and `ConfirmAcceptDialog` runs the final confirmation. In the account section, `AccountDeletionSection` and its controller start the deletion preview and submission. In goal detail, the remove confirmation calls `vm.remove.mutate`.

Sources: [apps/web/src/modules/goals/proposal-review.tsx:312-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L312-L319); [apps/web/src/modules/goals/proposal-review.tsx:160-222](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L160-L222); [apps/web/src/modules/account/account-deletion.tsx:1-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L1-L196); [apps/web/src/modules/goals/goal-detail.tsx:572-572](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L572-L572)

Background work starts from a durable queue. `process_account_deletion` runs one deletion stage for an operation ID, and `recover_account_deletions` runs at sweep time.

Sources: [core/auth/deletion_worker.py:60-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L60-L73); [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202)

## Main Flows

**Owner login and session handling.** `_login_verify` reads the Owner by email (`session.scalar` at `core/auth/routes.py:355`, with a `session.execute` fallback at line 366). On success it adds an AuthSession row (line 414). Each later request resolves its cookie through `auth_session`, which reads the AuthSession via `_account_session` (line 1160) and rotates `row.csrf_hash` (line 1180). `_account_session` writes `row.last_seen_at` only when the stored value is older than `_LAST_SEEN_TOUCH_SECONDS` (`core/auth/dependencies.py:132`), so most requests do not write. `revalidate_account_session` reads the AuthSession again (`core/auth/public.py:141-147`). Before admission, `lock_account_admission` reads the Owner and AuthSession under lock (`core/auth/public.py:250-263`). `logout` deletes the AuthSession (`core/auth/routes.py:1196`). `reauthenticate` sets `auth_session.reauthenticated_at` to the current UTC time (`core/auth/routes.py:646`).

Sources: [core/auth/routes.py:355-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L355-L366) [core/auth/routes.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L414-L414) [core/auth/routes.py:1160-1196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1160-L1196) [core/auth/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L646-L646) [core/auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132) [core/auth/public.py:141-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L141-L147) [core/auth/public.py:250-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L263)

**First-time owner bootstrap.** `provision_bootstrap_account_in_uow` adds a new Owner (`core/auth/public.py:50-51`). `recover_bootstrap_account_in_uow` reads the Owner by session `get` (`core/auth/recovery.py:34`) and updates it, then flushes (`core/auth/recovery.py:77-81`).

Sources: [core/auth/public.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L50-L51) [core/auth/recovery.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L34-L34) [core/auth/recovery.py:77-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L77-L81)

**Google sign-in and account linking.** `_google_login_branch` reads the GoogleIdentity by email (`core/auth/routes.py:899-904`). `_google_link_branch` reads the existing GoogleIdentity (`core/auth/routes.py:945-950`). If none exists, it adds one (`core/auth/routes.py:981-983`). If the identity exists, it sets `identity.email` (line 985). When the Owner's email matches, it sets `owner.email_verified_at` (line 988). It then deletes an AuthSession row through `session.delete(auth)` (line 991). `google_unlink` deletes the GoogleIdentity (`core/auth/routes.py:1148`). For invited accounts, `provision_invited_account_in_uow` adds the Owner (`core/auth/public.py:386`) and the GoogleIdentity (`core/auth/public.py:389-397`).

Sources: [core/auth/routes.py:899-904](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L899-L904) [core/auth/routes.py:945-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L945-L991) [core/auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148) [core/auth/public.py:386-397](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L386-L397)

**Password change and preferences.** `change_password` deletes AuthSession rows with `session.execute` (`core/auth/routes.py:677`). It sets `owner.password_hash` from `hash_password`, run in a worker thread (`core/auth/routes.py:676`). It then adds a new AuthSession (`core/auth/routes.py:680-688`).

Sources: [core/auth/routes.py:676-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L676-L688)

**Account deletion request.** `accept_account_deletion` adds an AccountDeletionOperation (`core/auth/deletion_routes.py:126`). It deletes all AuthSession rows (`core/auth/deletion_routes.py:128`) and sets `owner.account_state` to `"disabled"` (`core/auth/deletion_routes.py:127`). The web client submits the password-confirmed request and reads status through `readAccountDeletionStatus` and `acceptAccountDeletion` in `apps/web/src/modules/account/deletion-api.ts`.

## Error Handling

Requests are stopped at several layers: authentication dependencies, the auth routes, the owner-scoped goal and task services, and the web proposal-review component. Most guards raise an `HTTPException` with a fixed status and message. The service layer raises domain exceptions such as `TaskMissing`, `TaskConflict`, and `GoalConflict`, which are translated to HTTP responses or handled in the calling flow.

Session guards run first. `_account_session` returns 401 "Authentication required" when the token is missing, the session row is absent or expired, the session has been idle longer than `session_idle_hours`, or `get_active_account` returns no account. That last case covers disabled or incomplete identities. `_lock_auth_session` applies the same 401 to a session that is missing, belongs to a different owner, or has expired. `_require_recent_reauthentication` returns 403 "Reauthentication required" when the last owner password check is missing, is more than five minutes old, or lies in the future. `_raise_if_owner_lock_busy` converts PostgreSQL lock-contention error `55P03` into a 409 "Authentication state changed; retry the request".

Sources: [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146) [core/auth/routes.py:425-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L425-L430) [core/auth/routes.py:433-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L433-L441) [core/auth/routes.py:475-493](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L475-L493)

Sources: [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146) [core/auth/routes.py:425-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L425-L430) [core/auth/routes.py:433-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L433-L441) [core/auth/routes.py:475-493](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L475-L493)

CSRF handling fails closed. `_csrf_signature` returns 503 "CSRF protection is not configured" when no signing secret is set.

Sources: [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60)

Account erasure has its own guard. `authorize_account_erasure` raises `PermissionError` with "Account erasure scope is not authorized" when the deletion operation is not in the `queued`, `running`, or `failed` state, when the owner is not `disabled`, or when the workspace blockers do not match the scope. The check does not commit or lock anything, and failed operations stay retryable.

Sources: [core/auth/deletion_service.py:15-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L15-L39)

Task and goal writes use the following guards and messages:

| Guard or condition | Raised as | Result |
|---|---|---|
| Task not found (`TaskMissing`) | `_call` in tasks routes | HTTP 404, `task_not_found` |
| `TaskConflict` (stale or exhausted revision, ID conflict) | `_call` in tasks routes | HTTP 409, the conflict code, and `current_revision` when present |
| `ValueError` (invalid request) | `_call` in tasks routes | HTTP 422, `invalid_task_request` |
| Missing or non-canonical entity reference (`LookupError`) | `validate_entity_references_for_write` | `ValueError`: "entity_ids must identify current canonical entities", then HTTP 422 |
| `due_date` and `due_at` both set | `update_task` | `ValueError`: mutually exclusive |
| Cleared `title`, or `completed_at` on a task not marked done | `update_task` | `ValueError` |
| Stale revision or exhausted revision counter | `update_goal`, `delete_goal`, `delete_task` | `GoalConflict` or `TaskConflict` with `stale_revision` or `revision_exhausted` |
| Cleared `title` or `status` on a goal | `update_goal` | `ValueError` |
| More than 100 milestone, task, and entity references | `update_goal` | `ValueError` |
| Missing goal | `get_goal` | `GoalMissing` |
| Invalid idempotency scope | `create_task_in_uow` | `ValueError` |
| Server-generated accepted task ID already in use | `create_task_in_uow` | `TaskConflict` with `task_id_conflict` |
| Invalid IANA timezone | `list_tasks` | `ValueError`: "timezone must be a valid IANA timezone" |

When a goal reconciliation step fails inside a task write, `update_task` and `delete_task` roll back the session and re-raise the failure as `TaskConflict`. `delete_goal` likewise re-raises a task-detach `TaskConflict` as `GoalConflict`. In both cases the caller receives the same stale-revision or conflict code, and no partial write is committed.

Sources: [modules/tasks/routes.py:39-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L39-L60) [modules/tasks/public.py:340-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L340-L365) [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665) [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726) [modules/goals/public.py:729-748](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L729-L748) [modules/goals/public.py:794-836](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L794-L836) [modules/tasks/public.py:390-445](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L390-L445) [modules/tasks/public.py:776-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L776-L853) [modules/tasks/public.py:736-773](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L736-L773)

Sources: [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665) [modules/tasks/public.py:776-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L776-L853) [modules/goals/public.py:794-836](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L794-L836)

In the web app, `AcceptError` in the proposal review view shows the message "proposal.conflict" when the acceptance conflicts. In that case it also offers a refresh button. For other failures, it maps the error through `ownerFailureKey` to either "proposal.acceptFailed" or "goal.ownerMissing". `refreshCurrentGoal` shows "goal.readFailed" or the same owner-missing message when the reload fails. When the user refreshes after a conflict, the displayed goal must be refreshed before the proposal is resubmitted.

Sources: [apps/web/src/modules/goals/proposal-review.tsx:99-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L99-L144) [apps/web/src/modules/goals/proposal-review.tsx:366-377](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L366-L377)

## State Changes

Goal progress is computed from milestones, not stored as a manual value. `_calculate_progress` returns `0.0` when a goal has no milestones. Otherwise it counts the milestones whose `completed` flag is `True`, divides by the total number of milestones, multiplies by 100, and rounds to one decimal place. The docstring says the calculation includes task links, but the code shown only reads each milestone's `completed` flag.

Sources: [modules/goals/public.py:296-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L296-L302)

Goal writes start by locking the goal row. `_lock_goal` selects the `Goal` row matching both `goal_id` and the caller's `workspace_id`, applies `with_for_update()`, and sets `populate_existing`. This lock is the first domain lock in the flow. If no row matches, the function raises `GoalMissing` and the goal is not changed.

Sources: [modules/goals/public.py:383-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L383-L402)

Account erasure is finalized by `finalize_account_erasure`, which runs after the caller has taken the per-operation advisory lock. Before any cleanup, `authorize_account_erasure` checks the durable operation scope and the disabled owner state. The function then changes the following state:

| Target | Change in finalize |
|---|---|
| `Owner.default_workspace_id` | Set to `None` before workspace erasure runs |
| `AuthSession` rows for the account | Deleted |
| `GoogleIdentity` rows for the account | Deleted |
| Owner with `account_id == 1` | `password_hash` set to `""`, `email` and `email_verified_at` and `email_verification_source` set to `None`, `created_at` set to 1970-01-01 UTC (disabled bootstrap tombstone kept) |
| Owner with any other `account_id` | Owner row deleted |
| `AccountDeletionOperation` | `account_id` and `workspace_id` set to `None`, `cursor` set to `{}`, `status` set to `"succeeded"`, `phase` set to `"complete"`, `error_code` set to `None`, `completed_at` set to now (UTC) |

Sources: [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57)

The operation's status moves to a terminal state once finalization finishes. The diagram below shows that transition. They are shown only as a single entry point.

```mermaid
graph TD
    A[Erasure operation before finalize] --> B[authorize_account_erasure passes]
    B --> C[Workspace and owner cleanup]
    C --> D[Sessions and Google identities deleted]
    D --> E[Operation status succeeded phase complete]
    E --> F[expires_at set to completed_at plus 7 days]
```

The authorization check gates every cleanup write. `authorize_account_erasure` verifies that the durable operation scope matches and that the owner is disabled before finalization changes any rows. A completed erasure keeps only the operation record, and that record drops all personal scope and cursor fields. Its `expires_at` is set seven days after `completed_at`. Deletion receipts remain readable only until that expiry, and `deletion_status` reports progress without exposing raw identifiers.

Sources: [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57); [core/auth/deletion_service.py:15-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L15-L39)

Sources: [core/auth/deletion_service.py:15-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L15-L39)
