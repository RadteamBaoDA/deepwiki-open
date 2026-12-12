# Overview

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [modules/goals/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py)
- [core/auth/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py)
- [core/auth/dependencies.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py)
- [modules/tasks/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py)
- [core/auth/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py)
- [modules/goals/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py)
- [modules/tasks/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py)
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
- [core/auth/deletion_cleanup.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py)
- [apps/web/src/modules/goals/api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts)
- [apps/web/src/modules/tasks/api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts)
</details>

## Purpose and Scope

The repository holds an owner-scoped web application for managing account settings, strategic goals, and tasks. Its core authentication package handles login, sessions, and authorization, and account deletion with staged data erasure is supported. Owners plan strategic goals, track the tasks under them, and manage their preferences and appearance controls in the web app.

Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218); [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185); [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125)

This page is an entry point to the repository. It covers the top-level layout, build, run, and configuration, the main user flows, the technology stack, and the files a new developer should read first. For how the pieces fit together, see [Architecture](architecture).

Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218); [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185); [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125)

## Repository Layout

The repository has three main top-level areas: a core authentication package, feature modules, and a web frontend.

```mermaid
graph TD
    root[Repository] --> core[core/ shared auth, sessions, deletion]
    root --> modules[modules/ feature modules: goals, tasks]
    root --> web[apps/web/ web frontend]
    core --> auth[core/auth/ routes, dependencies, deletion workers]
    modules --> tasksmod[modules/tasks/ routes, public service, erasure]
    modules --> goalsmod[modules/goals/ public service, descriptor, erasure]
    web --> webmods[apps/web/src/modules/ per-module client API wrappers]
```

Sources: [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277) [core/auth/deletion_worker.py:1-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L1-L202) [modules/tasks/routes.py:1-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L1-L195) [modules/goals/public.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L115) [apps/web/src/modules/tasks/api.ts:1-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L1-L91) [apps/web/src/modules/goals/goal-detail.tsx:326-326](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L326-L326)

- `core/` holds shared authentication and session code. This includes `core/auth/routes.py` for the auth API, `core/auth/dependencies.py` for session and CSRF dependencies, `core/auth/deletion_worker.py` for durable recovery of account erasure, and `core/auth/deletion_cleanup.py` for resumable, staged erasure of account data.
- `modules/` holds feature modules. The `tasks` module provides owner task routes under `/api/v1/tasks` and a public service. The `goals` module provides a public service with goal operations, a descriptor, and erasure settings. Other modules must import through their public entry points.

Sources: [core/auth/dependencies.py:18-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L20) [core/auth/deletion_cleanup.py:1-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L1-L240) [modules/tasks/routes.py:63-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L115) [modules/tasks/descriptor.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L14) [modules/goals/descriptor.py:16-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L39) [apps/web/src/modules/tasks/api.ts:1-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L1-L91) [apps/web/src/modules/goals/api.ts:17-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L17-L22)

## Build, Run and Configuration

It does list runtime configuration constants defined in code, shown below.

| Name | Value | Where defined |
|---|---|---|
| `SESSION_COOKIE` | `bbd_session` | `core/auth/dependencies.py` |
| `CSRF_MAX_AGE_SECONDS` | `600` | `core/auth/dependencies.py` |
| `_LOGIN_FREE_FAILURES` | `3` | `core/auth/routes.py` |
| `_LOGIN_FAILURE_WINDOW_SECONDS` | `3600` | `core/auth/routes.py` |
| `_LOGIN_MAX_BACKOFF_SECONDS` | `900` | `core/auth/routes.py` |
| `OWNER_LOCK_WAIT_SECONDS` | `3.0` | `core/auth/routes.py` |
| `RECEIPT_COOKIE` | `bbd_account_deletion` | `core/auth/deletion_routes.py` |
| `RECEIPT_SECONDS` | `7 * 24 * 3600` | `core/auth/deletion_routes.py` |
| `MAX_REVISION` | `9_007_199_254_740_991` | `modules/goals/public.py` |
| `GOAL_EXPORT_PAGE_BYTES` | `16_777_216` | `modules/goals/public.py` |

Sources: [core/auth/dependencies.py:18-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L20), [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67), [core/auth/routes.py:176-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L178), [core/auth/deletion_routes.py:31-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L33), [modules/goals/public.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L115), [modules/goals/descriptor.py:16-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L39), [modules/tasks/descriptor.py:14-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L14-L14)

Login throttling uses the three-failure threshold and the 900-second backoff cap shown above. Deletion receipts last seven days.

Sources: [modules/goals/tools.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L67-L67), [core/auth/routes.py:176-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L178), [core/auth/deletion_routes.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L33-L33)

## Main Flows

The main user actions are exposed as HTTP endpoints in the core auth package and the goals and tasks modules. The web app calls these endpoints through UI actions. A scheduled job also runs account deletion recovery. See [Architecture](architecture) for how these pieces fit together.

| Flow | Endpoints | Handler |
|---|---|---|
| Authentication and sessions | `POST /api/v1/auth/login`, `POST /api/v1/auth/logout`, `GET /api/v1/auth/session`, `GET /api/v1/auth/sessions`, `DELETE /api/v1/auth/sessions/{session_id}`, `POST /api/v1/auth/sessions/revoke-others` | `login`, `logout`, `auth_session`, `list_sessions`, `revoke_session`, `revoke_other_sessions` |
| Account self-service | `POST /api/v1/auth/password`, `POST /api/v1/auth/reauthenticate`, `POST /api/v1/auth/google/start`, `GET /api/v1/auth/google/callback`, `GET /api/v1/auth/google/status`, `POST /api/v1/auth/google/unlink` | `change_password`, `reauthenticate`, `google_start`, `google_callback`, `google_status`, `google_unlink` |
| Initial setup | `GET /api/v1/auth/setup-status`, `POST /api/v1/auth/setup`, `GET /api/v1/auth/csrf` | `setup_status`, `create_owner`, `csrf` |
| Account deletion | `GET /api/v1/auth/account/deletion-preview`, `POST /api/v1/auth/account/deletion`, `GET /api/v1/auth/account/deletion-status` | `preview_account_deletion`, `accept_account_deletion`, `account_deletion_status` |
| Goals | `GET /api/v1/goals`, `POST /api/v1/goals`, `GET /api/v1/goals/{goal_id}`, `PATCH /api/v1/goals/{goal_id}`, `DELETE /api/v1/goals/{goal_id}`, `POST /api/v1/goals/{goal_id}/accept-plan` | `list_goals`, `create_goal`, `get_goal`, `update_goal`, `delete_goal`, `accept_plan` |
| Tasks | `GET /api/v1/tasks`, `POST /api/v1/tasks`, `GET /api/v1/tasks/{task_id}`, `PATCH /api/v1/tasks/{task_id}`, `DELETE /api/v1/tasks/{task_id}` | `list_tasks`, `create_task`, `get_task`, `update_task`, `delete_task` |

Sources: [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154), [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187), [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209), [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257), [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238), [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295), [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651), [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631), [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699), [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032), [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618), [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134), [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235), [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242), [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287), [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59), [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85), [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137), [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63), [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87), [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107), [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123), [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145), [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167), [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64), [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119), [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139), [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155), [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177)

Account deletion has two parts: a user-facing preview and accept flow, and a background recovery job. The user first reads the deletion preview, then accepts the deletion and checks its status. The scheduled job `recover_account_deletions` runs every thirty seconds to recover pending deletions.

```mermaid
graph TD
    A[GET deletion-preview] --> B[POST account/deletion]
    B --> C[GET deletion-status]
    D[Job: account_deletion.recover_sweep, every 30 s] --> E[recover_account_deletions]
```

Sources: [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59), [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85), [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137), [core/auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)

The web app triggers these flows through named UI actions. Goal deletion is confirmed in the goal detail view, and plan acceptance is confirmed in the proposal review view. Task deletion is confirmed in the task detail dialog. Password changes and account deletion submission are handled in the account modules.


Sources: [apps/web/src/modules/goals/goal-detail.tsx:124-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L124-L147), [apps/web/src/modules/goals/proposal-review.tsx:413-416](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L413-L416), [apps/web/src/modules/goals/proposal-review.tsx:216-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L216-L216), [apps/web/src/modules/tasks/task-detail.tsx:247-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L247-L256), [apps/web/src/modules/tasks/task-detail.tsx:107-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L107-L109), [apps/web/src/modules/account/change-password-dialog.tsx:147-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L147-L149), [apps/web/src/modules/account/account-deletion.tsx:126-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L126-L128)

## Technology Stack

The backend is written in Python and uses FastAPI. The auth dependencies are FastAPI dependencies that authenticate session tokens, enforce account or owner access, and raise `HTTPException` with 401 or 403 responses. The goals routes under `/api/v1/goals` and the task module's facade follow the same Python service pattern.
Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218); [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185); [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125)

The web frontend is written in TypeScript. Its per-module client wrappers, such as `fetchGoals`, `createGoal`, and `acceptPlan` in `apps/web/src/modules/goals/api.ts`, build requests through `apiRequest` and send CSRF headers on mutating calls.
Sources: [apps/web/src/modules/goals/api.ts:1-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L1-L87)

Session security relies on cryptographic helpers in `core/auth/dependencies.py`. These include HKDF-style key derivation (`derive_key`), session middleware key selection (`session_middleware_secret`), token hashing, origin checks, and CSRF token signing and validation (`_csrf_signature`, `_valid_csrf`).
Sources: [core/auth/dependencies.py:25-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L25-L34); [core/auth/dependencies.py:37-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L37-L41); [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60)

Sources: [core/auth/dependencies.py:63-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L63-L77)

## Where to Start

Begin with the account authentication facade in `core/auth/public.py`. The `get_active_account` function returns an active identity only when the account passes its checks, and it fails closed on disabled or incomplete accounts. Account 1 keeps legacy login, while every other account needs the explicit rollout flag.

Sources: [core/auth/public.py:57-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L57-L109)

Next, read the CSRF endpoint in `core/auth/routes.py`. The `csrf` handler issues a client CSRF token and its signed HTTP-only cookie.

Sources: [core/auth/routes.py:286-291](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L291)

For goal behavior, read `modules/goals/public.py`, where `_current_entity_projection` projects only current canonical entities through the entity owner's read contract. Then read `modules/goals/routes.py`, where `_call` translates goal domain exceptions into HTTP 404, 409, and 422 responses.

Sources: [modules/goals/public.py:355-380](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L355-L380) [modules/goals/routes.py:38-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L38-L59)

For task behavior, read `modules/tasks/public.py`, where `_to_task_read` projects a live task row into its detached public DTO, `TaskRead`.

Sources: [modules/tasks/public.py:279-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L279-L281)
