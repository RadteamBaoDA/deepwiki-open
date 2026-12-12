# Architecture

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [modules/tasks/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py)
- [core/auth/dependencies.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py)
- [core/auth/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py)
- [modules/goals/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py)
- [modules/tasks/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py)
- [modules/goals/models.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py)
- [modules/tasks/models.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py)
- [core/auth/models.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py)
- [core/auth/deletion_service.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py)
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
- [core/auth/deletion_cleanup.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py)
- [apps/web/src/modules/goals/api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts)
- [apps/web/src/modules/tasks/api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts)
</details>

## Purpose and Scope

This page describes how the system is divided into parts and how those parts depend on each other. The layout is modular. Each module exposes a public facade or entry point, a core registration layer uses module descriptors, and the backend serves REST routes under `/api/v1`. The web UI is organized as separate modules. The `apps/web` root itself has no description in the provided material.

The core authentication layer in `core/auth` handles account locking, admission, and deletion. Its `core/auth/public.py` facade exposes `lock_account_admission` and `lock_account_lifecycle`, and its deletion worker advances erasure stages. Within that worker, `process_account_deletion` calls `erase_account_data`, and `finalize_account_erasure` runs after workspace cleanup.

Sources: [C1]() [C3]()

The web UI modules depend on the backend only through the REST routes under `/api/v1`. The goals and tasks modules call the goal and task routes. The account modules call the auth, account-deletion, export, and settings routes. Each module reaches those routes through its own API file or dialog, so no UI module imports backend internals directly.

Sources: [C2]() [C6]()

The goals data is stored in the `goals` table, which is mapped by the private SQLAlchemy model `Goal`. Persistence details are covered on the Data and Persistence section of this page, and the endpoints and cross-cutting rules are covered in their own sections. For a broader view, see [Overview](overview) and [Key Flows](key_flows).

Sources: [modules/goals/models.py:1-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L1-L112)

## Components

The core authentication layer in `core/auth` handles account locking, admission, and deletion. Its `core/auth/public.py` facade exposes `lock_account_admission` and `lock_account_lifecycle`, and its deletion worker advances erasure stages. The `process_account_deletion` function calls `erase_account_data`, and `finalize_account_erasure` runs after workspace cleanup.

The tasks module has three main parts. Its `modules/tasks/routes.py` defines the protected REST routes, which delegate to the tasks public service. Its `modules/tasks/public.py` facade provides `create_task`, `delete_task`, and `create_task_in_uow`. Its `modules/tasks/models.py` defines the `Task` persistence model.

The goals module exposes its routes in `modules/goals/routes.py`, including `accept_plan`. Goal acceptance uses `create_task_in_uow` while holding the goal fence. The goals public facade provides `reconcile_task_milestone` and `require_active_goal_link`.

The web client has per-module API wrappers in `apps/web/src/modules/goals/api.ts` and `apps/web/src/modules/tasks/api.ts`. The UI components, such as `goal-detail.tsx`, `proposal-review.tsx`, `task-list.tsx`, and `task-form.tsx`, call these wrappers.

Sources: [core/auth/deletion_worker.py:60-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L60-L163); [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57); [core/auth/public.py:207-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L207-L280); [modules/tasks/routes.py:1-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L1-L195); [modules/tasks/public.py:390-445](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L390-L445); [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185); [modules/goals/public.py:486-486](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L486-L486); [apps/web/src/modules/goals/api.ts:1-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L1-L87); [apps/web/src/modules/tasks/api.ts:1-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L1-L91); [apps/web/src/modules/goals/goal-detail.tsx:326-326](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L326-L326); [apps/web/src/modules/tasks/task-list.tsx:275-275](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L275-L275); [modules/tasks/models.py:1-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L1-L106)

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

The web UI modules depend on the backend only through the REST routes under `/api/v1`. The goals and tasks modules call the goal and task routes, the account modules call the auth, account-deletion, export, and settings routes, and each module reaches those routes through its own API file or dialog.

| Web module | Outbound HTTP dependency | Caller |
|---|---|---|
| goals | `GET /api/v1/goals`, `GET /api/v1/goals/{id}`, `POST /api/v1/goals`, `PATCH /api/v1/goals/{id}`, `DELETE /api/v1/goals/{id}`, `POST /api/v1/goals/{id}/accept-plan` | `apps/web/src/modules/goals/api.ts` |
| tasks | `GET /api/v1/tasks`, `GET /api/v1/tasks/{id}`, `POST /api/v1/tasks`, `PATCH /api/v1/tasks/{id}`, `DELETE /api/v1/tasks/{id}` | `apps/web/src/modules/tasks/api.ts` |
| account | `POST /api/v1/auth/password`, `POST /api/v1/auth/account/deletion`, `GET /api/v1/exports/json` | `change-password-dialog.tsx`, `deletion-api.ts`, `account-deletion.tsx` |
| settings | `PUT /api/v1/settings/preferences` | `preferences-dialog.tsx` |

Sources: [apps/web/src/modules/goals/api.ts:13-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L79); [apps/web/src/modules/tasks/api.ts:29-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L85); [apps/web/src/modules/account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39); [apps/web/src/modules/account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40); [apps/web/src/modules/account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52); [apps/web/src/modules/account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408)

On the server side, the core auth layer depends on the application settings object (`request.app.state.settings`), which supplies `session_idle_hours` and `multi_workspace_enabled`. It also depends on the async database session to load `AuthSession` rows and the account owner record. Its FastAPI dependencies raise `HTTPException` with status 401 or 403 when authentication fails.

Sources: [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146); [core/auth/dependencies.py:18-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L20)

The active-account check depends on helpers outside the auth module. `get_active_account` calls `resolve_workspace_context` to confirm the owner's default workspace and owner membership, and it calls `normalize_account_email` to validate the stored email. It reads the `Owner` model. It does not grant workspace or operator authority by itself.

Sources: [core/auth/public.py:57-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L57-L109)

## Endpoints

This repository exposes its HTTP endpoints under `/api/v1`. The groups below follow the resource each endpoint serves.

### Auth sessions and sign-in

Clients read the current session with `GET /api/v1/auth/session` (`auth_session`) and list sessions with `GET /api/v1/auth/sessions` (`list_sessions`). They revoke one session with `DELETE /api/v1/auth/sessions/{session_id}` (`revoke_session`), revoke all other sessions with `POST /api/v1/auth/sessions/revoke-others` (`revoke_other_sessions`), and end the current session with `POST /api/v1/auth/logout` (`logout`). Sign-in uses `POST /api/v1/auth/login` (`login`), and `GET /api/v1/auth/csrf` (`csrf`) returns the CSRF token. Re-verification of identity uses `POST /api/v1/auth/reauthenticate` (`reauthenticate`), and password changes use `POST /api/v1/auth/password` (`change_password`).

Sources: [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154); [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209); [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257); [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238); [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187); [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295); [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287); [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631); [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651)

### Setup

Clients check whether initial setup is still pending with `GET /api/v1/auth/setup-status` (`setup_status`). The owner account is created with `POST /api/v1/auth/setup` (`create_owner`).

Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235); [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242)

### Account deletion

Account erasure has three endpoints in `core/auth/deletion_routes.py`. `GET /api/v1/auth/account/deletion-preview` (`preview_account_deletion`) shows the effects of deleting the account. `POST /api/v1/auth/account/deletion` (`accept_account_deletion`) accepts the deletion. `GET /api/v1/auth/account/deletion-status` (`account_deletion_status`) reports progress. The service layer in `core/auth/deletion_service.py` provides the matching `authorize_account_erasure` check, the `receipt_operation` lookup, and the `deletion_status` projection, which does not expose raw identifiers.

Sources: [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59); [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85); [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137); [core/auth/deletion_service.py:1-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L1-L56)

### Google sign-in link

Google account linking uses four endpoints. `GET /api/v1/auth/google/status` (`google_status`) reports the link state. `POST /api/v1/auth/google/start` (`google_start`) begins the link flow, and `GET /api/v1/auth/google/callback` (`google_callback`) completes it. `POST /api/v1/auth/google/unlink` (`google_unlink`) removes the link.

Sources: [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618); [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699); [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032); [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)

### Goals

The goals module provides `GET /api/v1/goals` (`list_goals`) and `POST /api/v1/goals` (`create_goal`). A single goal is read, updated, and deleted through `GET /api/v1/goals/{goal_id}` (`get_goal`), `PATCH /api/v1/goals/{goal_id}` (`update_goal`), and `DELETE /api/v1/goals/{goal_id}` (`delete_goal`). AI-proposed plans are accepted with `POST /api/v1/goals/{goal_id}/accept-plan` (`accept_plan`).

Sources: [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63); [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87); [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107); [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123); [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145); [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167)

### Tasks

The tasks module provides `GET /api/v1/tasks` (`list_tasks`) and `POST /api/v1/tasks` (`create_task`). A single task is read, updated, and deleted through `GET /api/v1/tasks/{task_id}` (`get_task`), `PATCH /api/v1/tasks/{task_id}` (`update_task`), and `DELETE /api/v1/tasks/{task_id}` (`delete_task`).

Sources: [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64); [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119); [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139); [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155); [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177)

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

The goals data lives in the `goals` table, which is mapped by the private SQLAlchemy model `Goal`. The model defines the table's columns, JSONB fields, and database check and unique constraints. It stores goal tracking data such as progress, status, milestones, and accepted proposals.
Sources: [modules/goals/models.py:1-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L1-L112)

The `Task` persistence model represents an actionable owner task. It tracks the lifecycle states inbox, todo, in_progress, blocked, done, and cancelled. Deadlines can be date-only or instant, and the model uses optimistic revisions. A deletion tombstone keeps accepted proposal identities replayable after a task leaves normal views. Workspace identity is mandatory and remains set even when canonical references are nullable or detached.
Sources: [modules/tasks/models.py:26-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L34)

Owner accounts, persisted owner sessions (`AuthSession`), and Google identity links (Google Sign-in Link) are defined as SQLAlchemy ORM models in the auth module. Constraints and indexes enforce normalized emails, valid account states, and workspace ownership. Session persistence is private to the auth public interface, which exposes `revalidate_account_session` to check a session token hash, its owner, its expiry, and the account's active identity in a short transaction.
Sources: [core/auth/models.py:1-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L1-L100); [core/auth/public.py:1-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L1-L405); [core/auth/public.py:129-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L129-L156)

The following table lists the goal data operations that the web and Python modules perform:

| Entity | Operation | Via | Location |
|---|---|---|---|
| Goal | read | `getGoal` (initial load) | [apps/web/src/modules/goals/proposal-review.tsx:358-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L358-L358) |
| Goal | read | `getGoal` (refresh) | [apps/web/src/modules/goals/proposal-review.tsx:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L371-L371) |
| Goal | read | `list_deadlines_within` | [modules/goals/public.py:1240-1251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1240-L1251) |
| Goal | delete | `deleteGoal` | [apps/web/src/modules/goals/goal-detail.tsx:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L289-L289) |

Sources: [apps/web/src/modules/goals/proposal-review.tsx:358-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L358-L371); [modules/goals/public.py:1240-1251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1240-L1251); [apps/web/src/modules/goals/goal-detail.tsx:289-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L289-L289)

Task listing is owner-fenced and bounded. `list_tasks` reads `Task` rows filtered by the scope's `workspace_id` and excludes rows with a `deleted_at` value. It orders results by `created_at` descending and then by `id` descending. It uses a cursor and fetches one extra row (`limit + 1`) to decide whether a next page exists. Local-midnight boundaries are computed separately for each day, so DST days can be 23 or 25 hours long.
Sources: [modules/tasks/public.py:736-773](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L736-L773)

Account erasure is tracked by `AccountDeletionOperation` records. `erase_account_data` runs the erasure in named stages: auxiliary, remote, graph, storage, shared, database, references, and verify. Each stage returns an `ErasureProgress` checkpoint, which makes the process resumable. A failed stage raises `AccountErasureStageError` with a fixed, safe code.
Sources: [core/auth/deletion_cleanup.py:1-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L1-L240)

Before any owner cleanup writes, `authorize_account_erasure` checks the durable operation record. The operation must belong to the same account and workspace and have a status of `queued`, `running`, or `failed`. The owner account must be `disabled`, and the workspace owner must match the scope. The check fails closed, and failed operations stay retryable.
Sources: [core/auth/deletion_service.py:15-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L15-L39)

The deletion worker, `recover_account_deletions`, runs at startup and every thirty seconds. It recovers lost enqueues and processes up to four non-succeeded operations per sweep, retaining their status and original authority on failure. Succeeded records are deleted once they pass `expires_at`, which is seven days after completion. Failed operations therefore do not disappear silently.
Sources: [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202)

The singleton owner is read by `get_demo_owner_id`, which selects the `Owner` row with `id` 1. If setup has not created that account, the function raises a `RuntimeError`.
Sources: [core/auth/public.py:159-164](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L159-L164)

## Cross-cutting Concerns

Authorization is enforced per route through guard functions. Account routes use `require_account` for reads, such as the deletion preview and the session list. They use `require_account_write` for state-changing calls, such as password change, logout, session revocation, and accepting account deletion. Goal and task routes use `require_workspace_observer_read` for reads and `require_workspace_write` for mutations.

Sources: [core/auth/routes.py:655-655](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L655-L655) [core/auth/deletion_routes.py:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L89-L89) [modules/goals/routes.py:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L65-L65) [modules/tasks/routes.py:122-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L122-L122)

| Guard | Example routes |
|---|---|
| `require_account` | GET /api/v1/auth/account/deletion-preview, GET /api/v1/auth/sessions |
| `require_account_write` | POST /api/v1/auth/password, POST /api/v1/auth/account/deletion, DELETE /api/v1/auth/sessions/{session_id} |
| `require_workspace_observer_read` | GET /api/v1/goals, GET /api/v1/goals/{goal_id}, GET /api/v1/tasks, GET /api/v1/tasks/{task_id} |
| `require_workspace_write` | POST /api/v1/goals, PATCH and DELETE /api/v1/goals/{goal_id}, POST /api/v1/goals/{goal_id}/accept-plan, POST /api/v1/tasks, PATCH and DELETE /api/v1/tasks/{task_id} |

Sources: [core/auth/deletion_routes.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L62-L62) [core/auth/routes.py:1210-1210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1210-L1210) [core/auth/routes.py:1260-1260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1260-L1260) [modules/goals/routes.py:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L108-L108) [modules/goals/routes.py:171-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L171-L171) [modules/tasks/routes.py:140-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L140-L140) [modules/tasks/routes.py:180-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L180-L180)

The web UI applies its own permission checks on task screens. The task completion checkbox is limited to the administrator viewer. The task edit form and the task delete dialog are guarded for non-admin viewers. Agent task write tools are gated by the `tasks.write` permission.

Sources: [apps/web/src/modules/tasks/task-list.tsx:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L184-L184) [apps/web/src/modules/tasks/task-detail.tsx:357-357](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L357-L357) [apps/web/src/modules/tasks/task-detail.tsx:405-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L405-L405) [modules/tasks/tools.py:162-162](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L162-L162)

Filtering is scoped to the workspace. Task reads and writes match on `Task.workspace_id == scope.workspace_id` and exclude soft-deleted rows where `Task.deleted_at` is null. Each call receives a `scope` and a `multi_workspace_enabled` flag, which is also set in the goals tools. Task updates use a revision fence. `update_task` locks the task row with `with_for_update`, rejects a stale `expected_revision`, and rejects a payload that sets both `due_date` and `due_at`. Locks are taken in a fixed order: goal locks first, then the task row, then sorted entity-owner fences.

Sources: [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665) [modules/goals/tools.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L67-L67)

Configuration values that apply across components are listed below.

| Name | Value | Source |
|---|---|---|
| `SESSION_COOKIE` | bbd_session | [core/auth/dependencies.py:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L18) |
| `CSRF_MAX_AGE_SECONDS` | 600 | [core/auth/dependencies.py:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L20-L20) |
| `_LOGIN_FREE_FAILURES` | 3 | [core/auth/routes.py:176-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L176) |
| `_LOGIN_MAX_BACKOFF_SECONDS` | 900 | [core/auth/routes.py:177-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L177-L177) |
| `_LOGIN_FAILURE_WINDOW_SECONDS` | 3600 | [core/auth/routes.py:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L178-L178) |
