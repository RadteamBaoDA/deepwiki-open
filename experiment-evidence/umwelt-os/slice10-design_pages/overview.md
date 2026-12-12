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
- [apps/web/src/modules/goals/goal-detail.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx)
- [apps/web/src/modules/account/account-deletion.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx)
- [modules/goals/tools.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py)
- [modules/tasks/tools.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py)
</details>

## Purpose and Scope

This repository holds an owner-scoped web and API application for managing strategic goals and tasks. It includes review and acceptance of AI-proposed goal plans. It also handles account sign-in, session control, and account deletion for signed-in users goalstasksproposal reviewsign-inaccount deletion.

The supplied context does not include build or run commands, so verify those steps against the repository's own project files.

## Repository Layout

The `core/auth` package holds the authentication layer. Its `routes.py` module provides owner bootstrap, password login, Google OAuth login and account linking, password reauthentication, and session management. Helpers in the same module handle CSRF cookies, audit logging, and Redis-backed login throttling. `deletion_worker.py` performs durable, resumable account erasure. `deletion_routes.py` exposes the deletion preview and acceptance endpoints.

Sources: [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277) [core/auth/deletion_worker.py:1-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L1-L202) [core/auth/deletion_routes.py:58-133](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L133)

The `modules` folder holds one folder per domain module, such as `goals` and `tasks`. Each module exposes a public service facade (`public.py`), REST routes that delegate to that facade, a descriptor, erasure table definitions, and agent tools. The `tasks` routes live under `/api/v1/tasks`, and the goal module defines the export size limit `GOAL_EXPORT_PAGE_BYTES`.

Sources: [modules/tasks/routes.py:1-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L1-L195) [modules/goals/public.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L115) [modules/tasks/descriptor.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L14) [modules/tasks/tools.py:1-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L1-L234)

The `apps/web` folder holds the React web client. Its `src/modules` folder groups UI code by domain. `goals/goal-detail.tsx` renders goal views, milestone checklists, and delete confirmation. `account/account-deletion.tsx` renders the account deletion section and its dialog.

Sources: [apps/web/src/modules/goals/goal-detail.tsx:1-577](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L1-L577) [apps/web/src/modules/account/account-deletion.tsx:1-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L1-L196)

```mermaid
graph TD
  A["apps/web (React client)"] --> B["core/auth/routes.py (auth API)"]
  A --> C["modules/tasks/routes.py (task API)"]
  C --> D["modules/tasks/public.py (tasks service)"]
  B --> E["core/auth/deletion_worker.py (erasure)"]
```

Sources: [apps/web/src/modules/goals/goal-detail.tsx:1-577](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L1-L577) [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277) [modules/tasks/routes.py:1-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L1-L195) [modules/tasks/public.py:448-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L448-L448) [core/auth/deletion_worker.py:1-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L1-L202)

## Build, Run and Configuration

This section lists only the configuration values found in source. Verify build and run steps against the repository's own project files.

| Name | Value | Location |
|---|---|---|
| `SESSION_COOKIE` | `bbd_session` | `core/auth/dependencies.py:18-18` |
| `CSRF_MAX_AGE_SECONDS` | `600` | `core/auth/dependencies.py:20-20` |
| `RECEIPT_COOKIE` | `bbd_account_deletion` | `core/auth/deletion_routes.py:31-31` |
| `RECEIPT_SECONDS` | `7 * 24 * 3600` | `core/auth/deletion_routes.py:33-33` |
| `OWNER_LOCK_WAIT_SECONDS` | `3.0` | `core/auth/routes.py:67-67` |
| `_LOGIN_FREE_FAILURES` | `3` | `core/auth/routes.py:176-176` |
| `_LOGIN_FAILURE_WINDOW_SECONDS` | `3600` | `core/auth/routes.py:178-178` |
| `_LOGIN_MAX_BACKOFF_SECONDS` | `900` | `core/auth/routes.py:177-177` |
| `GOAL_EXPORT_PAGE_BYTES` | `16_777_216` | `modules/goals/public.py:115-115` |
| `MAX_REVISION` | `9_007_199_254_740_991` | `modules/goals/public.py:114-114` |
| `ERASURE_TABLES` (tasks) | `("tasks",)` | `modules/tasks/erasure.py:12-12` |
| `ERASURE_TABLES` (goals) | `goals` | `modules/goals/erasure.py:12-12` |
| `erasure_order` (goals) | `60` | `modules/goals/descriptor.py:39-39` |

Sources: [core/auth/dependencies.py:18-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L20) [core/auth/deletion_routes.py:31-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L33) [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67) [core/auth/routes.py:176-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L178) [modules/goals/public.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L115) [modules/tasks/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L12-L12) [modules/goals/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L12-L12) [modules/goals/descriptor.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L39-L39)

The login throttle allows three failures free of backoff within a one-hour window, with backoff capped at 900 seconds. Deletion receipts live for seven days. Goal export is paginated in 16 MiB pages. The deletion sweep runs at startup and every thirty seconds, processes at most four operations per sweep, and only removes succeeded records after they expire.

Sources: [core/auth/routes.py:176-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L178) [core/auth/deletion_routes.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L33-L33) [modules/goals/public.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L115-L115) [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202)

## Main Flows

The main flows cover owner setup and login, Google OAuth, session control, account deletion, goal and task management, and goal plan acceptance. The endpoints below are the HTTP contracts that expose them, and the UI actions show where users trigger them. See [Architecture](architecture) for how these routes delegate to services.

Owner bootstrap and password login start with `setup_status` (GET `/api/v1/auth/setup-status`), then `create_owner` (POST `/api/v1/auth/setup`). Clients fetch a CSRF token from `csrf` (GET `/api/v1/auth/csrf`) and sign in through `login` (POST `/api/v1/auth/login`). They then read the current session with `auth_session` (GET `/api/v1/auth/session`), and end it with `logout` (POST `/api/v1/auth/logout`). Password changes use `change_password` (POST `/api/v1/auth/password`), and `reauthenticate` (POST `/api/v1/auth/reauthenticate`) handles re-verification.

Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651) [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631)

Google OAuth login and account linking use `google_status` (GET `/api/v1/auth/google/status`) to report link state, `google_start` (POST `/api/v1/auth/google/start`) to begin the flow, and `google_callback` (GET `/api/v1/auth/google/callback`) to complete it. `google_unlink` (POST `/api/v1/auth/google/unlink`) removes the link.

Sources: [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)

Session control lists sessions with `list_sessions` (GET `/api/v1/auth/sessions`). Users revoke one session with `revoke_session` (DELETE `/api/v1/auth/sessions/{session_id}`) or all other sessions with `revoke_other_sessions` (POST `/api/v1/auth/sessions/revoke-others`).

Sources: [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238)

Account deletion is staged and resumable. The scheduled job `recover_account_deletions` runs every thirty seconds and resumes erasure that was interrupted. In the UI, `AccountDeletionDialog` retries the preview through `preview.refetch`.

```mermaid
graph TD
  A[Preview deletion] --> B[Accept deletion]
  B --> C[Deletion status]
  B --> D[recover_account_deletions every 30 s]
  D --> C
```

Sources: [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85) [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) [core/auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) [apps/web/src/modules/account/account-deletion.tsx:88-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L88-L95)

Goal management covers list (GET `/api/v1/goals`), create (POST `/api/v1/goals`), read (GET `/api/v1/goals/{goal_id}`), update (PATCH `/api/v1/goals/{goal_id}`), and delete (DELETE `/api/v1/goals/{goal_id}`). In the UI, `GoalActions` triggers edit and delete, and `DeleteGoalDialog` confirms deletion. `GoalPager` requests the next and previous pages.

Sources: [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63) [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87) [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107) [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123) [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145) [apps/web/src/modules/goals/goal-detail.tsx:224-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L224-L229) [apps/web/src/modules/goals/goal-list.tsx:136-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L136-L138)

AI goal plan review and acceptance go through `accept_plan` (POST `/api/v1/goals/{goal_id}/accept-plan`). In the UI, `AcceptPlanButton` calls its `onClick` handler, and `ConfirmAcceptDialog` asks the owner to confirm. The service side makes acceptance idempotent: `modules/goals/public.py` creates tasks and milestones from the accepted plan, and it reconciles milestone-to-task links.

Sources: [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167) [apps/web/src/modules/goals/proposal-review.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L315-L317) [apps/web/src/modules/goals/proposal-review.tsx:413-416](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L413-L416) [apps/web/src/modules/goals/proposal-review.tsx:216-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L216-L216) [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262)

Task management covers list (GET `/api/v1/tasks`), create (POST `/api/v1/tasks`), read (GET `/api/v1/tasks/{task_id}`), update (PATCH `/api/v1/tasks/{task_id}`), and delete (DELETE `/api/v1/tasks/{task_id}`).

Sources: [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64) [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119) [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139) [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155) [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177) [apps/web/src/modules/tasks/task-detail.tsx:182-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L182-L184) [apps/web/src/modules/tasks/task-detail.tsx:199-201](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L199-L201) [apps/web/src/modules/tasks/task-detail.tsx:247-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L247-L256)

Paginated goal export is handled in the goals service, not a separate route in this contract. `export_page` produces snapshot pages with content digests, and `validate_export_fences` re-checks those digests before publication.

Sources: [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262)

## Technology Stack

The backend is written in Python. It uses FastAPI, which the auth dependencies rely on for request dependencies and `HTTPException` responses with 401 and 403 status codes. The authentication layer uses HKDF-style key derivation, token hashing, origin checks, and CSRF token signing and validation. The module barrels use TypeScript `index.ts` entry points. The stack includes Google OAuth for sign-in and account linking. The supplied context does not name any database or other external service.

Sources:

## Where to Start

Read `modules/goals/routes.py` first to see how the REST layer hands work to services. The `_call` helper runs a goal operation and translates domain exceptions into HTTP responses: `GoalMissing` becomes a 404, `GoalConflict` becomes a 409 with the current revision when one exists, and `ValueError` becomes a 422.
Sources: [modules/goals/routes.py:38-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L38-L59)

Next, read `modules/goals/public.py`, the public facade for the goals module. Its `_current_entity_projection` helper keeps only entity IDs that still resolve through the knowledge module's public read contract, and it removes duplicates while preserving order. This shows how one module reads data owned by another without reaching into its internals.
Sources: [modules/goals/public.py:355-380](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L355-L380)

Then read `modules/goals/tools.py` to understand agent access. `register_goal_tools` defines the read tools `goals.list` and `goals.get`, and the approval-gated write tools `goals.create`, `goals.update`, and `goals.delete`. The write handlers run through the approved-write lifecycle and call the public goals service, so agents never write goals directly.
Sources: [modules/goals/tools.py:1-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L1-L253)

For the tasks module, start with `modules/tasks/public.py`. The `_to_task_read` function converts a live task row into a detached `TaskRead` DTO, so callers receive a copy rather than the database-backed object.
Sources: [modules/tasks/public.py:279-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L279-L281)

For authentication, read `core/auth/routes.py`, especially the `/csrf` endpoint. The `csrf` handler issues a client CSRF token and sets its signed HTTP-only cookie, which the password and Google OAuth flows rely on.
Sources: [core/auth/routes.py:286-291](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L291)

For account deletion, read `core/auth/deletion_routes.py` in full. It covers the `/api/v1/auth/account` routes, including `preview_account_deletion` and `accept_account_deletion`, and it holds the browser-bound receipt in an HTTP-only cookie.
Sources: [core/auth/deletion_routes.py:1-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L1-L156)

Finally, read the `account_deletion_status` handler in the same file. It returns deletion progress based only on receipt authority, so it still works after the session is revoked. It sets `Cache-Control: no-store`, returns a 404 with `deletion_receipt_unavailable` when no receipt matches, and refreshes the receipt cookie with a remaining lifetime.
Sources: [core/auth/deletion_routes.py:136-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L156)
