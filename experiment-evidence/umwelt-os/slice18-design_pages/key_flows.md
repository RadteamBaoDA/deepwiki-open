# Key flows

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [modules/goals/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py)
- [core/auth/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py)
- [modules/tasks/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py)
- [core/auth/dependencies.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py)
- [core/auth/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py)
- [core/auth/deletion_cleanup.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py)
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
- [core/auth/deletion_routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py)
- [core/auth/deletion_service.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py)
- [modules/goals/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py)
- [modules/tasks/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py)
</details>

## Purpose and Scope

The flows are password and Google sign-in with session control, goal and task management, review and acceptance of AI-proposed goal plans, and account deletion with resumable erasure. Each flow is read through five views: entry points, main steps, error handling, and state changes.

The view is partial. It covers the account, goals, and tasks web-app modules, the core auth layer, and the backend goals and tasks modules. The endpoint list is incomplete because 327 further generated rows are omitted, so other routes may exist. Treat the steps here as the documented path in this view, not as a complete catalogue.

A goal with no milestones reports `0.0`. Otherwise the progress is the completed share of milestones, expressed as a percentage and rounded to one decimal place.

Sources: [modules/goals/public.py:296-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L296-L302)

## Entry Points

Flows start in three ways: a browser action in the web app that calls an HTTP endpoint, a direct HTTP request from an external client, or a background job that runs deletion stages. The endpoint list below is partial. The context marks 327 further generated rows as omitted, so other routes may exist.

Sign-in and session entry points are served by the core auth routes. `csrf` (GET `/api/v1/auth/csrf`) issues the CSRF token. `login` (POST `/api/v1/auth/login`) starts password sign-in. `create_owner` (POST `/api/v1/auth/setup`) is the owner bootstrap, and `setup_status` (GET `/api/v1/auth/setup-status`) reports whether setup is needed. Signed-in users reach `auth_session` (GET `/api/v1/auth/session`), `reauthenticate` (POST `/api/v1/auth/reauthenticate`), `change_password` (POST `/api/v1/auth/password`), and `logout` (POST `/api/v1/auth/logout`). Session control uses `list_sessions` (GET `/api/v1/auth/sessions`), `revoke_session` (DELETE `/api/v1/auth/sessions/{session_id}`), and `revoke_other_sessions` (POST `/api/v1/auth/sessions/revoke-others`).

Sources: [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651) [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238)

Google entry points are `google_start` (POST `/api/v1/auth/google/start`), `google_callback` (GET `/api/v1/auth/google/callback`), `google_status` (GET `/api/v1/auth/google/status`), and `google_unlink` (POST `/api/v1/auth/google/unlink`). The callback is the endpoint that completes Google sign-in and links the external identity to the user.

Sources: [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)

Account deletion starts from three HTTP routes: `preview_account_deletion` (GET `/api/v1/auth/account/deletion-preview`), `accept_account_deletion` (POST `/api/v1/auth/account/deletion`), and `account_deletion_status` (GET `/api/v1/auth/account/deletion-status`). After acceptance, the work continues without a request. `recover_account_deletions` runs at sweep time and drives up to four pending operations through `process_account_deletion`. Each stage is run by `erase_account_data`, which resumes from a persisted checkpoint.

Sources: [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85) [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202) [core/auth/deletion_worker.py:60-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L60-L73) [core/auth/deletion_cleanup.py:181-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L181-L240)

Goal entry points are `list_goals` (GET `/api/v1/goals`), `get_goal` (GET `/api/v1/goals/{goal_id}`), `create_goal` (POST `/api/v1/goals`), `update_goal` (PATCH `/api/v1/goals/{goal_id}`), and `delete_goal` (DELETE `/api/v1/goals/{goal_id}`). Plan review ends with `accept_plan` (POST `/api/v1/goals/{goal_id}/accept-plan`). The route handlers delegate to the goals facade, for example `create_goal` in `modules/goals/public.py`.

Sources: [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63) [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107) [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87) [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123) [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145) [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167) [modules/goals/public.py:540-592](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L540-L592)

Task entry points are `list_tasks` (GET `/api/v1/tasks`), `get_task` (GET `/api/v1/tasks/{task_id}`), `create_task` (POST `/api/v1/tasks`), `update_task` (PATCH `/api/v1/tasks/{task_id}`), and `delete_task` (DELETE `/api/v1/tasks/{task_id}`). The goals module also consumes task state. `linked_task_completion` in `modules/tasks/public.py` returns completion states for linked tasks, which the goal progress view uses.

Sources: [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64) [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139) [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119) [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155) [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177) [modules/tasks/public.py:448-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L448-L448) [modules/tasks/public.py:902-928](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L902-L928)

## Main Flows

### Sign-in and session control

Password login runs in `_login_verify`. It reads the `Owner` record with `session.scalar` and again with `session.execute`, then adds an `AuthSession` row. The route only creates the session after these reads complete.

Sources: [core/auth/routes.py:355-355](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L355-L355) [core/auth/routes.py:366-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L366-L366) [core/auth/routes.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L414-L414)

Before a request is served, `lock_account_admission` takes a lock on the `AuthSession` and `Owner` rows. `revalidate_account_session` then reads the `AuthSession` again. The `auth_session` route reads the session and updates `row.csrf_hash`, so the CSRF token stored for the session changes along this path.

Sources: [core/auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [core/auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263) [core/auth/public.py:141-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L141-L147) [core/auth/routes.py:1160-1160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1160-L1160) [core/auth/routes.py:1180-1180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1180-L1180)

`_account_session` in `dependencies.py` updates `row.last_seen_at` to the current time. It does this only when the time since the last update is greater than `_LAST_SEEN_TOUCH_SECONDS`, so most requests do not write to the session row.

Sources: [core/auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132)

`logout` deletes the current `AuthSession`. `reauthenticate` sets `auth_session.reauthenticated_at` to the current UTC time, which records that the user confirmed their password.

Sources: [core/auth/routes.py:1196-1196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1196-L1196) [core/auth/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L646-L646)

### Password change

`change_password` sets `owner.password_hash` to a new hash computed off the event loop with `asyncio.to_thread`. It then deletes the existing `AuthSession` rows and creates a new `AuthSession`, so the account's sessions are replaced after the change.

Sources: [core/auth/routes.py:676-676](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L676-L676) [core/auth/routes.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L677-L677) [core/auth/routes.py:680-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L680-L688)

### Google sign-in and account linking

Google login looks up the `GoogleIdentity` for the external account in `_google_login_branch`. Google linking uses `_google_link_branch`, which reads the identity and creates a `GoogleIdentity` only when none exists. When the identity already exists, the branch updates `identity.email`. If the owner's email matches the Google email, it sets `owner.email_verified_at`. The branch then deletes the session identified by `SESSION_COOKIE`.

Sources: [core/auth/routes.py:899-904](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L899-L904) [core/auth/routes.py:945-950](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L945-L950) [core/auth/routes.py:981-983](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L981-L983) [core/auth/routes.py:985-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L985-L985) [core/auth/routes.py:988-988](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L988-L988) [core/auth/routes.py:991-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L991-L991)

`google_unlink` deletes the `GoogleIdentity` row.

Sources: [core/auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148)

### Owner bootstrap

`provision_bootstrap_account_in_uow` adds the first `Owner` record. `recover_bootstrap_account_in_uow` reads the `Owner` from the session and then flushes the update, which repairs an account that is in an incomplete state.

Sources: [core/auth/public.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L50-L51) [core/auth/recovery.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L34-L34) [core/auth/recovery.py:77-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L77-L81)

### Goal create, edit, read, and delete

The web app creates and edits goals through `createGoal` and `updateGoal` in `goal-form.tsx`. `create_goal` adds a `Goal` row. Goal detail loads the goal with `getGoal` and refreshes it through `refreshCurrentGoal` after changes. `updateGoal` and `deleteGoal` are called from `useGoalWriteMutations`. The service-level `delete_goal` removes the row with `session.delete`.

Sources: [apps/web/src/modules/goals/goal-form.tsx:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L277-L277) [apps/web/src/modules/goals/goal-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L287-L287) [modules/goals/public.py:564-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L564-L581) [apps/web/src/modules/goals/goal-detail.tsx:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L289-L289) [apps/web/src/modules/goals/goal-detail.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L307-L307) [apps/web/src/modules/goals/goal-detail.tsx:328-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L328-L328) [apps/web/src/modules/goals/goal-detail.tsx:360-360](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L360-L360) [modules/goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829)

### AI-proposed plan acceptance

`ProposalReview` loads the goal with `getGoal` and then refreshes it with `refreshCurrentGoal`. When the owner accepts a plan, `accept_plan` replaces `goal.milestones` with the new milestone values.

Sources: [apps/web/src/modules/goals/proposal-review.tsx:358-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L358-L358) [apps/web/src/modules/goals/proposal-review.tsx:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L371-L371) [modules/goals/public.py:1089-1089](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1089-L1089)

### Task create, edit, completion, and delete

`create_task_in_uow` first checks for an existing task and then adds a new `Task`. `update_task` increments `task.revision` for each successful change, which is the basis for revision conflict handling. `delete_task` loads the task, then updates its attributes before the row is removed.

Sources: [modules/tasks/public.py:416-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L416-L421) [modules/tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443) [modules/tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639) [modules/tasks/public.py:788-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L788-L794) [modules/tasks/public.py:831-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L832)

`_task_goal_locator` finds the goal that a task is linked to, using `Task.goal_id` and `Task.id`.

Sources: [modules/tasks/public.py:530-536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L530-L536) [modules/tasks/public.py:537-543](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L537-L543)

When a task changes, `reconcile_task_milestone` runs. It locks each affected goal, which is limited to two goals, and recalculates the completed flags of linked milestones. Progress is recalculated unless the goal uses manual progress. If anything changed, the goal's `revision` is incremented.

Sources: [modules/goals/public.py:486-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L486-L537)

## Error Handling

Several guards stop a flow before it writes anything. Authentication and session checks run first, then CSRF and origin checks on owner writes, then revision fences on goal and task mutations. In this partial view, each guard raises or returns a stable error, and the failing request is not committed.

`_account_session` returns HTTP 401 with "Authentication required" when the token is missing, the session row is absent or expired, the session has been idle beyond the configured limit, or `get_active_account` returns `None`. `get_active_account` fails closed for disabled or incomplete accounts. It also rejects any account other than 1 unless the multi-workspace rollout flag is set. `_lock_auth_session` applies the same 401 for a missing session, a session owned by another owner, or an expired session.

Sources: [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146) [core/auth/public.py:57-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L57-L109)

`_authorize_owner_write` runs origin validation before session and CSRF checks. A disallowed origin returns 403 "Origin is not allowed". An invalid CSRF token, or one that does not match the session's CSRF hash, returns 403 "CSRF token is invalid" with the header `X-CSRF-Error: invalid`. If the CSRF signing secret is not configured, `_csrf_signature` returns 503 "CSRF protection is not configured". `_require_recent_reauthentication` returns 403 "Reauthentication required" when the last owner password check is missing or more than five minutes old.

Sources: [core/auth/dependencies.py:199-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L199-L218) [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60) [core/auth/routes.py:425-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L425-L430)

When a PostgreSQL nowait lock is busy (SQLSTATE `55P03`), `_raise_if_owner_lock_busy` returns 409 "Authentication state changed; retry the request". Account erasure is guarded by `authorize_account_erasure`. It raises `PermissionError` with "Account erasure scope is not authorized" when the operation is not queued, running, or failed; when the owner is not disabled; or when the workspace does not match. Failed operations stay retryable.

Sources: [core/auth/routes.py:433-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L433-L441) [core/auth/routes.py:475-493](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L475-L493) [core/auth/deletion_service.py:15-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L15-L39)

The task route wrapper `_call` maps domain exceptions to HTTP responses. `TaskMissing` becomes 404 `task_not_found`. `TaskConflict` becomes 409 with its code, and includes `current_revision` in details when one is available. `ValueError` becomes 422 `invalid_task_request`.

Sources: [modules/tasks/routes.py:39-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L39-L60)

| Guard | Condition | Response or exception |
|---|---|---|
| `_account_session` | Missing, expired, idle, or inactive session | 401 "Authentication required" |
| `_authorize_owner_write` | Origin not allowed | 403 "Origin is not allowed" |
| `_authorize_owner_write` | CSRF invalid | 403 "CSRF token is invalid" |
| `_csrf_signature` | No signing secret | 503 "CSRF protection is not configured" |
| `_require_recent_reauthentication` | Older than five minutes | 403 "Reauthentication required" |
| `_raise_if_owner_lock_busy` | Lock contention (`55P03`) | 409 "Authentication state changed; retry the request" |
| `TaskMissing` via `_call` | Task not found | 404 `task_not_found` |
| `TaskConflict` via `_call` | Revision or reconciliation conflict | 409 with `code` and `current_revision` |
| `ValueError` via `_call` | Invalid request | 422 `invalid_task_request` |

Sources: [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146) [core/auth/dependencies.py:199-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L199-L218) [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60) [core/auth/routes.py:425-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L425-L430) [core/auth/routes.py:433-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L433-L441) [modules/tasks/routes.py:39-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L39-L60)

Task writes check revisions under row locks. `update_task` raises `TaskMissing` when the locked row is absent. It rejects a stale expected revision through `_require_update_revision`. It also raises `ValueError` for these cases: both `due_date` and `due_at` are set, `title` is cleared, or `completed_at` is set on a task that is not done. If the goal reconciliation step raises `GoalConflict`, the transaction is rolled back and re-raised as `TaskConflict`. Entity references are validated by `validate_entity_references_for_write`. A `LookupError` from the entity owner becomes `ValueError` with "entity_ids must identify current canonical entities".

Sources: [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665) [modules/tasks/public.py:340-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L340-L365)

`delete_task` soft-deletes only after the revision check. A stale revision raises `TaskConflict` with code `stale_revision`. A revision at `MAX_REVISION` raises `TaskConflict` with code `revision_exhausted`. A `GoalConflict` during milestone reconciliation rolls back the transaction. `create_task_in_uow` raises `ValueError` "Invalid task materialization idempotency scope" for a mismatched goal, an empty or overlong key, or a position outside 0–99. It raises `TaskConflict` with code `task_id_conflict` if the deterministic task ID is already occupied. `list_tasks` raises `ValueError` "timezone must be a valid IANA timezone" for an invalid zone.

Sources: [modules/tasks/public.py:776-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L776-L853) [modules/tasks/public.py:390-445](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L390-L445) [modules/tasks/public.py:736-773](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L736-L773)

Goal writes use the same revision pattern. `update_goal` and `delete_goal` both raise `GoalConflict` with code `stale_revision` when the expected revision does not match, and with code `revision_exhausted` at `MAX_REVISION`. `update_goal` also raises `ValueError` when `title` or `status` is cleared, or when the combined milestone, task, and entity references exceed 100. `delete_goal` wraps any `TaskConflict` from `detach_goal_tasks` as a `GoalConflict`. `get_goal` raises `GoalMissing` when the goal is not found in the caller's workspace. The HTTP mapping for these goal exceptions is not part of this partial view.

Sources: [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726) [modules/goals/public.py:794-836](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L794-L836) [modules/goals/public.py:729-748](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L729-L748)

## State Changes

`_calculate_progress` returns `0.0` when a goal has no milestones. Otherwise it counts the milestones whose `completed` value is `True`, divides by the total number of milestones, multiplies by 100, and rounds to one decimal place.
Sources: [modules/goals/public.py:296-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L296-L302)

Goal writes take an owner-scoped row lock first. `_lock_goal` selects the `Goal` row matching both `goal_id` and the scope's `workspace_id`, applies `with_for_update()`, and sets `populate_existing=True` so the loaded state is fresh. If no row matches, it raises `GoalMissing`, so a goal outside the caller's workspace never reaches the later state changes.
Sources: [modules/goals/public.py:383-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L383-L402)

Account erasure is finalized in a fixed order inside the caller's transaction. `finalize_account_erasure` first confirms that `account_id` and `workspace_id` are set, then calls `authorize_account_erasure`. It clears `owner.default_workspace_id` and flushes before `finalize_account_workspace_erasure` runs. Only after that does it delete the `AuthSession` rows and the `GoogleIdentity` rows for the account.
Sources: [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57)

The owner record is handled in one of two ways, depending on the account:

- **Bootstrap account (`account_id == 1`):** the row is kept as a disabled tombstone. `password_hash` is set to `""`, `email`, `email_verified_at`, and `email_verification_source` are set to `None`, and `created_at` is set to 1970-01-01 UTC.
- **Any other account:** the `Owner` row is deleted with `session.delete(owner)`.

Sources: [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57)

When finalization completes, the `AccountDeletionOperation` record changes as follows:

| Field | Value after completion |
|---|---|
| `account_id` | `None` |
| `workspace_id` | `None` |
| `cursor` | `{}` |
| `status` | `"succeeded"` |
| `phase` | `"complete"` |
| `error_code` | `None` |
| `completed_at` | current UTC time |
| `expires_at` | `completed_at` + 7 days |

This clears all personal scope and cursor fields, which is why the completed receipt holds no personal identifiers.
Sources: [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57)

Before any cleanup write, `authorize_account_erasure` checks that the durable operation scope matches and that the owner is in the disabled state. Deletion progress is read through `deletion_status`, which looks up only unexpired deletion receipts and reports progress without raw identifiers. Once a receipt passes its `expires_at`, it no longer counts toward progress.
Sources: [core/auth/deletion_service.py:1-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L1-L56)

On the task side, state changes are governed by revision fencing. Soft delete and write paths in `modules/tasks/public.py` check the revision before changing a task, and export pages are checked by `validate_export_fences` before results are returned. The summary of this file does not give the exact fence fields or the goal reconciliation rules.
