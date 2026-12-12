# Architecture

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [modules/goals/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py)
- [modules/tasks/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py)
- [core/auth/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py)
- [core/auth/dependencies.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py)
- [modules/goals/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py)
- [modules/tasks/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py)
- [modules/goals/models.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py)
- [modules/tasks/models.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py)
- [core/auth/models.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py)
- [modules/goals/descriptor.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py)
- [modules/tasks/descriptor.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py)
- [modules/goals/erasure.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py)
- [modules/tasks/erasure.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py)
- [core/auth/deletion_cleanup.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py)
- [apps/web/src/modules/goals/api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts)
- [apps/web/src/modules/tasks/api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts)
</details>

## Purpose and Scope

The repository is a modular monorepo. It is divided into per-feature modules, and each module exposes a public surface through barrel or index exports, facades, and type-only APIs. The backend has two feature modules, `goals` and `tasks`. The web app is also organized into feature modules. For the product-level view, see the [Platform Overview](overview).

Sources: [modules/goals/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py) [modules/tasks/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py)

Within the backend, the route modules handle the HTTP surface for each resource. `modules/goals/routes.py` covers listing, creating, reading, updating, and deleting goals, plus `accept_plan`. `modules/tasks/routes.py` covers the matching task operations. The route modules do not reach into each other's persistence.

Sources: [modules/goals/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py) [modules/tasks/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py)

Because the dependency runs only over HTTP, the backend modules and the web feature modules can change independently as long as the route contracts hold.

Sources: [apps/web/src/modules/goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13) [apps/web/src/modules/goals/api.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L18-L18) [apps/web/src/modules/goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) [apps/web/src/modules/goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) [apps/web/src/modules/goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) [apps/web/src/modules/goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) [apps/web/src/modules/tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [apps/web/src/modules/tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34) [apps/web/src/modules/tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) [apps/web/src/modules/tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) [apps/web/src/modules/tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)

## Components

The backend has two feature modules, goals and tasks. Each has layered routes, a public facade, and persistence. The goals routes in `modules/goals/routes.py` handle listing, creating, reading, updating, and deleting goals, plus `accept_plan`. The tasks routes in `modules/tasks/routes.py` handle the matching task operations. Both route modules delegate to their module's public service and translate domain exceptions into HTTP errors.

The two backend modules call each other through lazy imports. `delete_goal` imports the tasks public module and calls `detach_goal_tasks` before it deletes the goal. `delete_task` imports the goals public module and calls `reconcile_task_milestone` when the task is linked to a goal. It is not redrawn here.

Sources: [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185); [modules/tasks/routes.py:1-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L1-L195); [modules/goals/public.py:794-836](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L794-L836); [modules/tasks/public.py:776-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L776-L853); [apps/web/src/modules/goals/api.ts:1-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L1-L87); [apps/web/src/modules/tasks/task-form.tsx:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L184-L184); [core/auth/public.py:300-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L300-L349)

The web app is organized into feature modules. Each has a client API layer, hooks, and presentational components. For example, `apps/web/src/modules/goals/api.ts` and `apps/web/src/modules/tasks/api.ts` wrap the REST routes. Hooks such as `useTaskSaveMutation` and `useTaskListQuery` sit between these wrappers and the components.

The core authentication module (`core/auth/public.py`) provides `lock_account_lifecycle`, which the account lifecycle paths use to lock accounts and the actor session before workspace lifecycle work.

```mermaid
graph TD
  subgraph u0["apps"]
    c0["apps/web"]
    c1["apps/web/modules/account"]
    c2["apps/web/modules/goals"]
    c3["apps/web/modules/tasks"]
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

The web app's feature modules depend on the backend only through HTTP routes. The goals client calls `fetchGoals`, `getGoal`, `createGoal`, `updateGoal`, `deleteGoal`, and `acceptPlan` on `/api/v1/goals` routes. The tasks client calls `fetchTasks`, `getTask`, `createTask`, `updateTask`, and `deleteTask` on `/api/v1/tasks` routes.
Sources: [apps/web/src/modules/goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13) [apps/web/src/modules/goals/api.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L18-L18) [apps/web/src/modules/goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) [apps/web/src/modules/goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) [apps/web/src/modules/goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) [apps/web/src/modules/goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) [apps/web/src/modules/tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [apps/web/src/modules/tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34) [apps/web/src/modules/tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) [apps/web/src/modules/tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) [apps/web/src/modules/tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)

The account feature in the web app makes its own calls. `acceptAccountDeletion` posts to `/api/v1/auth/account/deletion`, `useChangePassword` posts to `/api/v1/auth/password` from `ChangePasswordDialog`, and `usePreferencesSave` puts to `/api/v1/settings/preferences` from `PreferencesDialog`. `AccountDeletionIntro` reads `/api/v1/exports/json` to preview the deletion.
Sources: [apps/web/src/modules/account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) [apps/web/src/modules/account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) [apps/web/src/modules/account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408) [apps/web/src/modules/account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)

The backend authentication dependencies in `core/auth/dependencies.py` rely on the application settings held in `request.app.state.settings`. They read `session_idle_hours` to enforce idle timeouts and `multi_workspace_enabled` to gate account activation. They also rely on the persistence layer through an `AsyncSession` to load `AuthSession` rows. `_account_session` hands off account validation to `get_active_account`, which in turn depends on `normalize_account_email` and `resolve_workspace_context` to check the owner's email and default workspace membership.
Sources: [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146) [core/auth/dependencies.py:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L18) [core/auth/dependencies.py:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L20-L20) [core/auth/public.py:57-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L57-L109)

The goals module depends on the tasks module. `reconcile_task_milestone` in `modules/goals/public.py` imports the tasks public surface at call time and calls `linked_task_completion` to compute milestone completion. It accepts at most two goals per call and raises `ValueError` if given more.
Sources: [modules/goals/public.py:486-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L486-L537)

## Endpoints

The HTTP endpoints this repository provides are grouped below by resource. The generated lists each route with its handler, so this section does not repeat that table.

Authentication and setup routes cover the owner bootstrap, login, and session basics. `setup_status` and `create_owner` handle first-run owner setup (`POST /api/v1/auth/setup`). `login` (`POST /api/v1/auth/login`) and `logout` (`POST /api/v1/auth/logout`) manage the session. `csrf` (`GET /api/v1/auth/csrf`) returns the CSRF token, and `auth_session` (`GET /api/v1/auth/session`) returns the current session. `reauthenticate` (`POST /api/v1/auth/reauthenticate`) and `change_password` (`POST /api/v1/auth/password`) handle password confirmation.

Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651) [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187)

Session management routes list and revoke sessions. `list_sessions` (`GET /api/v1/auth/sessions`) lists active sessions. `revoke_session` (`DELETE /api/v1/auth/sessions/{session_id}`) revokes one session, and `revoke_other_sessions` (`POST /api/v1/auth/sessions/revoke-others`) revokes all sessions except the current one.

Sources: [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238)

Google sign-in routes manage the Google link. `google_status` (`GET /api/v1/auth/google/status`) reports link state, `google_start` (`POST /api/v1/auth/google/start`) begins the flow, `google_callback` (`GET /api/v1/auth/google/callback`) completes it, and `google_unlink` (`POST /api/v1/auth/google/unlink`) removes the link.

Sources: [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)

Account deletion routes come from the deletion route module. `preview_account_deletion` (`GET /api/v1/auth/account/deletion-preview`) shows the effects before deletion. `accept_account_deletion` (`POST /api/v1/auth/account/deletion`) accepts the deletion, and `account_deletion_status` (`GET /api/v1/auth/account/deletion-status`) returns its status.

Sources: [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85) [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)

Goal routes cover listing, reading, creating, updating, and deleting goals. `list_goals` (`GET /api/v1/goals`) and `get_goal` (`GET /api/v1/goals/{goal_id}`) read goals. `create_goal` (`POST /api/v1/goals`) creates one. `update_goal` (`PATCH /api/v1/goals/{goal_id}`) edits it, and `delete_goal` (`DELETE /api/v1/goals/{goal_id}`) removes it. `accept_plan` (`POST /api/v1/goals/{goal_id}/accept-plan`) accepts an AI-proposed plan for a goal.

Sources: [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63) [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87) [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107) [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123) [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145) [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167)

Task routes follow the same pattern. `list_tasks` (`GET /api/v1/tasks`) and `get_task` (`GET /api/v1/tasks/{task_id}`) read tasks. `create_task` (`POST /api/v1/tasks`) creates one, `update_task` (`PATCH /api/v1/tasks/{task_id}`) edits it, and `delete_task` (`DELETE /api/v1/tasks/{task_id}`) removes it.

Sources: [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64) [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119) [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139) [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155) [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177)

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

Goal data is stored in the `goals` table, which the private SQLAlchemy model `Goal` maps. The model holds progress, status, milestones, and accepted proposals in columns, some of them JSONB, and it applies database check and unique constraints.
Sources: [modules/goals/models.py:1-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L1-L112)

Owner data is persisted by the auth layer. The ORM models cover owner accounts, persisted owner sessions, and Google identity links. Constraints and indexes enforce normalized emails, valid account states, and workspace ownership. Session persistence is private to `core/auth`, and other code reaches it only through the public interface, which exposes `revalidate_owner_session` and `revalidate_account_session`.
Sources: [core/auth/models.py:1-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L1-L100)
Sources: [core/auth/public.py:1-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L1-L405)

Task persistence is defined by the `Task` model. It tracks the lifecycle states inbox, todo, in_progress, blocked, done, and cancelled. It supports date-only or instant deadlines and optimistic revisions. A deletion tombstone keeps accepted proposal identities replayable after a task leaves normal views. Workspace identity is mandatory on every task, even when canonical references are nullable or detached.
Sources: [modules/tasks/models.py:26-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L34)

The table below lists the entities on this page and where each one is persisted or handled.

| Entity | Persistence and behavior | Source |
|---|---|---|
| Goal | `goals` table; progress, status, milestones, and accepted proposals | [modules/goals/models.py:1-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L1-L112) |
| Task | Lifecycle states, optimistic revisions, deletion tombstone, mandatory workspace identity | [modules/tasks/models.py:26-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L34) |
| Owner Account | Owner account records with normalized emails and valid states | [core/auth/models.py:1-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L1-L100) |
| Login Session | Persisted owner sessions, private to the auth module | [core/auth/models.py:1-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L1-L100) |
| Google Sign-In Link | Google identity links for owner accounts | [core/auth/models.py:1-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L1-L100) |

Sources: [modules/goals/models.py:1-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L1-L112)
Sources: [modules/tasks/models.py:26-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L34)
Sources: [core/auth/models.py:1-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L1-L100)

Writes to goals are protected by revision checks and locking. `create_goal` admits the scope with a lock, validates entity references, and commits through `commit_with_replay`. `update_goal` raises `GoalConflict` with `stale_revision` when the expected revision does not match, and it refuses to advance past `MAX_REVISION`. `accept_plan` is idempotent. It stores each accepted proposal in the goal's `accepted_proposals` manifest, which records the content hash, task IDs, milestone IDs, and accepted goal revision. A repeated proposal returns the stored result through `_replay_accepted_plan`. Entity locks are taken in sorted order before task inserts so concurrent acceptances cannot deadlock.
Sources: [modules/goals/public.py:540-592](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L540-L592)
Sources: [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726)
Sources: [modules/goals/public.py:1036-1123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1036-L1123)

Task listing reads only rows in the caller's workspace whose `deleted_at` is null. Results are ordered by `created_at` and `id` and paged with a cursor.
Sources: [modules/tasks/public.py:736-773](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L736-L773)

Account deletion removes data in resumable stages. `erase_account_data` advances through the stages auxiliary, remote, graph, storage, shared, database, references, and verify. Each stage returns an `ErasureProgress` checkpoint. Failures are wrapped in `AccountErasureStageError` with a fixed safe code. The tables each module owns for this purpose are declared in its erasure file. The tasks module, for example, registers its ORM models and exposes its table tuple to the erasure owner.
Sources: [core/auth/deletion_cleanup.py:1-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L1-L240)
Sources: [core/auth/deletion_cleanup.py:71-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L71-L112)
Sources: [modules/tasks/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L1-L14)

Reads of goal data are served by `get_goal`, which the proposal review screen uses both when it first loads and when it refreshes the current goal. The bounded `list_deadlines_within` query also reads goals that have near deadlines.
Sources: [apps/web/src/modules/goals/proposal-review.tsx:358-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L358-L358)
Sources: [apps/web/src/modules/goals/proposal-review.tsx:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L371-L371)
Sources: [modules/goals/public.py:1240-1251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1240-L1251)

## Cross-cutting Concerns

Account routes are protected by named guards. The deletion preview (`GET /api/v1/auth/account/deletion-preview`) requires `require_account`, and accepting the deletion (`POST /api/v1/auth/account/deletion`) requires `require_account_write`.
Sources: [core/auth/deletion_routes.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L62-L62) [core/auth/deletion_routes.py:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L89-L89)

Goal and task routes use workspace-level actions. Read routes such as `list_goals`, `get_goal`, `list_tasks`, and `get_task` require the workspace observer read action. Mutating routes such as `create_goal`, `update_goal`, `delete_goal`, `accept_plan`, `create_task`, `update_task`, and `delete_task` require the workspace write action.
Sources: [modules/goals/routes.py:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L65-L65) [modules/goals/routes.py:171-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L171-L171) [modules/tasks/routes.py:66-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L66-L66) [modules/tasks/routes.py:180-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L180-L180)

The web UI mirrors some of these rules. In `TaskRows`, the task completion checkbox is disabled for administrator viewers and while `toggleMutation.isPending` is true. In `TaskDetail`, the task edit form and the delete dialog are guarded for non-admin viewers.
Sources: [apps/web/src/modules/tasks/task-list.tsx:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L184-L184) [apps/web/src/modules/tasks/task-detail.tsx:357-357](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L357-L357) [apps/web/src/modules/tasks/task-detail.tsx:405-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L405-L405)

Agent tools are gated by configuration. `register_task_tools.add` exposes the task write tools only under the `tasks.write` permission. Agent read tools run directly, while agent write tools go through the approved-write lifecycle.
Sources: [modules/tasks/tools.py:162-162](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L162-L162)

Filtering is applied in the service layer. `update_task` loads the task only when `Task.workspace_id` matches `scope.workspace_id` and `Task.deleted_at` is null, and it locks the row with `with_for_update()`. It then checks `expected_revision` through `_require_update_revision`, increments `task.revision`, and commits through `commit_with_replay` with the access fence.
Sources: [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665)

`CSRF_MAX_AGE_SECONDS` is `600`. `SESSION_COOKIE` is `bbd_session`. `RECEIPT_COOKIE` is `bbd_account_deletion`, and `RECEIPT_SECONDS` is `7 * 24 * 3600`.
Sources: [core/auth/dependencies.py:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L20-L20) [core/auth/dependencies.py:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L18) [core/auth/deletion_routes.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L31) [core/auth/deletion_routes.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L33-L33)

Login throttling and lock waits are also configured in the auth routes. `_LOGIN_FREE_FAILURES` is `3`, `_LOGIN_MAX_BACKOFF_SECONDS` is `900`, and `_LOGIN_FAILURE_WINDOW_SECONDS` is `3600`. `OWNER_LOCK_WAIT_SECONDS` is `3.0`.
Sources: [core/auth/routes.py:176-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L176) [core/auth/routes.py:177-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L177-L177) [core/auth/routes.py:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L178-L178) [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67)

Goal export and revision limits are defined in the goals public module. `MAX_REVISION` is `9_007_199_254_740_991`, and `GOAL_EXPORT_PAGE_BYTES` is `16_777_216`.
Sources: [modules/goals/public.py:114-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L114) [modules/goals/public.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L115-L115)

Account erasure is configured per module. The tasks descriptor sets `id` to `tasks` and `version` to `1.0.0`, and `ERASURE_TABLES` is `("tasks",)`. The goals descriptor sets `enabled` to `True` and `erasure_order` to `60`, and `ERASURE_TABLES` is `goals`.
Sources: [modules/tasks/descriptor.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L12) [modules/tasks/descriptor.py:14-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L14-L14) [modules/tasks/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L12-L12) [modules/goals/descriptor.py:16-16](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L16) [modules/goals/descriptor.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L39-L39) [modules/goals/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L12-L12)

The `multi_workspace_enabled` setting is passed as an explicit argument through scope-aware calls, such as `update_task` and the goals tool `_list`. This keeps workspace scoping consistent across modules.
Sources: [modules/goals/tools.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L67-L67) [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665)
