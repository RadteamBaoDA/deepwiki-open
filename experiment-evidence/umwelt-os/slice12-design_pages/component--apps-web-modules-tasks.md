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

This component is the web task management feature in `apps/web/src/modules/tasks`. It gives the owner a UI and client logic to list and filter tasks by view and keyword, view task details, create, edit, and delete tasks, and toggle task completion from the list.
Sources: [apps/web/src/modules/tasks/task-list.tsx:1-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L1-L434); [apps/web/src/modules/tasks/task-detail.tsx:1-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L1-L424); [apps/web/src/modules/tasks/task-form.tsx:1-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L1-L328)

Within the repository, the feature sits in the web frontend (`apps/web`) and is separate from the backend `modules/tasks` module. The client reaches the backend task REST endpoints through `api.ts`, which wraps the task CRUD calls and bounded batch lookup by ID, and it formats relative due labels in `due-label.ts`. Other modules are expected to import from the module's public entry point, `index.ts`, rather than from its internal files.
Sources: [apps/web/src/modules/tasks/api.ts:1-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L1-L91); [apps/web/src/modules/tasks/due-label.ts:1-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/due-label.ts#L1-L38)

## Responsibilities

- Lists owner tasks and filters them by view (`inbox`, `today`, `upcoming`, `blocked`, `completed`, `all`) and by keywords through `TaskList`, `matchesSelectedView`, and `matchesKeywords`.
  Sources: [apps/web/src/modules/tasks/task-list.tsx:1-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L1-L434); [apps/web/src/modules/tasks/task-list.tsx:45-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L45-L69)
- Shows task details with a header, read-only summary, Edit and Delete actions, and a delete confirmation dialog through `TaskDetail`, `TaskDetailHeader`, `TaskSummary`, `TaskActions`, and `DeleteTaskDialog`.
  Sources: [apps/web/src/modules/tasks/task-detail.tsx:1-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L1-L424); [apps/web/src/modules/tasks/task-detail.tsx:41-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L41-L112)
- Creates and edits tasks with a controlled form covering title, description, goal and entity references, status, and date-only and instant deadlines through `TaskForm` and `TaskFields`.
  Sources: [apps/web/src/modules/tasks/task-form.tsx:1-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L1-L328); [apps/web/src/modules/tasks/task-form.tsx:38-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L38-L115)
- Submits saves through `useTaskSaveMutation`, which sends an expected revision on updates and refreshes the cached task and related queries on success.
  Sources: [apps/web/src/modules/tasks/task-form.tsx:184-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L184-L226)
- Toggles task completion from list checkboxes through `useTaskToggle`, which sets status to `done` or `todo` and reloads the latest task after a revision conflict.
  Sources: [apps/web/src/modules/tasks/task-list.tsx:169-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L169-L204); [apps/web/src/modules/tasks/task-list.tsx:345-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L345-L373)
- Deletes tasks through `useTaskDeleteMutation`, passing the intent revision, and shows administrator viewers a read-only view.
  Sources: [apps/web/src/modules/tasks/task-detail.tsx:268-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L268-L299); [apps/web/src/modules/tasks/task-detail.tsx:1-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L1-L424)
- Wraps task CRUD calls and bounded batch lookup by ID through `fetchTasks`, `getTask`, `fetchTasksByIds`, `createTask`, `updateTask`, and `deleteTask`, and formats relative due labels with `dueLabel`.
  Sources: [apps/web/src/modules/tasks/api.ts:1-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L1-L91); [apps/web/src/modules/tasks/due-label.ts:1-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/due-label.ts#L1-L38)

## Key Files and Symbols

`apps/web/src/modules/tasks/index.ts` is the public entry point for the tasks module. It re-exports the module's public API and the `TaskDetail`, `TaskForm` and `TaskList` components, so other modules import only from this file.

Sources: [apps/web/src/modules/tasks/index.ts:1-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/index.ts#L1-L5)

`apps/web/src/modules/tasks/api.ts` contains the client-side request logic for tasks. The function `fetchTasks` takes an optional `TaskFilter` and copies each key in `TASK_FILTER_KEYS` that has a truthy value into URL search parameters. It then calls `apiRequest` on `/api/v1/tasks`, appending the query string only when parameters exist, and returns a `TaskPage`.

Sources: [apps/web/src/modules/tasks/api.ts:21-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L21-L30)

This section covers only the entry point and `fetchTasks`.

Sources: [apps/web/src/modules/tasks/index.ts:1-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/index.ts#L1-L5)

## Interfaces and Dependencies

The web tasks feature calls the backend task REST endpoints through the client module in `api.ts`.

| Symbol | Method | Path |
|---|---|---|
| `fetchTasks` | GET | /api/v1/tasks |
| `getTask` | GET | /api/v1/tasks/{id} |
| `createTask` | POST | /api/v1/tasks |
| `updateTask` | PATCH | /api/v1/tasks/{id} |
| `deleteTask` | DELETE | /api/v1/tasks/{id} |

`fetchTasks` and `getTask` handle reads, `createTask` adds new tasks, `updateTask` applies partial changes to an existing task, and `deleteTask` removes one. Status toggling and the other listing and editing actions in this component go through these same operations.

Sources: [apps/web/src/modules/tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29), [apps/web/src/modules/tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34), [apps/web/src/modules/tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60), [apps/web/src/modules/tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72), [apps/web/src/modules/tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)



## Data and State

The web client models a task as the `Task` entity, which carries an `id`, `owner_id`, `title`, optional `description`, a `TaskStatus` value, and optional `due_date`, `due_at`, and `completed_at` timestamps. It also holds an optional `goal_id`, an `entity_ids` string array, a numeric `revision`, and `created_at` and `updated_at` strings. The `Task` entity has no relations in the web type definition.

Sources: [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

The backend stores tasks in the `tasks` table, which is scoped by `workspace_id` and identified by a UUID `id` with a `uuid7` default. The `status` column defaults to `inbox`, `revision` defaults to `1`, and `entity_ids` defaults to an empty list. The model also includes a `deleted_at` timestamp, and `created_at` and `updated_at` default to the current time. The model declares associations to the owner, to goals, and to workspaces.

Sources: [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106)

The web tasks module exposes a non-component public surface in `public-api.ts`. It re-exports the API client functions and the task types, so data and helper code can import them without loading the React component graph. This module declares no functions of its own.

Sources: [apps/web/src/modules/tasks/public-api.ts:1-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/public-api.ts#L1-L4)

## Error Handling

The task UI rejects bad input in two layers: field-level checks in `TaskFields` and a submit-time guard in `handleSubmit`. Both are UI checks, and the rules below describe what the client enforces before a request is sent.

| Rule | Target | Constraint | Value or layer |
|---|---|---|---|
| `TaskFields` | `title` | required | ui |
| `TaskFields` | `title` | max length | 500 |
| `TaskFields` | `description` | max length | 10000 |
| `TaskFields` | `dueAt` | pattern | `/(Z\|[+-]\d{2}:\d{2})$/i` |
| `handleSubmit` | `title` | required | ui |
| `handleSubmit` | `dueAt` | pattern | `(Z\|[+-]\d{2}:\d{2})$` |

The guard checks the title and the due timestamp together, so a blank title or an offset-less timestamp is rejected before the mutation runs.

Sources: [apps/web/src/modules/tasks/task-form.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L54-L54), [apps/web/src/modules/tasks/task-form.tsx:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L58-L58), [apps/web/src/modules/tasks/task-form.tsx:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L108-L108), [apps/web/src/modules/tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287)

`refreshCurrentTask` in the task form clears the current task and calls `getTask`. If the call fails, it stores a message in `refreshError`, using `ownerFailureKey` to choose between the `task.ownerMissing` and `task.readFailed` translation keys. The `finally` block always clears the `refreshing` flag.

Sources: [apps/web/src/modules/tasks/task-form.tsx:269-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L269-L281)

`TaskReadStatus` shows a `role="alert"` block when the task query fails. The message uses the same `ownerFailureKey` mapping, and a retry button is disabled while the query is fetching.

Sources: [apps/web/src/modules/tasks/task-detail.tsx:115-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L115-L134)

`TaskDeleteError` displays a delete failure in an alert. When the failure is a conflict, it shows `task.deleteConflict` and a refresh button. After a refresh, it shows the current revision, and the user can choose to delete using that revision. Non-conflict failures use `ownerFailureKey` to pick the message.

Sources: [apps/web/src/modules/tasks/task-detail.tsx:159-206](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L159-L206)

The detail view's `refreshCurrentTask` follows the same pattern as the form's version. It sets `refreshError` on failure and always clears `refreshing` in `finally`, so the UI does not stay in a loading state after an error.

Sources: [apps/web/src/modules/tasks/task-detail.tsx:311-322](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L311-L322)
