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
</details>

## Purpose and Scope

The repository provides an owner-scoped workspace where users create, update, and delete strategic goals and tasks, and review and accept AI-proposed goal plans. It also handles account authentication, session management, and resumable account deletion.

The domain combines strategic goal and task planning for account owners with identity and account lifecycle management. Password and Google OAuth sign-in, along with account settings and deletion, support that workspace.

For the overall system design, see [Architecture](architecture).
Sources: [core/auth/routes.py:286-291](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L291)

## Repository Layout

The backend is organized as a `core/` package and a `modules/` directory. The `core/auth/` package holds authentication, sessions, CSRF handling, Google OAuth, and account deletion:

- `core/auth/routes.py` contains the auth API: owner setup, password login, Google OAuth, password change, reauthentication, and session management.
- `core/auth/dependencies.py` contains the request dependencies that resolve sessions and enforce write access.
- `core/auth/deletion_routes.py`, `core/auth/deletion_service.py`, and `core/auth/deletion_worker.py` hold the account deletion API, its service logic, and the worker that resumes erasure.
- `core/auth/google.py` builds the Google OAuth client.

The `modules/` directory holds feature modules. Each module owns its public service, REST routes, agent tools, descriptor, and erasure metadata:

- `modules/goals/` contains `public.py` (goal service), `tools.py` (goal agent tools), `descriptor.py`, and `erasure.py`.
- `modules/tasks/` contains `routes.py` (task REST routes under `/api/v1/tasks`), `public.py` (task service), `tools.py` (task agent tools), `descriptor.py`, and `erasure.py`.

Their folders are not described here.

Sources: [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277), [core/auth/dependencies.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L49-L49), [core/auth/deletion_routes.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L36-L36), [core/auth/deletion_service.py:42-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L42-L42), [core/auth/deletion_worker.py:1-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L1-L202), [core/auth/google.py:11-11](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google.py#L11-L11), [modules/goals/public.py:139-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L139-L139), [modules/goals/tools.py:60-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L60-L69), [modules/goals/descriptor.py:16-16](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L16), [modules/goals/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L12-L12), [modules/tasks/routes.py:1-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L1-L195), [modules/tasks/public.py:448-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L448-L448), [modules/tasks/tools.py:1-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L1-L234), [modules/tasks/descriptor.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L12), [modules/tasks/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L12-L12)

## Build, Run and Configuration


| Setting | Value | Location |
|---|---|---|
| `CSRF_MAX_AGE_SECONDS` | 600 | core/auth/dependencies.py:20 |
| `SESSION_COOKIE` | `bbd_session` | core/auth/dependencies.py:18 |
| `OWNER_LOCK_WAIT_SECONDS` | 3.0 | core/auth/routes.py:67 |
| `RECEIPT_COOKIE` | `bbd_account_deletion` | core/auth/deletion_routes.py:31 |
| `RECEIPT_SECONDS` | 7 * 24 * 3600 | core/auth/deletion_routes.py:33 |
| `_LOGIN_FREE_FAILURES` | 3 | core/auth/routes.py:176 |
| `_LOGIN_MAX_BACKOFF_SECONDS` | 900 | core/auth/routes.py:177 |
| `_LOGIN_FAILURE_WINDOW_SECONDS` | 3600 | core/auth/routes.py:178 |
| `GOAL_EXPORT_PAGE_BYTES` | 16_777_216 | modules/goals/public.py:115 |

Sources: [core/auth/dependencies.py:18-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L20) [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67) [core/auth/routes.py:176-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L178) [core/auth/deletion_routes.py:31-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L33) [modules/goals/public.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L115-L115)

`CSRF_MAX_AGE_SECONDS` bounds how long a CSRF cookie is accepted. The validator rejects a cookie whose expiry is already past or more than the maximum age in the future, and it compares the token and signature in constant time. [core/auth/dependencies.py:63-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L63-L77)

Sources: [core/auth/dependencies.py:63-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L63-L77)

Opaque authentication tokens are persisted as SHA-256 digests, not as raw values. [core/auth/dependencies.py:44-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L44-L46)

Sources: [core/auth/dependencies.py:44-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L44-L46)

## Main Flows

This section does not link to them.

Sources: [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262)

### Owner sign-in and session handling

Visitors bootstrap an owner with `create_owner` and check readiness with `setup_status`. They sign in with `login` or start Google OAuth with `google_start`, which returns through `google_callback`. Signed-in users read the CSRF token from `csrf`, inspect state with `auth_session` and `list_sessions`, and end sessions with `logout`, `revoke_session`, or `revoke_other_sessions`. Sensitive changes go through `reauthenticate`, `change_password`, and `google_unlink`.

| Method | Path | Handler |
|---|---|---|
| GET | /api/v1/auth/setup-status | `setup_status` |
| POST | /api/v1/auth/setup | `create_owner` |
| POST | /api/v1/auth/login | `login` |
| GET | /api/v1/auth/csrf | `csrf` |
| GET | /api/v1/auth/session | `auth_session` |
| GET | /api/v1/auth/sessions | `list_sessions` |
| DELETE | /api/v1/auth/sessions/{session_id} | `revoke_session` |
| POST | /api/v1/auth/sessions/revoke-others | `revoke_other_sessions` |
| POST | /api/v1/auth/logout | `logout` |
| POST | /api/v1/auth/reauthenticate | `reauthenticate` |
| POST | /api/v1/auth/password | `change_password` |
| GET | /api/v1/auth/google/status | `google_status` |
| POST | /api/v1/auth/google/start | `google_start` |
| GET | /api/v1/auth/google/callback | `google_callback` |
| POST | /api/v1/auth/google/unlink | `google_unlink` |

Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235), [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242), [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295), [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287), [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154), [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209), [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257), [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238), [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187), [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631), [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651), [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618), [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699), [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032), [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)

### Account deletion and recovery

Signed-in users preview the deletion with `preview_account_deletion`, accept it with `accept_account_deletion`, and poll progress with `account_deletion_status`. A scheduled job, `recover_account_deletions`, runs every thirty seconds to resume erasure. The account settings UI shows the deletion state and offers a retry action.

```mermaid
graph TD
    A[GET deletion-preview<br/>preview_account_deletion] --> B[POST deletion<br/>accept_account_deletion]
    B --> C[GET deletion-status<br/>account_deletion_status]
    D[Scheduled job every 30 s<br/>recover_account_deletions] --> B
    D --> C
```

Sources: [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59), [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85), [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137), [core/auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167), [apps/web/src/modules/account/account-deletion.tsx:88-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L88-L95)

### Goal and task REST API

Goals and tasks use the same CRUD pattern: list, create, read, update, and delete. Goals also expose `accept_plan`, which accepts an AI-proposed plan. Acceptance is idempotent and creates the tasks and milestones the plan describes. Milestones that link to tasks are reconciled through the stored task IDs.

| Resource | Method | Path | Handler |
|---|---|---|---|
| Goal | GET | /api/v1/goals | `list_goals` |
| Goal | POST | /api/v1/goals | `create_goal` |
| Goal | GET | /api/v1/goals/{goal_id} | `get_goal` |
| Goal | PATCH | /api/v1/goals/{goal_id} | `update_goal` |
| Goal | DELETE | /api/v1/goals/{goal_id} | `delete_goal` |
| Goal | POST | /api/v1/goals/{goal_id}/accept-plan | `accept_plan` |
| Task | GET | /api/v1/tasks | `list_tasks` |
| Task | POST | /api/v1/tasks | `create_task` |
| Task | GET | /api/v1/tasks/{task_id} | `get_task` |

## Technology Stack

The repository is written in Python, as shown by its `.py` modules. It uses FastAPI for its dependencies and HTTP error handling, where failed checks raise `HTTPException` responses with 401 or 403 status codes. Authentication uses HKDF-style key derivation, token hashing, and CSRF token signing. Google OAuth is used for external sign-in and identity linking.

Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218); [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185); [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125)

## Where to Start

Begin with `core/auth/routes.py`. Its `csrf` handler issues a client CSRF token and signed HTTP-only cookie, which every state-changing request depends on. Read it first to see how the auth API starts a session.
Sources: [core/auth/routes.py:286-291](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L291)

Next, read `core/auth/deletion_routes.py`. It implements password-confirmed account deletion under the `/api/v1/auth/account` routes. Its `account_deletion_status` handler reads progress using only the receipt, which is stored in an HTTP-only cookie through `receipt_token` and `set_receipt_cookie`. It also returns `no-store` caching and a 404 `deletion_receipt_unavailable` code when no receipt matches. Key entry points are `preview_account_deletion` and `accept_account_deletion`.
Sources: [core/auth/deletion_routes.py:1-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L1-L156); [core/auth/deletion_routes.py:136-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L156); [core/auth/deletion_routes.py:36-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L36-L39)

For goal HTTP behavior, read `modules/goals/routes.py`. Its `_call` helper translates domain exceptions into HTTP responses: `GoalMissing` becomes 404 `goal_not_found`, `GoalConflict` becomes 409 with the current revision when one is available, and `ValueError` becomes 422 `invalid_goal_request`. Any new goal endpoint should route its service calls through this helper so error shapes stay consistent.
Sources: [modules/goals/routes.py:38-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L38-L59)

Then read `modules/goals/public.py`, especially `_current_entity_projection`. It filters a goal's `entity_ids` down to current canonical entities by calling the knowledge entities public API, and it silently skips entries that raise `LookupError`. This shows how goals depend on another module's read contract without reaching into its internals.
Sources: [modules/goals/public.py:355-380](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L355-L380)

Read `modules/goals/tools.py` to understand the agent surface. `register_goal_tools` registers read tools (`goals.list`, `goals.get`) and approval-gated write tools (`goals.create`, `goals.update`, `goals.delete`) on the `ToolRegistry`. Write handlers run through the approved-write lifecycle created by `_writer` and then call the public goals service.
Sources: [modules/goals/tools.py:1-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L1-L253); [modules/goals/tools.py:156-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L156-L253); [modules/goals/tools.py:60-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L60-L69)

Finally, read `modules/tasks/public.py`. Its `_to_task_read` function projects a live `Task` row into a detached `TaskRead` DTO. Use this pattern when exposing task data outside the tasks module so that callers never receive ORM objects.
Sources: [modules/tasks/public.py:279-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L279-L281)

For the overall module layout and how these pieces connect, see [Architecture](architecture).
Sources: [modules/goals/tools.py:1-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L1-L253); [core/auth/routes.py:286-291](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L291)
