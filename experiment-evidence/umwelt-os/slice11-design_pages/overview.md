# Overview

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [modules/goals/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py)
- [core/auth/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py)
- [core/auth/dependencies.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py)
- [modules/goals/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py)
- [modules/tasks/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py)
- [modules/tasks/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py)
- [core/auth/deletion_routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py)
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
- [apps/web/src/modules/account/account-deletion.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx)
</details>

## Purpose and Scope

The repository provides an owner-scoped platform for managing strategic goals and tasks. Users can review and accept AI-proposed goal plans. The platform secures access through password and Google sign-in, session control, and account management. Its domain also covers account lifecycle and authentication, including deletion with tracked, resumable erasure, along with first-run owner setup status, user preferences, and privacy and retention information.

Sources: [core/auth/deletion_routes.py:1-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L1-L156), [core/auth/deletion_worker.py:1-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L1-L202), [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277), [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262), [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125), [docs/legal/en-us/privacy.md:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/docs/legal/en-us/privacy.md#L1-L1)

This page gives an overview of the repository layout, the build and configuration situation, the main user flows, the technology stack, and the files to read first.

Sources: [apps/web/src/modules/account/account-deletion.tsx:1-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L1-L196), [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185), [modules/tasks/routes.py:1-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L1-L195)

## Repository Layout

The repository has three top-level areas.

| Folder | What it holds |
|---|---|
| `core/` | The platform layer. `core/auth` contains the auth routes, request dependencies, the Google OAuth client, account deletion routes, service, and the recovery worker. |
| `modules/` | Feature modules `goals` and `tasks`. Each has a `public.py` facade, a `routes.py` REST router, a `descriptor.py` with registration metadata, an `erasure.py` table list, and agent tools in `tools.py` (goals). |
| `apps/web/` | The web UI. The account deletion screen is at `apps/web/src/modules/account/`. |

Sources: [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277) [core/auth/deletion_worker.py:1-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L1-L202) [modules/tasks/routes.py:1-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L1-L195) [modules/goals/descriptor.py:16-16](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L16) [modules/goals/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L12-L12) [modules/goals/tools.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L67-L67) [apps/web/src/modules/account/account-deletion.tsx:1-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L1-L196)

## Build, Run and Configuration

The runtime configuration values that are defined in the code are listed below.

| Name | Value | Purpose |
|---|---|---|
| `SESSION_COOKIE` | `bbd_session` | Name of the session cookie |
| `CSRF_MAX_AGE_SECONDS` | `600` | Maximum CSRF token lifetime |
| `RECEIPT_COOKIE` | `bbd_account_deletion` | Name of the account deletion receipt cookie |
| `RECEIPT_SECONDS` | `7 * 24 * 3600` | Receipt lifetime, equal to seven days |
| `OWNER_LOCK_WAIT_SECONDS` | `3.0` | Wait time for the owner lock |

Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218), [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277), [core/auth/deletion_routes.py:1-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L1-L156), [core/auth/deletion_worker.py:1-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L1-L202)

## Main Flows

The platform's main user actions map to REST endpoints under `/api/v1`, a web UI, one scheduled job, and agent tools. Detailed flow pages are linked from the [Architecture](architecture) page.

**Owner bootstrap and login.** A client reads `setup_status` on `GET /api/v1/auth/setup-status`, creates the first owner with `create_owner` on `POST /api/v1/auth/setup`, and signs in with `login` on `POST /api/v1/auth/login`. It fetches a CSRF token with `csrf` on `GET /api/v1/auth/csrf`.
Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287)

**Google sign-in and account linking.** `google_start` on `POST /api/v1/auth/google/start` begins the flow, and `google_callback` on `GET /api/v1/auth/google/callback` completes the login. `google_status` on `GET /api/v1/auth/google/status` reports link state, and `google_unlink` on `POST /api/v1/auth/google/unlink` removes the link.
Sources: [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)

**Session control and password change.** Signed-in users read `auth_session` and `list_sessions`, end the current session with `logout`, and revoke sessions with `revoke_other_sessions` on `POST /api/v1/auth/sessions/revoke-others` or `revoke_session` on `DELETE /api/v1/auth/sessions/{session_id}`. `change_password` on `POST /api/v1/auth/password` changes the password. In the web UI, `ChangePasswordDialog` submits the change through its `submit` handler.
Sources: [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651) [apps/web/src/modules/account/change-password-dialog.tsx:147-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L147-L149)

**Account deletion and erasure.** A signed-in user previews the effects with `preview_account_deletion` on `GET /api/v1/auth/account/deletion-preview`, then confirms with `accept_account_deletion` on `POST /api/v1/auth/account/deletion`. `account_deletion_status` on `GET /api/v1/auth/account/deletion-status` reports progress. The scheduled job `recover_account_deletions` runs every thirty seconds and resumes pending erasures. In the web UI, `AccountDeletionDialog` offers a `retry` action when the preview fails.

## Technology Stack

The repository is written in Python. Its backend uses FastAPI, as shown by the FastAPI dependencies that raise `HTTPException` responses with 401 and 403 status codes [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218).

Authentication uses HKDF-style key derivation, session middleware, token hashing, and CSRF token signing and validation [core/auth/dependencies.py:25-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L25-L34); [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60). Google OAuth is an external sign-in service with a callback endpoint.



## Where to Start

Read `core/auth/deletion_routes.py` first. It implements password-confirmed account deletion for the `/api/v1/auth/account` routes and defines `preview_account_deletion`, `accept_account_deletion`, `account_deletion_status`, and the receipt helpers `receipt_token` and `set_receipt_cookie`.

Sources: [core/auth/deletion_routes.py:1-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L1-L156), [core/auth/deletion_routes.py:84-133](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L133)

The status endpoint `account_deletion_status` shows how deletion progress is tracked. It reads progress using only the receipt, so it still works after the session is revoked. It sets `Cache-Control` to `no-store` and returns a 404 with `deletion_receipt_unavailable` when no matching operation exists.

Sources: [core/auth/deletion_routes.py:136-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L156)

The receipt cookie is set on each status read. The cookie lifetime follows the operation's `expires_at`, and it is held as an HTTP-only cookie. The helpers that handle deletion requests are in the range below.

Next, read `core/auth/routes.py`. The `csrf` route issues a client CSRF token and its signed HTTP-only cookie, which clients need before making state-changing requests.

Sources: [core/auth/routes.py:286-291](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L291)

For a feature module, start with `modules/goals/routes.py`. The `_call` helper runs a goal operation and maps domain exceptions to HTTP responses: `GoalMissing` becomes 404 `goal_not_found`, `GoalConflict` becomes 409, and `ValueError` becomes 422 `invalid_goal_request`.

Sources: [modules/goals/routes.py:38-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L38-L59)

To understand how goals expose data to other parts of the system, read `modules/goals/public.py`. The `_current_entity_projection` function keeps only current canonical entities by checking them through the knowledge entities module's read contract, and it skips entries that raise `LookupError`. For tasks, `modules/tasks/public.py` shows `_to_task_read`, which turns a live task row into a detached `TaskRead` DTO.

Sources: [modules/goals/public.py:355-380](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L355-L380), [modules/tasks/public.py:279-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L279-L281)

For the overall layering of the core platform and the feature modules, read the [Architecture](architecture) page after these files.
