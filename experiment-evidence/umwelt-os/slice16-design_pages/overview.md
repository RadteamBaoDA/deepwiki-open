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
- [core/auth/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py)
- [core/auth/deletion_routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py)
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
</details>

## Purpose and Scope

This repository provides a web app and backend services for owner-scoped goal and task management. Owners create, view, update, and delete strategic goals and actionable tasks, and they can accept AI-proposed goal plans. The repository also includes password and Google sign-in, session management, and resumable account deletion, which support that work.

The bootstrap owner identity is established during first-run setup by the core auth component. This page gives an overview of the repository layout, its build and configuration constants, the main user flows, the technology stack, and where a new developer should start reading. It does not include build, install, or run commands, because the source material does not provide them. For how the modules fit together, see [Architecture](architecture).

Sources: [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262) [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125) [apps/web/src/modules/goals/proposal-review.tsx:119-121](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L119-L121) [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277) [core/auth/google.py:11-11](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google.py#L11-L11) [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218) [core/auth/deletion_worker.py:1-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L1-L202) [core/auth/service.py:16-16](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/service.py#L16-L16)

## Repository Layout

The backend separates core/auth from domain modules. Each domain module exposes a public interface, REST routes, Pydantic DTOs, and domain services.

| Path | What it holds |
| --- | --- |
| `core/auth/` | Owner bootstrap, password and Google OAuth login, CSRF and session handling, password change and reauthentication, account deletion routes, service, and worker. |
| `modules/goals/` | Goal public interface (`create_goal`, `get_goal`, `list_goals`, `update_goal`, `delete_goal`), descriptor, erasure table definition, and agent tools. |
| `modules/tasks/` | Task REST routes under `/api/v1/tasks`, the task public interface (`create_task`, `list_tasks`, `update_task`, `delete_task`), descriptor, and erasure table definition. |

The web app is organized into feature modules.

Sources: [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277); [core/auth/deletion_worker.py:1-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L1-L202); [modules/goals/public.py:540-540](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L540-L540); [modules/goals/erasure.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L12-L14); [modules/tasks/routes.py:1-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L1-L195); [modules/tasks/public.py:448-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L448-L448); [modules/tasks/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L12-L12); [modules/goals/tools.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L67-L67)

## Build, Run and Configuration


| Name | Value | Purpose |
|---|---|---|
| `SESSION_COOKIE` | `bbd_session` | Name of the session cookie |
| `CSRF_MAX_AGE_SECONDS` | `600` | Maximum age of a CSRF token |
| `_LOGIN_FREE_FAILURES` | `3` | Failed logins allowed before backoff applies |
| `_LOGIN_MAX_BACKOFF_SECONDS` | `900` | Maximum login backoff |
| `_LOGIN_FAILURE_WINDOW_SECONDS` | `3600` | Window for counting login failures |
| `OWNER_LOCK_WAIT_SECONDS` | `3.0` | Wait time for the owner lock |
| `RECEIPT_COOKIE` | `bbd_account_deletion` | Cookie for the account-deletion receipt |
| `RECEIPT_SECONDS` | `7 * 24 * 3600` | Receipt lifetime, seven days |
| `GOAL_EXPORT_PAGE_BYTES` | `16_777_216` | Page size limit for goal export |
| `MAX_REVISION` | `9_007_199_254_740_991` | Maximum revision number |
| `ERASURE_TABLES` (tasks) | `("tasks",)` | Tables erased for the tasks module |
| `ERASURE_TABLES` (goals) | `goals` | Tables erased for the goals module |
| `erasure_order` (goals) | `60` | Erasure order for the goals module |

Sources: [core/auth/dependencies.py:18-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L20) [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67) [core/auth/routes.py:176-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L178) [core/auth/deletion_routes.py:31-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L33) [modules/goals/public.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L115) [modules/tasks/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L12-L12) [modules/goals/erasure.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L12-L14) [modules/goals/descriptor.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L39-L39)

## Main Flows

The main flows fall into five groups: owner setup and sign-in, sessions and Google linking, account deletion, goal and task CRUD, and UI actions in the web app. Each group lists the HTTP endpoints or background job that backs it. The flow pages themselves are not linked here, so see [Architecture](architecture) for how the modules fit together.

### Owner setup and sign-in

| Action | Method and path | Handler |
|---|---|---|
| Check first-run setup state | GET `/api/v1/auth/setup-status` | `setup_status` |
| Create the bootstrap owner | POST `/api/v1/auth/setup` | `create_owner` |
| Fetch CSRF token | GET `/api/v1/auth/csrf` | `csrf` |
| Sign in with password | POST `/api/v1/auth/login` | `login` |
| Read current session | GET `/api/v1/auth/session` | `auth_session` |
| Reauthenticate | POST `/api/v1/auth/reauthenticate` | `reauthenticate` |
| Sign out | POST `/api/v1/auth/logout` | `logout` |
| Change password | POST `/api/v1/auth/password` | `change_password` |

Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651) [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187)

### Sessions and Google linking

| Action | Method and path | Handler |
|---|---|---|
| List sessions | GET `/api/v1/auth/sessions` | `list_sessions` |
| Revoke one session | DELETE `/api/v1/auth/sessions/{session_id}` | `revoke_session` |
| Revoke all other sessions | POST `/api/v1/auth/sessions/revoke-others` | `revoke_other_sessions` |
| Start Google linking | POST `/api/v1/auth/google/start` | `google_start` |
| Google OAuth callback | GET `/api/v1/auth/google/callback` | `google_callback` |
| Google link status | GET `/api/v1/auth/google/status` | `google_status` |
| Unlink Google | POST `/api/v1/auth/google/unlink` | `google_unlink` |

Sources: [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)

### Password-confirmed account deletion

Deletion has three endpoints and one scheduled job. The user previews the effects, accepts the deletion, and then checks its status. The job `recover_account_deletions` runs every thirty seconds and resumes pending deletions.

```mermaid
sequenceDiagram
    participant U as Signed-in user
    participant W as Account settings (web)
    participant A as core/auth deletion routes
    participant J as recover_account_deletions (every 30 s)
    U->>W: Open account deletion
    W->>A: GET /api/v1/auth/account/deletion-preview
    A-->>W: Effects of deletion
    W->>A: POST /api/v1/auth/account/deletion
    W->>A: GET /api/v1/auth/account/deletion-status
    J->>A: Resume pending deletions
```

| Action | Method and path or job | Handler |
|---|---|---|
| Preview deletion effects | GET `/api/v1/auth/account/deletion-preview` | `preview_account_deletion` |
| Accept deletion | POST `/api/v1/auth/account/deletion` | `accept_account_deletion` |
| Check deletion status | GET `/api/v1/auth/account/deletion-status` | `account_deletion_status` |
| Resume deletions | Scheduled every thirty seconds | `recover_account_deletions` |

Sources: [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85) [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) [core/auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)

### Goal and task CRUD

| Action | Method and path | Handler |
|---|---|---|
| List goals | GET `/api/v1/goals` | `list_goals` |
| Create goal | POST `/api/v1/goals` | `create_goal` |
| Get goal | GET `/api/v1/goals/{goal_id}` | `get_goal` |
| Update goal | PATCH `/api/v1/goals/{goal_id}` | `update_goal` |
| Delete goal | DELETE `/api/v1/goals/{goal_id}` | `delete_goal` |
| Accept goal plan | POST `/api/v1/goals/{goal_id}/accept-plan` | `accept_plan` |
| List tasks | GET `/api/v1/tasks` | `list_tasks` |
| Create task | POST `/api/v1/tasks` | `create_task` |
| Get task | GET `/api/v1/tasks/{task_id}` | `get_task` |
| Update task | PATCH `/api/v1/tasks/{task_id}` | `update_task` |
| Delete task | DELETE `/api/v1/tasks/{task_id}` | `delete_task` |

Sources: [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63) [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87) [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107) [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123) [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145) [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167) [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64) [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119) [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139) [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155) [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177)

### UI actions in the web app

The web modules are the consumers of the endpoints above. The main actions are:

| Screen or component | Action | Calls or effect |
|---|---|---|
| `UserMenu` | `onOpenChangePassword` | Opens password change |
| `ChangePasswordDialog` | `submit` | Password change form |
| `AccountDeletionDialog` | `retry` | Reloads deletion preview |
| `ProposalReview` / `AcceptPlanButton` | `onClick` | Accepts a goal plan |
| `ConfirmAcceptDialog` | `onConfirm` | Confirms plan acceptance |
| `goal-list` | `onCreateGoal` | Starts goal creation |
| `GoalActions` | `onEdit`, `onDelete` | Edits or deletes a goal |

## Technology Stack

The backend is written in Python. The core authentication package uses FastAPI dependencies such as `_current_session`, `_account_session`, and `require_account`. Each returns the authenticated `AuthSession` or raises an `HTTPException` with status 401 or 403.
Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218); [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60)

The REST layer uses FastAPI-style routes. The goals routes under `/api/v1/goals` cover listing, creating, reading, updating, deleting, and accepting plans. A shared `_call` helper maps domain exceptions to HTTP error responses. Each module exposes Pydantic DTOs for its request and response shapes.
Sources: [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185); [modules/goals/routes.py:38-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L38-L59)

The tasks module is a Python facade, `modules/tasks/public.py`. It handles owner-scoped export pages with cursor encoding and fence validation, task create and update with goal reconciliation, soft delete with revision fencing, and the `TaskService` wrapper. It also provides `list_due_within` for the automations sweep.
Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125); [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208)

Session and CSRF handling are implemented with standard primitives in the core auth package. The session middleware key comes from `session_middleware_secret`, which is derived with `derive_key` (HKDF-style). Tokens are hashed, CSRF tokens are signed and validated through `_csrf_signature` and `_valid_csrf`, and origin checks run on write requests. Google OAuth supports sign-in and account linking, but the source context does not name the OAuth client library.
Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218); [core/auth/dependencies.py:25-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L25-L34); [core/auth/dependencies.py:63-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L63-L77)


## Where to Start

Begin with `core/auth/public.py`, which defines the account boundary. `get_active_account` returns an `AccountRead` only for a complete, active identity. For disabled or incomplete accounts it returns `None` (fails closed), grants no workspace resource or operator authority, and does not commit.
Sources: [core/auth/public.py:57-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L57-L109)

Next, read `core/auth/routes.py`. The `csrf` endpoint issues a client CSRF token and sets its signed HTTP-only cookie.
Sources: [core/auth/routes.py:286-291](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L291)

Then read `core/auth/deletion_routes.py` to understand password-confirmed account deletion and its status receipt. The `account_deletion_status` handler reads progress using only receipt authority, so it still works after session revocation. It sets `Cache-Control` to `no-store` and refreshes the receipt cookie through `set_receipt_cookie`. Other key symbols in this file are `accept_account_deletion`, `preview_account_deletion`, and `receipt_token`.
Sources: [core/auth/deletion_routes.py:1-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L1-L156); [core/auth/deletion_routes.py:136-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L156)

For the goal domain, read `modules/goals/routes.py`. The `_call` helper translates domain exceptions into HTTP responses: `GoalMissing` becomes a 404 with `goal_not_found`, `GoalConflict` becomes a 409, and `ValueError` becomes a 422.
Sources: [modules/goals/routes.py:38-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L38-L59)

Then read `modules/goals/public.py`. The `_current_entity_projection` function returns only current canonical entities by checking each entity through its owner's read contract, and it skips entries that raise `LookupError`.
Sources: [modules/goals/public.py:355-380](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L355-L380)

Finally, read `modules/tasks/public.py`. The `_to_task_read` function projects a live `Task` row into a detached `TaskRead` DTO using `model_validate`.
Sources: [modules/tasks/public.py:279-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L279-L281)
