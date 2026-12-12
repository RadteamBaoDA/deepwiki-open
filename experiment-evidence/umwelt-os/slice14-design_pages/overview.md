# Platform Overview

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [modules/goals/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py)
- [core/auth/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py)
- [core/auth/dependencies.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py)
- [modules/goals/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py)
- [modules/tasks/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py)
- [modules/goals/tools.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py)
</details>

## Purpose and Scope

This repository provides an owner-scoped personal productivity platform for strategic goals and tasks. It covers account lifecycle management, including bootstrap, login, sessions, and account erasure, along with a web UI for these features and agent tooling over goals and tasks. The domain is goal and task management for individual owners, with AI-proposed goal plans, account administration, and agent tool integration.


This page introduces the repository layout, build and configuration, main flows, technology stack, and where to start reading. The repository uses a feature-module layout: a core platform layer (`core/auth`), backend feature modules (`modules/goals`, `modules/tasks`) that expose REST routes and ToolRegistry tools, and a web app organized into per-feature UI modules (`apps/web/modules/*`).

Sources: [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277), [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185), [modules/tasks/routes.py:1-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L1-L195)

## Repository Layout

The architecture is a feature-module layout with three main areas:

- **`core/`** holds the core platform layer.
- **`modules/`** holds backend feature modules. Each exposes REST routes and, for goals, agent tools. Each module also contains a `descriptor.py` and an `erasure.py` that define its erasure behavior.
- **`apps/web/modules/*`** holds the web app, organized into one UI module per feature.


```mermaid
graph TD
    W[apps/web/modules/* : per-feature UI] --> R[modules/goals and modules/tasks : REST routes]
    R --> A[core/auth : sessions, CSRF, scope and write guards]
    G[modules/goals/tools.py : ToolRegistry tools] --> P[modules/goals/public.py : domain services]
    R --> P
```

Sources: [modules/tasks/routes.py:1-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L1-L195); [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277); [modules/goals/tools.py:60-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L60-L69); [core/auth/dependencies.py:165-165](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L165-L165)

## Build, Run and Configuration

Changing these values changes how the platform behaves.

Sources: [core/auth/dependencies.py:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L20-L20)

Session and CSRF settings are defined in the auth layer. `SESSION_COOKIE` is `bbd_session`, and `CSRF_MAX_AGE_SECONDS` is 600. A CSRF token is accepted only if its expiry lies within that window.

Sources: [core/auth/dependencies.py:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L18), [core/auth/dependencies.py:63-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L63-L77)

Login throttling is configured in `core/auth/routes.py`. The first 3 failures (`_LOGIN_FREE_FAILURES`) are free. Failures are counted over a 3600-second window (`_LOGIN_FAILURE_WINDOW_SECONDS`), and the backoff is capped at 900 seconds (`_LOGIN_MAX_BACKOFF_SECONDS`). The owner lock wait is `OWNER_LOCK_WAIT_SECONDS`, set to 3.0.

Sources: [core/auth/routes.py:176-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L178), [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67)

Account deletion receipts use the cookie `bbd_account_deletion` and last `RECEIPT_SECONDS`, which is 7 × 24 × 3600 seconds (7 days).

Sources: [core/auth/deletion_routes.py:31-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L33)

Goal exports are paginated. `GOAL_EXPORT_PAGE_BYTES` is 16,777,216 bytes (16 MiB). `MAX_REVISION` is 9,007,199,254,740,991, which is the largest safe integer.

Sources: [modules/goals/public.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L115)

Erasure order is set per module. The goals descriptor sets `erasure_order` to 60. Erasure of the `tasks` table is configured in `modules/tasks/erasure.py`.

Sources: [modules/goals/descriptor.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L39-L39), [modules/tasks/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L12-L12)

## Main Flows

Authentication and session handling are served by REST routes in `core/auth/routes.py`. `login` handles `POST /api/v1/auth/login`, `logout` handles `POST /api/v1/auth/logout`, and `auth_session` returns the current session on `GET /api/v1/auth/session`. `csrf` serves `GET /api/v1/auth/csrf`.

Sources: [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287)

Session inspection and revocation use `list_sessions` (`GET /api/v1/auth/sessions`), `revoke_other_sessions` (`POST /api/v1/auth/sessions/revoke-others`), and `revoke_session` (`DELETE /api/v1/auth/sessions/{session_id}`).

Sources: [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257)

Initial owner bootstrap uses `setup_status` (`GET /api/v1/auth/setup-status`) to check setup state and `create_owner` (`POST /api/v1/auth/setup`) to create the owner.

Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242)

Account preferences and password changes use `reauthenticate` (`POST /api/v1/auth/reauthenticate`) and `change_password` (`POST /api/v1/auth/password`). In the web app, `UserMenu` opens the change-password flow through `onOpenChangePassword`, and `ChangePasswordDialog` submits through `submit`. `PreferencesForm` closes the preferences dialog through `dismiss`.

Sources: [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651) [apps/web/src/modules/account/user-menu.tsx:129-129](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/user-menu.tsx#L129-L129) [apps/web/src/modules/account/change-password-dialog.tsx:147-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L147-L149) [apps/web/src/modules/account/preferences-dialog.tsx:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L300-L302)

## Technology Stack

The backend is written in Python and uses FastAPI. The auth dependencies use FastAPI dependency injection and raise `HTTPException`. Session handling uses a session middleware with HKDF-style key derivation, and CSRF tokens are signed and validated.

Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218); [core/auth/dependencies.py:25-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L25-L34); [core/auth/dependencies.py:37-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L37-L41)

## Where to Start

A new developer should read these files first:

1. `modules/goals/tools.py`, for how goal agent tools are registered through `register_goal_tools` and how write handlers use `_writer`.
2. `core/auth/routes.py`, for the CSRF endpoint and the session-related routes.
3. `modules/goals/routes.py`, for how REST routes call the goal service and translate domain errors to HTTP statuses.
4. `modules/goals/public.py`, for how goal results are projected to current canonical entities.

Then read the [System Architecture](architecture) page for the overall design. It is not covered here.

Sources: [modules/goals/tools.py:1-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L1-L253), [core/auth/routes.py:286-291](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L291), [modules/goals/routes.py:38-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L38-L59), [modules/goals/public.py:355-380](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L355-L380)
