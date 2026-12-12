# Overview

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [modules/goals/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py)
- [core/auth/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py)
- [core/auth/dependencies.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py)
- [modules/tasks/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py)
- [modules/goals/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py)
- [modules/tasks/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py)
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
- [apps/web/src/modules/goals/goal-detail.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx)
- [apps/web/src/modules/account/account-deletion.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx)
</details>

## Purpose and Scope

This repository provides a web application and backend for owner-scoped strategic goal and task management. Owners can list, create, edit, and delete goals and tasks, and review and accept AI-generated plan proposals for strategic goals. The system also handles sign-in, sessions, account settings, and resumable account deletion for signed-in users.
Sources: [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262) [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125) [apps/web/src/modules/goals/proposal-review.tsx:119-121](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L119-L121) [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277) [core/auth/deletion_worker.py:1-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L1-L202) [apps/web/src/modules/account/account-deletion.tsx:1-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L1-L196)

This page introduces the repository and orients a new developer. It covers the repository layout, build, run, and configuration, the main user flows with links to their detailed pages, the technology stack, and the files to read first. The Build, Run and Configuration section covers only the runtime configuration constants that control sessions, CSRF, login throttling, deletion, and export.
Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218) [core/auth/deletion_routes.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L31)

## Repository Layout

The repository is organized into backend feature and core modules and a web frontend:

| Folder | What it holds |
|---|---|
| `core/auth/` | Authentication and account lifecycle: login, Google OAuth, sessions, CSRF handling, dependencies, and the account deletion routes and worker. |
| `modules/goals/` | Backend goal feature: `public.py` service entry point, goal export reads, erasure definition, and descriptor. |
| `modules/tasks/` | Backend task feature: `routes.py` for the `/api/v1/tasks` REST routes, `public.py` service entry point, erasure definition, and descriptor. |
| `apps/web/src/modules/` | Web feature modules, such as `goals/` (goal detail and review views) and `account/` (account deletion section). |

Sources: [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277); [modules/tasks/routes.py:1-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L1-L195); [modules/goals/public.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L115); [modules/tasks/descriptor.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L14); [apps/web/src/modules/goals/goal-detail.tsx:1-577](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L1-L577); [apps/web/src/modules/account/account-deletion.tsx:1-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L1-L196)

## Build, Run and Configuration

Treat these as the defaults to check before deploying.

| Setting | Value | Location |
|---|---|---|
| `SESSION_COOKIE` | `bbd_session` | [core/auth/dependencies.py:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L18) |
| `CSRF_MAX_AGE_SECONDS` | `600` | [core/auth/dependencies.py:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L20-L20) |
| `OWNER_LOCK_WAIT_SECONDS` | `3.0` | [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67) |
| `_LOGIN_FREE_FAILURES` | `3` | [core/auth/routes.py:176-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L176) |
| `_LOGIN_MAX_BACKOFF_SECONDS` | `900` | [core/auth/routes.py:177-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L177-L177) |
| `_LOGIN_FAILURE_WINDOW_SECONDS` | `3600` | [core/auth/routes.py:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L178-L178) |
| `RECEIPT_COOKIE` | `bbd_account_deletion` | [core/auth/deletion_routes.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L31) |
| `RECEIPT_SECONDS` | `7 * 24 * 3600` | [core/auth/deletion_routes.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L33-L33) |
| `GOAL_EXPORT_PAGE_BYTES` | `16_777_216` | [modules/goals/public.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L115-L115) |
| `MAX_REVISION` | `9_007_199_254_740_991` | [modules/goals/public.py:114-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L114) |

The deletion worker's recovery sweep runs at startup and every thirty seconds. Each sweep processes at most four stages, and it deletes succeeded operations only after their seven-day expiry.

Sources: [core/auth/dependencies.py:18-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L20), [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67), [core/auth/routes.py:176-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L178), [core/auth/deletion_routes.py:31-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L33), [modules/goals/public.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L115), [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202)

## Main Flows

The main flows are owner bootstrap and sign-in, goal and task management, plan acceptance, sessions, account settings, and resumable account deletion. The tables below list each flow's HTTP endpoints and handlers. Structural detail is on the [Architecture](architecture) page.

### Owner Bootstrap and Authentication

| Action | Method and path | Handler |
|---|---|---|
| Create owner | POST `/api/v1/auth/setup` | `create_owner` |
| Check setup state | GET `/api/v1/auth/setup-status` | `setup_status` |
| Sign in | POST `/api/v1/auth/login` | `login` |
| Get CSRF token | GET `/api/v1/auth/csrf` | `csrf` |
| Check session | GET `/api/v1/auth/session` | `auth_session` |
| Reauthenticate | POST `/api/v1/auth/reauthenticate` | `reauthenticate` |
| Sign out | POST `/api/v1/auth/logout` | `logout` |

Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235), [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242), [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287), [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295), [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631), [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154), [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187)

### Session Management

| Action | Method and path | Handler |
|---|---|---|
| List sessions | GET `/api/v1/auth/sessions` | `list_sessions` |
| Revoke other sessions | POST `/api/v1/auth/sessions/revoke-others` | `revoke_other_sessions` |
| Revoke one session | DELETE `/api/v1/auth/sessions/{session_id}` | `revoke_session` |

Sources: [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209), [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238), [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257)

### Goal Management and Plan Acceptance

| Action | Method and path | Handler |
|---|---|---|
| List goals | GET `/api/v1/goals` | `list_goals` |
| Get goal | GET `/api/v1/goals/{goal_id}` | `get_goal` |
| Create goal | POST `/api/v1/goals` | `create_goal` |
| Update goal | PATCH `/api/v1/goals/{goal_id}` | `update_goal` |
| Delete goal | DELETE `/api/v1/goals/{goal_id}` | `delete_goal` |
| Accept AI plan | POST `/api/v1/goals/{goal_id}/accept-plan` | `accept_plan` |

Sources: [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63), [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87), [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107), [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123), [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145), [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167)

Plan acceptance is idempotent. The `GoalService` facade creates the tasks and milestones from the accepted plan.

Sources: [modules/goals/public.py:226-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L226-L279)

### Task Management

| Action | Method and path | Handler |
|---|---|---|
| List tasks | GET `/api/v1/tasks` | `list_tasks` |
| Get task | GET `/api/v1/tasks/{task_id}` | `get_task` |

## Technology Stack

The backend is written in Python. Each backend module exposes a `public.py` facade, and the code is layered into REST routes, service facades, ORM persistence, and Pydantic DTOs. The task module's facade covers export paging, task writes, and a unit-of-work path (`create_task_in_uow`), and the goals module defines its REST routes under `/api/v1/goals`.
Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125); [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185)

Request authentication and authorization use FastAPI-style dependencies. `require_account`, `_current_session`, and `_account_session` each return an authenticated `AuthSession` or raise an `HTTPException` with status 401 or 403. Write requests also pass through CSRF and origin checks.
Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218)

Cryptographic helpers in the same package use HKDF-style key derivation (`derive_key`) to select the session middleware secret. CSRF tokens are signed through `_csrf_signature` and checked by `_valid_csrf`.
Sources: [core/auth/dependencies.py:25-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L25-L34); [core/auth/dependencies.py:37-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L37-L41); [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60)

The web UI is organized as feature modules, each exposing an `index.ts` entry point. The UI covers goal and task views, account settings, and localized text rendering.
Sources: [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185)

Sign-in supports password and Google OAuth. The session and CSRF handling lives in the auth package, and account linking and deletion are handled through the same account-session checks.
Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218)

## Where to Start

Begin with `csrf` in `core/auth/routes.py`. It is a short REST route that issues a client CSRF token and sets its signed HTTP-only cookie, so it shows how the authentication layer hands state to the browser. Read this before the other auth code.

Sources: [core/auth/routes.py:286-291](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L291)

Next, read `modules/goals/routes.py`, specifically the `_call` helper. It runs a goal operation and translates domain exceptions into HTTP responses: `GoalMissing` becomes a 404, `GoalConflict` becomes a 409 with the current revision when one is available, and `ValueError` becomes a 422. This is the pattern to follow when you add goal endpoints.

Sources: [modules/goals/routes.py:38-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L38-L59)

Then read `_current_entity_projection` in `modules/goals/public.py`. It shows how a goal's linked entities are filtered to current canonical entities through the entity owner's read contract. Goal reads depend on this projection, so understanding it helps when you change goal responses.

Sources: [modules/goals/public.py:355-380](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L355-L380)

For the task side, read `_to_task_read` in `modules/tasks/public.py`. It projects a live task row into a detached `TaskRead` DTO through `model_validate`, which is the boundary between ORM persistence and the public API shape.

Sources: [modules/tasks/public.py:279-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L279-L281)

Finally, read the [Architecture](architecture) page. It explains how the feature modules, their public entry points, and the layered backend fit together, and it gives the context needed to interpret the files above.

Sources: [core/auth/routes.py:286-291](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L291)
