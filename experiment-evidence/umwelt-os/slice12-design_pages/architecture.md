# Architecture

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [modules/goals/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py)
- [modules/tasks/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py)
- [core/auth/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py)
- [core/auth/dependencies.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py)
- [core/auth/models.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py)
- [core/auth/deletion_service.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py)
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
- [core/auth/deletion_cleanup.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py)
- [core/auth/deletion_auxiliary.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py)
- [core/auth/deletion_models.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py)
- [modules/goals/models.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py)
- [modules/tasks/models.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py)
- [modules/goals/descriptor.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py)
- [modules/tasks/descriptor.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py)
- [modules/goals/erasure.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py)
- [modules/tasks/erasure.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py)
- [apps/web/src/modules/goals/api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts)
- [apps/web/src/modules/tasks/api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts)
</details>

## Purpose and Scope

The repository is divided into a web frontend in `apps/web` and three backend modules: `core/auth`, `modules/goals`, and `modules/tasks`. Each backend module exposes a public entry point or facade, and internal details such as session persistence stay private to the module.

Sources: [Components]()

The frontend does not reach into backend modules directly, so the HTTP interface is the only dependency boundary between the two parts.

Sources: [Dependencies]()

Within the backend, dependencies are kept inside each module. The goals module stores its data through the private SQLAlchemy model `Goal`, which is not exposed outside the module. Other parts of the system reach goal data only through the module's public interface.

Sources: [modules/goals/models.py:1-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L1-L112)

The page refers to that table rather than repeating it.

Sources: [Endpoints]()

## Components

The repository has a web frontend in `apps/web` and backend modules under `core/auth`, `modules/goals`, and `modules/tasks`. This section describes the responsibilities behind those calls rather than redrawing them.

The web client's goal and task API wrappers are thin. `apps/web/src/modules/goals/api.ts` exposes `fetchGoals`, `getGoal`, `createGoal`, `updateGoal`, `deleteGoal`, and `acceptPlan`, and each builds a request against `/api/v1/goals` through `apiRequest`. Mutating calls attach CSRF headers. `apps/web/src/modules/tasks/api.ts` follows the same pattern for `fetchTasks`, `getTask`, `fetchTasksByIds`, `createTask`, `updateTask`, and `deleteTask` under `/api/v1/tasks`.

Sources: [apps/web/src/modules/goals/api.ts:5-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L5-L14); [apps/web/src/modules/goals/api.ts:17-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L17-L19); [apps/web/src/modules/goals/api.ts:43-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L43-L52); [apps/web/src/modules/goals/api.ts:55-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L55-L64); [apps/web/src/modules/goals/api.ts:67-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L67-L75); [apps/web/src/modules/goals/api.ts:78-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L78-L87); [apps/web/src/modules/tasks/api.ts:21-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L21-L30); [apps/web/src/modules/tasks/api.ts:33-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L33-L35); [apps/web/src/modules/tasks/api.ts:38-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L38-L38); [apps/web/src/modules/tasks/api.ts:59-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L59-L68); [apps/web/src/modules/tasks/api.ts:71-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L71-L80); [apps/web/src/modules/tasks/api.ts:83-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L83-L91)

On the React side, the goal and task screens delegate their server state to controller hooks. `useGoalWriteMutations` and `useGoalDetailController` sit in `goal-detail.tsx`, `usePlanAcceptance` handles plan review in `proposal-review.tsx`, and `useTaskListQuery`, `useTaskToggle`, `useTaskSaveMutation`, and `useTaskDeleteMutation` cover the task list, status toggle, and editing. Each screen refreshes its current item with a local `refreshCurrentGoal` or `refreshCurrentTask` helper.

Sources: [apps/web/src/modules/goals/goal-detail.tsx:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L273-L273); [apps/web/src/modules/goals/goal-detail.tsx:326-326](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L326-L326); [apps/web/src/modules/goals/goal-detail.tsx:355-355](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L355-L355); [apps/web/src/modules/goals/proposal-review.tsx:249-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L249-L249); [apps/web/src/modules/goals/proposal-review.tsx:366-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L366-L366); [apps/web/src/modules/tasks/task-list.tsx:275-275](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L275-L275); [apps/web/src/modules/tasks/task-list.tsx:345-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L345-L345); [apps/web/src/modules/tasks/task-form.tsx:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L184-L184); [apps/web/src/modules/tasks/task-form.tsx:269-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L269-L269); [apps/web/src/modules/tasks/task-detail.tsx:268-268](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L268-L268)

The backend modules expose a public facade in each `public.py` file, and other modules call only that facade. `modules/goals/public.py` provides `get_goal`, `list_goals`, and `delete_goal`. `delete_goal` admits the owner, locks the goal, checks the revision fence, and then lazily imports `modules.tasks.public` to call `detach_goal_tasks` before deleting the goal. `modules/tasks/public.py` provides `create_task`, `create_task_in_uow`, and `delete_task`. `create_task_in_uow` is the write path used by goal acceptance while the goal fence is held. `delete_task` soft-deletes the task and then calls `reconcile_task_milestone` in the goals facade, so the two modules call each other only through their public entry points.

Sources: [modules/goals/public.py:729-748](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L729-L748); [modules/goals/public.py:751-791](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L751-L791); [modules/goals/public.py:794-836](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L794-L836); [modules/tasks/public.py:390-445](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L390-L445); [modules/tasks/public.py:776-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L776-L853)

Within `modules/tasks/public.py`, the facade also contains the owner-scoped export and validation path. It covers `export_page` with fence validation, `validate_export_fences`, and the cursor encode and decode helpers, and it provides `list_due_within` for the automations sweep. The file re-exports `register_task_tools` lazily, so agent tool access reaches tasks through this facade. Goal-side reconciliation uses `_reconcile_goal` and `_task_rows_for_goal`, both private to the goals module.

Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125); [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114); [modules/tasks/public.py:132-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L132-L139); [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208); [modules/tasks/public.py:211-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L211-L262); [modules/goals/public.py:453-453](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L453-L453); [modules/goals/public.py:473-473](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L473-L473)

Account lifecycle work sits in `core/auth`, which runs separately from the goal and task modules. The `core/auth/deletion_worker.py` file recovers account erasure durably. `recover_account_deletions` runs at sweep time and drives up to four pending operations through `process_account_deletion`, which advances one stage under a session advisory lock. Only after workspace cleanup does `finalize_account_erasure` remove the sessions, Google identities, and owner record, or reset bootstrap account 1 to a tombstone. If the advisory lock is not acquired, `process_account_deletion` returns `False` without raising. The deletion receipt is stored as `AccountDeletionOperation` in `core/auth/deletion_models.py`, and `receipt_operation` in `core/auth/deletion_service.py` looks it up without revealing whether an account exists.

Sources: [core/auth/deletion_worker.py:1-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L1-L202); [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57); [core/auth/deletion_worker.py:60-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L60-L163); [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202); [core/auth/deletion_models.py:1-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L1-L46); [core/auth/deletion_service.py:42-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L42-L49)

Each domain module also declares its own account-erasure participation. `modules/goals/erasure.py` defines `ERASURE_TABLES` as `("goals",)` and builds `ERASURE_OWNER` from it, while `modules/tasks/erasure.py` declares `("tasks",)`. The goals descriptor sets `erasure_order` to 60. The erasure coordinator uses these declarations, but callers must validate the persisted deletion operation before acting on them. The deletion cleanup path reaches the modules through `erase_account_data` and `_erase_shared_stage` in `core/auth/deletion_cleanup.py`.

Sources: [modules/goals/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L1-L14); [modules/goals/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L12-L12); [modules/goals/descriptor.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L39-L39); [modules/tasks/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L12-L12); [modules/tasks/descriptor.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L12); [modules/tasks/descriptor.py:14-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L14-L14); [core/auth/deletion_cleanup.py:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L91-L91); [core/auth/deletion_cleanup.py:181-181](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L181-L181)

```mermaid
graph TD
  subgraph u0["apps"]
    c0["apps/web/locales/en-us"]
    c1["apps/web/src/modules/account"]
    c2["apps/web/src/modules/goals"]
    c3["apps/web/src/modules/tasks"]
  end
  subgraph u1["core"]
    c4["core/auth"]
  end
  subgraph u2["modules"]
    c5["modules/goals"]
    c6["modules/tasks"]
  end
  c2 -->|1| c3
  c5 -->|13| c6
  c6 -->|1| c4
  c6 -->|7| c5
```

## Dependencies

The web frontend depends on the backend only through HTTP. Its goal client calls the goal endpoints, and its task client calls the task endpoints.

Sources: [apps/web/src/modules/goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13), [apps/web/src/modules/tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29)

The account screens depend on the auth and settings endpoints. The deletion flow reads the export snapshot before it accepts the deletion, and the password dialog and preferences dialog each call their own endpoint.

Sources: [apps/web/src/modules/account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52), [apps/web/src/modules/account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39), [apps/web/src/modules/account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408)

On the backend, the account check depends on the application settings (`multi_workspace_enabled`) and on workspace context resolution. The goals module depends on the tasks facade.

Sources: [core/auth/public.py:57-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L57-L109)

## Endpoints

This repository provides 36 HTTP endpoints across authentication and sessions, owner setup, Google linking, account deletion, goals, and tasks. The table lists each method, path, and handler, so this section groups the endpoints by resource and does not repeat the table.

Authentication and session endpoints are served from `core/auth/routes.py`. `csrf` issues the CSRF token that protected requests need. `login` and `logout` start and end a session, and `reauthenticate` re-verifies the user before a sensitive action. `change_password` updates the password. `auth_session` returns the current session, and `list_sessions` lists the user's sessions. Sessions can be revoked one at a time with `revoke_session` (`DELETE /api/v1/auth/sessions/{session_id}`) or in bulk with `revoke_other_sessions`.

Sources: [core/auth/routes.py:234-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L1257), [core/auth/deletion_routes.py:58-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L137), [modules/goals/routes.py:62-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L166), [modules/tasks/routes.py:63-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L176), [core/auth/routes.py:286-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L295), [core/auth/routes.py:630-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L651), [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154), [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187), [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209), [core/auth/routes.py:1237-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1257)

Owner setup endpoints also live in `core/auth/routes.py`. `setup_status` (`GET /api/v1/auth/setup-status`) reports whether initial setup is complete, and `create_owner` (`POST /api/v1/auth/setup`) creates the owner account during bootstrap.

Sources: [core/auth/routes.py:234-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L242)

Google linking endpoints are `google_status` (`GET /api/v1/auth/google/status`), `google_start` (`POST /api/v1/auth/google/start`), `google_callback` (`GET /api/v1/auth/google/callback`), and `google_unlink` (`POST /api/v1/auth/google/unlink`). Together they report link status, start the OAuth flow, handle the callback, and remove a linked Google identity.

Sources: [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618), [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699), [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032), [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)

Account deletion endpoints are in `core/auth/deletion_routes.py`. `preview_account_deletion` (`GET /api/v1/auth/account/deletion-preview`) shows the effects of deleting the account before the user commits. `accept_account_deletion` (`POST /api/v1/auth/account/deletion`) accepts the deletion, and `account_deletion_status` (`GET /api/v1/auth/account/deletion-status`) reports its progress.

Sources: [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59), [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85), [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)

Goal endpoints are in `modules/goals/routes.py`. `list_goals` and `create_goal` operate on the collection at `/api/v1/goals`. `get_goal`, `update_goal` (PATCH), and `delete_goal` (DELETE) operate on `/api/v1/goals/{goal_id}`. `accept_plan` (`POST /api/v1/goals/{goal_id}/accept-plan`) accepts an AI-proposed plan for a goal.

Sources: [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63), [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87), [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107), [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123), [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145), [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167)

Task endpoints are in `modules/tasks/routes.py`. `list_tasks` and `create_task` operate on `/api/v1/tasks`. `get_task`, `update_task` (PATCH), and `delete_task` (DELETE) operate on `/api/v1/tasks/{task_id}`.

Sources: [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64), [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119), [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139), [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155), [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177)

| Method | Path | Handler | Source |
|---|---|---|---|
| DELETE | /api/v1/auth/sessions/{session_id} | revoke_session | [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) |
| DELETE | /api/v1/goals/{goal_id} | delete_goal | [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145) |
| DELETE | /api/v1/tasks/{task_id} | delete_task | [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177) |
| GET | /api/v1/auth/account/deletion-preview | preview_account_deletion | [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) |
| GET | /api/v1/auth/account/deletion-status | account_deletion_status | [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) |
| GET | /api/v1/auth/csrf | csrf | [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) |
| GET | /api/v1/auth/google/callback | google_callback | [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) |
| GET | /api/v1/auth/google/status | google_status | [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) |
| GET | /api/v1/auth/session | auth_session | [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) |
| GET | /api/v1/auth/sessions | list_sessions | [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) |
| GET | /api/v1/auth/setup-status | setup_status | [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) |
| GET | /api/v1/goals | list_goals | [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63) |
| GET | /api/v1/goals/{goal_id} | get_goal | [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107) |
| GET | /api/v1/tasks | list_tasks | [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64) |
| GET | /api/v1/tasks/{task_id} | get_task | [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139) |
| PATCH | /api/v1/goals/{goal_id} | update_goal | [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123) |
| PATCH | /api/v1/tasks/{task_id} | update_task | [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155) |
| POST | /api/v1/auth/account/deletion | accept_account_deletion | [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85) |
| POST | /api/v1/auth/google/start | google_start | [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) |
| POST | /api/v1/auth/google/unlink | google_unlink | [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) |
| POST | /api/v1/auth/login | login | [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) |
| POST | /api/v1/auth/logout | logout | [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) |
| POST | /api/v1/auth/password | change_password | [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651) |
| POST | /api/v1/auth/reauthenticate | reauthenticate | [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) |
| POST | /api/v1/auth/sessions/revoke-others | revoke_other_sessions | [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) |
| POST | /api/v1/auth/setup | create_owner | [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) |
| POST | /api/v1/goals | create_goal | [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87) |
| POST | /api/v1/goals/{goal_id}/accept-plan | accept_plan | [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167) |
| POST | /api/v1/tasks | create_task | [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119) |

## Data and Persistence

The goals module stores its data in the `goals` table, mapped by the private SQLAlchemy model `Goal`. The model holds goal tracking data such as progress, status, milestones, and accepted proposals. Its JSONB fields and database check and unique constraints are defined in that model.
Sources: [modules/goals/models.py:1-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L1-L112)

`create_goal` writes each new `Goal` with `workspace_id`, `owner_id`, an initial `revision` of 1, and milestones and entity IDs stored as JSON values. `update_goal` checks `expected_revision` against the stored revision before it writes, and it increments the revision on each commit.
Sources: [modules/goals/public.py:540-592](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L540-L592) [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726)

Plan acceptance is recorded on the goal itself. `accept_plan` appends a manifest entry to `goal.accepted_proposals` containing the `proposal_id`, a `content_hash`, the created `task_ids`, the `milestone_ids`, and the `accepted_goal_revision`. A repeated proposal with the same ID is replayed from this stored manifest rather than creating tasks again.
Sources: [modules/goals/public.py:1036-1123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1036-L1123)

The tasks module stores its records in the `Task` model. The model tracks the lifecycle states inbox, todo, in_progress, blocked, done, and cancelled, and supports optimistic revisions. It also keeps a deletion tombstone so that accepted proposal identities can still be replayed after a task leaves normal views. Workspace identity is mandatory on every task. `list_tasks` reads only rows where `workspace_id` matches the caller's scope and `deleted_at` is null.
Sources: [modules/tasks/models.py:26-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L34) [modules/tasks/public.py:736-773](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L736-L773)

The auth layer's ORM models cover owner accounts, persisted owner sessions, and Google identity links. Constraints and indexes enforce normalized emails, valid account states, and workspace ownership. Session persistence stays inside this module, and other parts reach it only through the public facade in `core/auth/public.py`. `revalidate_account_session` checks the session token hash, its owner, and its expiry, and then confirms that the account is active.
Sources: [core/auth/models.py:1-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L1-L100) [core/auth/public.py:129-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L129-L156)

Account deletion is tracked in `AccountDeletionOperation` records. These records move through the statuses queued, running, failed, and succeeded. A recovery sweep retries non-succeeded operations, runs at most four stages per sweep, and keeps failed records with their original authority. Succeeded records expire after seven days and are then removed.
Sources: [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202)

Erasure of account data runs as resumable stages: auxiliary, remote, graph, storage, shared, database, references, and verify. Each stage returns an `ErasureProgress` checkpoint. The tables that each module owns are listed in `account_erasure_tables`. The tasks module declares its own table tuple for this purpose. Before any owner cleanup write, `authorize_account_erasure` requires that the operation is still in progress and that the owner account is disabled.
Sources: [core/auth/deletion_cleanup.py:1-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L1-L240) [modules/tasks/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L1-L14) [core/auth/deletion_service.py:15-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L15-L39)

Redis caches, OAuth cleanup state, and in-process discovery hints are erased in bounded SCAN pages. This runs after the PostgreSQL checkpoint phase. The operation cursor stores only the numeric SCAN position and a checkpoint marker, and no account data.
Sources: [core/auth/deletion_auxiliary.py:54-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L54-L109)

Goal reads in the web UI go through `getGoal`. The `ProposalReview` component reads a goal when it loads, and it reads again through `refreshCurrentGoal`. The `list_deadlines_within` query reads goals with near deadlines.
Sources: [apps/web/src/modules/goals/proposal-review.tsx:358-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L358-L358) [apps/web/src/modules/goals/proposal-review.tsx:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L371-L371) [modules/goals/public.py:1240-1251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1240-L1251)

## Cross-cutting Concerns

Authorization is enforced at the route level through guards. Account-deletion preview requires the `require_account` guard, while accepting the deletion requires `require_account_write`. Both guards are declared on the deletion routes, and the deletion preview is read-only.

Sources: [core/auth/deletion_routes.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L62-L62) [core/auth/deletion_routes.py:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L89-L89)

Goal routes split access by action. `list_goals` and `get_goal` require the workspace observer read permission. `create_goal`, `update_goal`, `delete_goal`, and `accept_plan` require the workspace write permission.

Sources: [modules/goals/routes.py:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L65-L65) [modules/goals/routes.py:90-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L90-L90) [modules/goals/routes.py:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L108-L108) [modules/goals/routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L127-L127) [modules/goals/routes.py:148-148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L148-L148) [modules/goals/routes.py:171-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L171-L171)

Task routes follow the same split. `list_tasks` and `get_task` require the observer read permission, and `create_task`, `update_task`, and `delete_task` require the workspace write permission.

Sources: [modules/tasks/routes.py:66-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L66-L66) [modules/tasks/routes.py:122-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L122-L122) [modules/tasks/routes.py:140-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L140-L140) [modules/tasks/routes.py:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L159-L159) [modules/tasks/routes.py:180-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L180-L180)

Session and account routes use the account and account write actions. `list_sessions` requires account access. `logout`, `reauthenticate`, `change_password`, `google_unlink`, `revoke_session`, and `revoke_other_sessions` require account write access.

Sources: [core/auth/routes.py:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L634-L634) [core/auth/routes.py:655-655](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L655-L655) [core/auth/routes.py:1136-1136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1136-L1136) [core/auth/routes.py:1191-1191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1191-L1191) [core/auth/routes.py:1210-1210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1210-L1210) [core/auth/routes.py:1240-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1240-L1240) [core/auth/routes.py:1260-1260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1260-L1260)

The web UI mirrors these rules for task controls. In the task list, the completion checkbox is disabled for administrator viewers and while a toggle mutation is pending. In the task detail view, the edit form and delete dialog are guarded for non-admin viewers.

Sources: [apps/web/src/modules/tasks/task-list.tsx:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L184-L184) [apps/web/src/modules/tasks/task-detail.tsx:357-357](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L357-L357) [apps/web/src/modules/tasks/task-detail.tsx:405-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L405-L405)

Agent tool writes are controlled by configuration rather than a route guard. The task write tools are registered under the `tasks.write` permission.

Sources: [modules/tasks/tools.py:162-162](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L162-L162)

Data access is filtered by owner workspace and soft-delete state. `update_task` loads the task only when `Task.workspace_id` matches `scope.workspace_id` and `Task.deleted_at` is null. The function also takes row locks and rejects stale writes through `expected_revision`.

Sources: [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665)

Concurrency is handled by ordering locks. `update_task` acquires goal locks first, then the task row with `with_for_update`, then sorted entity-owner fences. It increments `revision` on success and commits through `commit_with_replay` with the access fence.

Sources: [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665)

Configuration values set limits and lifetimes across components. Authentication uses `SESSION_COOKIE` (`bbd_session`) and `CSRF_MAX_AGE_SECONDS` (600). Login throttling uses `_LOGIN_FREE_FAILURES` (3), `_LOGIN_FAILURE_WINDOW_SECONDS` (3600), and `_LOGIN_MAX_BACKOFF_SECONDS` (900). `OWNER_LOCK_WAIT_SECONDS` is 3.0.

Sources: [core/auth/dependencies.py:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L18) [core/auth/dependencies.py:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L20-L20) [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67) [core/auth/routes.py:176-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L178)

Deletion receipts and export limits are also configured. The receipt cookie is `bbd_account_deletion` with a lifetime of `RECEIPT_SECONDS` (7 × 24 × 3600). Goal exports use `GOAL_EXPORT_PAGE_BYTES` (16,777,216), and revisions are capped by `MAX_REVISION` (9,007,199,254,740,991).

Sources: [core/auth/deletion_routes.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L31) [core/auth/deletion_routes.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L33-L33) [modules/goals/public.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L115)

Erasure is configured per module. The tasks module erases the `tasks` table, and the goals module erases `goals` with an `erasure_order` of 60.

Sources: [modules/tasks/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L12-L12) [modules/goals/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L12-L12) [modules/goals/descriptor.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L39-L39)
