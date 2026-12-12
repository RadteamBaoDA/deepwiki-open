# Overview

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [modules/goals/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py)
- [core/auth/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py)
- [core/auth/dependencies.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py)
- [modules/goals/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py)
- [modules/tasks/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py)
- [modules/tasks/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py)
- [modules/goals/tools.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py)
- [core/auth/deletion_routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py)
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
- [apps/web/src/modules/goals/goal-detail.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx)
- [apps/web/src/modules/goals/goal-list.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx)
- [apps/web/src/modules/tasks/task-form.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx)
</details>

## Purpose and Scope

The repository provides an owner-scoped web app and backend for personal goal and task management. It covers account, authentication, and session handling, including owner bootstrap, password and Google sign-in, and staged account deletion. It also supports AI goal plan proposals that owners review and accept, and agent tools that make approval-gated goal and task writes.
Sources: [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185)

The backend is written in Python with FastAPI.
Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218) [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185)

Within those, this run includes the `account`, `goals`, and `tasks` modules under `apps/web/src/modules/`, the `auth` package under `core/`, and the unit tests for the `goals` and `tasks` modules. The page does not describe what the other folders contain. Build and run commands are not part of this run's context.
Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218)

## Repository Layout

The top level of the repository has 11 folders. Each row below describes only what this run shows.

| Folder | What this run shows |
|---|---|
| `apps/` | Holds the web client. This run covers `apps/web/src/modules/`, which contains the React-style UI modules `account`, `goals`, and `tasks`. |
| `core/` | Holds shared backend components. This run covers `core/auth`, which has REST auth routes, dependencies, Google OAuth helpers, and the account deletion routes, service, and worker. |
| `modules/` | Holds backend feature modules. This run covers `modules/goals` and `modules/tasks`, each with routes, a public facade, erasure settings, and a descriptor. |
| `tests/` | Holds test suites. This run covers `tests/unit/modules/` for the `goals` and `tasks` modules. |

Sources: [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277); [core/auth/deletion_worker.py:1-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L1-L202); [modules/tasks/routes.py:1-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L1-L195); [modules/goals/descriptor.py:16-16](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L16); [modules/tasks/descriptor.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L14); [apps/web/src/modules/tasks/task-form.tsx:1-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L1-L328)

Within `modules/`, each feature module follows a similar split. Its routes call a public facade, and its erasure table list is declared separately. For example, the `goals` module erases the `goals` table, and the `tasks` module erases the `tasks` table.

Sources: [modules/goals/erasure.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L12-L14); [modules/tasks/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L12-L12)

## Build, Run and Configuration


| Name | Value | Location |
|---|---|---|
| `SESSION_COOKIE` | `bbd_session` | [core/auth/dependencies.py:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L18) |
| `CSRF_MAX_AGE_SECONDS` | `600` | [core/auth/dependencies.py:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L20-L20) |
| `_LOGIN_FREE_FAILURES` | `3` | [core/auth/routes.py:176-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L176) |
| `_LOGIN_MAX_BACKOFF_SECONDS` | `900` | [core/auth/routes.py:177-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L177-L177) |
| `_LOGIN_FAILURE_WINDOW_SECONDS` | `3600` | [core/auth/routes.py:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L178-L178) |
| `OWNER_LOCK_WAIT_SECONDS` | `3.0` | [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67) |
| `RECEIPT_COOKIE` | `bbd_account_deletion` | [core/auth/deletion_routes.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L31) |
| `RECEIPT_SECONDS` | `7 * 24 * 3600` | [core/auth/deletion_routes.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L33-L33) |
| `MAX_REVISION` | `9_007_199_254_740_991` | [modules/goals/public.py:114-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L114) |
| `GOAL_EXPORT_PAGE_BYTES` | `16_777_216` | [modules/goals/public.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L115-L115) |
| `ERASURE_TABLES` (goals) | `goals` | [modules/goals/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L12-L12) |
| `ERASURE_OWNER` (goals) | set in module | [modules/goals/erasure.py:14-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L14-L14) |
| `enabled` (goals descriptor) | `True` | [modules/goals/descriptor.py:16-16](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L16) |
| `erasure_order` (goals descriptor) | `60` | [modules/goals/descriptor.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L39-L39) |
| `ERASURE_TABLES` (tasks) | `("tasks",)` | [modules/tasks/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L12-L12) |
| `id` / `version` (tasks descriptor) | `tasks` / `1.0.0` | [modules/tasks/descriptor.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L14) |

Sources: [core/auth/dependencies.py:18-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L20) [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67) [core/auth/routes.py:176-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L178) [core/auth/deletion_routes.py:31-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L33) [modules/goals/public.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L115) [modules/goals/erasure.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L12-L14) [modules/goals/descriptor.py:16-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L39) [modules/tasks/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L12-L12) [modules/tasks/descriptor.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L14)

The `multi_workspace_enabled` flag is passed into the admission helper for both goals and tasks. Each module passes its own scope label to the shared admission function. Session and CSRF values are read from the cookie and settings objects. The deletion worker scans at startup and every thirty seconds. Each sweep runs at most four stages, and succeeded records expire after the receipt period.

Sources: [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114) [modules/goals/public.py:88-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L88-L111) [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202)

## Main Flows

The main flows cover owner setup and login, Google sign-in, session management, account deletion, goal and task management, plan acceptance, and the background deletion job. The routes below are the HTTP contracts that serve them, and the UI handlers are the React actions that call them.

**Owner bootstrap and password login.** A client checks `setup_status` at `GET /api/v1/auth/setup-status`, creates the first owner with `create_owner` at `POST /api/v1/auth/setup`, and signs in with `login` at `POST /api/v1/auth/login`. It fetches a CSRF token from `csrf` at `GET /api/v1/auth/csrf` and reads the current session from `auth_session` at `GET /api/v1/auth/session`.

Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154)

**Google sign-in and account linking.** The client reads `google_status` at `GET /api/v1/auth/google/status` and starts the flow with `google_start` at `POST /api/v1/auth/google/start`. The provider returns to `google_callback` at `GET /api/v1/auth/google/callback`. A linked account can be detached with `google_unlink` at `POST /api/v1/auth/google/unlink`.

Sources: [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)

**Session and password management.** Signed-in users list sessions with `list_sessions` at `GET /api/v1/auth/sessions`, revoke one with `revoke_session` at `DELETE /api/v1/auth/sessions/{session_id}`, and revoke the others with `revoke_other_sessions` at `POST /api/v1/auth/sessions/revoke-others`. They end the current session with `logout` at `POST /api/v1/auth/logout`. Password changes use `change_password` at `POST /api/v1/auth/password`, after `reauthenticate` at `POST /api/v1/auth/reauthenticate`. In the UI, `UserMenu` opens the change-password dialog, and `ChangePasswordDialog` submits it.

Sources: [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651) [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) [apps/web/src/modules/account/user-menu.tsx:129-129](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/user-menu.tsx#L129-L129) [apps/web/src/modules/account/change-password-dialog.tsx:147-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L147-L149)

**Account deletion and erasure.** The account settings dialog calls `preview_account_deletion` at `GET /api/v1/auth/account/deletion-preview` and then `accept_account_deletion` at `POST /api/v1/auth/account/deletion`. The owner can read the receipt through `account_deletion_status` at `GET /api/v1/auth/account/deletion-status`. A scheduled job, `recover_account_deletions`, runs every thirty seconds to recover pending deletions. The dialog's retry action refetches the preview through `AccountDeletionDialog`.

Sources: [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85) [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) [core/auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) [apps/web/src/modules/account/account-deletion.tsx:88-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L88-L95)

```mermaid
sequenceDiagram
    participant UI as Account settings UI
    participant API as Auth deletion routes
    participant Job as recover_account_deletions
    UI->>API: GET deletion-preview
    API-->>UI: Preview
    UI->>API: POST account deletion
    API-->>UI: Request accepted
    UI->>API: GET deletion-status
    API-->>UI: Status receipt
    Job->>API: Recover pending deletions every 30 seconds
```

Sources: [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85) [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) [core/auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)

**Goal management and plan acceptance.** Owners list goals with `list_goals` at `GET /api/v1/goals` and read one with `get_goal` at `GET /api/v1/goals/{goal_id}`. They create goals with `create_goal` at `POST /api/v1/goals`, edit them with `update_goal` at `PATCH /api/v1/goals/{goal_id}`, and delete them with `delete_goal` at `DELETE /api/v1/goals/{goal_id}`. An AI-proposed plan is accepted through `accept_plan` at `POST /api/v1/goals/{goal_id}/accept-plan`. In the UI, `AcceptPlanButton` triggers the acceptance and `ConfirmAcceptDialog` confirms it. `DeleteGoalDialog` confirms goal deletion. The goal service also exports paginated snapshots with content digests and validates their fences before publication.

Sources: [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63) [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107) [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87) [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123) [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145) [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167) [apps/web/src/modules/goals/proposal-review.tsx:413-416](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L413-L416) [apps/web/src/modules/goals/proposal-review.tsx:216-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L216-L216) [apps/web/src/modules/goals/goal-detail.tsx:124-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L124-L147) [modules/goals/public.py:161-223](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L161-L223)

**Task management.** Owners list tasks with `list_tasks` at `GET /api/v1/tasks` and read one with `get_task` at `GET /api/v1/tasks/{task_id}`. They create tasks with `create_task` at `POST /api/v1/tasks` and edit them with `update_task` at `PATCH /api/v1/tasks/{task_id}`. Deletion goes through `delete_task` at `DELETE /api/v1/tasks/{task_id}` and is fenced by revision. `DeleteTaskDialog` confirms the delete, and `TaskDeleteError` offers a refresh or a switch to the current revision before retrying.

## Technology Stack

The backend is written in Python and uses FastAPI. The authentication dependencies in `core/auth/dependencies.py` are FastAPI dependencies that return the authenticated session or raise HTTP 401 or 403 errors. The goal REST routes under `/api/v1/goals` use the same framework.
Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218) [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185)

Persistence uses async SQLAlchemy sessions behind service facades, and Pydantic DTOs define the request and response shapes. The task facade in `modules/tasks/public.py` covers export, create and update, and soft delete on this layer.
Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125)

The web front end consists of React-style UI modules, which are exposed through index entry points. The account, goals, and tasks modules in `apps/web/src/modules/` follow this pattern.
Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125)

Google OAuth is the external identity service. It handles Google sign-in and account linking, and the core auth package manages the resulting sessions, CSRF tokens, and origin checks.
Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218)

## Where to Start

A new developer should read these files first:

1. `core/auth/routes.py`, for the CSRF endpoint and how auth routes are set up.

Sources: [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277)

