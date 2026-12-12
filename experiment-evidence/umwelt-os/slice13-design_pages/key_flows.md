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
- [core/auth/deletion_routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py)
- [modules/tasks/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py)
- [core/auth/deletion_service.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py)
- [core/auth/deletion_cleanup.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py)
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
- [modules/goals/tools.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py)
- [apps/web/src/modules/goals/goal-detail.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx)
- [apps/web/src/modules/goals/proposal-review.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx)
- [apps/web/src/modules/goals/goal-form.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx)
- [apps/web/src/modules/tasks/task-detail.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx)
- [apps/web/src/modules/tasks/task-form.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx)
- [apps/web/src/modules/account/change-password-dialog.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx)
- [apps/web/src/modules/account/account-deletion.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx)
- [apps/web/src/modules/account/deletion-api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts)
- [apps/web/src/modules/account/deletion-status.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx)
- [apps/web/src/modules/account/google-link.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx)
</details>

## Purpose and Scope

This page summarizes the main end-to-end behaviors of the system: UI actions, REST calls, data effects, guards, state transitions, and messaging across goals, tasks, auth, and account deletion. The system provides an owner-scoped workspace where users create, update, and delete strategic goals and tasks, and review and accept AI-proposed goal plans. It also handles account sign-in, session management, and resumable account deletion. Password and Google OAuth sign-in, along with account settings, support that workspace.

Sources: [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277), [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262), [apps/web/src/modules/goals/goal-detail.tsx:1-577](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L1-L577), [apps/web/src/modules/tasks/task-detail.tsx:1-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L1-L424), [core/auth/deletion_worker.py:1-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L1-L202)

Each section answers a different question. Entry Points shows where a flow starts: a UI action in the web app that calls the client API modules, an HTTP endpoint served by the core auth package or the goals and tasks modules, or background work that recovers account deletion. Main Flows walks through the steps a flow runs and what it changes, such as how the goal detail screen loads, refreshes, saves, and deletes a goal. Error Handling lists the guards that stop a flow, either by raising an HTTP status with a stable code or message, or by raising a domain exception that a route translates. State Changes explains how goal progress is derived from milestones and how the calculation behaves in edge cases.

Read the page as a description of the behavior shown in the source context. Where a docstring and the code differ, this page follows the code. For example, the progress calculation's docstring mentions task links, but the code reads only milestone `completed` flags. Use the related pages for the architecture, the core auth package, and the goals and tasks modules when you need more detail on the components involved.

## Entry Points

Flows start in three kinds of places: UI actions in the web app that call the client API modules, HTTP endpoints served by the core auth package and the goals and tasks modules, and background work that recovers account deletion.

Sources: [apps/web/src/modules/goals/goal-detail.tsx:1-577](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L1-L577); [apps/web/src/modules/tasks/task-detail.tsx:1-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L1-L424); [apps/web/src/modules/account/account-deletion.tsx:1-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L1-L196); [core/auth/deletion_worker.py:1-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L1-L202)

The goal and task HTTP entry points are listed below. Each row maps one endpoint to the handler that serves it.

| Entry point | Method and path | Handler |
|---|---|---|
| `list_goals` | GET `/api/v1/goals` | `list_goals` |
| `create_goal` | POST `/api/v1/goals` | `create_goal` |
| `get_goal` | GET `/api/v1/goals/{goal_id}` | `get_goal` |
| `update_goal` | PATCH `/api/v1/goals/{goal_id}` | `update_goal` |
| `delete_goal` | DELETE `/api/v1/goals/{goal_id}` | `delete_goal` |
| `accept_plan` | POST `/api/v1/goals/{goal_id}/accept-plan` | `accept_plan` |
| `list_tasks` | GET `/api/v1/tasks` | `list_tasks` |
| `create_task` | POST `/api/v1/tasks` | `create_task` |
| `get_task` | GET `/api/v1/tasks/{task_id}` | `get_task` |
| `update_task` | PATCH `/api/v1/tasks/{task_id}` | `update_task` |
| `delete_task` | DELETE `/api/v1/tasks/{task_id}` | `delete_task` |

Sources: [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63); [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87); [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107); [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123); [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145); [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167); [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64); [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119); [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139); [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155); [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177)

The auth and account endpoints are the other main group. Sign-in starts with `login` or `google_start`, and `google_callback` completes Google sign-in. Account deletion starts with `preview_account_deletion` and then `accept_account_deletion`, and the client polls `account_deletion_status`.

Sources: [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295); [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699); [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032); [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59); [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85); [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)

In the web app, the goal UI starts flows through `useGoalDetailController`, `GoalForm`, and `ProposalReview`, where `AcceptPlanButton` opens `ConfirmAcceptDialog`. The task UI starts flows through `TaskDetail`, `DeleteTaskDialog`, and `TaskForm`. The account UI starts flows through `ChangePasswordDialog`, `GoogleLink` with `useGoogleLinkController`, `AccountDeletionSection`, and `AccountDeletionStatus`. These components call the client functions `deleteGoal`, `updateGoal`, `acceptAccountDeletion`, and `readAccountDeletionStatus`.

Sources: [apps/web/src/modules/goals/goal-detail.tsx:29-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L29-L84); [apps/web/src/modules/goals/goal-form.tsx:300-324](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L300-L324); [apps/web/src/modules/goals/proposal-review.tsx:339-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L339-L436); [apps/web/src/modules/tasks/task-detail.tsx:327-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L327-L424); [apps/web/src/modules/tasks/task-form.tsx:230-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L230-L328); [apps/web/src/modules/account/change-password-dialog.tsx:27-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L27-L75); [apps/web/src/modules/account/google-link.tsx:53-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L53-L97); [apps/web/src/modules/account/account-deletion.tsx:138-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L138-L196); [apps/web/src/modules/account/deletion-status.tsx:88-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L88-L115); [apps/web/src/modules/goals/api.ts:55-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L55-L67); [apps/web/src/modules/account/deletion-api.ts:17-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L17-L27)

Background deletion recovery is the one non-request entry point. `recover_account_deletions` runs at sweep time and processes up to four pending operations. Each operation calls `process_account_deletion(ctx, operation_id)`, which advances one stage under a session advisory lock. When cleanup is complete, `finalize_account_erasure` removes the remaining sessions, Google identities, and owner record.

Sources: [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202); [core/auth/deletion_worker.py:60-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L60-L73); [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57)

```mermaid
graph TD
  UI[Account deletion UI] --> API[acceptAccountDeletion]
  API --> EP[POST /api/v1/auth/account/deletion]
  EP --> ACC[accept_account_deletion]
  SWEEP[Sweep job] --> REC[recover_account_deletions]
  REC --> PROC[process_account_deletion]
```

Sources: [apps/web/src/modules/account/deletion-api.ts:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L27-L27); [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85); [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202); [core/auth/deletion_worker.py:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L60-L60)

## Main Flows

### Goal detail and edit

The goal detail screen loads a goal through `getGoal`. `useGoalDetailController` reads the goal, and `refreshCurrentGoal` re-reads it after a change. `useGoalWriteMutations` calls `updateGoal` to save edits and `deleteGoal` to remove the goal, so the detail view always reflects the stored record after a write.

Sources: [apps/web/src/modules/goals/goal-detail.tsx:328-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L328-L328) [apps/web/src/modules/goals/goal-detail.tsx:360-360](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L360-L360) [apps/web/src/modules/goals/goal-detail.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L307-L307) [apps/web/src/modules/goals/goal-detail.tsx:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L289-L289)

The goal form calls `createGoal` for new goals and `updateGoal` for existing ones.

Sources: [apps/web/src/modules/goals/goal-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L287-L287) [apps/web/src/modules/goals/goal-form.tsx:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L277-L277)

On the service side, `create_goal` adds a new `Goal` row, and `delete_goal` removes it with `session.delete`.

Sources: [modules/goals/public.py:564-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L564-L581) [modules/goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829)

### Goal plan review and acceptance

`ProposalReview` reads the goal with `getGoal` and re-reads it through `refreshCurrentGoal` after review actions. When a plan is accepted, `accept_plan` replaces the goal's `milestones` with the accepted values. The goal's planning state is therefore updated by acceptance, not by a separate step.

Sources: [apps/web/src/modules/goals/proposal-review.tsx:358-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L358-L358) [apps/web/src/modules/goals/proposal-review.tsx:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L371-L371) [modules/goals/public.py:1089-1089](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1089-L1089)

`list_deadlines_within` reads goals that have deadlines inside a time window. It is a read-only query and changes no data.

Sources: [modules/goals/public.py:1240-1251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1240-L1251)

### Task create, update, and delete

`create_task_in_uow` checks for an existing task with `session.scalar` before it adds the new `Task` with `session.add(task)`. `update_task` increments `task.revision` on each update. `delete_task` first reads the task, then changes its fields by attribute assignment, which marks the task as removed.

Sources: [modules/tasks/public.py:416-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L416-L421) [modules/tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443) [modules/tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639) [modules/tasks/public.py:788-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L788-L794) [modules/tasks/public.py:831-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L832)

`_task_goal_locator` looks up the owning `goal_id` or the task `id` for a task, so the flow can find the goal that must be locked before linked data changes.

Sources: [modules/tasks/public.py:530-536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L530-L536) [modules/tasks/public.py:537-543](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L537-L543)

The agent tools in the tasks module map to the same service calls: `_list` calls `list_tasks`, `_create` calls `create_task`, `_update` calls `update_task`, and `_delete` calls `delete_task`.

Sources: [modules/tasks/tools.py:45-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L45-L45) [modules/tasks/tools.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L82-L82) [modules/tasks/tools.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L94-L94) [modules/tasks/tools.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L125-L125)

When a linked task changes, `reconcile_task_milestone` updates each affected goal once. It locks at most two goals, sets each linked milestone's `completed` value from the task state, recalculates `progress` unless `manual_progress` is set, and then increments `goal.revision`. It raises `GoalConflict` if the revision has reached the maximum.

Sources: [modules/goals/public.py:486-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L486-L537)

The goal agent tools (`_create`, `_get`, `_list`, `_update`, `_delete`) call the matching goal service functions in the same way.

Sources: [modules/goals/tools.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L115-L115) [modules/goals/tools.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L76-L76) [modules/goals/tools.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L63-L63) [modules/goals/tools.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L127-L127) [modules/goals/tools.py:146-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L146-L146)

### Sign-in and session handling

`_login_verify` reads the `Owner` by email (`session.scalar`, with an `session.execute` fallback) and creates an `AuthSession` with `session.add`. Before admission, `lock_account_admission` reads the owner and any existing session under a lock.

Sources: [core/auth/routes.py:355-355](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L355-L355) [core/auth/routes.py:366-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L366-L366) [core/auth/routes.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L414-L414) [core/auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [core/auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263)

For each request, `_account_session` refreshes `row.last_seen_at` only when more time than `_LAST_SEEN_TOUCH_SECONDS` has passed since the last touch. `revalidate_account_session` reads the stored session again. The `auth_session` route updates `row.csrf_hash` when it issues a CSRF token, and `logout` deletes the `AuthSession`.

Sources: [core/auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132) [core/auth/public.py:141-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L141-L147) [core/auth/routes.py:1160-1160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1160-L1160) [core/auth/routes.py:1180-1180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1180-L1180) [core/auth/routes.py:1196-1196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1196-L1196)

`reauthenticate` sets `auth_session.reauthenticated_at` to the current UTC time, which is what allows sensitive actions to proceed.

Sources: [core/auth/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L646-L646)

### Password change

`change_password` hashes the new password with `hash_password` and writes it to `owner.password_hash`. It then deletes the existing `AuthSession` rows and creates a new `AuthSession`.

Sources: [core/auth/routes.py:676-676](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L676-L676) [core/auth/routes.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L677-L677) [core/auth/routes.py:680-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L680-L688)

### Google sign-in and linking

The Google login branch reads the `GoogleIdentity` linked to the external identity. The link branch reads the identity too. When no identity exists, it adds one. When the owner's email matches the Google email, it sets `owner.email_verified_at` to the current UTC time. It also updates `identity.email` and deletes the session cookie (`await session.delete(auth)`). `google_unlink` deletes the identity.

## Error Handling

Guards in the flows stop a request by raising an HTTP status with a stable code or message, or by raising a domain exception that a route translates. The table lists the main guards and their results.

| Guard | Trigger | Result |
|---|---|---|
| `_account_session` | Missing, expired, or idle-timed-out token, or no active account | 401 "Authentication required" |
| `_require_recent_reauthentication` | Owner password check missing or older than five minutes | 403 "Reauthentication required" |
| `_csrf_signature` | CSRF signing secret not configured | 503 "CSRF protection is not configured" |
| `_raise_if_owner_lock_busy` | PostgreSQL `55P03` nowait lock contention | 409 "Authentication state changed; retry the request" |
| `_lock_auth_session` | Session missing, owned by another owner, or expired | 401 "Authentication required" |
| `_call` (tasks routes) | `TaskMissing`, `TaskConflict`, or `ValueError` | 404 `task_not_found`, 409 with the conflict code, or 422 `invalid_task_request` |

Session guards fail closed. `_account_session` returns 401 when the token is missing, the row is absent or expired, the session has been idle longer than `session_idle_hours`, or `get_active_account` returns no account. Authentication does not grant data access; scoped operations still apply their own checks.

Sources: [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146); [core/auth/public.py:57-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L57-L109)

Reauthentication is time-boxed. Sensitive owner actions require a successful password check within the preceding five minutes. If that check is missing, older than five minutes, or has a negative age, the flow stops with 403 and the client must reauthenticate.

Sources: [core/auth/routes.py:425-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L425-L430)

Lock contention is retryable. `_lock_auth_session` takes the auth row with `nowait`. When PostgreSQL reports SQLSTATE `55P03`, `_raise_if_owner_lock_busy` returns 409 so the client can retry the request.

Sources: [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146), [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60), [core/auth/routes.py:425-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L425-L430), [core/auth/routes.py:433-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L433-L441), [core/auth/routes.py:475-493](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L475-L493), [modules/tasks/routes.py:39-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L39-L60)

Goal writes use revision fences. `update_goal` and `delete_goal` raise `GoalConflict` with code `stale_revision` when the expected revision differs from the stored revision, and with `revision_exhausted` once the revision reaches `MAX_REVISION`. `update_goal` also raises `ValueError` when `title` or `status` is cleared, or when the combined milestone, task, and entity references exceed 100. In `delete_goal`, a `TaskConflict` from `detach_goal_tasks` is re-raised as `GoalConflict`, so the goal is not deleted.

Sources: [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726); [modules/goals/public.py:794-836](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L794-L836)

Task writes stop on revision, date, and reference rules. `update_task` rejects a stale revision and rejects requests that set both `due_date` and `due_at`, clear `title`, or set `completed_at` on a task that is not `done`. If milestone reconciliation raises `GoalConflict`, the task update rolls back and raises `TaskConflict`. `delete_task` raises `TaskConflict` for a stale or exhausted revision. `create_task_in_uow` raises `task_id_conflict` when the server-generated accepted-plan task ID is already in use, and `ValueError` for an invalid idempotency scope. `list_tasks` raises `ValueError` for an invalid IANA timezone.

Sources: [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665); [modules/tasks/public.py:776-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L776-L853); [modules/tasks/public.py:390-445](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L390-L445); [modules/tasks/public.py:736-773](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L736-L773)

Entity references must be current. `validate_entity_references_for_write` converts a `LookupError` from the entity owner into `ValueError("entity_ids must identify current canonical entities")`. The task routes then return 422. `update_goal` runs the same check for goal entity references.

Sources: [modules/tasks/public.py:340-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L340-L365); [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726)

Account erasure stops on unauthorized scope. `authorize_account_erasure` raises `PermissionError` when the deletion operation is missing or not in `queued`, `running`, or `failed` status, when the owner is not `disabled`, or when the workspace owner check fails. Failed operations stay retryable. On the client, the deletion status view shows a "no receipt" message for a 404 and a generic unavailable message for other query errors, with a retry action unless the status is `succeeded`.

Sources: [core/auth/deletion_service.py:15-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L15-L39); [apps/web/src/modules/account/deletion-status.tsx:66-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L66-L85)

Missing goals are reported in the UI. `get_goal` raises `GoalMissing` when the goal is not in the caller's workspace. The goal detail and goal form screens catch the failure in `refreshCurrentGoal`, then show a message chosen by `ownerFailureKey`, either `goal.ownerMissing` or `goal.readFailed`.

Sources: [modules/goals/public.py:729-748](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L729-L748); [apps/web/src/modules/goals/goal-detail.tsx:355-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L355-L366); [apps/web/src/modules/goals/goal-form.tsx:375-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L375-L387)

## State Changes

`_calculate_progress` returns `0.0` when a goal has no milestones. Otherwise it counts milestones whose `completed` flag is `True`, multiplies by 100, divides by the total milestone count, and rounds to one decimal place. For example, completing 1 of 4 milestones gives 25.0. The docstring mentions task links, but the code shown reads only the milestone `completed` flags.

Sources: [modules/goals/public.py:296-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L296-L302)

Goal writes start by locking the goal row. `_lock_goal` selects the `Goal` row matching both `goal_id` and the caller's `workspace_id`, applies `with_for_update()` and `populate_existing`, and uses this lock as the first domain lock. If no row matches, it raises `GoalMissing` and the change does not proceed.

Sources: [modules/goals/public.py:383-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L383-L402)

Task changes run through the tasks facade. Create and update reconcile the linked goal and validate entity and goal references before writing. Deletes are soft deletes guarded by revision fencing, so a stale revision is rejected rather than silently overwriting the task. Export pages are also fenced and validated per owner scope.

Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125)

Agent goal writes do not change state directly. `goals.create`, `goals.update`, and `goals.delete` are approval-gated. Their handlers run through the approved-write lifecycle and call the goals service only after that lifecycle admits the write.

Sources: [modules/goals/tools.py:156-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L156-L253)

Account erasure has an explicit state gate. `authorize_account_erasure` checks the durable operation scope and confirms the owner is disabled before any cleanup write runs. Progress is reported through `deletion_status`, which reads unexpired deletion receipts and projects progress without raw identifiers.

```mermaid
graph TD
A[Deletion accepted] --> B[Owner disabled]
B --> C[authorize_account_erasure passes]
C --> D[Cleanup writes]
D --> E[Unexpired deletion receipt]
E --> F[deletion_status projects progress]
```

Sources: [core/auth/deletion_service.py:15-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L15-L39), [core/auth/deletion_service.py:42-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L42-L49)

Write requests that fail authentication or authorization leave state unchanged. Protected dependencies return the authenticated session or raise `HTTPException` with 401 or 403. Write requests also pass origin and CSRF checks before reaching any domain code.

Sources: [core/auth/dependencies.py:63-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L63-L77)

Goal REST writes map domain exceptions to HTTP responses through a shared helper, so a failed domain transition returns an error response and does not leave a partial goal change. Plan acceptance is idempotent, so repeating an accepted plan request does not apply the plan a second time.

Sources: [modules/goals/routes.py:38-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L38-L59), [modules/goals/routes.py:107-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L107-L119)
