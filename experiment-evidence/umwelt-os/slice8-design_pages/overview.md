# Platform Overview

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [modules/goals/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py)
- [modules/goals/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py)
- [modules/tasks/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py)
- [modules/tasks/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py)
- [core/auth/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py)
- [core/auth/dependencies.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py)
- [core/auth/deletion_routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py)
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
- [core/auth/deletion_cleanup.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py)
- [apps/web/src/modules/goals/goal-detail.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx)
- [apps/web/src/modules/goals/proposal-review.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx)
- [apps/web/src/modules/account/account-deletion.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx)
</details>

## Purpose and Scope

The repository holds an owner-scoped platform for managing strategic goals and their tasks. Owners can view, create, edit, and delete goals and tasks, and accept AI-proposed plans from a review screen. The platform also provides password and Google OAuth login, session management, and resumable account deletion with data erasure.
Sources: [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262), [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277), [apps/web/src/modules/account/account-deletion.tsx:1-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L1-L196)

The domain is strategic goal and task management for owners, supported by account authentication, preferences, and account lifecycle management. This page summarizes the repository layout, build and configuration, main flows, technology stack, and where to start. Flow-level detail is in [Architecture](architecture). That section reports only the configuration constants found in the code.
Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125), [core/auth/deletion_worker.py:1-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L1-L202)

## Repository Layout

The repository is a modular monorepo. Three top-level areas appear in the source paths:

- `modules/` holds per-feature backend modules such as `modules/goals` and `modules/tasks`. Each exposes a public surface through `public.py` and includes routes, a module `descriptor.py`, and an `erasure.py` that declares the tables it erases.
- `core/` holds platform code. `core/auth` contains the auth routes, dependencies, service, Google OAuth helpers, and the account deletion routes, worker, and cleanup code.
- `apps/web/` holds the web app. Its `src/modules/` folder contains feature modules such as `goals` and `account`, each with a client API layer, hooks, and presentational components.

Sources: [modules/goals/descriptor.py:16-16](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L16), [modules/goals/erasure.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L12-L14), [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277), [apps/web/src/modules/goals/goal-detail.tsx:1-577](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L1-L577), [apps/web/src/modules/account/account-deletion.tsx:1-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L1-L196)

```mermaid
graph TD
  repo[Repository] --> modules[modules: backend feature modules]
  repo --> core[core: platform and auth]
  repo --> web[apps/web: web app]
  modules --> goals[modules/goals]
  modules --> tasks[modules/tasks]
  core --> auth[core/auth]
  web --> wgoals[src/modules/goals]
  web --> waccount[src/modules/account]
```

Sources: [modules/goals/public.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L115), [modules/tasks/descriptor.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L14), [core/auth/deletion_routes.py:31-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L33), [apps/web/src/modules/goals/proposal-review.tsx:1-436](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L1-L436)

## Build, Run and Configuration

The configuration values below are the constants found in the code. They control CSRF expiry, session and receipt cookies, login throttling, export page size, and revision limits.

| Name | Value | Location |
|---|---|---|
| `CSRF_MAX_AGE_SECONDS` | 600 | `core/auth/dependencies.py:20` |
| `SESSION_COOKIE` | `bbd_session` | `core/auth/dependencies.py:18` |
| `RECEIPT_COOKIE` | `bbd_account_deletion` | `core/auth/deletion_routes.py:31` |
| `RECEIPT_SECONDS` | 7 * 24 * 3600 | `core/auth/deletion_routes.py:33` |
| `OWNER_LOCK_WAIT_SECONDS` | 3.0 | `core/auth/routes.py:67` |
| `_LOGIN_FREE_FAILURES` | 3 | `core/auth/routes.py:176` |
| `_LOGIN_MAX_BACKOFF_SECONDS` | 900 | `core/auth/routes.py:177` |
| `_LOGIN_FAILURE_WINDOW_SECONDS` | 3600 | `core/auth/routes.py:178` |
| `GOAL_EXPORT_PAGE_BYTES` | 16_777_216 | `modules/goals/public.py:115` |
| `MAX_REVISION` | 9_007_199_254_740_991 | `modules/goals/public.py:114` |
| `ERASURE_TABLES` (tasks) | `("tasks",)` | `modules/tasks/erasure.py:12` |
| `ERASURE_TABLES` (goals) | `goals` | `modules/goals/erasure.py:12` |

Sources: [core/auth/dependencies.py:18-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L20) [core/auth/deletion_routes.py:31-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L33) [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67) [core/auth/routes.py:176-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L178) [modules/goals/public.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L115) [modules/tasks/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L12-L12) [modules/goals/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L12-L12)

Module registration is controlled by the descriptor files. The goals descriptor sets `enabled` to `True` and `erasure_order` to 60. The tasks descriptor sets `id` to `tasks` and `version` to `1.0.0`.

Sources: [modules/goals/descriptor.py:16-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L39) [modules/tasks/descriptor.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L14)

## Main Flows

The platform's main user actions are owner bootstrap and login, goal and task CRUD, plan acceptance, account deletion, Google linking, and session management. The web UI calls REST routes under `/api/v1`, and goal and task routes delegate to the goals module's service facade. Flow-level detail is in [Architecture](architecture).

Sources: [core/auth/routes.py:234-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L242), [core/auth/routes.py:286-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L295)

| Flow | Method and path | Handler | Source |
|---|---|---|---|
| Owner bootstrap | GET `/api/v1/auth/setup-status` | `setup_status` | [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) |
| Owner bootstrap | POST `/api/v1/auth/setup` | `create_owner` | [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) |
| Password login | GET `/api/v1/auth/csrf` | `csrf` | [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) |
| Password login | POST `/api/v1/auth/login` | `login` | [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) |
| Session check | GET `/api/v1/auth/session` | `auth_session` | [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) |
| Logout | POST `/api/v1/auth/logout` | `logout` | [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) |
| Session management | GET `/api/v1/auth/sessions` | `list_sessions` | [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) |
| Session management | POST `/api/v1/auth/sessions/revoke-others` | `revoke_other_sessions` | [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) |
| Session management | DELETE `/api/v1/auth/sessions/{session_id}` | `revoke_session` | [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) |
| Password change | POST `/api/v1/auth/reauthenticate` | `reauthenticate` | [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) |
| Password change | POST `/api/v1/auth/password` | `change_password` | [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651) |

Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235), [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242), [core/auth/routes.py:286-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L295), [core/auth/routes.py:630-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L651), [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154), [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187), [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209), [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238), [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257)

Goal and task CRUD is exposed through the goals and tasks route modules. Each goal and task has a list, read, create, update, and delete route. Goal create and update are handled by the `GoalService` facade in `modules/goals/public.py`, which runs over an async SQLAlchemy session.

| Flow | Method and path | Handler | Source |
|---|---|---|---|
| Goal list and read | GET `/api/v1/goals` | `list_goals` | [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63) |
| Goal list and read | GET `/api/v1/goals/{goal_id}` | `get_goal` | [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107) |
| Goal write | POST `/api/v1/goals` | `create_goal` | [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87) |
| Goal write | PATCH `/api/v1/goals/{goal_id}` | `update_goal` | [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123) |
| Goal write | DELETE `/api/v1/goals/{goal_id}` | `delete_goal` | [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145) |
| Task list and read | GET `/api/v1/tasks` | `list_tasks` | [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64) |
| Task list and read | GET `/api/v1/tasks/{task_id}` | `get_task` | [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139) |
| Task write | POST `/api/v1/tasks` | `create_task` | [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119) |
| Task write | PATCH `/api/v1/tasks/{task_id}` | `update_task` | [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155) |
| Task write | DELETE `/api/v1/tasks/{task_id}` | `delete_task` | [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177) |

## Technology Stack

The backend is written in Python. The REST routes for owner goals under `/api/v1/goals` are protected routes that list, create, read, update, and delete goals and accept plan proposals. A shared helper, `_call`, maps domain exceptions to HTTP error responses.
Sources: [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185)

Authentication and authorization are built on FastAPI-style dependencies. These dependencies authenticate session tokens, enforce account or owner access, and apply CSRF and origin checks to write requests. Failed checks raise `HTTPException` with 401 or 403 status. The cryptographic helpers use HKDF-style key derivation, session middleware key selection, token hashing, and CSRF token signing and validation.
Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218)

The tasks module is exposed through a facade in `modules/tasks/public.py`. It supports owner-scoped paginated export pages with fence validation, along with soft delete under revision fencing and filtered queries. Its persistence layer is accessed through units of work, as shown by `create_task_in_uow`.
Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125)

It also does not describe the `apps/web` component beyond its role as a user-interface component.
Sources: [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185)

## Where to Start

Begin with the account routes in `core/auth/routes.py`. The `csrf` handler issues a client CSRF token and its signed HTTP-only cookie, which the other session-based flows depend on.
Sources: [core/auth/routes.py:286-291](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L291)

Next, read `core/auth/deletion_routes.py`. It implements password-confirmed account deletion and the browser-bound status receipt for the `/api/v1/auth/account` routes. Key symbols are `accept_account_deletion`, `preview_account_deletion`, `account_deletion_status`, `receipt_token`, and `set_receipt_cookie`. The `account_deletion_status` handler reads progress using only receipt authority, sets `Cache-Control` to `no-store`, and returns a 404 with `deletion_receipt_unavailable` when no receipt matches.
Sources: [core/auth/deletion_routes.py:1-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L1-L156); [core/auth/deletion_routes.py:136-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L156); [core/auth/deletion_routes.py:84-133](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L133); [core/auth/deletion_routes.py:58-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L81); [core/auth/deletion_routes.py:36-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L36-L39)

For goal behavior, read `modules/goals/routes.py`. The `_call` helper translates domain exceptions into HTTP statuses: `GoalMissing` becomes 404 `goal_not_found`, `GoalConflict` becomes 409 with the current revision when one is available, and `ValueError` becomes 422 `invalid_goal_request`.
Sources: [modules/goals/routes.py:38-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L38-L59)

Then read `modules/goals/public.py`. The `_current_entity_projection` helper projects only current canonical entities through the entity owner's read contract, skipping any entity that raises `LookupError` and removing duplicates from `entity_ids`. This is the module's public surface for goal reads, so it is a good place to see how cross-module data is handled.
Sources: [modules/goals/public.py:355-380](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L355-L380)

For tasks, read `modules/tasks/public.py`. The `_to_task_read` helper projects a live task row into a detached public `TaskRead` DTO, so callers never receive the persistence object itself.
Sources: [modules/tasks/public.py:279-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L279-L281)

On the web side, read `apps/web/src/modules/goals/proposal-review.tsx`. The `ProposalReviewHeader` component renders the review title and the proposal's ID and expected revision, and it shows a close button when an `onClose` handler is supplied. The revision shown here is the value used for the revision check when an AI-proposed plan is accepted.
Sources: [apps/web/src/modules/goals/proposal-review.tsx:225-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L225-L242)

For the module layout and how these pieces fit together, see [Architecture](architecture).
Sources: [modules/goals/public.py:355-380](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L355-L380)
