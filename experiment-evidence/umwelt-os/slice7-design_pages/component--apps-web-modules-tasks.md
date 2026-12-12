# Web Tasks Feature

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

This component is the web UI and client logic for owner tasks. It covers listing, viewing, creating, editing, completing, and deleting tasks. It also holds the shared task types and the API wrapper that the screens use. The task list supports the views `inbox`, `today`, `upcoming`, `blocked`, `completed`, and `all`, with keyword filtering and cursor paging capped at 100 items.

Sources: [apps/web/src/modules/tasks/task-list.tsx:45-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L45-L60) [apps/web/src/modules/tasks/task-list.tsx:376-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L376-L434)

In the repository, the component sits in the web app's tasks module under `apps/web/src/modules/tasks`. It is one of the feature packages on the web side, each with its own UI, service facade, and API wrapper. Other modules should reach it only through its public entry point, `apps/web/src/modules/tasks/index.ts`, which re-exports the module's public API and the `TaskDetail`, `TaskForm`, and `TaskList` components.

Sources: [apps/web/src/modules/tasks/task-list.tsx:376-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L376-L434)

## Responsibilities

- Lists owner tasks by view (`inbox`, `today`, `upcoming`, `blocked`, `completed`, `all`), with keyword filtering and cursor paging capped at 100 items. The list is built in `deriveTaskListView`.
  Sources: [apps/web/src/modules/tasks/task-list.tsx:376-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L376-L434) [apps/web/src/modules/tasks/task-list.tsx:45-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L45-L60)

- Renders task rows with completion checkboxes, and toggles status through `useTaskToggle`, which handles revision conflicts (HTTP 409) by reloading the latest task.
  Sources: [apps/web/src/modules/tasks/task-list.tsx:169-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L169-L204) [apps/web/src/modules/tasks/task-list.tsx:345-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L345-L373)

- Shows a task detail view with Edit and Delete actions. Administrator viewers get a read-only view.
  Sources: [apps/web/src/modules/tasks/task-detail.tsx:1-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L1-L424) [apps/web/src/modules/tasks/task-detail.tsx:100-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L100-L112)

- Creates and edits tasks through `TaskForm`, which holds the controlled fields for title, description, goal and entity references, status, and date-only and instant deadlines.
  Sources: [apps/web/src/modules/tasks/task-form.tsx:38-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L38-L115)

- Saves tasks through `useTaskSaveMutation`, which sends an expected revision on update and refreshes the `tasks`, `goals`, and `goal` query caches on success.
  Sources: [apps/web/src/modules/tasks/task-form.tsx:184-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L184-L226)

- Deletes tasks after a confirmation dialog. The delete carries the expected revision and handles conflicts.
  Sources: [apps/web/src/modules/tasks/task-detail.tsx:268-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L268-L299) [apps/web/src/modules/tasks/api.ts:83-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L83-L91)

- Wraps the task REST routes (`/api/v1/tasks`) in API functions and looks up up to 100 task IDs in batches of 4.
  Sources: [apps/web/src/modules/tasks/api.ts:38-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L38-L56) [apps/web/src/modules/tasks/api.ts:59-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L59-L68) [apps/web/src/modules/tasks/api.ts:71-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L71-L80)

- Formats relative due labels and classifies tasks by calendar day in the owner's timezone. This is pure formatting with no I/O.
  Sources: [apps/web/src/modules/tasks/due-label.ts:29-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/due-label.ts#L29-L38) [apps/web/src/modules/tasks/task-list.tsx:21-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L21-L27)

## Key Files and Symbols

The public entry point for the tasks module is `apps/web/src/modules/tasks/index.ts`. It re-exports the module's public API and the `TaskDetail`, `TaskForm` and `TaskList` components, so other modules should import only from this file.

Sources: [apps/web/src/modules/tasks/index.ts:1-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/index.ts#L1-L5)

`fetchTasks` in `apps/web/src/modules/tasks/api.ts` builds the task list request. It takes an optional `TaskFilter` and copies each key in `TASK_FILTER_KEYS` that has a truthy value into URL search parameters. It then calls `apiRequest<TaskPage>` on `/api/v1/tasks`, appending the query string only when one exists.

Sources: [apps/web/src/modules/tasks/api.ts:21-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L21-L30)

## Interfaces and Dependencies

The tasks web module consumes five REST endpoints through its API wrapper, `api.ts`. It does not expose any endpoints of its own.

| Function | Method | Path |
|---|---|---|
| `fetchTasks` | GET | `/api/v1/tasks` |
| `getTask` | GET | `/api/v1/tasks/{id}` |
| `createTask` | POST | `/api/v1/tasks` |
| `updateTask` | PATCH | `/api/v1/tasks/{id}` |
| `deleteTask` | DELETE | `/api/v1/tasks/{id}` |

Sources: [apps/web/src/modules/tasks/api.ts:29-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L85)

Each function is a client-side call that maps one task operation to one HTTP route. `fetchTasks` lists tasks, `getTask` reads a single task by `id`, `createTask` adds a task, `updateTask` applies partial changes to a task, and `deleteTask` removes a task by `id`.

Sources: [apps/web/src/modules/tasks/api.ts:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L34) [apps/web/src/modules/tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) [apps/web/src/modules/tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) [apps/web/src/modules/tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)

## Data and State

The web layer models a task as a `Task` type with `id`, `owner_id`, `title`, `description`, `status` (a `TaskStatus`), `due_date`, `due_at`, `completed_at`, `goal_id`, `entity_ids`, `revision`, `created_at`, and `updated_at`. Nullable fields are typed as `string | null`, and `entity_ids` is a string array. This shape is the client's view of a task and mirrors the backend record.

Sources: [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

On the backend, tasks live in a `tasks` table. Each row is scoped by `workspace_id` and `owner_id`, and its `id` is a UUID generated with `uuid7`. New rows default to `status` = `inbox`, `revision` = 1, and `entity_ids` = an empty list, with `created_at` and `updated_at` set to `now()`. `deleted_at` is nullable, which indicates that deletion is recorded on the row rather than removing it. The model links each task to its owner, goals, and workspaces through association relations.

Sources: [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106)

The `revision` integer is the main state-change guard. Both the web `Task` type and the backend column carry it, and the main flows describe listing, editing, completion, and deletion as operations that use revision fencing. The sources do not show the exact comparison logic.

Sources: [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23), [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106)

The module's public API file holds no state of its own. It only re-exports the API client functions and task types so that data and helper code can import them without loading the React component graph. The sources do not show a client-side store or cache.

Sources: [apps/web/src/modules/tasks/public-api.ts:1-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/public-api.ts#L1-L4)

## Error Handling

The task form blocks submission in `handleSubmit` when any of several conditions hold. The guard returns early with an error when `canSave` is false, when `mutation.isPending` is true, when the trimmed title is empty, or when a due instant is set but does not end with a `Z` or a `±HH:MM` offset. The check uses the same pattern as the field-level validation, so a due value without a timezone designator is rejected before a mutation starts.

Sources: [apps/web/src/modules/tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287)

The title is validated in two places. `TaskFields` marks `title` as required at the UI layer and caps it at 500 characters. `handleSubmit` repeats the required check on the trimmed value, so whitespace-only titles are rejected.

Sources: [apps/web/src/modules/tasks/task-form.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L54-L54)
Sources: [apps/web/src/modules/tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287)

The description field in `TaskFields` has a maximum length of 10000 characters.

Sources: [apps/web/src/modules/tasks/task-form.tsx:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L58-L58)

The `dueAt` field in `TaskFields` applies the pattern `/(Z|[+-]\d{2}:\d{2})$/i`, which is the same constraint enforced again in `handleSubmit`.

Sources: [apps/web/src/modules/tasks/task-form.tsx:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L108-L108)

The following table summarizes the client-side rules:

| Target | Constraint | Value | Enforced in |
|---|---|---|---|
| `title` | required (UI) | trimmed non-empty | `TaskFields`, `handleSubmit` |
| `title` | max length | 500 | `TaskFields` |
| `description` | max length | 10000 | `TaskFields` |
| `dueAt` | pattern | trailing `Z` or `±HH:MM` | `TaskFields`, `handleSubmit` |

Sources: [apps/web/src/modules/tasks/task-form.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L54-L54)
Sources: [apps/web/src/modules/tasks/task-form.tsx:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L58-L58)
Sources: [apps/web/src/modules/tasks/task-form.tsx:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L108-L108)
Sources: [apps/web/src/modules/tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287)

Read and refresh failures are mapped to user-facing messages through `ownerFailureKey`, which selects a missing-owner message or a generic read failure. `TaskReadStatus` shows a status line while a fetch is in flight and an alert with a retry button when the query fails. Its retry button is disabled during a fetch.

Sources: [apps/web/src/modules/tasks/task-detail.tsx:115-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L115-L134)

On delete, `TaskDeleteError` shows a conflict message when the task revision is stale. In that case it offers a refresh action. Otherwise it shows the owner-missing or delete-failed message. After a conflict, the user can load the current revision and reuse its `revision` value for the delete. Both `refreshCurrentTask` implementations clear the current task, call `getTask`, and on failure set a refresh error from `ownerFailureKey`. The `finally` block always clears the refreshing flag.

Sources: [apps/web/src/modules/tasks/task-detail.tsx:159-206](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L159-L206)
Sources: [apps/web/src/modules/tasks/task-form.tsx:269-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L269-L281)
Sources: [apps/web/src/modules/tasks/task-detail.tsx:311-322](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L311-L322)
