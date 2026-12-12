# Repository Overview

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [modules/goals/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py)
- [core/auth/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py)
- [core/auth/dependencies.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py)
- [modules/goals/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py)
- [modules/tasks/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py)
- [modules/goals/descriptor.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py)
- [modules/tasks/descriptor.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py)
- [modules/tasks/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py)
- [core/auth/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py)
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
- [core/auth/deletion_cleanup.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py)
- [modules/goals/tools.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py)
- [modules/tasks/tools.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py)
- [apps/web/src/modules/goals/api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts)
</details>

## Purpose and Scope

This repository is a web app for owner-scoped account management, goals, and tasks. It pairs core authentication and account-lifecycle code with feature modules for goals and tasks. Its covered flows include owner bootstrap and sign-in, session handling, Google account linking, account preferences and password changes, and account deletion.

Sources: [core/auth/public.py:57-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L57-L109)

## Repository Layout


- `core/auth/` holds the shared auth package. It contains the auth routes (`routes.py`), request dependencies (`dependencies.py`), public helpers (`public.py`), Google OAuth helpers (`google.py`), and account-deletion code (`deletion_routes.py`, `deletion_cleanup.py`, `deletion_worker.py`).
- `modules/` holds backend feature modules. `modules/goals/` and `modules/tasks/` each define a `descriptor.py` for core registration, a `public.py` service, REST routes, agent `tools.py`, and `erasure.py`.
- `apps/web/src/modules/` holds frontend feature code, such as the goal API client (`api.ts`), goal detail view (`goal-detail.tsx`), and goal form (`goal-form.tsx`).

```mermaid
graph TD
  R["Repository"] --> C["core/auth: shared auth and account lifecycle"]
  R --> M["modules: backend feature modules"]
  R --> W["apps/web/src/modules: frontend feature modules"]
  M --> G["modules/goals"]
  M --> T["modules/tasks"]
```

Sources: [core/auth/routes.py:1-1277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1-L1277); [core/auth/deletion_cleanup.py:1-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L1-L240); [modules/goals/descriptor.py:1-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L1-L42); [modules/tasks/descriptor.py:1-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L1-L41); [apps/web/src/modules/goals/api.ts:17-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L17-L19)

Sources: [core/auth/dependencies.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L49-L49); [modules/tasks/tools.py:1-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L1-L234)

## Build, Run and Configuration

It does not show how to build or start the application. Their current values are:

- Session and CSRF: the session cookie is `bbd_session`, and the CSRF token maximum age is 600 seconds.
- Login throttling: three failures are free, the failure window is 3600 seconds, and the maximum backoff is 900 seconds.
- Account deletion: the receipt cookie is `bbd_account_deletion`, and the receipt lifetime is 7 days.
- Owner lock: the owner lock wait is 3.0 seconds.
- Goal export: each export page is capped at 16,777,216 bytes.
- Revision limit: `MAX_REVISION` is 9,007,199,254,740,991.
- Erasure order: the goals module has `erasure_order` set to 60, and the tasks module has descriptor `version` set to 1.0.0.

Sources: [core/auth/dependencies.py:18-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L20), [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67), [core/auth/routes.py:176-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L178), [core/auth/deletion_routes.py:31-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L33), [modules/goals/public.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L115), [modules/goals/descriptor.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L39-L39), [modules/tasks/descriptor.py:14-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L14-L14)

## Main Flows

The main flows cover owner bootstrap and sign-in, session handling, Google account linking, account preferences and password changes, account deletion, goal and task management, and one scheduled job. The HTTP endpoints below are the contracts the web frontend calls.

Owner bootstrap and authentication use the `core/auth` routes. `setup_status` reports whether setup is complete, and `create_owner` performs the first-time bootstrap. `login` and `logout` handle password sign-in and sign-out. `csrf` issues the CSRF token, `auth_session` returns the current session, and `reauthenticate` confirms the user's identity again. `list_sessions`, `revoke_session`, and `revoke_other_sessions` manage active sessions.

Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257)

Google account linking uses `google_status` to report link state, `google_start` to begin the OAuth flow, `google_callback` to complete it, and `google_unlink` to remove the link.

Sources: [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)

Account preferences and password changes use `change_password`. In the web app, `onOpenChangePassword` in `UserMenu` opens the dialog, and `submit` in `ChangePasswordDialog` sends the change. Preference edits are cancelled or reloaded through the `PreferencesForm` and `PreferencesStatusPanels` handlers.

Sources: [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651) [apps/web/src/modules/account/user-menu.tsx:129-129](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/user-menu.tsx#L129-L129) [apps/web/src/modules/account/change-password-dialog.tsx:147-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L147-L149) [apps/web/src/modules/account/preferences-dialog.tsx:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L300-L302) [apps/web/src/modules/account/preferences-dialog.tsx:120-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L120-L122)

Account deletion has three steps. The user previews what will be removed with `preview_account_deletion`, accepts with `accept_account_deletion`, and checks progress with `account_deletion_status`. The web app's `AccountDeletionDialog` retries the preview on failure. A background job, `recover_account_deletions`, runs every thirty seconds, as the diagram shows.

```mermaid
sequenceDiagram
    participant U as Signed-in user
    participant API as Deletion routes
    participant W as recover_account_deletions
    U->>API: GET deletion-preview (preview_account_deletion)
    U->>API: POST account/deletion (accept_account_deletion)
    U->>API: GET deletion-status (account_deletion_status)
    W->>W: Runs every thirty seconds
```

Sources: [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85) [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) [core/auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) [apps/web/src/modules/account/account-deletion.tsx:88-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L88-L95)

Goal management covers listing, reading, creating, updating, and deleting goals. The endpoints are `list_goals`, `get_goal`, `create_goal`, `update_goal`, and `delete_goal`. Plan acceptance uses `accept_plan`. In the UI, `onCreateGoal` in `GoalList` starts a new goal, `onEdit` and `onDelete` in `GoalActions` edit or delete one, `onConfirm` in `DeleteGoalDialog` confirms deletion, and `onClick` in `AcceptPlanButton` accepts a proposed plan. `onConfirm` in `ConfirmAcceptDialog` confirms the acceptance.

Sources: [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63) [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87) [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107) [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123) [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145) [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167) [apps/web/src/modules/goals/goal-list.tsx:215-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L215-L217) [apps/web/src/modules/goals/goal-detail.tsx:224-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L224-L229) [apps/web/src/modules/goals/goal-detail.tsx:124-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L124-L147) [apps/web/src/modules/goals/proposal-review.tsx:413-416](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L413-L416) [apps/web/src/modules/goals/proposal-review.tsx:216-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L216-L216)

Task management follows the same pattern. The endpoints are `list_tasks`, `get_task`, `create_task`, `update_task`, and `delete_task`. In the UI, `handleSubmit` in `TaskForm` saves a task, `onEdit` and `onDelete` in `TaskActions` edit or delete one, and `onConfirm` in `DeleteTaskDialog` confirms deletion.

Sources: [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64) [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119) [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139) [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155) [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177) [apps/web/src/modules/tasks/task-form.tsx:292-292](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L292-L292) [apps/web/src/modules/tasks/task-detail.tsx:104-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L104-L109) [apps/web/src/modules/tasks/task-detail.tsx:247-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L247-L256)

## Technology Stack

The backend is written in Python and uses FastAPI, as shown by its FastAPI dependencies and `HTTPException` responses. The frontend is written in TypeScript and calls the backend through `apiRequest`. The API is REST, versioned under `/api/v1`. Security relies on HKDF-style key derivation, session middleware, signed CSRF tokens, and origin checks. Sign-in supports passwords and Google OAuth. Agent tools are registered on a `ToolRegistry`. The material names no database or external service explicitly.

Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218) [core/auth/dependencies.py:37-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L37-L41) [apps/web/src/modules/goals/api.ts:1-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L1-L87) [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185)

## Where to Start

Start with `get_active_account` in `core/auth/public.py`. It decides whether an account is a complete active identity and fails closed: it returns `None` for disabled or incomplete accounts. Account 1 keeps legacy login, and other accounts also need the explicit multi-workspace rollout flag.
Sources: [core/auth/public.py:57-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L57-L109)

Next, read the `csrf` route in `core/auth/routes.py`. It issues a client CSRF token and sets its signed HTTP-only cookie, which shows how clients obtain CSRF protection.
Sources: [core/auth/routes.py:286-291](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L291)

For goal behavior, read `_current_entity_projection` in `modules/goals/public.py`. It limits a goal's entity IDs to current canonical entities, resolved through the entity owner's read contract.
Sources: [modules/goals/public.py:355-380](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L355-L380)

Then read `_call` in `modules/goals/routes.py`. It maps goal domain exceptions to HTTP responses: `GoalMissing` becomes 404, `GoalConflict` becomes 409, and `ValueError` becomes 422.
Sources: [modules/goals/routes.py:38-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L38-L59)

Read `modules/goals/tools.py` to see how goal agent tools are built. `register_goal_tools` registers read tools (`goals.list`, `goals.get`) and approval-gated write tools (`goals.create`, `goals.update`, `goals.delete`) on the ToolRegistry. Write handlers run through the approved-write lifecycle and call the public goals service.
Sources: [modules/goals/tools.py:1-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L1-L253); [modules/goals/tools.py:156-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L156-L253); [modules/goals/tools.py:87-104](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L87-L104); [modules/goals/tools.py:90-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L90-L102); [modules/goals/tools.py:60-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L60-L69)

For tasks, read `_to_task_read` in `modules/tasks/public.py`. It projects a live task row into a detached public DTO, which is the shape the task module exposes outward.
Sources: [modules/tasks/public.py:279-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L279-L281)

Finally, read the [Architecture](architecture) page for the layered design that connects the frontend, the core auth package, and the backend feature modules.
Sources: [modules/goals/tools.py:1-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L1-L253)
