# Repository Overview

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [modules/goals/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py)
- [modules/tasks/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py)
- [core/auth/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py)
- [core/auth/dependencies.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py)
- [core/auth/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py)
- [modules/goals/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py)
- [modules/tasks/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py)
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
- [apps/web/src/modules/account/account-deletion.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx)
- [apps/web/src/modules/goals/goal-detail.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx)
</details>

## Purpose and Scope

This repository holds a web app and backend modules for owner-scoped goal and task management, with account, authentication, and account-deletion lifecycle support. The domain is personal productivity: strategic goals, milestones, tasks, and AI-proposed goal plans, along with owner accounts, Google OAuth linking, and account erasure.

This page is an overview. It describes the repository layout, the configuration constants that appear in the code, the main user flows and their endpoints, the technology stack, and a reading order for new developers. Step-by-step flow details are in [Key Flows](key_flows), the module structure is in [System Architecture](architecture), and configuration details are in [Configuration](configuration).

Sources: [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262) [core/auth/public.py:1-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L1-L405) [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125)

## Repository Layout

The repository is split into a web client, backend auth code, feature modules, and legal documents. The main top-level folders are:

- `apps/web/src/modules/`: the React web UI. The `account` folder holds the account deletion section, user menu, preferences dialog, and password dialog. The `goals` folder holds goal detail, form, list, and proposal review views. The `tasks` folder holds task list, detail, and form views.
- `core/auth/`: authentication and account lifecycle. It contains the auth routes, deletion routes, FastAPI dependencies, the public auth interface, the deletion worker, and the Google client.
- `core/workspaces/`: scope admission (`admit_scope`), used by the goal and task modules.
- `modules/goals/`: goal REST routes, the public facade, erasure settings, the module descriptor, and agent tools.
- `modules/tasks/`: task REST routes, the public facade, erasure settings, and the module descriptor.
- `modules/knowledge/`: a separate module that the goals facade reads entity references from.
- `docs/legal/en-us/`: the privacy notice, refund policy, and terms of use.

```mermaid
graph TD
  UI[apps/web modules] --> API[REST routes under /api/v1]
  API --> PUB[public.py facades]
  PUB --> AUTH[core/auth public.py]
  PUB --> WS[core/workspaces admission]
  API --> AUTHR[core/auth routes and dependencies]
  JOB[core/auth deletion_worker] --> AUTH
```

Sources: [apps/web/src/modules/account/account-deletion.tsx:1-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L1-L196) [apps/web/src/modules/goals/goal-detail.tsx:1-577](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L1-L577) [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277) [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218) [core/auth/public.py:1-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L1-L405) [core/auth/deletion_worker.py:1-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L1-L202) [modules/goals/public.py:88-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L88-L111) [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114) [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185) [modules/tasks/routes.py:1-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L1-L195) [docs/legal/en-us/privacy.md:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/docs/legal/en-us/privacy.md#L1-L1)

## Build, Run and Configuration

The provided context does not include build, install, or run commands, so this page cannot document them. Check the repository root for its build and run instructions.

The context does show several configuration constants. These are the names and values most relevant to someone running or reading the code:

| Name | Value | Meaning |
|---|---|---|
| `SESSION_COOKIE` | `bbd_session` | Cookie name for the session token |
| `CSRF_MAX_AGE_SECONDS` | `600` | Maximum CSRF token age |
| `RECEIPT_COOKIE` | `bbd_account_deletion` | Cookie name for the account deletion receipt |
| `RECEIPT_SECONDS` | `7 * 24 * 3600` | Receipt lifetime (seven days) |
| `OWNER_LOCK_WAIT_SECONDS` | `3.0` | Bounded wait for the owner row lock |
| `_LOGIN_FREE_FAILURES` | `3` | Failed logins allowed before backoff |
| `_LOGIN_MAX_BACKOFF_SECONDS` | `900` | Maximum login backoff |
| `_LOGIN_FAILURE_WINDOW_SECONDS` | `3600` | Failure counting window |
| `GOAL_EXPORT_PAGE_BYTES` | `16_777_216` | Goal export page size limit |
| `MAX_REVISION` | `9_007_199_254_740_991` | Upper bound for goal revisions |

The feature flag `multi_workspace_enabled` is read from settings. Account 1 keeps legacy login, and other accounts need this flag to pass the active-account check.

Sources: [core/auth/deletion_routes.py:31-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L33) [core/auth/dependencies.py:18-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L20) [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67) [core/auth/routes.py:176-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L178) [modules/goals/public.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L115) [core/auth/public.py:57-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L57-L109)

## Main Flows

The repository supports these user actions:

- Account deletion request and recovery
- Password and Google OAuth login, with session and CSRF handling
- Google account link and unlink
- Goal create, view, edit, and delete
- AI-proposed goal plan review and idempotent acceptance
- Task list, detail, create, edit, complete, and delete, with revision conflict handling
- Agent tool reads and approval-gated writes for goals and tasks
- Digest-validated paginated export snapshots

The main REST endpoints are listed below.

| Method and path | Handler |
|---|---|
| `POST /api/v1/auth/login` | `login` |
| `GET /api/v1/auth/csrf` | `csrf` |
| `GET /api/v1/auth/google/callback` | `google_callback` |
| `POST /api/v1/auth/google/start` | `google_start` |
| `POST /api/v1/auth/google/unlink` | `google_unlink` |
| `GET /api/v1/auth/session` | `auth_session` |
| `POST /api/v1/auth/sessions/revoke-others` | `revoke_other_sessions` |
| `DELETE /api/v1/auth/sessions/{session_id}` | `revoke_session` |
| `GET /api/v1/auth/account/deletion-preview` | `preview_account_deletion` |
| `POST /api/v1/auth/account/deletion` | `accept_account_deletion` |
| `GET /api/v1/goals` | `list_goals` |
| `POST /api/v1/goals` | `create_goal` |
| `GET /api/v1/goals/{goal_id}` | `get_goal` |
| `PATCH /api/v1/goals/{goal_id}` | `update_goal` |
| `DELETE /api/v1/goals/{goal_id}` | `delete_goal` |
| `POST /api/v1/goals/{goal_id}/accept-plan` | `accept_plan` |
| `GET /api/v1/tasks` | `list_tasks` |
| `POST /api/v1/tasks` | `create_task` |
| `GET /api/v1/tasks/{task_id}` | `get_task` |
| `PATCH /api/v1/tasks/{task_id}` | `update_task` |
| `DELETE /api/v1/tasks/{task_id}` | `delete_task` |

Sources: [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85) [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63) [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87) [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107) [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123) [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145) [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167) [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64) [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119) [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139) [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155) [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177)

Account deletion runs as a durable background process. The following diagram shows the lifecycle.

```mermaid
graph TD
  REQ[Accepted deletion request] --> PEND[Pending operation]
  PEND --> SWEEP[Timer sweep every 30 seconds]
  SWEEP --> STAGE[process_account_deletion advances one stage]
  STAGE --> FIN[finalize_account_erasure removes sessions, Google identities, owner record]
  FIN --> DONE[Succeeded]
  DONE --> EXP[Purged after seven days]
```

The sweep runs `recover_account_deletions`, which handles up to four pending operations per run. Failed operations keep their status and are not removed.

Sources: [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202) [core/auth/deletion_worker.py:18-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L18-L57) [core/auth/deletion_worker.py:60-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L60-L73) [core/auth/deletion_routes.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L33-L33)

The scheduled job is `account_deletion.recover_sweep`, which runs every thirty seconds and calls `recover_account_deletions`. The context lists the external events `task.created`, `task.updated`, and `task.deleted`, but it does not describe their consumers.

Sources: [core/auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202)

## Technology Stack

The backend is written in Python. It uses FastAPI-style routers and dependencies, with `HTTPException` used for error responses. Pydantic models are used for request and response validation, such as `TaskRead` and `ValidationError`. Persistence uses async SQLAlchemy sessions. Redis is used for login throttling, per-address rate limits, and Google OAuth state. Google sign-in uses OIDC through Authlib and `httpx`. The service layer uses facades, typed scopes, and resumable staged jobs.

The web app is written in TypeScript and React. It uses React hooks with query and mutation objects, and `useTranslations` for localized labels.

Sources: [core/auth/routes.py:294-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L332) [modules/tasks/routes.py:118-135](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L135) [core/auth/routes.py:148-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L148-L173) [core/auth/google.py:11-11](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google.py#L11-L11) [core/auth/routes.py:1031-1130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1130) [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114) [apps/web/src/modules/goals/goal-detail.tsx:90-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L90-L152)

## Where to Start

A new developer should read these files first, in roughly this order:

1. `core/auth/routes.py`: login, Google OAuth, and session management.
2. `core/auth/dependencies.py`: session and CSRF dependencies that guard write requests.
3. `core/auth/public.py`: the public auth interface and active-account checks.
4. `modules/goals/routes.py` and `modules/goals/public.py`: goal endpoints and the goal facade.
5. `modules/tasks/routes.py` and `modules/tasks/public.py`: task endpoints and the task facade.
6. `core/auth/deletion_worker.py`: the account deletion recovery sweep.
7. `apps/web/src/modules/goals/goal-detail.tsx` and `apps/web/src/modules/account/account-deletion.tsx`: example web views for goals and account deletion.

For deeper reading, see [System Architecture](architecture), [Key Flows](key_flows), and [Configuration](configuration).

Sources: [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277) [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218) [core/auth/public.py:1-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L1-L405) [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185) [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262) [modules/tasks/routes.py:1-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L1-L195) [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125) [core/auth/deletion_worker.py:1-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L1-L202) [apps/web/src/modules/goals/goal-detail.tsx:1-577](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L1-L577) [apps/web/src/modules/account/account-deletion.tsx:1-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L1-L196)