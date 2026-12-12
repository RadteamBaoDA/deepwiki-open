# Overview

# Purpose and Scope

This repository provides a web app for personal productivity and goal management. It covers account management, goals with AI plan review, owner task management, and a core authentication and account lifecycle layer. The core layer handles login, password verification, sessions, and account deletion.

This page describes the repository layout, build and configuration settings, main flows, technology stack, and where a new developer should start. Flow details live on the linked pages.

Sources: [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295), [modules/goals/routes.py:86-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L103), [modules/tasks/routes.py:118-135](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L135)

# Repository Layout

The repository is organized as feature modules, each with a public entry point. The main top-level folders are:

| Folder | Contents |
|---|---|
| `core/auth` | Authentication routes, FastAPI dependencies, account deletion routes, and the deletion recovery worker |
| `modules/goals` | Goal routes, public surface, erasure settings, and module descriptor |
| `modules/tasks` | Task routes, erasure settings, and module descriptor |
| `apps/web/src/modules/goals` | Goal list, goal detail, goal form, and plan proposal review UI |
| `apps/web/src/modules/tasks` | Task list, task detail, and task form UI |
| `apps/web/src/modules/account` | User menu, preferences dialog, password change, and account deletion UI |

Sources: [core/auth/dependencies.py:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L18), [core/auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167), [modules/goals/descriptor.py:16-16](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L16), [modules/tasks/descriptor.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L12), [apps/web/src/modules/goals/proposal-review.tsx:413-416](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L413-L416), [apps/web/src/modules/tasks/task-detail.tsx:247-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L247-L256), [apps/web/src/modules/account/user-menu.tsx:121-121](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/user-menu.tsx#L121-L121)

# Build, Run and Configuration

The provided context does not include build or run commands. It does list configuration constants that control sessions, CSRF, login throttling, account deletion receipts, and goal export. The table below shows the main values.

| Name | Value | Meaning |
|---|---|---|
| `SESSION_COOKIE` | `bbd_session` | Name of the session cookie |
| `CSRF_MAX_AGE_SECONDS` | `600` | Lifetime of CSRF tokens |
| `RECEIPT_COOKIE` | `bbd_account_deletion` | Cookie for the account deletion receipt |
| `RECEIPT_SECONDS` | `7 * 24 * 3600` | Receipt lifetime, seven days |
| `OWNER_LOCK_WAIT_SECONDS` | `3.0` | Wait time for the owner lock |
| `_LOGIN_FREE_FAILURES` | `3` | Failed logins allowed before backoff |
| `_LOGIN_MAX_BACKOFF_SECONDS` | `900` | Maximum login backoff |
| `_LOGIN_FAILURE_WINDOW_SECONDS` | `3600` | Window for counting login failures |
| `GOAL_EXPORT_PAGE_BYTES` | `16777216` | Page size for goal export |
| `MAX_REVISION` | `9007199254740991` | Maximum revision value |

Session lifetime is set from `session_lifetime_hours`. See the [Configuration](configuration) page for details.

Sources: [core/auth/dependencies.py:18-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L20), [core/auth/deletion_routes.py:31-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L33), [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67), [core/auth/routes.py:176-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L178), [modules/goals/public.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L115), [core/auth/routes.py:686-686](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L686-L686)

# Main Flows

The main user actions are password sign-in and session handling, account preferences and password change, Google account link and unlink, account deletion with receipt polling, and goal list, detail, and delete. The table lists the key HTTP endpoints. For step-by-step behavior, see [Key Flows](key_flows).

| Method and path | Handler |
|---|---|
| `POST /api/v1/auth/login` | `login` |
| `GET /api/v1/auth/session` | `auth_session` |
| `POST /api/v1/auth/password` | `change_password` |
| `POST /api/v1/auth/google/start` | `google_start` |
| `POST /api/v1/auth/google/unlink` | `google_unlink` |
| `POST /api/v1/auth/account/deletion` | `accept_account_deletion` |
| `GET /api/v1/auth/account/deletion-status` | `account_deletion_status` |
| `GET /api/v1/goals` | `list_goals` |
| `POST /{goal_id}/accept-plan` | `accept_plan` |
| `GET /api/v1/tasks` | `list_tasks` |

A scheduled job, `recover_account_deletions`, runs every thirty seconds. The diagram below shows the account deletion flow.

```mermaid
sequenceDiagram
    participant U as User
    participant W as Web UI
    participant A as Auth API
    participant K as Timer
    participant R as Deletion Worker
    U->>W: Confirm account deletion
    W->>A: POST /api/v1/auth/account/deletion
    A-->>W: Receipt cookie bbd_account_deletion
    W->>A: GET /api/v1/auth/account/deletion-status
    A-->>W: Current deletion status
    K->>R: Every thirty seconds
    R->>A: recover_account_deletions
```

Sources: [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295), [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154), [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651), [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699), [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134), [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85), [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137), [core/auth/deletion_routes.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L31), [modules/goals/routes.py:62-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L83), [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167), [modules/tasks/routes.py:63-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L115), [core/auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)

# Technology Stack

The backend is written in Python and uses FastAPI, as shown by the FastAPI dependencies in `core/auth`. The web UI is written in TypeScript using `.tsx` components under `apps/web`. Session and CSRF handling use cookies and request checks. Google OpenID Connect provides Google sign-in. The context does not name other frameworks or external services.

Sources: [core/auth/dependencies.py:18-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L20), [apps/web/src/modules/goals/proposal-review.tsx:413-416](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L413-L416), [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699)

# Where to Start

A new developer should read these files first:

1. `core/auth/dependencies.py`, which defines the session cookie, the CSRF age, and the FastAPI dependencies.
2. `core/auth/routes.py`, which contains login, session, password, and Google routes.
3. `core/auth/deletion_routes.py` and `core/auth/deletion_worker.py`, which cover account deletion and recovery.
4. `modules/goals/routes.py` and `modules/goals/public.py`, which cover goal endpoints and export limits.
5. `modules/tasks/routes.py`, which covers task endpoints.
6. `apps/web/src/modules/account/user-menu.tsx`, which is the entry point for account actions in the UI.

For system structure, read [Architecture](architecture). For flow details, read [Key Flows](key_flows). For settings, read [Configuration](configuration).

Sources: [core/auth/dependencies.py:18-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L20), [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295), [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85), [core/auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167), [modules/goals/routes.py:62-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L83), [modules/goals/public.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L115), [modules/tasks/routes.py:63-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L115), [apps/web/src/modules/account/user-menu.tsx:121-121](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/user-menu.tsx#L121-L121)## Purpose and Scope

This repository provides a web app for personal productivity and goal management. It covers account management, goals with AI plan review, owner task management, and a core authentication and account lifecycle layer. The core layer handles password sign-in, session security (including CSRF and origin checks on API requests), Google account linking, and account deletion.

This page describes what the repository is for and introduces the layout, build and run steps, main flows, technology stack, and onboarding path that the following sections cover.

Sources: none (the provided context is empty, so no source labels can be cited)

## Repository Layout

The evidence covers two top-level folders, `core/` and `modules/`. Other top-level folders are not shown in the provided context.

`core/` holds the shared authentication and account lifecycle layer. In `core/auth/`, `dependencies.py` defines the session cookie name `SESSION_COOKIE` (`bbd_session`) and `CSRF_MAX_AGE_SECONDS` (600). `routes.py` defines login throttling constants, including `_LOGIN_FREE_FAILURES` (3), `_LOGIN_MAX_BACKOFF_SECONDS` (900), and `_LOGIN_FAILURE_WINDOW_SECONDS` (3600). `deletion_routes.py` defines the `RECEIPT_COOKIE` (`bbd_account_deletion`) and `RECEIPT_SECONDS` (7 days) used for account deletion receipts.

Sources: [core/auth/dependencies.py:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L18), [core/auth/dependencies.py:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L20-L20), [core/auth/routes.py:176-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L178), [core/auth/deletion_routes.py:31-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L33)

`modules/` holds the feature modules. Each module contains a `descriptor.py` and an `erasure.py`. The `goals` module, in `modules/goals/`, has the following files:

- `descriptor.py` sets `enabled` and `erasure_order` (60).
- `erasure.py` defines `ERASURE_TABLES` as `("goals",)` and `ERASURE_OWNER`.
- `public.py` defines `MAX_REVISION` and `GOAL_EXPORT_PAGE_BYTES` (16,777,216 bytes).
- `tools.py` reads `multi_workspace_enabled` from the context settings.

Sources: [modules/goals/descriptor.py:16-16](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L16), [modules/goals/descriptor.py:39-

## Build, Run and Configuration

The provided context does not include build or run commands, such as install, test, or start steps. This section therefore covers only the configuration constants that the code defines. Values are listed as they appear in the source. Settings whose values are not stated are marked as such.

Session and CSRF settings control how the web app authenticates requests. The session cookie is named `SESSION_COOKIE` with value `bbd_session`. CSRF tokens are valid for `CSRF_MAX_AGE_SECONDS` = 600 seconds.

Sources: [core/auth/dependencies.py:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L18), [core/auth/dependencies.py:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L20-L20)

Login throttling is governed by three constants. `_LOGIN_FREE_FAILURES` is 3, so the first three failures are not delayed. `_LOGIN_FAILURE_WINDOW_SECONDS` is 3600, which sets the failure-counting window to one hour. `_LOGIN_MAX_BACKOFF_SECONDS` is 900, which caps the backoff at 15 minutes. `OWNER_LOCK_WAIT_SECONDS` is 3.0, which sets how long the auth routes wait for the owner lock. The session lifetime is set through `session_lifetime_hours`, but its value is not stated in the context.

Sources: [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67), [core/auth/routes.py:176-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L176), [core/auth/routes.py:177-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L177-L177), [core/auth/routes.py:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L178-L178), [core/auth/routes.py:686-686](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L686-L686)

Account deletion uses a receipt cookie. `RECEIPT_COOKIE` is named `bbd_account_deletion`, and `RECEIPT_SEC

## Technology Stack

The provided `<context>` is empty, so this section cannot confirm the languages, frameworks, or services the repository uses. The `<shared>` summary mentions FastAPI dependencies in `core/auth`, but it has no source label, so I have not included it as a verified fact.

Sources: none available. The `<context>` block contains no source labels to cite.

## Where to Start

I can't list the files or pages a new developer should read first. The `<context>` block is empty, so there are no source paths or labels to cite, and I won't name files from the summary alone.

To write this section, please provide the `<context>` content with the repository's file paths and page labels. Once it's supplied, I'll list the starting files and pages, each with its `Sources: [path:a-b]()` citation.

