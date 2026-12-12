# Overview

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [modules/goals/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py)
- [core/auth/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py)
- [core/auth/dependencies.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py)
- [modules/tasks/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py)
- [modules/goals/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py)
- [modules/tasks/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py)
- [core/auth/deletion_routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py)
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
- [apps/web/src/modules/account/account-deletion.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx)
- [apps/web/src/modules/goals/goal-detail.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx)
</details>

## Purpose and Scope

The repository appears to hold an owner-scoped productivity application for managing goals and tasks. Owners can review and accept AI-generated plan proposals for their goals. The application also secures owner accounts with password and Google sign-in, session control, and self-service account deletion with resumable erasure. This purpose is inferred from the component descriptions. The README and build files are empty, so the repository does not state it directly.
Sources: [C1]() [C2]() [C3]()

The domain covers goal and task management, account security, and the account data lifecycle. Account preferences, password changes, and data retention explanations are handled in the web app's account management area.
Sources: [C1]() [C6]() [C7]()

It covers the repository layout, build and configuration, the main owner flows, the technology stack, and where a new developer should start. The architecture is modular. Feature modules expose public entry points or facades and register descriptors with core. The code is split between a client-side web app and server-side modules and core packages. For the detailed layout, see the [Architecture](architecture) page.
Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218)

## Repository Layout

The codebase is modular. Feature modules expose public entry points or facades, register descriptors with core, and are split between a client-side web app and server-side modules and core packages. The top-level folders are:

- `apps/web`: the client-side web app.

Sources:

## Build, Run and Configuration

The build files and README are empty. The table below lists the configuration constants found in the source.

| Name | Value | Where it applies |
|---|---|---|
| `CSRF_MAX_AGE_SECONDS` | 600 | CSRF token expiry window |
| `SESSION_COOKIE` | `bbd_session` | Session cookie name |
| `RECEIPT_COOKIE` | `bbd_account_deletion` | Account deletion receipt cookie name |
| `RECEIPT_SECONDS` | 7 * 24 * 3600 | Receipt lifetime for account deletion |
| `OWNER_LOCK_WAIT_SECONDS` | 3.0 | Owner lock wait time |
| `_LOGIN_FREE_FAILURES` | 3 | Failed logins allowed before backoff |
| `_LOGIN_MAX_BACKOFF_SECONDS` | 900 | Maximum login backoff |
| `_LOGIN_FAILURE_WINDOW_SECONDS` | 3600 | Login failure counting window |
| `GOAL_EXPORT_PAGE_BYTES` | 16_777_216 | Goal export page size |
| `MAX_REVISION` | 9_007_199_254_740_991 | Maximum revision number |
| `ERASURE_TABLES` (tasks) | `("tasks",)` | Tables erased for tasks |
| `ERASURE_TABLES` (goals) | `goals` | Tables erased for goals |
| `multi_workspace_enabled` | flag | Multi-workspace switch used by goal tools |

Sources: [core/auth/dependencies.py:18-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L20) [core/auth/deletion_routes.py:31-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L33) [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67) [core/auth/routes.py:176-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L178) [modules/goals/public.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L115) [modules/goals/descriptor.py:16-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L39) [modules/tasks/descriptor.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L14) [modules/tasks/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L12-L12) [modules/goals/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L12-L12) [modules/goals/tools.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L67-L67)

The account deletion sweep runs at startup and every thirty seconds. Each sweep handles at most four stages. Failed records keep their status, and only succeeded records expire after seven days.

Sources: [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202)

## Main Flows

The owner-facing flows fall into six groups: owner bootstrap and login, Google account linking, sessions and password changes, account deletion, goal and task management, and export. Each group lists its HTTP endpoints and the handler that serves each one.

Owner bootstrap and login use `create_owner` for first-time setup, `setup_status` to check whether setup is done, and `login` for password sign-in. Clients check the session with `auth_session` and the CSRF token with `csrf`. Signing out uses `logout`.

Sources: [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287)

| Flow | Method and path | Handler |
|---|---|---|
| Owner setup | POST /api/v1/auth/setup | `create_owner` |
| Setup status | GET /api/v1/auth/setup-status | `setup_status` |
| Password login | POST /api/v1/auth/login | `login` |
| Current session | GET /api/v1/auth/session | `auth_session` |
| Logout | POST /api/v1/auth/logout | `logout` |
| CSRF token | GET /api/v1/auth/csrf | `csrf` |

Sources: [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287)

Google sign-in and linking use `google_start` to begin the OAuth flow and `google_callback` to complete it. Clients read link state with `google_status` and remove the link with `google_unlink`.

Sources: [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)

Sensitive actions require the owner to reauthenticate with a password first, through `reauthenticate`. Password changes go through `change_password`. Active sessions are listed with `list_sessions`. The owner can revoke all other sessions with `revoke_other_sessions` or revoke one session with `revoke_session`.

Sources: [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651) [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257)

Account deletion is resumable. The owner previews the effects with `preview_account_deletion`, submits the request with `accept_account_deletion`, and checks progress with `account_deletion_status`. A scheduled job, `recover_account_deletions`, runs every thirty seconds to resume erasure that was interrupted.

Sources: [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85) [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) [core/auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)

```mermaid
sequenceDiagram
    participant Owner
    participant Web as Web app
    participant API as Auth routes
    participant Worker as Deletion sweep
    Owner->>Web: Open account deletion
    Web->>API: GET deletion-preview
    API-->>Web: Effects of deletion
    Owner->>Web: Confirm deletion
    Web->>API: POST deletion
    API-->>Web: Request accepted
    loop Every 30 seconds
        Worker->>API: recover_account_deletions
    end
    Web->>API: GET deletion-status
    API-->>Web: Erasure progress
```

Sources: [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85) [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) [core/auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)

Goal management uses the goals API. Clients list goals with `list_goals`, create them with `create_goal`, read one with `get_goal`, update it with `update_goal`, and delete it with `delete_goal`. Reviewing an AI-generated plan ends with `accept_plan`, which accepts the plan for that goal.

Sources: [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63) [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87) [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107) [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123) [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145) [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167)

Task management uses the tasks API: `list_tasks`, `create_task`, `get_task`, `update_task`, and `delete_task`. The goals module also reconciles milestones with tasks and accepts plans idempotently, creating tasks and milestones as needed.

Sources: [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64) [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119) [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139) [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155) [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177) [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262)

Several web UI actions trigger these endpoints. Submitting an account deletion runs `submit` in the account deletion screen.

Sources: [apps/web/src/modules/goals/proposal-review.tsx:413-416](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L413-L416) [apps/web/src/modules/tasks/task-detail.tsx:107-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L107-L109) [apps/web/src/modules/tasks/task-detail.tsx:247-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L247-L256) [apps/web/src/modules/account/user-menu.tsx:129-129](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/user-menu.tsx#L129-L129) [apps/web/src/modules/account/change-password-dialog.tsx:147-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L147-L149) [apps/web/src/modules/account/user-menu.tsx:130-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/user-menu.tsx#L130-L132) [apps/web/src/modules/account/account-deletion.tsx:126-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L126-L128)

Goal exports are paginated snapshots. Each page carries a content digest, and `validate_export_fences` re-checks those digests before publication. The export logic and the `GoalService` facade live in `modules/goals/public.py`.

## Technology Stack

The server-side code is written in Python. The core authentication package defines FastAPI dependencies that authenticate session tokens, enforce account or owner access, and apply CSRF and origin checks to write requests. Each dependency returns the authenticated `AuthSession` or raises an `HTTPException` with a 401 or 403 status.
Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218); [core/auth/dependencies.py:63-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L63-L77)

Session and request security rely on hand-written cryptographic helpers in the same package. These include `derive_key` for HKDF-style key derivation, `session_middleware_secret` for session middleware key selection, token hashing, origin checks, and CSRF token signing and validation through `_csrf_signature` and `_valid_csrf`.
Sources: [core/auth/dependencies.py:25-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L25-L34); [core/auth/dependencies.py:37-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L37-L41)

The goals module exposes protected REST routes under `/api/v1/goals`, covering `list_goals`, `create_goal`, `get_goal`, `update_goal`, `delete_goal`, and `accept_plan`. A shared `_call` helper maps domain exceptions to HTTP error responses.
Sources: [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185); [modules/goals/routes.py:107-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L107-L119)

The tasks module is a facade for export and write paths. It provides owner-scoped export pages through `export_page` and `validate_export_fences`, with cursor encoding and decoding for pagination. It also includes `create_task_in_uow` and a `TaskService` wrapper, which indicates a unit-of-work pattern for persistence.
Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125); [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208); [modules/tasks/public.py:211-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L211-L262)

The client is a separate web app in `apps/web`, which handles account preferences, password changes, and account deletion. The supplied context does not name the client language, UI framework, database, or external services beyond Google OAuth sign-in, so those are not confirmed here.
Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218)

## Where to Start

Read the [Architecture](architecture) page first. It describes the modular layout: feature modules expose public entry points or facades, and they register descriptors with core.

Sources: [modules/goals/public.py:355-380](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L355-L380); [modules/tasks/public.py:279-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L279-L281)

Next, read the public facades for the two main domains, starting with `modules/goals/public.py`. Its `_current_entity_projection` shows how goal results are filtered to current canonical entities through the entity owner's read contract. The task facade in `modules/tasks/public.py` is shorter: `_to_task_read` turns a live task row into a detached public DTO.

Sources: [modules/goals/public.py:355-380](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L355-L380); [modules/tasks/public.py:279-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L279-L281)

Then read the HTTP layer for goals in `modules/goals/routes.py`. The `_call` helper translates domain exceptions into HTTP statuses: missing goals return 404, conflicts return 409 with the current revision when one is available, and invalid requests return 422.

Sources: [modules/goals/routes.py:38-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L38-L59)

For authentication, start with `core/auth/routes.py`. The `csrf` route issues a client CSRF token and sets its signed HTTP-only cookie, which is how clients check protection state.

Sources: [core/auth/routes.py:286-291](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L291)

Finally, read `core/auth/deletion_routes.py`. It implements password-confirmed account deletion and the `account_deletion_status` route, which reads progress from a browser-bound receipt cookie. This route still works after the session is revoked, so it is a useful file to study for the deletion lifecycle.

Sources: [core/auth/deletion_routes.py:1-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L1-L156); [core/auth/deletion_routes.py:136-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L156)
