# Web Tasks UI (apps/web/modules/tasks)

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [apps/web/src/modules/tasks/api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts)
- [apps/web/src/modules/tasks/task-form.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx)
- [apps/web/src/modules/tasks/types.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts)
- [apps/web/src/modules/tasks/task-list.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx)
- [apps/web/src/modules/tasks/task-detail.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx)
- [apps/web/src/modules/tasks/due-label.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/due-label.ts)
- [apps/web/src/modules/tasks/index.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/index.ts)
- [apps/web/src/modules/tasks/public-api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/public-api.ts)
</details>

## Purpose and Scope

This component is the owner-facing task user interface in the web app. It lets an owner list, view, create, edit, complete, and delete tasks, and it calls the task REST API to do so. It sits in the web client under `apps/web/src/modules/tasks`, and its entry point is `apps/web/src/modules/tasks/index.ts`.

Sources: [apps/web/src/modules/tasks/index.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/index.ts)

## Responsibilities

The component is the owner-facing task UI in the web app. It lists, views, creates, edits, completes, and deletes tasks, and it talks to the task REST API.

- Lists owner tasks with a view selector (inbox, today, upcoming, blocked, completed, all) and keyword filters, using `TaskList`, `TaskViewSelect`, `matchesSelectedView`, and `matchesKeywords`. Sources: [apps/web/src/modules/tasks/task-list.tsx:1-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L1-L434)
- Toggles task completion from the list and handles revision conflicts by reloading the latest task, using `useTaskToggle`. Sources: [apps/web/src/modules/tasks/task-list.tsx:345-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L345-L373)
- Shows task details, with read-only output for administrator viewers, using `TaskDetail` and `TaskSummary`. Sources: [apps/web/src/modules/tasks/task-detail.tsx:1-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L1-L424)
- Creates and edits tasks through `TaskForm`, which sends the expected revision on update and blocks submission without a title or without a UTC offset on a due instant. Sources: [apps/web/src/modules/tasks/task-form.tsx:184-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L184-L226) and [apps/web/src/modules/tasks/task-form.tsx:284-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L284-L289)
- Deletes tasks after confirmation in `DeleteTaskDialog`, with the delete intent tied to the current revision through `useTaskDeleteMutation`. Sources: [apps/web/src/modules/tasks/task-detail.tsx:268-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L268-L299)
- Wraps the task REST calls under `/api/v1/tasks` (`fetchTasks`, `getTask`, `fetchTasksByIds`, `createTask`, `updateTask`, `deleteTask`). Sources: [apps/web/src/modules/tasks/api.ts:1-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L1-L91)
- Formats relative due labels (overdue, today, weekday, or short date) from calendar day strings, using `dueLabel` and `dayDiff`. Sources: [apps/web/src/modules/tasks/due-label.ts:1-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/due-label.ts#L1-L38)
- Defines the shared TypeScript types for task status, views, projections, payloads, lookup results, and paginated pages. Sources: [apps/web/src/modules/tasks/types.ts:1-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L1-L73)

Sources: [apps/web/src/modules/tasks/task-list.tsx:1-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L1-L434)

## Key Files and Symbols

The module entry point is `apps/web/src/modules/tasks/index.ts`. It re-exports the public API and the `TaskDetail`, `TaskForm` and `TaskList` components, so other modules import only from this file.

Sources: [apps/web/src/modules/tasks/index.ts:1-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/index.ts#L1-L5)

The API client in `apps/web/src/modules/tasks/api.ts` includes `fetchTasks`. It copies the keys in `TASK_FILTER_KEYS` that have truthy values into URL search parameters, then calls `apiRequest` on `/api/v1/tasks` with any query string. It returns a `TaskPage`.

Sources: [apps/web/src/modules/tasks/api.ts:21-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L21-L30)

The available context names no other key symbols or files for this component.

Sources: [apps/web/src/modules/tasks/index.ts:1-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/index.ts#L1-L5)

## Interfaces and Dependencies

The web tasks client calls five REST endpoints under `/api/v1/tasks`. Each call is defined in the API client module.

Sources: [apps/web/src/modules/tasks/api.ts:29-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L85)

| Contract | Function | Method and path | Defined at |
|---|---|---|---|
| `fetchTasks` | `fetchTasks` | GET `/api/v1/tasks` | [apps/web/src/modules/tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) |
| `getTask` | `getTask` | GET `/api/v1/tasks/{id}` | [apps/web/src/modules/tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34) |
| `createTask` | `createTask` | POST `/api/v1/tasks` | [apps/web/src/modules/tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) |
| `updateTask` | `updateTask` | PATCH `/api/v1/tasks/{id}` | [apps/web/src/modules/tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |
| `deleteTask` | `deleteTask` | DELETE `/api/v1/tasks/{id}` | [apps/web/src/modules/tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) |

Sources: [apps/web/src/modules/tasks/api.ts:29-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L85)

## Data and State

The `Task` record is defined in two places. The web client declares it as a TypeScript interface in `types.ts`, with `id`, `owner_id`, `title`, `description`, `status` (typed as `TaskStatus`), `due_date`, `due_at`, `completed_at`, `goal_id`, `entity_ids`, `revision`, `created_at`, and `updated_at`. Date and time fields are strings or null, and `entity_ids` is a string array. The client type declares no relations.
Sources: [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

The backend stores tasks in the `tasks` table, defined by the Python model in `modules/tasks/models.py`. The model adds fields the client type does not list: `workspace_id` (UUID) and `deleted_at` (datetime, nullable). Its `id` is a UUID generated by default with `uuid7`, and `status` defaults to `inbox`. `revision` defaults to 1, and `entity_ids` defaults to an empty list. `created_at` and `updated_at` default to `now()`. The model declares associations to the owner, goals, and workspaces.
Sources: [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106)

The web module's public entry point, `public-api.ts`, re-exports the API client functions and task types. Data and helper code can import these without loading the React component graph. The file declares no functions of its own.
Sources: [apps/web/src/modules/tasks/public-api.ts:1-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/public-api.ts#L1-L4)

## Error Handling

`handleSubmit` in the task form rejects a save before any mutation runs. It returns early when any of these holds: `canSave` is false, `mutation.isPending` is true, the trimmed `title` is empty, or `instant` is set but does not end with a `Z` or a `±HH:MM` offset. The check is case-insensitive for the `Z`.

Sources: [apps/web/src/modules/tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287)

The `TaskFields` component enforces the field-level rules below. The `title` and `description` limits and the `dueAt` pattern are the same constraints `handleSubmit` relies on.

| Symbol | Field | Constraint | Value | Layer |
|---|---|---|---|---|
| `TaskFields` | `title` | required | non-empty | UI |
| `TaskFields` | `title` | max length | 500 | UI |
| `TaskFields` | `description` | max length | 10000 | UI |
| `handleSubmit` | `title` | required | non-empty | UI |
| `handleSubmit` | `dueAt` | pattern | `(Z\|[+-]\d{2}:\d{2})$` | UI |

Sources: [apps/web/src/modules/tasks/task-form.tsx:54-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L54-L58) [apps/web/src/modules/tasks/task-form.tsx:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L108-L108) [apps/web/src/modules/tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287)

Read and refresh failures are shown to the user, not thrown. `TaskReadStatus` in the task detail view renders a `role="alert"` block when the query fails, with a retry button that is disabled while the query is fetching. `TaskDeleteError` renders a conflict message and a refresh action when the delete hits a revision conflict. Otherwise it shows a generic failure message. Both choose their message with `ownerFailureKey`, which selects between `task.ownerMissing` and a read or delete fallback key.

Sources: [apps/web/src/modules/tasks/task-detail.tsx:115-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L115-L134) [apps/web/src/modules/tasks/task-detail.tsx:159-206](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L159-L206)

The refresh helpers `refreshCurrentTask` in the task form and in the task detail view follow the same pattern. They clear the current task, call `getTask`, and on failure store a translated message in `refreshError`. They reset the `refreshing` flag in a `finally` block, so the UI can recover and retry.

Sources: [apps/web/src/modules/tasks/task-form.tsx:269-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L269-L281) [apps/web/src/modules/tasks/task-detail.tsx:311-322](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L311-L322)
