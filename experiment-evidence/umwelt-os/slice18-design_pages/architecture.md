# Architecture

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [modules/goals/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py)
- [modules/tasks/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py)
- [core/auth/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py)
- [core/auth/dependencies.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py)
- [core/auth/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py)
- [modules/goals/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py)
- [modules/tasks/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py)
- [modules/goals/descriptor.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py)
- [modules/tasks/descriptor.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py)
- [modules/goals/models.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py)
- [modules/tasks/models.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py)
- [core/auth/models.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py)
- [core/auth/deletion_cleanup.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py)
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
- [apps/web/src/modules/goals/api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts)
- [apps/web/src/modules/tasks/api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts)
</details>

## Purpose and Scope

The generated component diagram shows the web UI modules, backend feature modules, and core auth package, along with the calls between them.

Sources: [modules/goals/models.py:1-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L1-L112)

## Components

The repository splits into web UI modules, backend feature modules, and a shared core auth package. The generated component diagram shows these parts and the calls between them, so this section describes the calls rather than redrawing the diagram.

The web UI modules for goals and tasks each have a client wrapper. In `apps/web/src/modules/goals/api.ts`, functions such as `fetchGoals`, `updateGoal`, `deleteGoal`, and `acceptPlan` build requests to `/api/v1/goals` through `apiRequest`, and mutating calls attach CSRF headers. The tasks wrapper in `apps/web/src/modules/tasks/api.ts` follows the same pattern for `fetchTasks`, `createTask`, `updateTask`, and `deleteTask` against `/api/v1/tasks`.

Sources: [apps/web/src/modules/goals/api.ts:1-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L1-L87); [apps/web/src/modules/tasks/api.ts:1-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L1-L91)

The backend goals and tasks modules follow the same layering. Their REST routes in `modules/goals/routes.py` and `modules/tasks/routes.py` validate input, apply workspace dependencies, and delegate to each module's public facade. The routes translate domain exceptions into HTTP errors. The facades in `modules/goals/public.py` and `modules/tasks/public.py` hold the owner-scoped read and write logic, including `get_goal`, `list_goals`, `delete_goal`, `create_task_in_uow`, and `delete_task`.

Sources: [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185); [modules/tasks/routes.py:1-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L1-L195); [modules/goals/public.py:729-836](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L729-L836); [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125)

The goals and tasks facades call each other in both directions. `delete_goal` imports the tasks facade and calls `detach_goal_tasks` before it deletes the goal. `delete_task` imports the goals facade and calls `reconcile_task_milestone` when the task belongs to a goal. Goal and task deletes both use revision fencing, so a stale expected revision raises a conflict instead of applying the write.

Sources: [modules/goals/public.py:794-836](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L794-L836); [modules/tasks/public.py:776-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L776-L853)

The core auth package handles authentication, sessions, and account lifecycle, and it is shared across features. `core/auth/routes.py` provides the auth API for owner setup, password login, Google OAuth, reauthentication, and session management. Its helpers manage CSRF tokens, audit logging, and login throttling. Account-level locking is done in `lock_account_lifecycle` in `core/auth/public.py`, which takes owner row locks in ascending ID order before checking the actor's live session and CSRF hash.

Sources: [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277); [core/auth/public.py:300-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L300-L349)

Account deletion is handled by `core/auth/deletion_worker.py`. `finalize_account_erasure` runs after workspace cleanup. It removes the account's sessions and Google identities, then deletes the owner record or resets bootstrap account 1 to a tombstone. `recover_account_deletions` runs at sweep time and advances pending operations through `process_account_deletion`. Authorization for each erasure step is checked by `authorize_account_erasure` in `core/auth/deletion_service.py`.

Sources: [core/auth/deletion_worker.py:1-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L1-L202); [core/auth/deletion_service.py:15-15](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L15-L15)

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

The web UI goals module depends on the backend goals REST API through its client wrapper. It calls `fetchGoals` (GET `/api/v1/goals`), `getGoal` (GET `/api/v1/goals/{id}`), `createGoal` (POST `/api/v1/goals`), `updateGoal` (PATCH `/api/v1/goals/{id}`), `deleteGoal` (DELETE `/api/v1/goals/{id}`), and `acceptPlan` (POST `/api/v1/goals/{id}/accept-plan`).

Sources: [apps/web/src/modules/goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13); [apps/web/src/modules/goals/api.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L18-L18); [apps/web/src/modules/goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44); [apps/web/src/modules/goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56); [apps/web/src/modules/goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69); [apps/web/src/modules/goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)

The web UI tasks module depends on the backend tasks REST API in the same way. It calls `fetchTasks` (GET `/api/v1/tasks`), `getTask` (GET `/api/v1/tasks/{id}`), `createTask` (POST `/api/v1/tasks`), `updateTask` (PATCH `/api/v1/tasks/{id}`), and `deleteTask` (DELETE `/api/v1/tasks/{id}`).

Sources: [apps/web/src/modules/tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29); [apps/web/src/modules/tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34); [apps/web/src/modules/tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60); [apps/web/src/modules/tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72); [apps/web/src/modules/tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)

The web UI account module depends on several backend endpoints outside its own folder. The account deletion intro calls GET `/api/v1/exports/json`, and the deletion API wrapper calls POST `/api/v1/auth/account/deletion`. The change-password dialog calls POST `/api/v1/auth/password`, and the preferences dialog calls PUT `/api/v1/settings/preferences`.

Sources: [apps/web/src/modules/account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52); [apps/web/src/modules/account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40); [apps/web/src/modules/account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39); [apps/web/src/modules/account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408)

The core auth package depends on the application's `Settings` object, which it reads from `request.app.state.settings` to get the idle-session limit and the multi-workspace rollout flag. It also depends on the `session_idle_hours` setting and the `SESSION_COOKIE` (`bbd_session`) and `CSRF_MAX_AGE_SECONDS` (600) constants.

Sources: [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146); [core/auth/dependencies.py:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L18); [core/auth/dependencies.py:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L20-L20)

The core auth package also depends on persistence and workspace resolution. The `get_active_account` check reads the `Owner` record, normalizes the email with `normalize_account_email`, and calls `resolve_workspace_context` to confirm owner membership in the default workspace. Token lookup uses the `AuthSession` record keyed by a hash from `_hash`.

Sources: [core/auth/public.py:57-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L57-L109); [core/auth/dependencies.py:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L44-L44); [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218)

The goals backend depends on the tasks backend. `reconcile_task_milestone` imports `modules.tasks.public` at call time and calls its `linked_task_completion` function to compute each linked task's completion state before it updates the goal's milestones and progress.

Sources: [modules/goals/public.py:486-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L486-L537)

## Endpoints

This repository exposes its HTTP endpoints through the handler table on this page (), which lists each method, path, and handler. The routes below are grouped by resource.

Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235), [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242), [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287), [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295), [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618), [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631), [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651), [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699), [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032), [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134), [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154), [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187), [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209), [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238), [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257)

**Auth and sessions (`/api/v1/auth`)** are implemented in `core/auth/routes.py`. They cover owner setup (`setup_status` GET, `create_owner` POST), CSRF token issuance (`csrf` GET), password login and logout (`login` POST, `logout` POST), session checks and reauthentication (`auth_session` GET, `reauthenticate` POST), password changes (`change_password` POST), session listing and revocation (`list_sessions` GET, `revoke_other_sessions` POST, `revoke_session` DELETE), and Google sign-in (`google_status` GET, `google_start` POST, `google_callback` GET, `google_unlink` POST).

Sources: [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59), [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85), [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)

**Account deletion (`/api/v1/auth/account`)** is implemented in `core/auth/deletion_routes.py`. `preview_account_deletion` (GET `/deletion-preview`) returns a preview, `accept_account_deletion` (POST `/deletion`) accepts the erasure, and `account_deletion_status` (GET `/deletion-status`) reports progress.

Sources: [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63), [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87), [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107), [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123), [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145), [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167)

**Goals (`/api/v1/goals`)** are implemented in `modules/goals/routes.py`. They include `list_goals` (GET) and `create_goal` (POST) on the collection, `get_goal` (GET), `update_goal` (PATCH), and `delete_goal` (DELETE) on `/{goal_id}`, and `accept_plan` (POST `/{goal_id}/accept-plan`) for accepting an AI-proposed plan.

Sources: [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64), [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119), [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139), [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155), [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177)

**Tasks (`/api/v1/tasks`)** are implemented in `modules/tasks/routes.py`. They include `list_tasks` (GET) and `create_task` (POST) on the collection, and `get_task` (GET), `update_task` (PATCH), and `delete_task` (DELETE) on `/{task_id}`.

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

The goals module stores goal records in the `goals` table through the private SQLAlchemy model `Goal`. The model holds progress, status, milestones, and accepted proposals. Its JSONB fields keep milestone and proposal data inside the goal row, and database check and unique constraints guard the stored values.
Sources: [modules/goals/models.py:1-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L1-L112)

The tasks module persists `Task` records. A task moves through the lifecycle states inbox, todo, in_progress, blocked, done, and cancelled. Its deadlines can be date-only or instants, and it carries an optimistic revision. A deletion tombstone keeps accepted proposal identities replayable after a task leaves normal views. Workspace identity is mandatory on every task.
Sources: [modules/tasks/models.py:26-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L34)

The core auth package defines the ORM models for owner accounts, persisted owner sessions, and Google identity links. Constraints and indexes enforce normalized emails, valid account states, and workspace ownership. Session persistence is private to this package, and other code reaches it only through the public interface in `core/auth/public.py`.
Sources: [core/auth/models.py:1-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L1-L100); [core/auth/public.py:1-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L1-L405)

Account deletion is tracked as an `AccountDeletionOperation` record. A background sweep runs at startup and every thirty seconds, processes at most four pending operations per pass, and retries failed ones without losing their status or original authority. Succeeded records are purged after their expiry time.
Sources: [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202)

Erasure of account data runs through named stages: auxiliary, remote, graph, storage, shared, database, references, and verify. Each stage returns an `ErasureProgress` checkpoint, so an interrupted erasure can resume. Failures are wrapped in `AccountErasureStageError` with a fixed, safe code.
Sources: [core/auth/deletion_cleanup.py:1-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L1-L240); [core/auth/deletion_cleanup.py:181-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L181-L240)

Goal writes are guarded by revisions. `update_goal` rejects a request whose `expected_revision` does not match the stored revision and raises `GoalConflict` with the code `stale_revision`. Each successful write increments the revision. Plan acceptance is idempotent: `accept_plan` stores a manifest in `accepted_proposals` containing the proposal ID, content hash, task IDs, milestone IDs, and accepted revision. A repeated acceptance replays that stored manifest instead of creating new tasks.
Sources: [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726); [modules/goals/public.py:1036-1123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1036-L1123)

Task reads are bounded and owner-fenced. `list_tasks` filters on `workspace_id` and excludes rows where `deleted_at` is set. It pages with a cursor built from `created_at` and `id`, and it fetches one extra row to decide whether a next page exists.
Sources: [modules/tasks/public.py:736-773](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L736-L773)

Goal reads are made by the goals service and by the web proposal review screen. The table below lists these data effects.

| Caller | Entity | Operation | Via |
|---|---|---|---|
| ProposalReview | Goal | read | getGoal |
| ProposalReview.refreshCurrentGoal | Goal | read | getGoal |
| list_deadlines_within | Goal | read | list_deadlines_within |

Sources: [apps/web/src/modules/goals/proposal-review.tsx:358-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L358-L358); [apps/web/src/modules/goals/proposal-review.tsx:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L371-L371); [modules/goals/public.py:1240-1251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1240-L1251)

## Cross-cutting Concerns

Authorization in this slice is expressed as guards on each route, with the required action set per endpoint. Account and session routes use `require_account` for read-only actions and `require_account_write` for state-changing ones. `preview_account_deletion` and `list_sessions` require `account`. `accept_account_deletion`, `google_unlink`, `logout`, `reauthenticate`, `change_password`, `revoke_session`, and `revoke_other_sessions` require account write.

Sources: [core/auth/deletion_routes.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L62-L62), [core/auth/deletion_routes.py:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L89-L89), [core/auth/routes.py:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L634-L634), [core/auth/routes.py:655-655](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L655-L655), [core/auth/routes.py:1136-1136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1136-L1136), [core/auth/routes.py:1191-1191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1191-L1191), [core/auth/routes.py:1210-1210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1210-L1210), [core/auth/routes.py:1240-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1240-L1240), [core/auth/routes.py:1260-1260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1260-L1260)

Goal and task routes split access by workspace role. Read endpoints (`list_goals`, `get_goal`, `list_tasks`, `get_task`) require the workspace observer read action. Write endpoints (`create_goal`, `update_goal`, `delete_goal`, `accept_plan`, `create_task`, `update_task`, `delete_task`) require the workspace write action.

Sources: [modules/goals/routes.py:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L65-L65), [modules/goals/routes.py:90-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L90-L90), [modules/goals/routes.py:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L108-L108), [modules/goals/routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L127-L127), [modules/goals/routes.py:148-148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L148-L148), [modules/goals/routes.py:171-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L171-L171), [modules/tasks/routes.py:66-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L66-L66), [modules/tasks/routes.py:122-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L122-L122), [modules/tasks/routes.py:140-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L140-L140), [modules/tasks/routes.py:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L159-L159), [modules/tasks/routes.py:180-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L180-L180)

The web UI applies its own guards. In the task list, the completion checkbox is disabled for administrator viewers and while a toggle mutation is pending. In the task detail view, the edit form and the delete dialog are guarded for non-admin viewers.

Sources: [apps/web/src/modules/tasks/task-list.tsx:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L184-L184), [apps/web/src/modules/tasks/task-detail.tsx:357-357](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L357-L357), [apps/web/src/modules/tasks/task-detail.tsx:405-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L405-L405)

Agent write tools are gated by configuration. `register_task_tools.add` exposes task write tools under the `tasks.write` permission. The goal tools receive a `multi_workspace_enabled` setting through `_list`.

Sources: [modules/tasks/tools.py:162-162](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L162-L162), [modules/goals/tools.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L67-L67)

Task updates are filtered and fenced at the data layer. `update_task` looks up the task by `Task.id`, `Task.workspace_id == scope.workspace_id`, and `Task.deleted_at` being null, and takes a row lock with `with_for_update`. It then checks the caller's `expected_revision` through `_require_update_revision`, increments `task.revision`, and validates any referenced goal with `require_active_goal_link`. A `GoalConflict` raised during milestone reconciliation is rolled back and re-raised as `TaskConflict`.

Sources: [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665)

Configuration constants that apply across components are listed below.

| Name | Value | Where defined |
|---|---|---|
| `CSRF_MAX_AGE_SECONDS` | 600 | `core/auth/dependencies.py` |
| `SESSION_COOKIE` | `bbd_session` | `core/auth/dependencies.py` |
| `RECEIPT_COOKIE` | `bbd_account_deletion` | `core/auth/deletion_routes.py` |
| `RECEIPT_SECONDS` | 7 * 24 * 3600 | `core/auth/deletion_routes.py` |
| `_LOGIN_FREE_FAILURES` | 3 | `core/auth/routes.py` |
| `_LOGIN_MAX_BACKOFF_SECONDS` | 900 | `core/auth/routes.py` |
| `_LOGIN_FAILURE_WINDOW_SECONDS` | 3600 | `core/auth/routes.py` |
| `OWNER_LOCK_WAIT_SECONDS` | 3.0 | `core/auth/routes.py` |
| `MAX_REVISION` | 9_007_199_254_740_991 | `modules/goals/public.py` |
| `GOAL_EXPORT_PAGE_BYTES` | 16_777_216 | `modules/goals/public.py` |

Sources: [core/auth/dependencies.py:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L18), [core/auth/dependencies.py:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L20-L20), [core/auth/deletion_routes.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L31), [core/auth/deletion_routes.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L33-L33), [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67), [core/auth/routes.py:176-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L176), [core/auth/routes.py:177-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L177-L177), [core/auth/routes.py:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L178-L178), [modules/goals/public.py:114-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L114), [modules/goals/public.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L115-L115)

Account erasure is coordinated per module. The goals module sets `ERASURE_OWNER` and `ERASURE_TABLES` (`goals`) in its erasure module and declares `erasure_order` as 60 in its descriptor.
