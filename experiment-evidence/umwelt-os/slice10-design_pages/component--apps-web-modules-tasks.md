# component--apps-web-modules-tasks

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

This component is the owner task management UI and client logic in the web app. It lists and filters tasks, shows task details, creates and edits tasks with revision-aware conflict handling, and deletes tasks. It lives in the `apps/web/src/modules/tasks/` folder, which is the web client side of the tasks feature. The API-side tasks module is documented separately in component--modules-tasks.

Other modules import from this component only through `apps/web/src/modules/tasks/index.ts`, which re-exports the module's public API along with `TaskDetail`, `TaskForm`, and `TaskList`. The module reaches the backend through functions in `apps/web/src/modules/tasks/api.ts`, which wrap the five `/api/v1/tasks` endpoints it consumes. It exposes no endpoints of its own.

Sources: [apps/web/src/modules/tasks/task-list.tsx:1-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L1-L434), [apps/web/src/modules/tasks/index.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/index.ts), [apps/web/src/modules/tasks/api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts)

## Responsibilities

- Renders the owner task list with view selection (inbox, today, upcoming, blocked, completed, all), keyword and exclude filters, loading and error notices, and paging through owner cursors.
  Sources: [apps/web/src/modules/tasks/task-list.tsx:1-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L1-L434)

- Classifies tasks for list views and filters with pure helpers such as `matchesSelectedView`, `matchesKeywords`, `calendarDay`, and `isOpenTask`.
  Sources: [apps/web/src/modules/tasks/task-list.tsx:45-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L45-L69)

- Toggles task completion from the list with `useTaskToggle`, sending the task's current revision and refreshing the conflicting task when the server returns a 409.
  Sources: [apps/web/src/modules/tasks/task-list.tsx:345-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L345-L373)

- Shows task details through `TaskDetail`, including the header, read-only summary, and Edit and Delete actions. Administrator viewers get a read-only view.
  Sources: [apps/web/src/modules/tasks/task-detail.tsx:1-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L1-L424)

- Opens the `TaskDetail` delete flow through `DeleteTaskDialog` and `useTaskDeleteMutation`, which passes the revision in the delete intent and handles revision conflicts.
  Sources: [apps/web/src/modules/tasks/task-detail.tsx:268-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L268-L299)

- Creates and edits tasks through `TaskForm`, which renders the controlled fields and validates title and UTC offset before submitting.
  Sources: [apps/web/src/modules/tasks/task-form.tsx:1-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L1-L328)

- Saves tasks through `useTaskSaveMutation`, which calls `createTask` or `updateTask` with an expected revision and refreshes the cached task and related queries on success.
  Sources: [apps/web/src/modules/tasks/task-form.tsx:184-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L184-L226), [apps/web/src/modules/tasks/api.ts:1-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L1-L91)

- Formats compact relative due labels (overdue, today, weekday, or short date) through `dueLabel`.
  Sources: [apps/web/src/modules/tasks/due-label.ts:1-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/due-label.ts#L1-L38)

- Defines the shared task types, including status, list views, the task projection, create and update payloads, lookup results, filters, and pages.
  Sources: [apps/web/src/modules/tasks/types.ts:1-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L1-L73)

## Key Files and Symbols

The public entry point of the tasks module is `apps/web/src/modules/tasks/index.ts`. It re-exports the module's public API and the `TaskDetail`, `TaskForm` and `TaskList` components, so other modules import only from this file.

Sources: [apps/web/src/modules/tasks/index.ts:1-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/index.ts#L1-L5)

The `fetchTasks` function in `apps/web/src/modules/tasks/api.ts` builds the task list request. It copies each key in `TASK_FILTER_KEYS` that has a truthy value from the optional `TaskFilter` into URL search parameters. It then calls `apiRequest` on `/api/v1/tasks`, appending the query string when one exists, and returns a `TaskPage`.

Sources: [apps/web/src/modules/tasks/api.ts:21-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L21-L30)

## Interfaces and Dependencies

The tasks UI module consumes five HTTP endpoints under `/api/v1/tasks`. Each one is wrapped by a function in `apps/web/src/modules/tasks/api.ts`. This component exposes no endpoints, events, or external systems of its own.

Sources: [apps/web/src/modules/tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29), [apps/web/src/modules/tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34), [apps/web/src/modules/tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60), [apps/web/src/modules/tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72), [apps/web/src/modules/tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)

| Function | Method | Path | Purpose |
|---|---|---|---|
| `fetchTasks` | GET | `/api/v1/tasks` | List tasks |
| `getTask` | GET | `/api/v1/tasks/{id}` | Read one task |
| `createTask` | POST | `/api/v1/tasks` | Create a task |
| `updateTask` | PATCH | `/api/v1/tasks/{id}` | Edit a task |
| `deleteTask` | DELETE | `/api/v1/tasks/{id}` | Delete a task |

`fetchTasks` and `getTask` are the read calls. `createTask`, `updateTask`, and `deleteTask` are the write calls. This section does not describe them.

Sources: [apps/web/src/modules/tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29), [apps/web/src/modules/tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34), [apps/web/src/modules/tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60), [apps/web/src/modules/tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72), [apps/web/src/modules/tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)

## Data and State

The web client models a task with the `Task` type in `apps/web/src/modules/tasks/types.ts`. It has an `id` and an `owner_id`, plus `title`, `description`, `status` (typed as `TaskStatus`), and `due_date` and `due_at`, which are both nullable. It also carries `completed_at`, `goal_id`, and `entity_ids` as a `string[]`. Two fields support change tracking: `revision` (a number) and `updated_at`, alongside `created_at`.
Sources: [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

The server persists tasks in the `tasks` table, defined by the `Task` model in `modules/tasks/models.py`. Its key columns are `workspace_id` (UUID) and `id` (UUID, defaulting to `uuid7`), and `owner_id` (int). `status` defaults to `inbox`. `revision` is an int that defaults to `1`, and `entity_ids` defaults to an empty list. Timestamps `created_at` and `updated_at` default to `now()`. The model also includes `deleted_at`, which marks soft deletion. It declares associations to an owner, to goals, and to workspaces.
Sources: [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106)

The client and server shapes differ in a few ways. The client `owner_id` is a `number`, while the server uses an int. The server adds `workspace_id` and `deleted_at`, which the client type does not expose. Task status is typed as `TaskStatus` on the client, while the server stores it as a plain string with the default `inbox`. Because `revision` exists on both sides, the client can compare its copy against the stored value when handling conflicts.
Sources: [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23) [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106)

The module's public entry point, `apps/web/src/modules/tasks/public-api.ts`, holds no state of its own. It re-exports the API client functions and task types so that data and helper code can import them without loading the React component graph.
Sources: [apps/web/src/modules/tasks/public-api.ts:1-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/public-api.ts#L1-L4)

## Error Handling

The task form rejects bad input in `handleSubmit`. It returns early, without saving, when `canSave` is false, a mutation is already pending, the trimmed title is empty, or `instant` lacks a timezone offset. The offset check requires a `Z` or `±hh:mm` suffix.

Sources: [apps/web/src/modules/tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287)

The form validates each field in the UI layer:

| Field | Validated in | Constraint | Value |
|---|---|---|---|
| `title` | `TaskFields` | required | UI layer |
| `title` | `TaskFields` | max length | 500 |
| `description` | `TaskFields` | max length | 10000 |
| `dueAt` | `TaskFields` | pattern | `/(Z|[+-]\d{2}:\d{2})$/i` |
| `title` | `handleSubmit` | required | UI layer |
| `dueAt` | `handleSubmit` | pattern | `(Z|[+-]\d{2}:\d{2})$` |

Sources: [apps/web/src/modules/tasks/task-form.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L54-L54) [apps/web/src/modules/tasks/task-form.tsx:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L58-L58) [apps/web/src/modules/tasks/task-form.tsx:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L108-L108) [apps/web/src/modules/tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287)

When a task is deleted and the server reports a revision conflict, `TaskDeleteError` shows a `role="alert"` message. If `conflict` is true, it shows `task.deleteConflict` and a refresh button. Otherwise it shows a message derived from `ownerFailureKey`. Once a current revision is loaded, the user can choose to use it for the delete.

Sources: [apps/web/src/modules/tasks/task-detail.tsx:159-206](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L159-L206)

`TaskReadStatus` shows a loading status while the task query is fetching. If the query fails, it shows an alert with a message from `ownerFailureKey` and a retry button that is disabled while fetching.

Sources: [apps/web/src/modules/tasks/task-detail.tsx:115-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L115-L134)

Both `refreshCurrentTask` functions clear the current task, fetch it again with `getTask`, and store any failure in `refreshError` using `ownerFailureKey`. The detail view's version fetches by `taskId`, and the form's version returns early when there is no `task`.

Sources: [apps/web/src/modules/tasks/task-form.tsx:269-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L269-L281) [apps/web/src/modules/tasks/task-detail.tsx:311-322](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L311-L322)
