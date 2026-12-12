# Web Tasks Feature (apps/web/modules/tasks)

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

This component is the owner-facing task management UI in the web app, located at `apps/web/modules/tasks`. It lists and filters the owner's tasks, shows task details, creates and edits tasks, deletes tasks with confirmation, and calls the tasks API. Other modules import from its public entry point, `apps/web/src/modules/tasks/index.ts`, which re-exports the module's public API and the `TaskDetail`, `TaskForm`, and `TaskList` components. The backend counterpart is described in [Tasks Module (modules/tasks)](component--modules-tasks).

Sources: [apps/web/src/modules/tasks/index.ts:1-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/index.ts#L1-L5), [apps/web/src/modules/tasks/task-list.tsx:1-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L1-L434)

## Responsibilities

- Lists owner tasks in a view-filtered, keyword-filtered list through `TaskList`, with a `TaskViewSelect` and loading, error, and missing-ID notices.
  Sources: [apps/web/src/modules/tasks/task-list.tsx:1-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L1-L434)

- Filters tasks client-side by view and keywords using `matchesSelectedView` and `matchesKeywords`.
  Sources: [apps/web/src/modules/tasks/task-list.tsx:45-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L45-L60); [apps/web/src/modules/tasks/task-list.tsx:63-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L63-L69)

- Toggles task completion from row checkboxes, with revision-based conflict handling. Checkboxes are disabled for administrator viewers.
  Sources: [apps/web/src/modules/tasks/task-list.tsx:169-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L169-L204); [apps/web/src/modules/tasks/task-list.tsx:104-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L104-L120)

- Shows a task's details in `TaskDetail`, with a read-only summary and Edit and Delete actions. Administrator viewers get a read-only view.
  Sources: [apps/web/src/modules/tasks/task-detail.tsx:1-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L1-L424); [apps/web/src/modules/tasks/task-detail.tsx:74-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L74-L97)

- Deletes a task only after confirmation in `DeleteTaskDialog`, using the current revision as the delete intent.
  Sources: [apps/web/src/modules/tasks/task-detail.tsx:268-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L268-L299); [apps/web/src/modules/tasks/task-detail.tsx:327-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L327-L424)

- Creates and edits tasks through `TaskForm`, which sends an expected revision on updates and handles save conflicts and refresh.
  Sources: [apps/web/src/modules/tasks/task-form.tsx:1-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L1-L328); [apps/web/src/modules/tasks/task-form.tsx:184-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L184-L226)

- Calls the task API through client wrappers: `fetchTasks`, `getTask`, `fetchTasksByIds`, `createTask`, `updateTask`, and `deleteTask`.
  Sources: [apps/web/src/modules/tasks/api.ts:1-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L1-L91)

- Formats compact relative due labels (overdue, today, weekday, or month and day) through `dueLabel`.
  Sources: [apps/web/src/modules/tasks/due-label.ts:1-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/due-label.ts#L1-L38)

## Key Files and Symbols

The public entry point is `apps/web/src/modules/tasks/index.ts`. It re-exports the module's public API and the `TaskDetail`, `TaskForm` and `TaskList` components, so other modules import only from this file.
Sources: [apps/web/src/modules/tasks/index.ts:1-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/index.ts#L1-L5)

The `fetchTasks` function in `apps/web/src/modules/tasks/api.ts` loads the owner's task list. It copies each key in `TASK_FILTER_KEYS` that has a truthy value from the optional `TaskFilter` into a `URLSearchParams` object. It then calls `apiRequest<TaskPage>` on `/api/v1/tasks`, appending the query string only when it is non-empty.
Sources: [apps/web/src/modules/tasks/api.ts:21-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L21-L30)

## Interfaces and Dependencies

This component calls the tasks HTTP API through the client wrapper in `apps/web/src/modules/tasks/api.ts`. The wrapper covers listing, reading, creating, updating, and deleting tasks, all under the `/api/v1/tasks` resource.

Sources: [apps/web/src/modules/tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [apps/web/src/modules/tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34) [apps/web/src/modules/tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) [apps/web/src/modules/tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) [apps/web/src/modules/tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)

| Method | Path | Purpose |
|---|---|---|
| GET | `/api/v1/tasks` | List tasks for the list and filter views |
| GET | `/api/v1/tasks/{id}` | Load a single task for the detail view |
| POST | `/api/v1/tasks` | Create a task |
| PATCH | `/api/v1/tasks/{id}` | Update an existing task |
| DELETE | `/api/v1/tasks/{id}` | Delete a task after confirmation |

Sources: [apps/web/src/modules/tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [apps/web/src/modules/tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34) [apps/web/src/modules/tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) [apps/web/src/modules/tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) [apps/web/src/modules/tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)

The context records no events published or consumed by this component, and no other external systems. Its only outbound dependency is the tasks API listed above.

Sources: [apps/web/src/modules/tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [apps/web/src/modules/tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)

## Data and State

The web component models a task as a `Task` type in the frontend module. The type has `id` and `title` as strings, `owner_id` as a number, `status` as a `TaskStatus`, and nullable `description`, `due_date`, `due_at`, and `completed_at` fields. It also has `goal_id` (nullable), `entity_ids` as a string array, `revision` as a number, and `created_at` and `updated_at` as strings. The type declares no relations.

Sources: [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

The backend `tasks` table holds the persisted form of the same entity. Its `id` is a UUID generated by `uuid7`, and each row carries a `workspace_id`. `status` defaults to `inbox`, `entity_ids` defaults to an empty list, and `revision` defaults to 1. `created_at` and `updated_at` default to the current time. The table also has a `deleted_at` column, which means deletion is recorded on the row rather than only removing it. The model declares association relations to `owner`, `goals`, and `workspaces`.

Sources: [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106)

The frontend's public surface for the tasks module is `public-api.ts`. It re-exports the API client functions and the task types, so data and helper code can import them without loading the React component graph. The file declares no functions of its own.

Sources: [apps/web/src/modules/tasks/public-api.ts:1-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/public-api.ts#L1-L4)

## Error Handling

The task form in `task-form.tsx` blocks submission when the form is not ready. The guard in `handleSubmit` returns an error without calling the mutation when any of these hold: `canSave` is false, `mutation.isPending` is true, the trimmed `title` is empty, or `instant` is set but does not end in a `Z` or `±HH:MM` offset.

Sources: [apps/web/src/modules/tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287)

The form declares the following input constraints:

| Target | Constraint | Value or layer | Source |
|---|---|---|---|
| `title` | required | layer=ui | [apps/web/src/modules/tasks/task-form.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L54-L54) |
| `title` | max_length | 500 | [apps/web/src/modules/tasks/task-form.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L54-L54) |
| `description` | max_length | 10000 | [apps/web/src/modules/tasks/task-form.tsx:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L58-L58) |
| `dueAt` | pattern | `(Z\|[+-]\d{2}:\d{2})$` with case-insensitive match | [apps/web/src/modules/tasks/task-form.tsx:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L108-L108) |

Sources: [apps/web/src/modules/tasks/task-form.tsx:54-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L54-L58), [apps/web/src/modules/tasks/task-form.tsx:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L108-L108)

The `dueAt` pattern is also checked in the submit guard, so a value without a timezone designator is rejected before the mutation runs.

Sources: [apps/web/src/modules/tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287)

`refreshCurrentTask` in `task-form.tsx` returns early when there is no current `task`. If `getTask` fails, the error is mapped through `ownerFailureKey` to either `task.ownerMissing` or `task.readFailed`, and the message is stored in `refreshError`. The loading flag is cleared in `finally`.

Sources: [apps/web/src/modules/tasks/task-form.tsx:269-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L269-L281)

`refreshCurrentTask` in `task-detail.tsx` follows the same pattern. It clears the current revision, calls `getTask(taskId)`, and maps any failure through `ownerFailureKey` to a `task.ownerMissing` or `task.readFailed` message.

Sources: [apps/web/src/modules/tasks/task-detail.tsx:311-322](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L311-L322)

`TaskReadStatus` shows a status line while the task is loading. When the query errors, it renders an alert with the mapped message from `ownerFailureKey` and a retry button that is disabled while the query is fetching.

Sources: [apps/web/src/modules/tasks/task-detail.tsx:115-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L115-L134)

`TaskDeleteError` handles delete failures. When `conflict` is true, it shows the `task.deleteConflict` message and a refresh button. Otherwise it shows the mapped owner or delete-failure message. If a current task has been fetched, it displays that revision and offers to use it for the delete, which lets the owner retry against the latest `revision`.

Sources: [apps/web/src/modules/tasks/task-detail.tsx:159-206](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L159-L206)
