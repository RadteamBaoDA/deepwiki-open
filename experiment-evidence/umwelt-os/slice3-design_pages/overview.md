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
</details>

## Purpose and Scope

This repository holds an owner-scoped web application for managing strategic goals and tasks. It also handles account management and authentication. The system lets signed-in users create, view, update, and delete goals and tasks through a web app, and review AI-proposed goal plans. It also manages sessions, account settings, and account deletion, including resumable erasure of interrupted deletions.

This page introduces the repository layout, build and configuration points, main flows, technology stack, and reading order for new developers. The text provided for the `apps/web` root has no description, so this page does not describe that root in detail.

Sources: [core/auth/routes.py:286-291](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L291) [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87) [core/auth/deletion_routes.py:84-133](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L133)

## Repository Layout

The repository is organized around a few top-level areas. Each module exposes a descriptor that the core registration layer uses.

| Folder | What it holds |
|---|---|
| `core/auth/` | Authentication routes, FastAPI dependencies, session and CSRF handling, Google sign-in, public auth interface, and account deletion routes and worker. |
| `modules/goals/` | Goal REST routes, the goals public facade, goal erasure, goal tools, and the module descriptor. |
| `modules/tasks/` | Task REST routes, the tasks public facade, task erasure, and the module descriptor. |
| `apps/web/src/modules/` | Web UI modules for account, goals, and tasks. Each UI module imports only through module boundaries. |
| `docs/legal/en-us/` | Existing legal documents: privacy notice, refund policy, and terms of use. |

Sources: [core/auth/public.py:1-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L1-L405) [modules/goals/descriptor.py:16-16](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L16) [modules/tasks/descriptor.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L14) [apps/web/src/modules/account/user-menu.tsx:121-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/user-menu.tsx#L121-L132) [docs/legal/en-us/privacy.md:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/docs/legal/en-us/privacy.md#L1-L1)

## Build, Run and Configuration

The configuration values below appear in the source and are the main settings a developer should know about.

| Name | Value | Purpose |
|---|---|---|
| `SESSION_COOKIE` | `bbd_session` | Cookie that carries the session token. |
| `CSRF_MAX_AGE_SECONDS` | `600` | Maximum CSRF token age window. |
| `RECEIPT_COOKIE` | `bbd_account_deletion` | Cookie that binds a deletion receipt to the browser. |
| `RECEIPT_SECONDS` | `7 * 24 * 3600` | Lifetime of the deletion receipt. |
| `OWNER_LOCK_WAIT_SECONDS` | `3.0` | Bounded wait for the owner row lock. |
| `_LOGIN_FREE_FAILURES` | `3` | Failed logins allowed before backoff starts. |
| `_LOGIN_MAX_BACKOFF_SECONDS` | `900` | Upper bound for login backoff. |
| `_LOGIN_FAILURE_WINDOW_SECONDS` | `3600` | Window for counting login failures. |
| `GOAL_EXPORT_PAGE_BYTES` | `16_777_216` | Page size limit for goal export snapshots. |
| `MAX_REVISION` | `9_007_199_254_740_991` | Upper bound for revision numbers in goal operations. |
| `multi_workspace_enabled` | Settings flag | Rollout gate for accounts other than account 1. |

Settings are read from the application state, for example `request.app.state.settings`. The multi-workspace flag gates account activity and is passed into the scope admission calls.

For more detail, see [Configuration](configuration).

Sources: [core/auth/dependencies.py:18-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L20) [core/auth/deletion_routes.py:31-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L33) [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67) [core/auth/routes.py:176-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L178) [modules/goals/public.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L115) [core/auth/public.py:57-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L57-L109) [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114)

## Main Flows

The application exposes REST endpoints under `/api/v1`. The table lists the main endpoints by area.

| Area | Method and path | Handler |
|---|---|---|
| Session | `GET /api/v1/auth/session` | `auth_session` |
| Session | `GET /api/v1/auth/sessions` | `list_sessions` |
| Session | `DELETE /api/v1/auth/sessions/{session_id}` | `revoke_session` |
| Session | `POST /api/v1/auth/sessions/revoke-others` | `revoke_other_sessions` |
| Login and setup | `GET /api/v1/auth/setup-status`, `POST /api/v1/auth/setup`, `POST /api/v1/auth/login`, `POST /api/v1/auth/logout` | `setup_status`, `create_owner`, `login`, `logout` |
| CSRF | `GET /api/v1/auth/csrf` | `csrf` |
| Password | `POST /api/v1/auth/password`, `POST /api/v1/auth/reauthenticate` | `change_password`, `reauthenticate` |
| Google | `POST /api/v1/auth/google/start`, `GET /api/v1/auth/google/callback`, `GET /api/v1/auth/google/status`, `POST /api/v1/auth/google/unlink` | `google_start`, `google_callback`, `google_status`, `google_unlink` |
| Account deletion | `GET /api/v1/auth/account/deletion-preview`, `POST /api/v1/auth/account/deletion`, `GET /api/v1/auth/account/deletion-status` | `preview_account_deletion`, `accept_account_deletion`, `account_deletion_status` |
| Goals | `GET /api/v1/goals`, `POST /api/v1/goals`, `GET`, `PATCH`, `DELETE /api/v1/goals/{goal_id}`, `POST /api/v1/goals/{goal_id}/accept-plan` | `list_goals`, `create_goal`, `get_goal`, `update_goal`, `delete_goal`, `accept_plan` |
| Tasks | `GET /api/v1/tasks`, `POST /api/v1/tasks`, `GET`, `PATCH`, `DELETE /api/v1/tasks/{task_id}` | `list_tasks`, `create_task`, `get_task`, `update_task`, `delete_task` |

Account deletion works in three steps. The preview issues a receipt cookie before acceptance, so a lost response can be recovered. Acceptance re-checks the password under lock, queues an operation, disables the account, and revokes sessions. Status reads progress using the receipt.

On the UI side, `AcceptPlanButton.onClick` accepts goal plan proposals, and `TaskActions.delete` and `DeleteTaskDialog.confirm` handle task deletion.

Two task-related events are listed as external systems: `task.created` and `task.updated`, and `task.deleted`. The provided text does not name their consumers.

Sources: [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) [core/auth/routes.py:234-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L242) [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651) [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85) [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63) [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87) [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107) [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123) [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145) [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167) [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64) [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119) [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139) [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155) [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177) [apps/web/src/modules/goals/proposal-review.tsx:413-416](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L413-L416) [apps/web/src/modules/tasks/task-detail.tsx:104-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L104-L109) [apps/web/src/modules/tasks/task-detail.tsx:247-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L247-L256)

The sequence below shows the account deletion flow.

```mermaid
sequenceDiagram
    participant U as Signed-in user
    participant A as Deletion routes
    participant D as Database
    participant W as Recovery sweep
    U->>A: GET deletion-preview
    A-->>U: Preview and receipt cookie
    U->>A: POST deletion with password
    A->>D: Queue operation, disable account, revoke sessions
    A-->>U: 202 DeletionStatus
    U->>A: GET deletion-status
    A-->>U: Safe progress
    W->>D: Resume queued deletions every 30 seconds
```

Sources: [core/auth/deletion_routes.py:58-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L81) [core/auth/deletion_routes.py:84-133](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L133) [core/auth/deletion_routes.py:136-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L156) [core/auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)

For the broader sequence of flows, see [Key Flows](key_flows).

## Technology Stack

The repository uses the following technologies, as shown in the provided code:

- **Python** for the backend, with **FastAPI**-style routers, dependencies, and `HTTPException` responses. Request and response models use **Pydantic**.
- **SQLAlchemy** with an async session (`AsyncSession`) for persistence, including row locks.
- **Redis** for login and attempt throttling, OAuth state, and Google invitation proofs.
- **Authlib** for Google OIDC sign-in, with **httpx** for provider calls.
- **TypeScript and React** (`.tsx` files) for the web UI in `apps/web`.

Sources: [core/auth/routes.py:148-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L148-L173) [core/auth/routes.py:1031-1051](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1051) [core/auth/google.py:11-11](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google.py#L11-L11) [core/auth/dependencies.py:165-165](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L165-L165) [modules/goals/public.py:88-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L88-L111) [apps/web/src/modules/account/change-password-dialog.tsx:147-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L147-L149)

## Where to Start

Read these files first to understand the main patterns:

1. `core/auth/dependencies.py`: session and CSRF checks, and the account and owner access dependencies.
2. `core/auth/routes.py`: login, setup, Google sign-in, and session management.
3. `core/auth/public.py`: the public auth interface, including `get_active_account`, which defines a complete active identity.
4. `core/auth/deletion_routes.py`: the account deletion preview, acceptance, and status flow.
5. `modules/goals/routes.py` and `modules/goals/public.py`: goal REST routes and the goals facade.
6. `modules/tasks/routes.py` and `modules/tasks/public.py`: task REST routes and the tasks facade.
7. `apps/web/src/modules/account/account-deletion.tsx`: the deletion UI.

For the architecture overview, read [Architecture](architecture). For settings, read [Configuration](configuration).

Sources: [core/auth/dependencies.py:63-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L63-L77) [core/auth/routes.py:294-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L332) [core/auth/public.py:57-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L57-L109) [core/auth/deletion_routes.py:84-133](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L133) [modules/goals/routes.py:38-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L38-L59) [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114) [apps/web/src/modules/account/account-deletion.tsx:126-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L126-L128)