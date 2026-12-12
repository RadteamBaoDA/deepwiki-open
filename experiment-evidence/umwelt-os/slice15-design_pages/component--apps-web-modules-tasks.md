# Web Tasks Feature Module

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

The Web Tasks Feature Module is the owner task management UI in the web application. It also provides the client-side data access for tasks. Owners use it to list, view, create, edit, complete, and delete tasks, and it handles revision-based conflicts when a task has changed since it was loaded. It lives in `apps/web/src/modules/tasks/`, one of the web feature modules. Other modules import its public API from `apps/web/src/modules/tasks/index.ts`, which re-exports `TaskDetail`, `TaskForm`, and `TaskList`.

The module's HTTP calls go to the REST routes under `/api/v1/tasks`, which are implemented in the [Tasks Backend Module](component--modules-tasks). For the wider system, see [Architecture](architecture) and [Key Flows](key_flows).

Sources: [apps/web/src/modules/tasks/task-list.tsx:1-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L1-L434)

## Responsibilities

- Lists owner tasks with a view selector, loading, error, and missing-ID notices, and rows with completion checkboxes (`TaskList`, `TaskRows`, `TaskViewSelect`, `TaskListNotices`).
  Sources: [apps/web/src/modules/tasks/task-list.tsx:1-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L1-L434)

- Filters the loaded tasks by selected view and keywords, and classifies them by calendar day (`matchesSelectedView`, `matchesKeywords`, `calendarDay`, `isOpenTask`).
  Sources: [apps/web/src/modules/tasks/task-list.tsx:21-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L21-L27), [apps/web/src/modules/tasks/task-list.tsx:30-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L30-L32), [apps/web/src/modules/tasks/task-list.tsx:45-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L45-L60), [apps/web/src/modules/tasks/task-list.tsx:63-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L63-L69)

- Toggles task completion through an update that sends the expected revision, and reloads the latest task on a 409 conflict (`useTaskToggle`).
  Sources: [apps/web/src/modules/tasks/task-list.tsx:345-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L345-L373)

- Shows a task's details, with Edit and Delete actions, and a delete confirmation dialog (`TaskDetail`, `TaskActions`, `DeleteTaskDialog`).
  Sources: [apps/web/src/modules/tasks/task-detail.tsx:1-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L1-L424), [apps/web/src/modules/tasks/task-detail.tsx:100-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L100-L112)

- Deletes a task only with the revision the owner reviewed, and clears cached task, task list, goal, and goal list data after success (`useTaskDeleteMutation`).
  Sources: [apps/web/src/modules/tasks/task-detail.tsx:268-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L268-L299)

- Creates and edits tasks through a controlled form, with draft state, a title requirement, a UTC offset check for due instants, and saves that carry the expected revision (`TaskForm`, `TaskFields`, `useTaskSaveMutation`).
  Sources: [apps/web/src/modules/tasks/task-form.tsx:1-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L1-L328), [apps/web/src/modules/tasks/task-form.tsx:184-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L184-L226)

- Wraps the task REST calls as client functions, including a bounded batch lookup by ID (`fetchTasks`, `getTask`, `fetchTasksByIds`, `createTask`, `updateTask`, `deleteTask`).
  Sources: [apps/web/src/modules/tasks/api.ts:1-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L1-L91)

- Formats compact relative due labels from calendar day strings (`dueLabel`, `dayDiff`).
  Sources: [apps/web/src/modules/tasks/due-label.ts:1-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/due-label.ts#L1-L38)

## Key Files and Symbols

`apps/web/src/modules/tasks/index.ts` is the public entry point for the tasks module. It re-exports the module's public API along with the `TaskDetail`, `TaskForm`, and `TaskList` components, so other modules import from this file only.

Sources: [apps/web/src/modules/tasks/index.ts:1-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/index.ts#L1-L5)

`apps/web/src/modules/tasks/api.ts` holds the client-side data access. Its `fetchTasks(filter?)` function copies each key in `TASK_FILTER_KEYS` that has a truthy value from the filter into URL search parameters. It then calls `apiRequest<TaskPage>` on `/api/v1/tasks`, appending the query string only when one is present.

Sources: [apps/web/src/modules/tasks/api.ts:21-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L21-L30)

## Interfaces and Dependencies

The Web Tasks Feature Module reaches the backend through client-side functions in `apps/web/src/modules/tasks/api.ts`.

Sources: [apps/web/src/modules/tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29), [apps/web/src/modules/tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34), [apps/web/src/modules/tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60), [apps/web/src/modules/tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72), [apps/web/src/modules/tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)

| Client function | Method | Path | Source |
|---|---|---|---|
| `fetchTasks` | GET | `/api/v1/tasks` | [apps/web/src/modules/tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) |
| `getTask` | GET | `/api/v1/tasks/{id}` | [apps/web/src/modules/tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34) |
| `createTask` | POST | `/api/v1/tasks` | [apps/web/src/modules/tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) |
| `updateTask` | PATCH | `/api/v1/tasks/{id}` | [apps/web/src/modules/tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |
| `deleteTask` | DELETE | `/api/v1/tasks/{id}` | [apps/web/src/modules/tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) |

Sources: [apps/web/src/modules/tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29), [apps/web/src/modules/tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34), [apps/web/src/modules/tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60), [apps/web/src/modules/tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72), [apps/web/src/modules/tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)

The server side of these endpoints is documented in the [Tasks Backend Module](component--modules-tasks) page.

Sources: [apps/web/src/modules/tasks/api.ts:29-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L85)

## Data and State

The client-side `Task` type mirrors the task record the backend returns. It carries `id`, `owner_id`, `title`, `description`, `status` (typed as `TaskStatus`), `due_date`, `due_at`, `completed_at`, `goal_id`, `entity_ids`, `revision`, `created_at`, and `updated_at`. Dates and identifiers are typed as strings, and `description`, `due_date`, `due_at`, `completed_at`, and `goal_id` are nullable. The client type declares no relations.

Sources: [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

The backend stores tasks in the `tasks` table, mapped by the ORM `Task` model. Each row is scoped by `workspace_id` and `owner_id`. The `id` is a UUID generated by `uuid7`. The `status` column defaults to `inbox`, `entity_ids` defaults to an empty list, and `revision` starts at 1. `created_at` and `updated_at` default to the current time. The model also has a `deleted_at` column, which indicates that rows are removed by marking them rather than by deleting them outright. The model relates each task to its owner, to goals through `goal_id`, and to workspaces. The client type omits `workspace_id` and `deleted_at`, so the UI does not see those fields.

Sources: [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106)

Each write changes the task's `revision` value. The client carries the revision it last read, and the page's purpose is to handle conflicts with this revision-based check. Updates to `updated_at` and `completed_at` accompany status changes, including completion. The stored `revision` on the server is the authority for whether a write is current.

Sources: [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106)

The module's `public-api.ts` file re-exports the API client functions and the task types. Data and helper code can import these without loading the React component graph. The file declares no functions and no logic of its own.

Sources: [apps/web/src/modules/tasks/public-api.ts:1-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/public-api.ts#L1-L4)

## Error Handling

The task form validates input in `TaskFields` and `handleSubmit`. The title is required at the UI layer and limited to 500 characters, and the description is limited to 10000 characters.

Sources: [apps/web/src/modules/tasks/task-form.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L54-L54) [apps/web/src/modules/tasks/task-form.tsx:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L58-L58)

The `dueAt` field in `TaskFields` must match the pattern `/(Z|[+-]\d{2}:\d{2})$/i`, so a due timestamp must carry a UTC `Z` or a numeric offset.

Sources: [apps/web/src/modules/tasks/task-form.tsx:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L108-L108)

`handleSubmit` runs a guard before saving. It returns early, without submitting, when any of these holds: `canSave` is false, `mutation.isPending` is true, `title.trim()` is empty, or `instant` is set but does not end in a `Z` or `±hh:mm` offset. The title check is repeated here as a required-field check at the UI layer.

Sources: [apps/web/src/modules/tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287)

`refreshCurrentTask` in the task form reloads the task with `getTask`. If the reload fails, it stores a translated message in `refreshError`, chosen by `ownerFailureKey` from `task.ownerMissing` or `task.readFailed`. The previous `currentTask` is cleared before each attempt.

Sources: [apps/web/src/modules/tasks/task-form.tsx:269-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L269-L281)

`TaskReadStatus` in the task detail view shows an alert when the read query fails. The message uses the same `ownerFailureKey` mapping, and a retry button refetches the task. While the query is fetching, a status line is shown instead.

Sources: [apps/web/src/modules/tasks/task-detail.tsx:115-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L115-L134)

`TaskDeleteError` shows an alert after a failed delete. If `conflict` is true, it displays `task.deleteConflict` and offers a refresh action. Otherwise it displays the owner-missing or delete-failed message. When a current task is loaded, the component shows its title, status, revision, and due date, plus an action to delete using that revision.

Sources: [apps/web/src/modules/tasks/task-detail.tsx:159-206](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L159-L206)

`refreshCurrentTask` in the task detail view follows the same pattern as the form version. It reloads the task by `taskId` and, on failure, sets `refreshError` using `ownerFailureKey` with `task.ownerMissing` or `task.readFailed`.

Sources: [apps/web/src/modules/tasks/task-detail.tsx:311-322](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L311-L322)
