# Overview

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [modules/goals/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py)
- [core/auth/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py)
- [core/auth/dependencies.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py)
- [modules/goals/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py)
- [modules/tasks/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py)
- [core/auth/deletion_routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py)
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
- [core/auth/deletion_cleanup.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py)
</details>

## Purpose and Scope

The repository holds an owner-scoped goal and task management platform. It includes a web UI, backend REST routes, agent tools, and handling for authentication, sessions, and account lifecycle. Owners create, view, edit, and delete goals and tasks, review and accept AI-proposed goal plans, and manage sign-in, session control, and resumable account deletion.

Sources: [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277); [modules/goals/tools.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L67-L67)

This page introduces the repository layout, build, run and configuration, main flows, technology stack, and where a new developer should start. The backend is organized as modular feature packages, and the authentication package is `core/auth`. The available material does not include build or run commands, so those are not covered in detail here.

Sources: [core/auth/deletion_cleanup.py:1-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L1-L240)

## Repository Layout

The backend is organized as modular feature packages. The authentication package is `core/auth`, which holds the auth REST routes, request dependencies, deletion routes and services, the deletion worker, and the erasure cleanup logic. Feature modules such as `modules/goals` and `modules/tasks` each follow the same pattern: a `public.py` service facade, a `descriptor.py`, an `erasure.py`, and agent `tools.py`. The web side is also described as modular, with feature packages that each have their own UI. The available material does not list the exact top-level web folders.
Sources: [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277); [core/auth/deletion_cleanup.py:1-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L1-L240); [modules/goals/descriptor.py:16-16](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L16); [modules/goals/erasure.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L12-L14); [modules/tasks/descriptor.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L14); [modules/tasks/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L12-L12); [modules/goals/tools.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L67-L67)

## Build, Run and Configuration

The configuration constants that govern runtime behavior are listed below.

| Constant | Value | Location |
|---|---|---|
| `SESSION_COOKIE` | `bbd_session` | `core/auth/dependencies.py:18-18` |
| `CSRF_MAX_AGE_SECONDS` | `600` | `core/auth/dependencies.py:20-20` |
| `RECEIPT_COOKIE` | `bbd_account_deletion` | `core/auth/deletion_routes.py:31-31` |
| `RECEIPT_SECONDS` | `7 * 24 * 3600` | `core/auth/deletion_routes.py:33-33` |
| `OWNER_LOCK_WAIT_SECONDS` | `3.0` | `core/auth/routes.py:67-67` |
| `_LOGIN_FREE_FAILURES` | `3` | `core/auth/routes.py:176-176` |
| `_LOGIN_MAX_BACKOFF_SECONDS` | `900` | `core/auth/routes.py:177-177` |
| `_LOGIN_FAILURE_WINDOW_SECONDS` | `3600` | `core/auth/routes.py:178-178` |
| `MAX_REVISION` | `9_007_199_254_740_991` | `modules/goals/public.py:114-114` |
| `GOAL_EXPORT_PAGE_BYTES` | `16_777_216` | `modules/goals/public.py:115-115` |
| `ERASURE_TABLES` (tasks) | `("tasks",)` | `modules/tasks/erasure.py:12-12` |
| `erasure_order` (goals) | `60` | `modules/goals/descriptor.py:39-39` |

Sources: [core/auth/dependencies.py:18-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L20), [core/auth/deletion_routes.py:31-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L33), [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67), [core/auth/routes.py:176-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L178), [modules/goals/public.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L115), [modules/tasks/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L12-L12), [modules/goals/descriptor.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L39-L39)

Session and CSRF tokens are persisted as SHA-256 digests, not as raw values. CSRF cookies are accepted only within the configured expiry window, and their signatures are compared in constant time.

Sources: [core/auth/dependencies.py:44-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L44-L46), [core/auth/dependencies.py:63-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L63-L77)

## Main Flows

The owner-facing flows are served by REST routes under `/api/v1`, one scheduled job, and web UI actions in the `apps/web` feature modules. The tables below list each route with its method and handler.

**Authentication and session flows**

| Flow | Method and path | Handler |
|---|---|---|
| First-run setup | GET `/api/v1/auth/setup-status`, POST `/api/v1/auth/setup` | `setup_status`, `create_owner` |
| CSRF and password sign-in | GET `/api/v1/auth/csrf`, POST `/api/v1/auth/login`, POST `/api/v1/auth/logout` | `csrf`, `login`, `logout` |
| Session control | GET `/api/v1/auth/session`, GET `/api/v1/auth/sessions`, DELETE `/api/v1/auth/sessions/{session_id}`, POST `/api/v1/auth/sessions/revoke-others` | `auth_session`, `list_sessions`, `revoke_session`, `revoke_other_sessions` |
| Password change | POST `/api/v1/auth/reauthenticate`, POST `/api/v1/auth/password` | `reauthenticate`, `change_password` |
| Google sign-in and linking | GET `/api/v1/auth/google/callback`, GET `/api/v1/auth/google/status`, POST `/api/v1/auth/google/start`, POST `/api/v1/auth/google/unlink` | `google_callback`, `google_status`, `google_start`, `google_unlink` |

Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235), [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242), [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287), [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295), [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187), [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154), [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209), [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257), [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238), [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631), [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651), [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032), [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618), [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699), [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)

**Account deletion flow**

| Step | Method and path | Handler |
|---|---|---|
| Preview effects | GET `/api/v1/auth/account/deletion-preview` | `preview_account_deletion` |
| Accept deletion | POST `/api/v1/auth/account/deletion` | `accept_account_deletion` |
| Check status | GET `/api/v1/auth/account/deletion-status` | `account_deletion_status` |

Sources: [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59), [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85), [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)

The erasure of a deleted account is resumed by the scheduled job `recover_account_deletions`, which runs every thirty seconds. This sweep recovers staged account erasures that were not finished in an earlier run.

Sources: [core/auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)

**Goal and task flows**

| Action | Goal route | Task route |
|---|---|---|
| List | GET `/api/v1/goals` (`list_goals`) | GET `/api/v1/tasks` (`list_tasks`) |
| Create | POST `/api/v1/goals` (`create_goal`) | POST `/api/v1/tasks` (`create_task`) |
| View | GET `/api/v1/goals/{goal_id}` (`get_goal`) | GET `/api/v1/tasks/{task_id}` (`get_task`) |

## Technology Stack

The backend is written in Python. It uses FastAPI, with protected routes implemented as FastAPI dependencies that return an authenticated session or raise HTTP 401 or 403 errors. Cryptographic helpers use HKDF-style key derivation, and CSRF tokens are signed and validated. The stack also includes session middleware and origin checks for write requests. Google OAuth is used for sign-in.

Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218); [core/auth/dependencies.py:25-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L25-L34); [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60); [core/auth/dependencies.py:63-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L63-L77); [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185)

## Where to Start

Begin with `core/auth/deletion_routes.py`. It implements password-confirmed account deletion and the browser-bound status receipt for the `/api/v1/auth/account` routes. The main symbols are `accept_account_deletion`, `preview_account_deletion`, and `account_deletion_status`. The receipt is stored in an HTTP-only cookie, which lets the client poll deletion progress.
Sources: [core/auth/deletion_routes.py:1-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L1-L156)

Within that file, read `account_deletion_status` next. It reads progress using only receipt authority, so it still works after the session is revoked. It sets `Cache-Control` to `no-store`, returns 404 with `deletion_receipt_unavailable` when no operation matches the receipt, and refreshes the receipt cookie through `set_receipt_cookie`.
Sources: [core/auth/deletion_routes.py:136-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L156)

Next, read `core/auth/routes.py`. The `csrf` route issues a client CSRF token and its signed HTTP-only cookie. Clients call it before they sign in, so it is the entry point for the sign-in flow.
Sources: [core/auth/routes.py:286-291](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L291)

For the goal module, read `modules/goals/routes.py`. The `_call` helper translates domain exceptions into HTTP responses: `GoalMissing` becomes 404 with `goal_not_found`, `GoalConflict` becomes 409 and includes `current_revision` when it is available, and `ValueError` becomes 422 with `invalid_goal_request`. Reading it shows how goal errors reach clients.
Sources: [modules/goals/routes.py:38-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L38-L59)

Then read `modules/goals/public.py`. The `_current_entity_projection` helper keeps only current canonical entities by calling the knowledge entities public interface. It skips any entity that raises `LookupError`. This file shows how a feature module reads data owned by another module through its public surface. For the wider package layout, see [Architecture](architecture).
Sources: [modules/goals/public.py:355-380](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L355-L380)

Last, read `modules/tasks/public.py`. The `_to_task_read` helper projects a live task row into a detached `TaskRead` DTO, so callers receive a public data shape rather than the ORM object.
Sources: [modules/tasks/public.py:279-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L279-L281)
