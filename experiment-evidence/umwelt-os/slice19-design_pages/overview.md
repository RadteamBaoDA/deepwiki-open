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
- [modules/goals/tools.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py)
- [modules/tasks/tools.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py)
- [apps/web/src/modules/goals/api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts)
- [apps/web/src/modules/tasks/api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts)
</details>

## Purpose and Scope

## Repository Layout

The table below lists the top-level folders included in this run. Other folders are outside the scope of this page.

| Folder | What it holds in this run |
|---|---|
| `apps/` | Web client code. This run includes `apps/web/src/modules/` with the `account`, `goals`, and `tasks` folders, for example the task API wrapper `fetchTasks`, `getTask`, and `createTask`. |
| `core/` | Shared platform code. This run includes `core/auth/`, which holds the auth routes (`login`, `google_callback`, session revocation), dependencies, and account deletion routes, service, and worker. |
| `modules/` | Server feature modules. This run includes `modules/goals/` and `modules/tasks/`, each with a public facade (`public.py`), REST routes, agent tools, erasure definitions, and a descriptor. |
| `tests/` | Test code. This run includes `tests/unit/modules/` with the `goals` and `tasks` folders. |

Sources: [apps/web/src/modules/tasks/api.ts:1-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L1-L91), [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277), [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218), [core/auth/deletion_routes.py:1-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L1-L156), [core/auth/deletion_worker.py:1-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L1-L202), [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262), [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185), [modules/goals/tools.py:1-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L1-L253), [modules/goals/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L12-L12), [modules/goals/descriptor.py:16-16](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L16), [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125), [modules/tasks/routes.py:1-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L1-L195), [modules/tasks/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L12-L12), [modules/tasks/descriptor.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L12)

## Build, Run and Configuration

The configuration values below are fixed in code. They are not read from environment variables in the excerpts provided.

Authentication and session settings:
- `SESSION_COOKIE` is `bbd_session`.
- `CSRF_MAX_AGE_SECONDS` is `600`. A CSRF cookie is rejected if it has expired or if its expiry is more than this many seconds in the future.
- `OWNER_LOCK_WAIT_SECONDS` is `3.0`.
- Login throttling uses `_LOGIN_FREE_FAILURES` (`3`), `_LOGIN_FAILURE_WINDOW_SECONDS` (`3600`), and `_LOGIN_MAX_BACKOFF_SECONDS` (`900`).

Account deletion settings:
- `RECEIPT_COOKIE` is `bbd_account_deletion`.
- `RECEIPT_SECONDS` is `7 * 24 * 3600`, which is seven days.
- `ERASURE_TABLES` is `("tasks",)` in the tasks module and `goals` in the goals module.
- The deletion sweep runs at startup and every thirty seconds, handles at most four stages per sweep, and expires only terminal records after seven days.

Other settings:
- `GOAL_EXPORT_PAGE_BYTES` is `16_777_216`.
- `MAX_REVISION` is `9_007_199_254_740_991`.

Sources: [core/auth/dependencies.py:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L20-L20) [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67) [core/auth/routes.py:176-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L178) [core/auth/deletion_routes.py:31-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L33) [modules/tasks/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L12-L12) [modules/goals/erasure.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L12-L14) [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202) [modules/goals/public.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L115) [modules/goals/descriptor.py:16-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L16-L39) [modules/tasks/descriptor.py:12-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L14)

The deletion worker stores only SHA-256 digests of opaque authentication tokens, not the tokens themselves.

Sources: [core/auth/dependencies.py:44-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L44-L46)

## Main Flows

The main flows cover owner setup and sign-in, session and account management, goal and task management, account deletion, and the web UI actions that call these endpoints. The HTTP routes below are grouped by flow. Each group lists the method, path, and handler. The flow pages linked from this section are not listed in the available context, so no links are given here.

**Owner setup and sign-in.** A visitor checks whether first-run setup is complete with `setup_status`, then creates the owner with `create_owner`. Password sign-in uses `login`, and `csrf` provides the token for the session flow.

Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295)

**Session and password management.** Signed-in users read their session with `auth_session`, list sessions with `list_sessions`, and reauthenticate with `reauthenticate`. They can change their password with `change_password`, log out with `logout`, revoke a single session with `revoke_session`, and revoke all other sessions with `revoke_other_sessions`.

Sources: [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651) [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238)

**Google account linking.** `google_status` reports the linking state, `google_start` begins the link, `google_callback` completes the Google flow, and `google_unlink` removes the linked identity.

Sources: [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)

**Password-confirmed account deletion.** A signed-in user reviews the effects with `preview_account_deletion` and submits the request with `accept_account_deletion`. The user can check progress with `account_deletion_status`. The erasure is resumed by the scheduled job `recover_account_deletions`, which runs every thirty seconds.

Sources: [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85) [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) [core/auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)

```mermaid
sequenceDiagram
    participant Client as Signed-in user or external client
    participant API as Deletion routes
    participant Worker as recover_account_deletions
    Client->>API: GET deletion-preview
    Client->>API: POST deletion
    API-->>Client: Deletion request recorded
    loop every thirty seconds
        Worker->>Worker: Resume pending erasure
    end
    Client->>API: GET deletion-status
    API-->>Client: Erasure progress
```

Sources: [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85) [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) [core/auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)

**Goal management over REST.** Owners list goals with `list_goals`, read one with `get_goal`, and create one with `create_goal`. They update a goal with `update_goal` and delete it with `delete_goal`. AI plan proposals are accepted with `accept_plan`.

| Flow | Handler | Method and path |
|---|---|---|
| List goals | `list_goals` | GET /api/v1/goals |
| Read goal | `get_goal` | GET /api/v1/goals/{goal_id} |
| Create goal | `create_goal` | POST /api/v1/goals |
| Update goal | `update_goal` | PATCH /api/v1/goals/{goal_id} |
| Delete goal | `delete_goal` | DELETE /api/v1/goals/{goal_id} |
| Accept plan | `accept_plan` | POST /api/v1/goals/{goal_id}/accept-plan |

Sources: [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63) [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107) [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87) [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123) [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145) [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167)

**Task management over REST.** Owners list tasks with `list_tasks`, read one with `get_task`, and create one with `create_task`. They update a task with `update_task` and delete it with `delete_task`.

| Flow | Handler | Method and path |
|---|---|---|
| List tasks | `list_tasks` | GET /api/v1/tasks |
| Read task | `get_task` | GET /api/v1/tasks/{task_id} |
| Create task | `create_task` | POST /api/v1/tasks |
| Update task | `update_task` | PATCH /api/v1/tasks/{task_id} |
| Delete task | `delete_task` | DELETE /api/v1/tasks/{task_id} |

Sources: [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64) [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139) [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119) [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155) [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177)

**Web UI actions.** The web UI calls the same goal and task operations through component handlers. `onClick` in `ProposalReview` accepts a plan, and `ConfirmAcceptDialog.onConfirm` asks for confirmation first. `DeleteGoalDialog.onConfirm` and `DeleteTaskDialog.onConfirm` confirm deletions. `GoalForm` and `TaskForm` submit create and edit changes. `ChangePasswordDialog.submit` handles password changes from the account area. `PreferencesDialog` handles account preferences, and `AccountDeletionDialog` shows the deletion preview with a retry action.

Sources: [apps/web/src/modules/goals/proposal-review.tsx:413-416](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L413-L416) [apps/web/src/modules/goals/proposal-review.tsx:216-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L216-L216) [apps/web/src/modules/goals/goal-detail.tsx:124-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L124-L147) [apps/web/src/modules/tasks/task-detail.tsx:247-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L247-L256) [apps/web/src/modules/goals/goal-form.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L315-L317) [apps/web/src/modules/tasks/task-form.tsx:292-292](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L292-L292) [apps/web/src/modules/account/change-password-dialog.tsx:147-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L147-L149) [apps/web/src/modules/account/preferences-dialog.tsx:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L300-L302) [apps/web/src/modules/account/account-deletion.tsx:88-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L88-L95)

## Technology Stack

The backend is written in Python and uses FastAPI. Its dependencies return an authenticated `AuthSession` or raise `HTTPException` with 401 or 403 responses. Protected routes and write requests use CSRF token signing, validation, and origin checks.

Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218); [core/auth/dependencies.py:54-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L54-L60); [core/auth/dependencies.py:63-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L63-L77)

The web UI is written in TypeScript. Its API wrappers use a shared `apiRequest` helper to call the `/api/v1/goals` endpoints.

Sources: [apps/web/src/modules/goals/api.ts:1-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L1-L87); [apps/web/src/modules/goals/api.ts:22-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L22-L40)

Google sign-in is an external identity option, and linked Google identities are stored as Google Sign-In Links.

Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218)

## Where to Start

Begin with `core/auth/deletion_routes.py`, which implements password-confirmed account deletion for the `/api/v1/auth/account` routes. Read `preview_account_deletion` and `accept_account_deletion` first, then `account_deletion_status`, which reports progress from a browser-bound receipt held in an HTTP-only cookie. The status handler sets `Cache-Control` to `no-store` and can still answer after the session is revoked, because it relies on receipt authority. Helpers such as `receipt_token` and `set_receipt_cookie` are used there too.
Sources: [core/auth/deletion_routes.py:1-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L1-L156) [core/auth/deletion_routes.py:136-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L156) [core/auth/deletion_routes.py:84-133](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L133)

Next, read `modules/goals/tools.py`. It defines the goal agent tools on the `ToolRegistry` through `register_goal_tools`. The read tools (`goals.list`, `goals.get`) are separate from the approval-gated write tools (`goals.create`, `goals.update`, `goals.delete`). The write handlers run through the approved-write lifecycle, built by `_writer`, and call the public goals service.
Sources: [modules/goals/tools.py:1-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L1-L253) [modules/goals/tools.py:156-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L156-L253) [modules/goals/tools.py:87-104](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L87-L104) [modules/goals/tools.py:60-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L60-L69)

Then read `modules/goals/routes.py`, specifically the `_call` helper. It runs a goal operation and maps domain exceptions to HTTP responses: `GoalMissing` becomes a 404 with `goal_not_found`, `GoalConflict` becomes a 409 that includes the current revision when one is available, and `ValueError` becomes a 422 with `invalid_goal_request`.
Sources: [modules/goals/routes.py:38-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L38-L59)

Read `modules/goals/public.py` next to see how goal results are projected. `_current_entity_projection` keeps only entity IDs that the knowledge entities module still resolves for the caller's scope, and it removes duplicates while preserving order.
Sources: [modules/goals/public.py:355-380](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L355-L380)

For the task side, read `modules/tasks/public.py`. `_to_task_read` converts a live task row into a detached `TaskRead` DTO, so callers receive a copy rather than the ORM row.
Sources: [modules/tasks/public.py:279-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L279-L281)

Finally, read `core/auth/routes.py`, where the `csrf` endpoint issues a client CSRF token and its signed HTTP-only cookie.
Sources: [core/auth/routes.py:286-291](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L291) 
