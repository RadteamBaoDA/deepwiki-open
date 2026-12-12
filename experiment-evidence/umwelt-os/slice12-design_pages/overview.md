# Overview

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [modules/goals/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py)
- [modules/tasks/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py)
- [core/auth/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py)
- [core/auth/dependencies.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py)
- [core/auth/deletion_routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py)
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
- [modules/goals/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py)
- [modules/tasks/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py)
- [modules/goals/tools.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py)
- [modules/tasks/tools.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py)
- [apps/web/src/modules/goals/goal-detail.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx)
- [apps/web/src/modules/goals/goal-list.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx)
- [apps/web/src/modules/tasks/task-list.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx)
- [apps/web/src/modules/account/account-deletion.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx)
</details>

## Purpose and Scope

The repository holds an owner-scoped workspace for strategic goals and tasks. It serves one individual owner and includes authentication, session management, and account lifecycle handling, including account erasure. It also provides a web UI in `apps/web`, REST access to the goal and task modules, and agent-tool access to the same modules. Agent tools can read data directly, while writes require approval.

Sources: [core/auth/deletion_routes.py:1-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L1-L156), [apps/web/src/modules/account/account-deletion.tsx:1-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L1-L196), [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185), [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125), [modules/goals/tools.py:1-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L1-L253)

This page introduces the repository and states what the rest of the wiki covers: the top-level layout, build, run, and configuration, the main user flows, the technology stack, and where a new developer should start reading. The configuration section covers only the constants defined in the code. The [Architecture](architecture) page describes the module layout in more detail.

## Repository Layout

The `apps/web` folder holds the web frontend. Its goal UI lives in `apps/web/src/modules/goals`, including `goal-detail.tsx` (goal view and edit) and `goal-list.tsx` (goal list, filters, and paging). Its task UI lives in `apps/web/src/modules/tasks`, centered on `task-list.tsx`. Account screens, such as the account deletion section, live in `apps/web/src/modules/account`.

Sources: [apps/web/src/modules/goals/goal-detail.tsx:1-577](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L1-L577); [apps/web/src/modules/goals/goal-list.tsx:1-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L1-L243); [apps/web/src/modules/tasks/task-list.tsx:1-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L1-L434); [apps/web/src/modules/account/account-deletion.tsx:1-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L1-L196)

The `core` folder holds shared backend services. The `core/auth` package contains the auth API routes (`routes.py`), request dependencies such as session and CSRF checks (`dependencies.py`), the Google OAuth client (`google.py`), and the account deletion code (`deletion_routes.py`, `deletion_service.py`, `deletion_worker.py`). Each package exposes a public entry point, for example `core/auth/public.py`.

Sources: [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277); [core/auth/deletion_worker.py:1-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L1-L202); [core/auth/deletion_routes.py:31-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L42); [core/auth/dependencies.py:18-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L20); [core/auth/google.py:11-11](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google.py#L11-L11)

The `modules` folder holds the goal and task backend modules. Each module has a public facade (`public.py`), a descriptor (`descriptor.py`), an erasure definition (`erasure.py`), and agent tools (`tools.py`). The tasks module also has REST routes in `routes.py`.

Sources: [modules/goals/public.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L115); [modules/goals/descriptor.py:16-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L39); [modules/goals/erasure.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L12-L14); [modules/goals/tools.py:60-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L60-L69); [modules/tasks/descriptor.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L14); [modules/tasks/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L12-L12); [modules/tasks/routes.py:39-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L39-L60)

```mermaid
graph TD
  C[core] --> CA[core/auth]
  M[modules] --> MG[modules/goals]
  M --> MT[modules/tasks]
```

Sources: [apps/web/src/modules/goals/goal-detail.tsx:1-577](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L1-L577); [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277); [modules/tasks/routes.py:1-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L1-L195)

## Build, Run and Configuration


| Name | Value | Location |
|---|---|---|
| `CSRF_MAX_AGE_SECONDS` | 600 | core/auth/dependencies.py:20-20 |
| `SESSION_COOKIE` | bbd_session | core/auth/dependencies.py:18-18 |
| `RECEIPT_COOKIE` | bbd_account_deletion | core/auth/deletion_routes.py:31-31 |

## Main Flows

Owner bootstrap and login begin with a setup check, then owner creation, then sign-in. `setup_status` answers `GET /api/v1/auth/setup-status`, `create_owner` handles `POST /api/v1/auth/setup`, `login` handles `POST /api/v1/auth/login`, and `auth_session` reports the current session at `GET /api/v1/auth/session`.

Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235), [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242), [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295), [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154)

Google linking uses four endpoints. `google_start` (`POST /api/v1/auth/google/start`) begins sign-in, `google_callback` (`GET /api/v1/auth/google/callback`) handles the OAuth return, `google_status` (`GET /api/v1/auth/google/status`) reports link status, and `google_unlink` (`POST /api/v1/auth/google/unlink`) removes the link.

Sources: [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699), [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032), [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618), [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)

Session and password actions cover the rest of the auth surface. `csrf` (`GET /api/v1/auth/csrf`) issues CSRF tokens, `list_sessions` (`GET /api/v1/auth/sessions`) lists sessions, `revoke_session` (`DELETE /api/v1/auth/sessions/{session_id}`) revokes one session, and `revoke_other_sessions` (`POST /api/v1/auth/sessions/revoke-others`) revokes the rest. `reauthenticate` (`POST /api/v1/auth/reauthenticate`), `change_password` (`POST /api/v1/auth/password`), and `logout` (`POST /api/v1/auth/logout`) complete the flow. In the UI, `onOpenChangePassword` in `UserMenu` opens the change-password dialog, and its `submit` handler sends the change.

Sources: [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287), [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209), [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257), [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238), [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631), [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651), [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187), [apps/web/src/modules/account/user-menu.tsx:129-129](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/user-menu.tsx#L129-L129), [apps/web/src/modules/account/change-password-dialog.tsx:147-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L147-L149)

Goal actions expose list, create, read, update, and delete. `list_goals` (`GET /api/v1/goals`) and `create_goal` (`POST /api/v1/goals`) cover the collection. `get_goal` (`GET /api/v1/goals/{goal_id}`), `update_goal` (`PATCH /api/v1/goals/{goal_id}`), and `delete_goal` (`DELETE /api/v1/goals/{goal_id}`) cover a single goal. In the UI, `GoalActions` drives `onEdit` and `onDelete`, and `DeleteGoalDialog` runs `onConfirm`.

Sources: [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63), [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87), [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107), [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123), [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145), [apps/web/src/modules/goals/goal-detail.tsx:224-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L224-L229), [apps/web/src/modules/goals/goal-detail.tsx:124-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L124-L147)

AI-proposed plan acceptance is handled by `accept_plan` (`POST /api/v1/goals/{goal_id}/accept-plan`). In the UI, `onClick` triggers the action, and `ConfirmAcceptDialog` confirms it. The goals facade performs the accept step idempotently, creating tasks and milestones.

Sources: [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167), [apps/web/src/modules/goals/proposal-review.tsx:413-416](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L413-L416), [apps/web/src/modules/goals/proposal-review.tsx:216-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L216-L216), [modules/goals/public.py:226-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L226-L279)

Task actions cover listing, reading, creating, updating, and deleting. `list_tasks` (`GET /api/v1/tasks`) and `create_task` (`POST /api/v1/tasks`) handle the collection. `get_task` (`GET /api/v1/tasks/{task_id}`), `update_task` (`PATCH /api/v1/tasks/{task_id}`), and `delete_task` (`DELETE /api/v1/tasks/{task_id}`) handle a single task. In the UI, `TaskActions` drives `onEdit` and `onDelete`, and `DeleteTaskDialog` runs `onConfirm`. This page's context does not name a dedicated status-toggle endpoint.

Sources: [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64), [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119), [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139), [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155), [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177), [apps/web/src/modules/tasks/task-detail.tsx:104-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L104-L109), [apps/web/src/modules/tasks/task-detail.tsx:247-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L247-L256)

Account deletion is resumable.

## Technology Stack

The backend is written in Python. The auth dependencies use FastAPI-style dependencies that return an authenticated `AuthSession` or raise an `HTTPException` with status 401 or 403. The auth layer uses HKDF-style key derivation, token hashing, and CSRF token signing. The frontend lives in `apps/web`.

Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218); [core/auth/dependencies.py:25-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L25-L41); [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185)

## Where to Start

Begin with the public entry points and route files that show how requests reach the goal and task modules. The [Architecture](architecture) page gives the module layout.

- `modules/goals/public.py` is the goals facade. `_current_entity_projection` returns only current canonical entities, read through the knowledge entities public contract.
  Sources: [modules/goals/public.py:355-380](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L355-L380)

- `modules/goals/routes.py` holds the goal HTTP routes. `_call` translates domain exceptions into HTTP statuses (404, 409, 422).
  Sources: [modules/goals/routes.py:38-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L38-L59)

- `modules/goals/tools.py` defines the goal agent tools. `register_goal_tools` registers the read tools (`goals.list`, `goals.get`) and the approval-gated write tools (`goals.create`, `goals.update`, `goals.delete`). Write handlers run through the approved-write lifecycle and call the public goals service.
  Sources: [modules/goals/tools.py:1-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L1-L253)

- `modules/tasks/public.py` is the task facade. `_to_task_read` projects a live task row into a detached `TaskRead` DTO.
  Sources: [modules/tasks/public.py:279-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L279-L281)

- `core/auth/routes.py` contains the `csrf` route, which issues a client CSRF token and its signed HTTP-only cookie for protected requests.
  Sources: [core/auth/routes.py:286-291](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L291)

- `core/auth/deletion_routes.py` implements password-confirmed account deletion. It covers `preview_account_deletion`, `accept_account_deletion`, and `account_deletion_status`. The status endpoint reads progress using only the receipt, held in an HTTP-only cookie (`receipt_token`, `set_receipt_cookie`), so it still works after the session is revoked.
  Sources: [core/auth/deletion_routes.py:1-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L1-L156)

- `apps/web/src/modules/tasks/task-list.tsx` is the task list UI. It groups due dates by local day with `dueAtLocalDay`, using the display timezone.
  Sources: [apps/web/src/modules/tasks/task-list.tsx:394-394](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L394-L394)
