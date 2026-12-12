# Overview

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [modules/goals/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py)
- [core/auth/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py)
- [core/auth/dependencies.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py)
- [core/auth/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py)
- [modules/tasks/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py)
- [modules/goals/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py)
- [modules/tasks/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py)
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
- [apps/web/src/modules/goals/api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts)
- [apps/web/src/modules/tasks/api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts)
</details>

## Purpose and Scope

The repository provides a web application for owner-scoped management of accounts, strategic goals, and tasks. Its backend is built on FastAPI and exposes REST routes, AI agent tools, and authentication and account-erasure services. Account sign-in and identity checks sit in the shared auth core, which decides whether an account is complete and active. This page covers the repository layout, build and configuration constants, the main user flows, the technology stack, and the files to read first. For the modular structure in more detail, see [Architecture](architecture).

Sources: [core/auth/public.py:57-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L57-L109)

## Repository Layout

The repository is modular. Four areas hold most of the code:

- `core/auth` holds the shared authentication and account services. It contains the auth API routes, the account-erasure worker, request dependencies, and the Google sign-in helpers.
- `modules/goals` owns the goals backend domain. It exposes a service facade in `public.py`, plus a descriptor, erasure definitions, and agent tools.
- `modules/tasks` owns the tasks backend domain. It provides the REST routes under `/api/v1/tasks`, the `public.py` service facade, and its own descriptor and erasure definitions.
- `apps/web/src/modules` hosts the matching feature modules for the UI and client API layers. It includes the task and goal API wrappers and the goal detail, form, and proposal review components.

```mermaid
graph TD
    R[Repository] --> CA[core/auth: shared auth and account services]
    R --> MG[modules/goals: goals domain]
    R --> MT[modules/tasks: tasks domain]
    R --> AW[apps/web/src/modules: UI and client API]
    AW --> AWT[tasks/api.ts]
    AW --> AWG[goals: detail, form, proposal review]
```

Sources: [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277); [core/auth/deletion_worker.py:1-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L1-L202); [modules/goals/public.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1); [modules/goals/descriptor.py:16-16](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L16); [modules/goals/erasure.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L12-L14); [modules/tasks/routes.py:1-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L1-L195); [modules/tasks/descriptor.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L14); [modules/tasks/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L12-L12); [apps/web/src/modules/tasks/api.ts:1-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L1-L91); [apps/web/src/modules/goals/api.ts:17-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L17-L22); [apps/web/src/modules/goals/goal-detail.tsx:326-326](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L326-L326); [apps/web/src/modules/goals/goal-form.tsx:375-375](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L375-L375); [apps/web/src/modules/goals/proposal-review.tsx:366-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L366-L366)

## Build, Run and Configuration


Sources: [core/auth/dependencies.py:18-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L20), [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67), [core/auth/routes.py:176-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L178), [core/auth/deletion_routes.py:31-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L33), [modules/goals/public.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L115), [modules/tasks/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L12-L12), [modules/goals/erasure.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L12-L14), [modules/goals/tools.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L67-L67), [modules/goals/descriptor.py:16-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L39), [modules/tasks/descriptor.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L14)

| Constant | Value | Location |
|---|---|---|
| `SESSION_COOKIE` | `bbd_session` | core/auth/dependencies.py:18-18 |
| `CSRF_MAX_AGE_SECONDS` | `600` | core/auth/dependencies.py:20-20 |
| `OWNER_LOCK_WAIT_SECONDS` | `3.0` | core/auth/routes.py:67-67 |
| `_LOGIN_FREE_FAILURES` | `3` | core/auth/routes.py:176-176 |
| `_LOGIN_MAX_BACKOFF_SECONDS` | `900` | core/auth/routes.py:177-177 |
| `_LOGIN_FAILURE_WINDOW_SECONDS` | `3600` | core/auth/routes.py:178-178 |
| `RECEIPT_COOKIE` | `bbd_account_deletion` | core/auth/deletion_routes.py:31-31 |
| `RECEIPT_SECONDS` | `7 * 24 * 3600` | core/auth/deletion_routes.py:33-33 |
| `MAX_REVISION` | `9_007_199_254_740_991` | modules/goals/public.py:114-114 |
| `GOAL_EXPORT_PAGE_BYTES` | `16_777_216` | modules/goals/public.py:115-115 |
| `ERASURE_TABLES` (tasks) | `("tasks",)` | modules/tasks/erasure.py:12-12 |
| `ERASURE_TABLES` (goals) | `goals` | modules/goals/erasure.py:12-12 |
| `goals.enabled` | `True` | modules/goals/descriptor.py:16-16 |
| `goals.erasure_order` | `60` | modules/goals/descriptor.py:39-39 |
| `tasks.id` | `tasks` | modules/tasks/descriptor.py:12-12 |
| `tasks.version` | `1.0.0` | modules/tasks/descriptor.py:14-14 |

Sources: [core/auth/dependencies.py:18-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L20), [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67), [core/auth/routes.py:176-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L178), [core/auth/deletion_routes.py:31-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L33), [modules/goals/public.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L115), [modules/tasks/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L12-L12), [modules/goals/erasure.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L12-L14), [modules/goals/descriptor.py:16-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L39), [modules/tasks/descriptor.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L14)

Session and CSRF behavior is driven by `SESSION_COOKIE` and `CSRF_MAX_AGE_SECONDS`. `_valid_csrf` rejects a CSRF cookie whose expiry is already past or more than `CSRF_MAX_AGE_SECONDS` in the future, then compares the submitted token and signature in constant time. Opaque authentication tokens are not stored in plain text; `_hash` persists their SHA-256 digest.

Sources: [core/auth/dependencies.py:18-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L20), [core/auth/dependencies.py:44-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L44-L46), [core/auth/dependencies.py:63-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L63-L77)

Login throttling is configured by `_LOGIN_FREE_FAILURES` (3 free failures), `_LOGIN_MAX_BACKOFF_SECONDS` (900 seconds maximum backoff), and `_LOGIN_FAILURE_WINDOW_SECONDS` (3600 seconds). `OWNER_LOCK_WAIT_SECONDS` sets the wait of 3.0 seconds for the owner lock in the routes module.

Sources: [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67), [core/auth/routes.py:176-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L178)

Account deletion uses the `RECEIPT_COOKIE` (`bbd_account_deletion`) and `RECEIPT_SECONDS` (seven days) values. The `recover_account_deletions` job runs at startup and every thirty seconds, processes at most four stages per sweep, and expires only succeeded records after seven days. Failed operations keep their status and are retried rather than discarded.

Sources: [core/auth/deletion_routes.py:31-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L33), [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202)

Goal and task limits are set in the goals and tasks modules. `MAX_REVISION` caps revision numbers and `GOAL_EXPORT_PAGE_BYTES` sets the export page size at 16 MiB. The goals module's `multi_workspace_enabled` value is passed into the shared `admit_scope` admission check, which the goals and tasks modules both call. The `goals` module is enabled, and its erasure order is 60. The `tasks` module has the identifier `tasks` and version `1.0.0`.

Sources: [modules/goals/public.py:88-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L88-L111), [modules/goals/public.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L115), [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114), [modules/goals/tools.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L67-L67), [modules/goals/descriptor.py:16-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L39), [modules/tasks/descriptor.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L14)

Deployment responsibilities are described in the legal terms, which cover a self-hosted service and operator responsibilities. Deployers should read those terms before running the service.

Sources: [docs/legal/en-us/terms.md:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/docs/legal/en-us/terms.md#L1-L1)

## Main Flows

The authentication flows cover owner bootstrap, password sign-in, and session handling. `GET /api/v1/auth/setup-status` (`setup_status`) and `POST /api/v1/auth/setup` (`create_owner`) handle owner bootstrap. `POST /api/v1/auth/login` (`login`) signs in with a password, and `GET /api/v1/auth/session` (`auth_session`) reads the current session. Clients fetch a CSRF token from `GET /api/v1/auth/csrf` (`csrf`).

Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235), [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242), [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287), [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295), [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154)

Account preferences, password, and sessions use `POST /api/v1/auth/password` (`change_password`), `POST /api/v1/auth/reauthenticate` (`reauthenticate`), `GET /api/v1/auth/sessions` (`list_sessions`), `POST /api/v1/auth/sessions/revoke-others` (`revoke_other_sessions`), `DELETE /api/v1/auth/sessions/{session_id}` (`revoke_session`), and `POST /api/v1/auth/logout` (`logout`).

Sources: [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631), [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651), [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187), [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209), [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238), [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257), [apps/web/src/modules/account/user-menu.tsx:129-129](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/user-menu.tsx#L129-L129), [apps/web/src/modules/account/change-password-dialog.tsx:147-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L147-L149)

Google linking uses `POST /api/v1/auth/google/start` (`google_start`), `GET /api/v1/auth/google/callback` (`google_callback`), `GET /api/v1/auth/google/status` (`google_status`), and `POST /api/v1/auth/google/unlink` (`google_unlink`). Clients use the status endpoint to check whether a Google account is linked.

Sources: [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618), [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699), [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032), [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)

Password-confirmed account deletion has three endpoints: `GET /api/v1/auth/account/deletion-preview` (`preview_account_deletion`), `POST /api/v1/auth/account/deletion` (`accept_account_deletion`), and `GET /api/v1/auth/account/deletion-status` (`account_deletion_status`). In the UI, the account-deletion form submits through `submit`, and the preview and status screens retry failed loads through `retry`.

Sources: [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59), [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85), [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137), [core/auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167), [apps/web/src/modules/account/account-deletion.tsx:88-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L88-L95), [apps/web/src/modules/account/account-deletion.tsx:126-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L126-L128), [apps/web/src/modules/account/deletion-status.tsx:76-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L76-L78)

```mermaid
graph TD
    A[Preview deletion] --> B[Accept deletion with password]
    B --> C[Poll deletion status]
    D[Recover sweep every 30 s] --> C
    C --> E[Erasure complete]
```

Sources: [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59), [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85), [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137), [core/auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)

Goal management uses `GET /api/v1/goals` (`list_goals`), `GET /api/v1/goals/{goal_id}` (`get_goal`), `POST /api/v1/goals` (`create_goal`), `PATCH /api/v1/goals/{goal_id}` (`update_goal`), and `DELETE /api/v1/goals/{goal_id}` (`delete_goal`). AI-proposed plans are accepted through `POST /api/v1/goals/{goal_id}/accept-plan` (`accept_plan`), which the UI triggers from `AcceptPlanButton.onClick`. The service-side acceptance is idempotent and creates tasks and milestones. The goal list and detail screens expose create, edit, and delete actions through `onCreateGoal`, `onEdit`, and `onDelete`.

Sources: [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63), [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87), [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107), [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123), [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145), [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167), [apps/web/src/modules/goals/proposal-review.tsx:413-416](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L413-L416), [apps/web/src/modules/goals/goal-list.tsx:215-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L215-L217), [apps/web/src/modules/goals/goal-detail.tsx:224-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L224-L226), [apps/web/src/modules/goals/goal-detail.tsx:227-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L227-L229), [modules/goals/public.py:540-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L540-L581)

Task management uses `GET /api/v1/tasks` (`list_tasks`), `GET /api/v1/tasks/{task_id}` (`get_task`), `POST /api/v1/tasks` (`create_task`), `PATCH /api/v1/tasks/{task_id}` (`update_task`), and `DELETE /api/v1/tasks/{task_id}` (`delete_task`).

## Technology Stack

The backend is written in Python and uses FastAPI for routing and dependency injection. FastAPI dependencies return an authenticated session or raise `HTTPException` with 401 or 403 status. The auth layer uses CSRF token signing and validation, and origin checks on write requests. The web client is written in TypeScript and calls the backend through a shared `apiRequest` helper.

Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218)

Sources: [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60)

Sources: [apps/web/src/modules/goals/api.ts:5-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L5-L14)

## Where to Start

Begin with `get_active_account` in `core/auth/public.py`. It decides whether an account counts as a complete, active identity. Account 1 keeps legacy login, and every other account needs the explicit rollout flag. The function fails closed on disabled or incomplete accounts, which include a missing password hash, a missing default workspace, or an unverified or mismatched email.
Sources: [core/auth/public.py:57-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L57-L109)

Next, read the `csrf` route in `core/auth/routes.py`. It issues a client CSRF token and sets its signed, HTTP-only cookie, so you can see how the auth routes hand tokens to clients.
Sources: [core/auth/routes.py:286-291](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L291)

For the goals REST API, read `_call` in `modules/goals/routes.py`. It is the single place where goal domain exceptions become HTTP responses: a missing goal returns 404, a conflict returns 409 with the current revision when one is available, and a `ValueError` returns 422.
Sources: [modules/goals/routes.py:38-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L38-L59)

Then read `_current_entity_projection` in `modules/goals/public.py`. It limits a goal's `entity_ids` to entities that still resolve as current canonical entities for the caller's scope, and it drops any it cannot resolve.
Sources: [modules/goals/public.py:355-380](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L355-L380)

Finally, read `_to_task_read` in `modules/tasks/public.py`. It shows how a live task row is projected into its detached public DTO, which is the shape that task routes return.
Sources: [modules/tasks/public.py:279-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L279-L281)

For how these pieces fit together across the modules, read the [Architecture](architecture) page.
Sources: [core/auth/public.py:57-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L57-L109)
