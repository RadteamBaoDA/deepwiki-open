# Overview

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [modules/goals/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py)
- [core/auth/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py)
- [core/auth/dependencies.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py)
- [modules/goals/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py)
- [modules/tasks/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py)
- [modules/tasks/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py)
- [core/auth/deletion_routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py)
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
- [apps/web/src/modules/goals/goal-detail.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx)
- [apps/web/src/modules/goals/proposal-review.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx)
- [apps/web/src/modules/account/account-deletion.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx)
</details>

## Purpose and Scope

This repository is an owner-scoped productivity workspace. Owners use it to manage strategic goals, actionable tasks, and AI-proposed goal plans, which they can review and accept. It also provides password and Google sign-in, session control, and self-service account deletion with resumable erasure. The goals features are exposed as REST endpoints under `/api/v1/goals`, and the core auth layer supplies the authenticated `AuthSession` that these routes depend on.
Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218) [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185)

Other folders in the repository are not described here. For how these modules fit together, see [Architecture](architecture).
Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218)

## Repository Layout

The top-level folders in this view are listed below. Only the parts in this view are described.

| Folder | What it holds in this view |
|---|---|
| `apps/` | The web app. Under `apps/web/src/modules/`, the account, goals, and tasks UI modules are in this view (3 of 23 folders). |
| `core/` | The shared core package. Only `core/auth` is in this view (1 of 9 folders). It holds auth routes, dependencies, and account deletion logic. |
| `modules/` | Backend feature modules. The goals and tasks modules are in this view (2 of 23 folders). Each has a public service, REST routes, a descriptor, and erasure metadata. |
| `tests/` | Test code. Only `tests/unit/modules/` is in this view, for goals and tasks (2 of 23 folders). |


## Build, Run and Configuration

The configuration below comes from named constants in the source files.

| Setting | Value | Purpose |
|---|---|---|
| `SESSION_COOKIE` | `bbd_session` | Name of the session cookie. |
| `CSRF_MAX_AGE_SECONDS` | `600` | Maximum CSRF token lifetime. |
| `RECEIPT_COOKIE` | `bbd_account_deletion` | Cookie for the account-deletion receipt. |
| `RECEIPT_SECONDS` | `7 * 24 * 3600` | Receipt lifetime, seven days. |
| `OWNER_LOCK_WAIT_SECONDS` | `3.0` | Wait time when locking an owner. |
| `_LOGIN_FREE_FAILURES` | `3` | Failed logins allowed before backoff starts. |
| `_LOGIN_MAX_BACKOFF_SECONDS` | `900` | Maximum login backoff. |
| `_LOGIN_FAILURE_WINDOW_SECONDS` | `3600` | Window for counting login failures. |
| `GOAL_EXPORT_PAGE_BYTES` | `16_777_216` | Page size limit for goal export. |
| `MAX_REVISION` | `9_007_199_254_740_991` | Upper bound for revision numbers. |
| `ERASURE_TABLES` (tasks) | `("tasks",)` | Tables erased for the tasks module. |
| `ERASURE_TABLES` (goals) | `goals` | Table erased for the goals module. |

Sources: [core/auth/dependencies.py:18-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L20), [core/auth/deletion_routes.py:31-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L33), [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67), [core/auth/routes.py:176-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L178), [modules/goals/public.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L115), [modules/tasks/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L12-L12), [modules/goals/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L12-L12)

The deletion worker runs at startup and every thirty seconds. Each sweep processes at most four stages. Failed operations keep their status and original authority, and only terminal records expire after seven days.

Sources: [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202)

Session and CSRF tokens are persisted only as SHA-256 digests. CSRF cookies are rejected if they are malformed, expired, or more than `CSRF_MAX_AGE_SECONDS` in the future, or if the signature does not match. These checks return `False` and do not raise an error.

Sources: [core/auth/dependencies.py:44-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L44-L46), [core/auth/dependencies.py:63-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L63-L77)

## Main Flows

The main flows fall into five groups: password and session access, Google account linking and sign-in, account deletion, goal management, and task management. Each group lists the user action, the HTTP endpoint or UI action that starts it, and the handler that serves it. The [Architecture](architecture) page describes how these modules fit together.

Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187)

Password sign-in starts with `login` on `POST /api/v1/auth/login`. A signed-in user checks the current session with `auth_session` on `GET /api/v1/auth/session` and logs out with `logout` on `POST /api/v1/auth/logout`. Clients fetch CSRF tokens from `csrf` on `GET /api/v1/auth/csrf`. Owner bootstrap uses `setup_status` on `GET /api/v1/auth/setup-status` to check whether setup is needed, and `create_owner` on `POST /api/v1/auth/setup` to create the owner.

Sources: [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651) [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) [apps/web/src/modules/account/change-password-dialog.tsx:147-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L147-L149) [apps/web/src/modules/account/user-menu.tsx:129-129](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/user-menu.tsx#L129-L129)

Re-authentication runs through `reauthenticate` on `POST /api/v1/auth/reauthenticate`. Password changes go through `change_password` on `POST /api/v1/auth/password`, and the change-password dialog submits this form through its `submit` handler. Session control is available through `list_sessions` on `GET /api/v1/auth/sessions`, `revoke_session` on `DELETE /api/v1/auth/sessions/{session_id}`, and `revoke_other_sessions` on `POST /api/v1/auth/sessions/revoke-others`. The user menu opens the password dialog through `onOpenChangePassword`.

Sources: [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)

Google sign-in uses four endpoints. `google_status` on `GET /api/v1/auth/google/status` reports the linking state, and `google_start` on `POST /api/v1/auth/google/start` begins the flow. The external provider returns to `google_callback` on `GET /api/v1/auth/google/callback`, which links the external identity to the user. `google_unlink` on `POST /api/v1/auth/google/unlink` removes the link.

Sources: [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85) [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) [core/auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) [apps/web/src/modules/account/account-deletion.tsx:88-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L88-L95) [apps/web/src/modules/account/deletion-status.tsx:76-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L76-L78)

Account deletion has three steps. A user previews the deletion with `preview_account_deletion` on `GET /api/v1/auth/account/deletion-preview`, accepts it with `accept_account_deletion` on `POST /api/v1/auth/account/deletion`, and tracks progress with `account_deletion_status` on `GET /api/v1/auth/account/deletion-status`. The account deletion dialog and the status screen both offer a retry action that refetches their data. A scheduled job, `recover_account_deletions`, runs every thirty seconds to resume erasure that was left incomplete.

Sources: [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63) [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87) [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107) [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123) [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145) [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167) [apps/web/src/modules/goals/goal-list.tsx:136-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L136-L138) [apps/web/src/modules/goals/goal-detail.tsx:124-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L124-L147) [apps/web/src/modules/goals/proposal-review.tsx:413-416](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L413-L416) [apps/web/src/modules/goals/proposal-review.tsx:216-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L216-L216)

Goal flows run through `/api/v1/goals`.

## Technology Stack

The backend is written in Python. The core auth layer defines FastAPI dependencies that return the authenticated `AuthSession` or raise `HTTPException` with 401 or 403 responses. The goals routes are REST endpoints under `/api/v1/goals`.
Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218) [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185)

Authentication uses several mechanisms. The auth layer provides HKDF-style key derivation, session middleware key selection, token hashing, origin checks, and CSRF token signing and validation. Users can sign in with a password or with Google OAuth, and the Google callback links the external identity to the user.
Sources: [core/auth/dependencies.py:25-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L25-L34) [core/auth/dependencies.py:37-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L37-L41) [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60)

The tasks module exposes agent tools through `register_task_tools`, which is lazily re-exported from its public facade. Its write paths apply revision fencing and owner-scoped export pages with cursor encoding.
Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125) [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208)

The web front end lives under `apps/web/src/modules/`, with account, goals, and tasks modules. Each web module has a client API wrapper and public barrel exports. The locale resources are en-US. The summary does not name the front-end framework, so none is stated here.
Sources: [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114) [core/auth/dependencies.py:63-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L63-L77)

The build and configuration files were empty in this partial view, so no build tools, runtime versions, or external services beyond Google OAuth are documented.
Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218)

## Where to Start

Begin with `core/auth/deletion_routes.py`. It implements password-confirmed account deletion and the browser-bound status receipt, and its key symbols are `preview_account_deletion`, `accept_account_deletion`, `account_deletion_status`, `receipt_token`, and `set_receipt_cookie`. Read it alongside [Architecture](architecture) to see how the core auth layer fits with the feature modules.

Sources: [core/auth/deletion_routes.py:1-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L1-L156)

The `/deletion-status` handler, `account_deletion_status`, reads progress using only receipt authority, so it still works after session revocation. It sets `Cache-Control` to `no-store`, returns a 404 with `deletion_receipt_unavailable` when no receipt matches, and refreshes the receipt cookie with a remaining lifetime.

Sources: [core/auth/deletion_routes.py:136-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L156)

Next, read the CSRF endpoint in `core/auth/routes.py`. The `csrf` handler issues a client CSRF token together with its signed HTTP-only cookie, which is the basis for origin protection on the auth routes.

Sources: [core/auth/routes.py:286-291](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L291)

For the backend goals module, read `_call` in `modules/goals/routes.py` first. It translates domain exceptions into HTTP responses: `GoalMissing` becomes 404 with `goal_not_found`, `GoalConflict` becomes 409 with the conflict code and any `current_revision`, and `ValueError` becomes 422 with `invalid_goal_request`.

Sources: [modules/goals/routes.py:38-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L38-L59)

The public contract for goals is in `modules/goals/public.py`. The helper `_current_entity_projection` keeps only the entity IDs that still resolve through the knowledge entities module's read contract, and it removes duplicates while preserving order.

Sources: [modules/goals/public.py:355-380](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L355-L380)

For the backend tasks module, read `_to_task_read` in `modules/tasks/public.py`. It projects a live task row into a detached `TaskRead` DTO, so callers receive a copy rather than the ORM object.

Sources: [modules/tasks/public.py:279-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L279-L281)

On the web side, start with `ProposalReviewHeader` in `apps/web/src/modules/goals/proposal-review.tsx`. It shows the proposal review title and revision, and it provides a close action that is disabled while a request is pending. This is the entry point for the goal plan review flow.

Sources: [apps/web/src/modules/goals/proposal-review.tsx:225-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L225-L242)
