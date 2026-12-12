# Architecture

## Purpose and Scope

This page describes how the repository is divided into parts and how those parts depend on each other. The repository provides a web app with account management, goal management with AI plan review, owner task management, and a core authentication and account lifecycle layer. Feature modules, such as goals and tasks, each expose a public entry point. The `core/auth` layer provides the FastAPI dependencies that the features rely on for sign-in, sessions, and account deletion. The evidence does not state an overall architecture pattern explicitly.

Sources: [core/auth/dependencies.py:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L18) [core/auth/dependencies.py:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L20-L20) [modules/goals/descriptor.py:16-16](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L16) [modules/tasks/descriptor.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L12)

Each feature module depends on `core/auth` for these FastAPI dependencies and reaches other features through their public entry points. The web app's account, goal, and task areas are therefore separated into feature modules, with shared authentication and account lifecycle behavior kept in the core layer.

Sources: [modules/goals/public.py:114-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L114) [apps/web/src/modules/account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)

## Purpose and Scope

This page describes how the repository is divided into parts and how those parts depend on each other. The repository provides a web app with account management, goal management with AI plan review, owner task management, and a core authentication and account lifecycle layer. Feature modules, such as goals and tasks, each expose a public entry point. The `core/auth` layer provides the FastAPI dependencies that the features rely on for sign-in, sessions, and account deletion.

Sources: [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67), [modules/goals/public.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L115), [modules/tasks/descriptor.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L14)

## Components

The component diagram on this page, which is already present, shows the components and the calls between them. This section does not redraw it.

The `core/auth` package contains the routes for sign-in and session handling in `routes.py`, and the account deletion routes in `deletion_routes.py`. Each feature module has a descriptor that identifies it. The goals descriptor sets `enabled` and `erasure_order`, and the tasks descriptor sets `id` to `tasks` and `version` to `1.0.0`. Each module also has an erasure definition that names the tables it owns. The goals erasure defines `ERASURE_OWNER` from `ERASURE_TABLES`, and the tasks erasure defines its own `ERASURE_TABLES`.

Goal tools read `multi_workspace_enabled` from the request `context["settings"]`, so the goals module reads shared settings that are supplied through the context.

Sources: [core/auth/deletion_routes.py:31-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L33), [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67), [modules/goals/descriptor.py:16-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L39), [modules/goals/erasure.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L12-L14), [modules/goals/tools.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L67-L67), [modules/tasks/descriptor.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L14), [modules/tasks/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L12-L12)

```mermaid
graph TD
  subgraph u0["apps"]
    c0["apps/web/modules/account"]
    c1["apps/web/modules/goals"]
    c2["apps/web/modules/tasks"]
  end
  subgraph u1["core"]
    c3["core/auth"]
  end
  subgraph u2["modules"]
    c4["modules/goals"]
    c5["modules/tasks"]
  end
  c0 -->|4| c1
  c1 -->|3| c0
  c2 -->|1| c0
  c2 -->|2| c1
  c4 -->|9| c5
  c5 -->|3| c4
```

## Dependencies

The context does not list the external packages or services that each part depends on. The only dependencies it shows are internal:

- Goal and task modules each provide an erasure definition that `core/auth` can use during account deletion. Each definition names the tables it owns.
- The goals module reads settings from the `context` dictionary.

# Purpose and Scope

This page describes how the repository is divided into parts and how those parts depend on each other. The repository provides a web app for account management, goals with AI plan review, owner task management, and a core authentication and account lifecycle layer. Each feature module exposes a public entry point, and `core/auth` provides FastAPI dependencies.

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408)

## Components

The web feature modules call the backend HTTP API directly. The goals module calls the goal endpoints, and the tasks module calls the task endpoints. The account module calls the authentication, deletion, and settings endpoints. The component diagram on this page shows these calls and is not repeated here.

Sources: [apps/web/src/modules/goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13)

Sources: [apps/web/src/modules/tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29)

## Dependencies

The web modules depend on the backend HTTP API under `/api/v1`. The account deletion client posts to `/api/v1/auth/account/deletion`, and the account deletion flow downloads a JSON export from `/api/v1/exports/json`.

Sources: [apps/web/src/modules/account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40)

Sources: [apps/web/src/modules/account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)

The `core/auth` layer depends on fixed configuration values. The session cookie is named `SESSION_COOKIE` with the value `bbd_session`, and CSRF tokens are limited by `CSRF_MAX_AGE_SECONDS`, which is 600 seconds.

S

## Endpoints

This section lists the HTTP endpoints this repository provides, grouped by resource: sessions and authentication, account and deletion, Google sign-in, goals, and tasks. Goal and task paths appear as declared in their route modules. The evidence does not state a router prefix for them, so they are shown relative.

Sources: [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59)

| Method | Path | Handler | Source |
|---|---|---|---|
| DELETE | /api/v1/auth/sessions/{session_id} | revoke_session | [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) |
| DELETE | /{goal_id} | delete_goal | [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145) |
| DELETE | /{task_id} | delete_task | [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177) |
| GET | /api/v1/auth/account/deletion-preview | preview_account_deletion | [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) |
| GET | /api/v1/auth/account/deletion-status | account_deletion_status | [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) |
| GET | /api/v1/auth/csrf | csrf | [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) |
| GET | /api/v1/auth/google/callback | google_callback | [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) |
| GET | /api/v1/auth/google/status | google_status | [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) |
| GET | /api/v1/auth/session | auth_session | [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) |
| GET | /api/v1/auth/sessions | list_sessions | [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) |
| GET | /api/v1/auth/setup-status | setup_status | [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) |
| GET | /api/v1/goals | list_goals | [modules/goals/routes.py:62-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L83) |
| GET | /api/v1/tasks | list_tasks | [modules/tasks/routes.py:63-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L115) |
| GET | /{goal_id} | get_goal | [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107) |
| GET | /{task_id} | get_task | [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139) |
| PATCH | /{goal_id} | update_goal | [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123) |
| PATCH | /{task_id} | update_task | [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155) |
| POST | /api/v1/auth/account/deletion | accept_account_deletion | [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85) |
| POST | /api/v1/auth/google/start | google_start | [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) |
| POST | /api/v1/auth/google/unlink | google_unlink | [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) |
| POST | /api/v1/auth/login | login | [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) |
| POST | /api/v1/auth/logout | logout | [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) |
| POST | /api/v1/auth/password | change_password | [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651) |
| POST | /api/v1/auth/reauthenticate | reauthenticate | [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) |
| POST | /api/v1/auth/sessions/revoke-others | revoke_other_sessions | [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) |
| POST | /api/v1/auth/setup | create_owner | [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) |
| POST | /api/v1/goals | create_goal | [modules/goals/routes.py:86-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L103) |
| POST | /api/v1/tasks | create_task | [modules/tasks/routes.py:118-135](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L135) |
| POST | /{goal_id}/accept-plan | accept_plan | [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167) |

## Data and Persistence

The goal data path has two layers. The web modules read and change goals through client functions: `getGoal` loads a goal on the detail and proposal review screens, `updateGoal` saves edits, and `deleteGoal` removes a goal. On the server side, the goals public surface exposes `list_goals`, `get_goal`, `create_goal`, `update_goal`, and `delete_goal`, which perform the `goal` create, read, update, and delete operations.
Sources: [apps/web/src/modules/goals/proposal-review.tsx:358-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L358-L358) [apps/web/src/modules/goals/proposal-review.tsx:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L371-L371) [apps/web/src/modules/goals/goal-detail.tsx:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L289-L289) [apps/web/src/modules/goals/goal-detail.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L307-L307) [apps/web/src/modules/goals/goal-detail.tsx:328-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L328-L328) [apps/web/src/modules/goals/goal-detail.tsx:360-360](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L360-L360) [modules/goals/tools.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L63-L63) [modules/goals/tools.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L76-L76) [modules/goals/tools.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L115-L115) [modules/goals/tools.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L127-L127) [modules/goals/tools.py:146-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L146-L146)

Owner tasks are persisted through the `Task` model, which tracks the execution lifecycle across inbox, todo, in_progress, blocked, done, and cancelled states. The model supports date-only or instant deadlines and optimistic revisions. It also keeps a deletion tombstone so accepted proposal identities can still be replayed after a task leaves normal views, and it requires workspace identity. The tasks public surface uses `list_tasks`, `create_task`, `update_task`, and `delete_task` to read, create, update, and delete `Task` rows.
Sources: [modules/tasks/models.py:26-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L34) [modules/tasks/tools.py:45-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L45-L45) [modules/tasks/tools.py:82-

# Architecture

## Purpose and Scope

This page describes how the repository is divided into parts and how those parts depend on each other. The repository provides a web app with account management, goal management with AI plan review, owner task management, and a core authentication and account lifecycle layer. Each feature module exposes a public entry point, and `core/auth`

Sources: [apps/web/src/modules/account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52), [modules/goals/public.py:114-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L114), [modules/tasks/routes.py:63-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L115), [core/auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263)

## Cross-cutting Concerns

Access control in this repository is enforced through guards on route handlers and through permission entries that the context records by name. Account routes in `core/auth/deletion_routes.py` and `core/auth/routes.py` require an authenticated account, and some of them also require account write access. Task UI controls in `apps/web/src/modules/tasks/` are restricted by viewer role.

| Permission | Subject | Object | Enforced by |
|---|---|---|---|
| `require_account` (preview account deletion) | account | `GET /api/v1/auth/account/deletion-preview` | guard |
| `require_account_write` (accept account deletion) | account | `POST /api/v1/auth/account/deletion` | guard |
| `google_unlink` requires account write | owner account | `POST /google/unlink` | guard |
| `list_sessions` requires account | owner account | `GET /sessions` | guard |
| `logout` requires account write | owner account | `POST /logout` | guard |
| Administrator task completion | administrator viewer | task completion checkbox | guard |
| Non-admin task edit form | non-admin viewer | task edit form | guard |
| Non-admin task delete dialog | non-admin viewer | task delete dialog | guard |
| `tasks.write` | task write tools | `tasks.write` | config |

Sources: [core/auth/deletion_routes.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L62-L62) [core/auth/deletion_routes.py:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L89-L89) [core/auth/routes.py:1136-1136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1136-L1136) [core/auth/routes.py:1210-1210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1210-L1210) [core/auth/routes.py:1191-1191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1191-L1191) [apps/web/src/modules/tasks/task-list.tsx:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L184-L184) [apps/web/src/modules/tasks/task-detail.tsx:357-357](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L357-L357) [apps/web/src/modules/tasks/task-detail.tsx:405-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L405-L405) [modules/tasks/tools.py:162-162](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L162-L162)

Session and request checks are shared through `core/auth/dependencies.py`. The session cookie is named by `SESSION_COOKIE`, and CSRF tokens expire after `CSRF_MAX_AGE_SECONDS`. Login throttling in `core/auth/routes.py` uses `_LOGIN_FREE_FAILURES`, `_LOGIN_FAILURE_WINDOW_SECOND

