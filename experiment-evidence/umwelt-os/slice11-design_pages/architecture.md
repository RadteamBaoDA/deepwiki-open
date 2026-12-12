# Architecture

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [modules/goals/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py)
- [modules/tasks/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py)
- [core/auth/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py)
- [core/auth/dependencies.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py)
- [modules/goals/descriptor.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py)
- [modules/tasks/descriptor.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py)
- [core/auth/deletion_cleanup.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py)
- [core/auth/deletion_worker.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py)
- [modules/goals/models.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py)
- [modules/tasks/models.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py)
- [core/auth/models.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py)
- [apps/web/src/modules/goals/api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts)
- [apps/web/src/modules/tasks/api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts)
</details>

## Purpose and Scope

The system is divided into a core platform layer, `core/auth`, and two feature modules, `modules/goals` and `modules/tasks`. Each feature module exposes a facade, REST routes under `/api/v1`, agent tools, and registration metadata. The source material does not name a specific architectural pattern.


The web UI modules depend on the backend only through HTTP calls to `/api/v1`. The web UI does not reach into backend internals directly.


The backend parts are isolated from one another at the data layer.


## Components

Refer to it for the overall layout.

The tasks facade in `modules/tasks/public.py` covers export pages with fence validation, task creation through `create_task_in_uow`, and soft deletion through `delete_task`. Goal acceptance uses `create_task_in_uow` while holding the goal fence. The goals facade in `modules/goals/public.py` provides `list_goals`, `get_goal`, and `delete_goal`. `delete_goal` calls `tasks.detach_goal_tasks` before deleting the goal.

Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125) [modules/tasks/public.py:390-445](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L390-L445) [modules/goals/public.py:729-748](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L729-L748) [modules/goals/public.py:751-791](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L751-L791) [modules/goals/public.py:794-836](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L794-L836)

The web UI modules call the REST routes through client wrappers. The goals wrappers in `apps/web/src/modules/goals/api.ts` and the tasks wrappers in `apps/web/src/modules/tasks/api.ts` build requests to `/api/v1/goals` and `/api/v1/tasks` through `apiRequest`. Mutating calls include CSRF headers.

Sources: [apps/web/src/modules/goals/api.ts:1-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L1-L87) [apps/web/src/modules/tasks/api.ts:1-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L1-L91)

```mermaid
graph TD
  subgraph u0["apps"]
    c0["apps/web"]
    c1["apps/web/modules/account"]
    c2["apps/web/modules/goals"]
    c3["apps/web/modules/tasks"]
  end
  subgraph u1["core"]
    c4["core/auth"]
  end
  subgraph u2["modules"]
    c5["modules/goals"]
    c6["modules/tasks"]
  end
  c2 -->|1| c3
  c5 -->|13| c6
  c6 -->|1| c4
  c6 -->|7| c5
```

## Dependencies

The web UI modules under `apps/web/src/modules` depend on the backend only through HTTP calls to `/api/v1`. The goals client uses `fetchGoals` (GET `/api/v1/goals`), `getGoal` (GET `/api/v1/goals/{id}`), `createGoal` (POST), `updateGoal` (PATCH), `deleteGoal` (DELETE), and `acceptPlan` (POST `/api/v1/goals/{id}/accept-plan`).

Sources: [apps/web/src/modules/goals/api.ts:13-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L79)

The tasks client depends on the tasks routes in the same way. It uses `fetchTasks` and `getTask` for reads, `createTask` for creation, `updateTask` (PATCH) for changes, and `deleteTask` (DELETE) for removal.

Sources: [apps/web/src/modules/tasks/api.ts:29-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L85)

The account screens depend on auth and settings routes. `useChangePassword` posts to `/api/v1/auth/password` from `ChangePasswordDialog`. `acceptAccountDeletion` posts to `/api/v1/auth/account/deletion`. `AccountDeletionIntro` reads `/api/v1/exports/json`. `usePreferencesSave` sends a PUT to `/api/v1/settings/preferences` from `PreferencesDialog`.

| Consumer | Call | Route |
|---|---|---|
| `useChangePassword` (`ChangePasswordDialog`) | POST | `/api/v1/auth/password` |
| `acceptAccountDeletion` | POST | `/api/v1/auth/account/deletion` |
| `AccountDeletionIntro` | GET | `/api/v1/exports/json` |
| `usePreferencesSave` (`PreferencesDialog`) | PUT | `/api/v1/settings/preferences` |

Sources: [apps/web/src/modules/account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39); [apps/web/src/modules/account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40); [apps/web/src/modules/account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52); [apps/web/src/modules/account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408)

On the backend, `core/auth/dependencies.py` depends on the application `Settings` object held in `request.app.state`. It reads `session_idle_hours` and `multi_workspace_enabled` from it. It also depends on the `AuthSession` store, accessed through an async database session, and on FastAPI's `HTTPException` to return 401 and 403 responses. Its cookie name, `bbd_session`, and CSRF lifetime of 600 seconds are module constants.

Sources: [core/auth/dependencies.py:1-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L1-L218); [core/auth/dependencies.py:18-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L20); [core/auth/dependencies.py:109-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L109-L146)

`get_active_account` in `core/auth/public.py` depends on the `Owner` model, workspace resolution through `resolve_workspace_context`, and `normalize_account_email` to validate an account's email. Account 1 keeps legacy login, and other accounts require the `multi_workspace_enabled` rollout flag.

Sources: [core/auth/public.py:57-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L57-L109)

The goals module depends on the tasks module's facade. `reconcile_task_milestone` in `modules/goals/public.py` imports `modules.tasks` public at call time and calls `linked_task_completion` to get each linked task's completion state. It also depends on the `Scope` object for workspace isolation and on a database session that holds the goal locks.

Sources: [modules/goals/public.py:486-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L486-L537)

## Endpoints


Authentication and session routes sit under `/api/v1/auth`. The setup routes are `GET /api/v1/auth/setup-status` (`setup_status`) and `POST /api/v1/auth/setup` (`create_owner`). Sign-in and session control use `POST /api/v1/auth/login` (`login`), `POST /api/v1/auth/logout` (`logout`), `POST /api/v1/auth/reauthenticate` (`reauthenticate`), `GET /api/v1/auth/session` (`auth_session`), `GET /api/v1/auth/sessions` (`list_sessions`), `POST /api/v1/auth/sessions/revoke-others` (`revoke_other_sessions`), and `DELETE /api/v1/auth/sessions/{session_id}` (`revoke_session`). `GET /api/v1/auth/csrf` (`csrf`) returns the CSRF token for clients. Password changes use `POST /api/v1/auth/password` (`change_password`).

Sources: [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651) [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257)

Google sign-in endpoints are also under `/api/v1/auth`. `POST /api/v1/auth/google/start` (`google_start`) begins the OAuth flow, and `GET /api/v1/auth/google/callback` (`google_callback`) completes the login when Google returns. `GET /api/v1/auth/google/status` (`google_status`) reports the link state, and `POST /api/v1/auth/google/unlink` (`google_unlink`) removes the Google sign-in link.

Sources: [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)

Account deletion endpoints are defined in `core/auth/deletion_routes.py`. `GET /api/v1/auth/account/deletion-preview` (`preview_account_deletion`) shows the effects of deleting the account before confirmation. `POST /api/v1/auth/account/deletion` (`accept_account_deletion`) confirms the deletion, and `GET /api/v1/auth/account/deletion-status` (`account_deletion_status`) reports the status of the tracked deletion request.

Sources: [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85) [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)

Goal endpoints are provided by the goals module under `/api/v1/goals`. `GET /api/v1/goals` (`list_goals`) and `POST /api/v1/goals` (`create_goal`) handle the collection. `GET /api/v1/goals/{goal_id}` (`get_goal`), `PATCH /api/v1/goals/{goal_id}` (`update_goal`), and `DELETE /api/v1/goals/{goal_id}` (`delete_goal`) handle a single goal. `POST /api/v1/goals/{goal_id}/accept-plan` (`accept_plan`) accepts an AI-proposed plan for a goal.

Sources: [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63) [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87) [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107) [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123) [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145) [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167)

Task endpoints are provided by the tasks module under `/api/v1/tasks`. `GET /api/v1/tasks` (`list_tasks`) and `POST /api/v1/tasks` (`create_task`) handle the collection. `GET /api/v1/tasks/{task_id}` (`get_task`), `PATCH /api/v1/tasks/{task_id}` (`update_task`), and `DELETE /api/v1/tasks/{task_id}` (`delete_task`) handle a single task.

Sources: [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64) [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119) [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139) [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155) [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177)

| Method | Path | Handler | Source |
|---|---|---|---|
| DELETE | /api/v1/auth/sessions/{session_id} | revoke_session | [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) |
| DELETE | /api/v1/goals/{goal_id} | delete_goal | [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145) |
| DELETE | /api/v1/tasks/{task_id} | delete_task | [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177) |
| GET | /api/v1/auth/account/deletion-preview | preview_account_deletion | [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) |
| GET | /api/v1/auth/account/deletion-status | account_deletion_status | [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) |
| GET | /api/v1/auth/csrf | csrf | [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) |
| GET | /api/v1/auth/google/callback | google_callback | [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) |
| GET | /api/v1/auth/google/status | google_status | [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) |
| GET | /api/v1/auth/session | auth_session | [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) |
| GET | /api/v1/auth/sessions | list_sessions | [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) |
| GET | /api/v1/auth/setup-status | setup_status | [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) |
| GET | /api/v1/goals | list_goals | [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63) |
| GET | /api/v1/goals/{goal_id} | get_goal | [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107) |
| GET | /api/v1/tasks | list_tasks | [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64) |
| GET | /api/v1/tasks/{task_id} | get_task | [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139) |
| PATCH | /api/v1/goals/{goal_id} | update_goal | [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123) |
| PATCH | /api/v1/tasks/{task_id} | update_task | [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155) |
| POST | /api/v1/auth/account/deletion | accept_account_deletion | [core/auth/deletion_routes.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L84-L85) |
| POST | /api/v1/auth/google/start | google_start | [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) |
| POST | /api/v1/auth/google/unlink | google_unlink | [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) |
| POST | /api/v1/auth/login | login | [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) |
| POST | /api/v1/auth/logout | logout | [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) |
| POST | /api/v1/auth/password | change_password | [core/auth/routes.py:650-651](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L650-L651) |
| POST | /api/v1/auth/reauthenticate | reauthenticate | [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) |
| POST | /api/v1/auth/sessions/revoke-others | revoke_other_sessions | [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) |
| POST | /api/v1/auth/setup | create_owner | [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) |
| POST | /api/v1/goals | create_goal | [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87) |
| POST | /api/v1/goals/{goal_id}/accept-plan | accept_plan | [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167) |
| POST | /api/v1/tasks | create_task | [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119) |

## Data and Persistence

Persistence is split by module. Each feature module and the core auth layer define their own SQLAlchemy models, and the private models are not exposed outside their owners. The goals module stores goal tracking data in the `goals` table through the private `Goal` model. Its columns include progress, status, milestones, and accepted proposals, and it uses JSONB fields and database check and unique constraints.

Sources: [modules/goals/models.py:1-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L1-L112)

The `Goal` model keeps `milestones`, `entity_ids`, and `accepted_proposals` as stored lists. Writes go through the goals facade. `create_goal` rejects linking tasks before the goal exists and caps a goal at 100 milestone and entity references. `update_goal` checks `expected_revision` against the stored `revision` and raises `GoalConflict` with `stale_revision` on mismatch. It also raises `revision_exhausted` when the counter reaches the safe maximum, and it increments `revision` on every successful write.

Sources: [modules/goals/public.py:540-592](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L540-L592), [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726)

Plan acceptance is recorded in the goal's `accepted_proposals` manifest. Each entry stores the `proposal_id`, a `content_hash`, the created `task_ids`, the `milestone_ids`, and the `accepted_goal_revision`. `accept_plan` looks up an existing entry by `proposal_id` and replays the stored result instead of creating tasks again. Entity references are locked as one sorted set before task inserts, which avoids deadlocks between concurrent acceptances.

Sources: [modules/goals/public.py:1036-1123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1036-L1123)

Tasks are stored by the tasks module's `Task` model. It tracks the lifecycle states inbox, todo, in_progress, blocked, done, and cancelled. Deadlines may be date-only or instant values, and the model uses optimistic revisions. Deleted tasks keep a deletion tombstone so that accepted proposal identities can still be replayed after a task leaves normal views. Workspace identity is mandatory on every task. `list_tasks` reads only rows where `deleted_at` is null, applies the owner's workspace filter, and pages with a keyset cursor over `created_at` and `id`.

Sources: [modules/tasks/models.py:26-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L34), [modules/tasks/public.py:736-773](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L736-L773)

Account data lives in the core auth models. These cover owner accounts, persisted owner sessions, and Google identity links. Constraints and indexes enforce normalized emails, valid account states, and workspace ownership. Session persistence is private to the auth module. Callers use `revalidate_account_session`, which checks the stored session hash, the account owner, the expiry time, and that the account is still active.

Sources: [core/auth/models.py:1-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L1-L100), [core/auth/public.py:129-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L129-L156)

Account deletion is tracked by `AccountDeletionOperation` records, which hold a `status`, a `next_attempt_at` time, and an `expires_at` time. The recovery sweep runs at startup and every thirty seconds. It picks up to four non-succeeded operations whose `next_attempt_at` has passed. Failed operations keep their status and retry, and succeeded records are deleted once `expires_at` has passed, which is seven days after completion. The erasure workflow in `erase_account_data` moves through the stages auxiliary, remote, graph, storage, shared, database, references, and verify. Each stage returns an `ErasureProgress` checkpoint so that erasure can resume.

Sources: [core/auth/deletion_worker.py:166-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L166-L202), [core/auth/deletion_cleanup.py:1-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_cleanup.py#L1-L240)

The web client reads goal data through the same goal API. `ProposalReview` loads the goal with `getGoal` when it displays a proposal, and `refreshCurrentGoal` reloads it after an update.

Sources: [apps/web/src/modules/goals/proposal-review.tsx:358-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L358-L358), [apps/web/src/modules/goals/proposal-review.tsx:371-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L371-L371)

## Cross-cutting Concerns

Authorization is enforced by guards on each route, and the guard used depends on the resource. Account routes use `require_account` for reads and `require_account_write` for changes. Account deletion preview is a read guarded by `require_account`, and accepting the deletion is a write guarded by `require_account_write`.

Sources: [core/auth/deletion_routes.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L62-L62) [core/auth/deletion_routes.py:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L89-L89)

Account session and credential routes also require the account write action. These include `change_password`, `reauthenticate`, `logout`, `revoke_session`, `revoke_other_sessions`, and `google_unlink`. The `list_sessions` route requires the account action.

Sources: [core/auth/routes.py:655-655](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L655-L655) [core/auth/routes.py:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L634-L634) [core/auth/routes.py:1191-1191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1191-L1191) [core/auth/routes.py:1260-1260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1260-L1260) [core/auth/routes.py:1240-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1240-L1240) [core/auth/routes.py:1136-1136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1136-L1136) [core/auth/routes.py:1210-1210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1210-L1210)

Goal and task routes use workspace roles. Read routes (`list_goals`, `get_goal`, `list_tasks`, `get_task`) require the workspace observer read action. Write routes (`create_goal`, `update_goal`, `delete_goal`, `accept_plan`, `create_task`, `update_task`, `delete_task`) require the workspace write action.

Sources: [modules/goals/routes.py:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L65-L65), [modules/goals/routes.py:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L108-L108), [modules/goals/routes.py:90-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L90-L90), [modules/goals/routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L127-L127), [modules/goals/routes.py:148-148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L148-L148), [modules/goals/routes.py:171-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L171-L171), [modules/tasks/routes.py:66-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L66-L66), [modules/tasks/routes.py:140-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L140-L140), [modules/tasks/routes.py:122-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L122-L122), [modules/tasks/routes.py:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L159-L159), [modules/tasks/routes.py:180-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L180-L180), [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665)

Agent tools are gated by configuration rather than a route guard. The task write tools are registered under the `tasks.write` permission through `register_task_tools.add`.

Sources: [modules/tasks/tools.py:162-162](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L162-L162)

The web UI mirrors these rules for task controls. The `task-list.tsx` completion checkbox is disabled for administrator viewers and while a toggle mutation is pending. In `task-detail.tsx`, the edit form and the delete dialog are guarded for non-admin viewers. The UI guards are a presentation layer and do not replace the server-side route guards.

Sources: [apps/web/src/modules/tasks/task-list.tsx:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L184-L184) [apps/web/src/modules/tasks/task-detail.tsx:357-357](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L357-L357) [apps/web/src/modules/tasks/task-detail.tsx:405-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L405-L405)

Writes to tasks are filtered by workspace and by soft deletion. `update_task` loads the task only when its `workspace_id` matches the caller's scope and its `deleted_at` is null, and it locks the row with `with_for_update`. Each update is fenced by `expected_revision`, and a successful write increments `task.revision`. Goal locks are taken before the task row, and entity-owner fences are taken in sorted order, which avoids lock-order conflicts. The write is committed through `commit_with_replay` with the access fence. The `multi_workspace_enabled` flag is carried in `scope` and passed to every helper.

Sources: [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665)

Several validation rules apply to task updates. `due_date` and `due_at` are mutually exclusive, and `title` cannot be cleared. `completed_at` is valid only when the status is `done`. A new goal link must pass `require_active_goal_link`.

Configuration values set limits and timing across the system. `CSRF_MAX_AGE_SECONDS` is 600, and `SESSION_COOKIE` is `bbd_session`. Login throttling uses `_LOGIN_FREE_FAILURES` (3), `_LOGIN_MAX_BACKOFF_SECONDS` (900), and `_LOGIN_FAILURE_WINDOW_SECONDS` (3600). `OWNER_LOCK_WAIT_SECONDS` is 3.0.

Sources: [core/auth/dependencies.py:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L20-L20) [core/auth/dependencies.py:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L18-L18) [core/auth/routes.py:176-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L176-L178) [core/auth/routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L67-L67)

Account deletion receipts are controlled by `RECEIPT_COOKIE` (`bbd_account_deletion`) and `RECEIPT_SECONDS` (7 * 24 * 3600). Goal export and revision limits are set by `GOAL_EXPORT_PAGE_BYTES` (16_777_216) and `MAX_REVISION` (9_007_199_254_740_991).

Sources: [core/auth/deletion_routes.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L31-L31) [core/auth/deletion_routes.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L33-L33) [modules/goals/public.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L114-L115)

Erasure is configured per module. The `tasks` module erases the `tasks` table, and the `goals` module erases the `goals` table with `erasure_order` set to 60. The `tasks` module descriptor declares id `tasks` and version `1.0.0`.

Sources: [modules/tasks/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L12-L12) [modules/goals/erasure.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L12-L12) [modules/goals/descriptor.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L39-L39) [modules/tasks/descriptor.py:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L12-L12) [modules/tasks/descriptor.py:14-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L14-L14)
