# Web Tasks Module (apps/web/modules/tasks)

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

This component is the client-side UI for task management in the owner's web app. It lists tasks with a view selector, keyword filters, and paging, and it supports task details, creating and editing tasks, and deleting them. The main list is built around `TaskList`, which uses `TaskViewSelect`, `matchesSelectedView`, and `matchesKeywords` to narrow the results.
Sources: [apps/web/src/modules/tasks/task-list.tsx:1-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L1-L434)

The module lives under `apps/web/src/modules/tasks` in the web client, which is one of the feature modules in the modular architecture. Its public entry point is `apps/web/src/modules/tasks/index.ts`, which re-exports `TaskDetail`, `TaskForm`, and `TaskList`, so other web modules import only from that file. The module does not expose server endpoints of its own. It only calls the tasks API.
Sources: [apps/web/src/modules/tasks/task-list.tsx:1-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L1-L434)

## Responsibilities

- Lists owner tasks with a view selector (inbox, today, upcoming, blocked, completed, all), keyword include and exclude filters, and paging. Selected IDs are capped at 100. Handled by `TaskList`, `TaskViewSelect`, `matchesSelectedView`, and `matchesKeywords`.
  Sources: [apps/web/src/modules/tasks/task-list.tsx:1-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L1-L434) [apps/web/src/modules/tasks/task-list.tsx:45-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L45-L69)

- Renders task rows with completion checkboxes and compact due labels. Finished tasks sort to the bottom, and admin viewers cannot toggle tasks. Handled by `TaskRows`, `TaskListNotices`, and `dueLabel`.
  Sources: [apps/web/src/modules/tasks/task-list.tsx:124-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L124-L204) [apps/web/src/modules/tasks/due-label.ts:29-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/due-label.ts#L29-L38)

- Toggles a task's completion status with the expected revision. On a 409 conflict it reloads the latest task. Handled by `useTaskToggle`.
  Sources: [apps/web/src/modules/tasks/task-list.tsx:345-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L345-L373)

- Shows task details with Edit and Delete actions and a read-only view for admin viewers. Handled by `TaskDetail`, `TaskDetailHeader`, `TaskSummary`, and `TaskActions`.
  Sources: [apps/web/src/modules/tasks/task-detail.tsx:1-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L1-L424) [apps/web/src/modules/tasks/task-detail.tsx:41-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L41-L112)

- Creates and edits tasks through a controlled form. It validates the title and requires an explicit UTC offset on any due instant. Handled by `TaskForm`, `TaskFields`, `useTaskSaveMutation`, and `handleSubmit`.
  Sources: [apps/web/src/modules/tasks/task-form.tsx:1-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L1-L328) [apps/web/src/modules/tasks/task-form.tsx:184-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L184-L226) [apps/web/src/modules/tasks/task-form.tsx:284-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L284-L289)

- Deletes a task after confirmation, sending the current revision as the intent. It refreshes the task and goal caches and handles revision conflicts. Handled by `DeleteTaskDialog` and `useTaskDeleteMutation`.
  Sources: [apps/web/src/modules/tasks/task-detail.tsx:268-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L268-L299)

- Calls the task REST endpoints through a thin client wrapper. Batch lookup by ID is bounded to 100 IDs, fetched 4 at a time, and reports missing tasks. Handled by `fetchTasks`, `getTask`, `fetchTasksByIds`, `createTask`, `updateTask`, and `deleteTask`.
  Sources: [apps/web/src/modules/tasks/api.ts:1-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L1-L91) [apps/web/src/modules/tasks/api.ts:38-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L38-L56) [apps/web/src/modules/tasks/api.ts:59-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L59-L91)

## Key Files and Symbols

The public entry point is `apps/web/src/modules/tasks/index.ts`. It re-exports the module's public API and the `TaskDetail`, `TaskForm` and `TaskList` components, so other modules import only from this file.

Sources: [apps/web/src/modules/tasks/index.ts:1-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/index.ts#L1-L5)

`fetchTasks` in `apps/web/src/modules/tasks/api.ts` is the task listing call. It copies each key in `TASK_FILTER_KEYS` that has a value into a `URLSearchParams` query string. It then calls `apiRequest` with `/api/v1/tasks` and the query string, and returns a `Promise<TaskPage>`.

Sources: [apps/web/src/modules/tasks/api.ts:21-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L21-L30)

No other key symbols are identified in the available context.

## Interfaces and Dependencies

The component consumes five HTTP endpoints from the tasks API. The context records all five as calls the component makes, so it works as a client and does not expose endpoints of its own.

| Method | Path | Defined in |
|---|---|---|
| GET | `/api/v1/tasks` | apps/web/src/modules/tasks/api.ts:29-29 |
| GET | `/api/v1/tasks/{id}` | apps/web/src/modules/tasks/api.ts:34-34 |
| POST | `/api/v1/tasks` | apps/web/src/modules/tasks/api.ts:60-60 |
| PATCH | `/api/v1/tasks/{id}` | apps/web/src/modules/tasks/api.ts:72-72 |
| DELETE | `/api/v1/tasks/{id}` | apps/web/src/modules/tasks/api.ts:85-85 |

Sources: [apps/web/src/modules/tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [apps/web/src/modules/tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34) [apps/web/src/modules/tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) [apps/web/src/modules/tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) [apps/web/src/modules/tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)

These calls match the component's responsibilities. Listing and filtering use the collection `GET`, task details use the item `GET`, creation uses `POST`, edits use `PATCH`, and deletion uses `DELETE`. Each item operation is addressed by the task `{id}`.

Sources: [apps/web/src/modules/tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [apps/web/src/modules/tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34) [apps/web/src/modules/tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) [apps/web/src/modules/tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) [apps/web/src/modules/tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)

The page's public entry point for other web modules is mentioned in its description but is not detailed in the available context.

Sources: [apps/web/src/modules/tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [apps/web/src/modules/tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)

## Data and State

The web client models a task with the `Task` type, which has an `id`, `owner_id`, `title`, optional `description`, `status` of type `TaskStatus`, optional `due_date` and `due_at`, optional `completed_at`, optional `goal_id`, `entity_ids` as a string list, a numeric `revision`, and `created_at` and `updated_at` timestamps. The type declares no relations.

Sources: [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

The server-side `Task` model maps to the `tasks` table. It adds `workspace_id` (UUID) and a nullable `deleted_at` timestamp, which the client type does not list. Its `id` defaults to a `uuid7` value, `status` defaults to `inbox`, `entity_ids` defaults to an empty list, and `revision` defaults to `1`. `created_at` and `updated_at` default to the current time. The model has association relations to `owner`, `goals`, and `workspaces`.

Sources: [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106)

The `revision` field is the main mechanism for tracking changes to a task. It starts at `1` on the server, and the client carries the same field, so the stored value shows how many times a task has been changed. Soft deletion is handled through `deleted_at`, which marks a task as removed without dropping the row. The client type has no such field, so the client does not show whether a task has been soft-deleted.

Sources: [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106), [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

The module's public entry point, `public-api.ts`, re-exports the API client functions and task types. Other code can import data and helper functions from it without loading the React component graph. The file declares no functions and no state of its own.

Sources: [apps/web/src/modules/tasks/public-api.ts:1-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/public-api.ts#L1-L4)

## Error Handling

The task form validates the title and description, and checks the due date format. Its `handleSubmit` guard rejects submissions before any mutation starts. The title is required at the UI layer and must not exceed 500 characters. The description must not exceed 10000 characters.
Sources: [apps/web/src/modules/tasks/task-form.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L54-L54) [apps/web/src/modules/tasks/task-form.tsx:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L58-L58)

The due date must be a full instant that ends in `Z` or an explicit offset such as `+02:00`. The pattern is checked with a case-insensitive match where the value is validated, and the `dueAt` pattern is enforced again in the submit guard.
Sources: [apps/web/src/modules/tasks/task-form.tsx:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L108-L108) [apps/web/src/modules/tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287)

`handleSubmit` returns an error without saving when any of these hold: the form cannot be saved (`canSave` is false), a mutation is already pending, the trimmed title is empty, or `instant` lacks a timezone designator.
Sources: [apps/web/src/modules/tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287)

Refreshing the current task in the form clears the previous state and calls `getTask`. If the read fails, it sets a refresh error using the message from `ownerFailureKey`, which maps the error to either a missing-owner or a read-failed message. The `finally` block always clears the refreshing flag.
Sources: [apps/web/src/modules/tasks/task-form.tsx:269-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L269-L281)

`TaskReadStatus` shows a loading status while the task is fetching. On error, it shows an alert with a retry button that is disabled during fetching. The message is chosen by `ownerFailureKey`, using the missing-owner or read-failed key.
Sources: [apps/web/src/modules/tasks/task-detail.tsx:115-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L115-L134)

`TaskDeleteError` shows an alert for failed deletes. A conflict gets its own message (`task.deleteConflict`) and a refresh button. Other errors use the missing-owner or delete-failed key. After a refresh, the component shows the current revision, and the user can choose to delete against that revision.
Sources: [apps/web/src/modules/tasks/task-detail.tsx:159-206](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L159-L206)

The detail view's `refreshCurrentTask` follows the same pattern as the form. It clears the current task, calls `getTask(taskId)`, and on failure sets a refresh error chosen by `ownerFailureKey`.
Sources: [apps/web/src/modules/tasks/task-detail.tsx:311-322](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L311-L322)
