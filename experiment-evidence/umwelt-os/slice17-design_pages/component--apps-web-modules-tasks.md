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

The Web Tasks Feature provides the owner task UI in the web application. It includes a task list with a view selector and completion checkboxes, a task detail view, a create and edit form, a client API wrapper for task CRUD and batch lookup, and pure helpers that classify and label tasks. It is the browser-side counterpart of the owner task REST routes and does not own the backend records or endpoints.

Sources: [apps/web/src/modules/tasks/task-list.tsx:1-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L1-L434)

In the repository, the feature lives in `apps/web/src/modules/tasks/`, one of the module folders under `apps/web/src/modules/`. Other modules import from its `index.ts` public entry point, which re-exports `TaskDetail`, `TaskForm`, and `TaskList`, so callers do not depend on its internal files. The backend side of tasks is described on the Tasks Module page, and the overall layering is covered on the Architecture page.

Sources: [apps/web/src/modules/tasks/task-list.tsx:1-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L1-L434)

## Responsibilities

- Renders the owner task list with a view selector, loading, error, and missing-ID notices, and task rows with completion checkboxes (`TaskList`, `TaskRows`, `TaskViewSelect`, `TaskListNotices`).
  Sources: [apps/web/src/modules/tasks/task-list.tsx:1-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L1-L434); [apps/web/src/modules/tasks/task-list.tsx:104-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L104-L120); [apps/web/src/modules/tasks/task-list.tsx:124-162](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L124-L162); [apps/web/src/modules/tasks/task-list.tsx:169-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L169-L204)

- Classifies tasks by view and keywords, and builds calendar-day and relative due labels with pure helpers (`matchesSelectedView`, `matchesKeywords`, `calendarDay`, `isOpenTask`, `dueLabel`, `dayDiff`).
  Sources: [apps/web/src/modules/tasks/task-list.tsx:45-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L45-L60); [apps/web/src/modules/tasks/task-list.tsx:63-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L63-L69); [apps/web/src/modules/tasks/due-label.ts:1-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/due-label.ts#L1-L38)

- Shows a task detail view with a header, read-only summary, Edit and Delete actions, and a delete confirmation dialog. Administrator viewers get a read-only view (`TaskDetail`, `TaskDetailHeader`, `TaskSummary`, `TaskActions`, `DeleteTaskDialog`).
  Sources: [apps/web/src/modules/tasks/task-detail.tsx:1-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L1-L424)

- Creates and edits tasks through a controlled form. On update it sends the expected revision, and submission requires a title and an explicit UTC offset when a due instant is set (`TaskFields`, `useTaskSaveMutation`, `TaskForm`, `handleSubmit`).
  Sources: [apps/web/src/modules/tasks/task-form.tsx:38-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L38-L115); [apps/web/src/modules/tasks/task-form.tsx:184-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L184-L226); [apps/web/src/modules/tasks/task-form.tsx:284-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L284-L289)

- Provides a client API wrapper for task CRUD and bounded batch lookup by ID. Each function builds a request and delegates to `apiRequest` (`fetchTasks`, `getTask`, `fetchTasksByIds`, `createTask`, `updateTask`, `deleteTask`).
  Sources: [apps/web/src/modules/tasks/api.ts:1-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L1-L91); [apps/web/src/modules/tasks/api.ts:38-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L38-L56)

- Runs revision-fenced deletes. The delete request carries `expected_revision`, and a 409 response is surfaced as a revision conflict (`useTaskDeleteMutation`, `TaskDeleteError`).
  Sources: [apps/web/src/modules/tasks/task-detail.tsx:268-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L268-L299); [apps/web/src/modules/tasks/api.ts:83-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L83-L91)

## Key Files and Symbols

`apps/web/src/modules/tasks/index.ts` is the public entry point for the tasks module. It re-exports the module's public API along with the `TaskDetail`, `TaskForm`, and `TaskList` components, so other modules import from this file only.

Sources: [apps/web/src/modules/tasks/index.ts:1-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/index.ts#L1-L5)

`fetchTasks` in `apps/web/src/modules/tasks/api.ts` is the client call that loads the task list. It takes an optional `TaskFilter`, copies each key listed in `TASK_FILTER_KEYS` that has a truthy value into a `URLSearchParams` query string, and sends a request through `apiRequest` to `/api/v1/tasks`. It returns a `Promise<TaskPage>`.

Sources: [apps/web/src/modules/tasks/api.ts:21-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L21-L30)

## Interfaces and Dependencies

The tasks feature calls the owner task REST endpoints through its client API wrapper and exposes no endpoints of its own. All five calls are made from `apps/web/src/modules/tasks/api.ts`.

Sources: [apps/web/src/modules/tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29), [apps/web/src/modules/tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34), [apps/web/src/modules/tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60), [apps/web/src/modules/tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72), [apps/web/src/modules/tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)

| Contract | Function | HTTP method and path | Source |
|---|---|---|---|
| Consumes | `fetchTasks` | GET `/api/v1/tasks` | [apps/web/src/modules/tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) |
| Consumes | `getTask` | GET `/api/v1/tasks/{id}` | [apps/web/src/modules/tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34) |
| Consumes | `createTask` | POST `/api/v1/tasks` | [apps/web/src/modules/tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) |
| Consumes | `updateTask` | PATCH `/api/v1/tasks/{id}` | [apps/web/src/modules/tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |
| Consumes | `deleteTask` | DELETE `/api/v1/tasks/{id}` | [apps/web/src/modules/tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) |

Sources: [apps/web/src/modules/tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29), [apps/web/src/modules/tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34), [apps/web/src/modules/tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60), [apps/web/src/modules/tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72), [apps/web/src/modules/tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)

## Data and State

The web feature models a task as a client-side type that mirrors the backend record. The frontend `Task` type declares `id`, `owner_id`, `title`, `description`, `status` (typed as `TaskStatus`), `due_date`, `due_at`, `completed_at`, `goal_id`, `entity_ids`, `revision`, `created_at`, and `updated_at`. Dates and timestamps are declared as strings, and `description`, `due_date`, `due_at`, `completed_at`, and `goal_id` may be null. The type declares no relations.

Sources: [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

The backing persistence model is the `Task` class, mapped to the `tasks` table. It is scoped by `workspace_id` (UUID) and `owner_id` (int). Its `id` is a UUID with a `uuid7` default. `status` defaults to `'inbox'`, `entity_ids` defaults to an empty list, and `revision` starts at 1. The model also carries a `deleted_at` timestamp, and `created_at` and `updated_at` default to `now()`. Its association relations are `owner`, `goals`, and `workspaces`.

Sources: [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106)

Changes to task state go through the owner REST routes and the service layer, and the `revision` counter is the value that revision-fenced operations, such as delete, check against. The web client does not keep a separate local store for tasks in this component. The `public-api.ts` entry point only re-exports the API client functions and task types, so data and helper code can use them without loading the React component graph. It declares no functions of its own.

Sources: [apps/web/src/modules/tasks/public-api.ts:1-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/public-api.ts#L1-L4)

## Error Handling

The `handleSubmit` function in the task form rejects a submission before any write when one of these conditions holds: the form cannot be saved (`!canSave`), a mutation is already pending (`mutation.isPending`), the trimmed title is empty (`!title.trim()`), or a due instant is present but lacks a `Z` or `+HH:MM`/`-HH:MM` offset. The check is a UI-layer guard that returns an error outcome, so the request is never sent.
Sources: [apps/web/src/modules/tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287)

The same `handleSubmit` guard also enforces the title requirement at the UI layer, so a blank title is rejected before submission. The `TaskFields` component adds the field-level constraints: `title` is required and limited to 500 characters, `description` is limited to 10000 characters, and `dueAt` must match the offset pattern `/(Z|[+-]\d{2}:\d{2})$/i`.
Sources: [apps/web/src/modules/tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287), [apps/web/src/modules/tasks/task-form.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L54-L54), [apps/web/src/modules/tasks/task-form.tsx:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L58-L58), [apps/web/src/modules/tasks/task-form.tsx:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L108-L108)

The `refreshCurrentTask` function in the task form catches any failure from `getTask`, stores a translated message in `refreshError` using `ownerFailureKey`, and clears the loading flag in `finally`. The message falls back to the `task.readFailed` key unless the error maps to the owner-missing key.
Sources: [apps/web/src/modules/tasks/task-form.tsx:269-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L269-L281)

The `TaskReadStatus` component shows an alert when the task query fails. It displays a translated message from `ownerFailureKey` and a retry button that calls `query.refetch()`. The button is disabled while the query is fetching.
Sources: [apps/web/src/modules/tasks/task-detail.tsx:115-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L115-L134)

The `TaskDeleteError` component handles failed revision-fenced deletes. When the error is a conflict, it shows the `task.deleteConflict` message and a refresh button. Otherwise it shows a message from `ownerFailureKey`. After a refresh, it displays the current revision and offers a button, `use.currentRevisionForDelete`, that lets the user retry the delete with that revision.
Sources: [apps/web/src/modules/tasks/task-detail.tsx:159-206](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L159-L206)

The `refreshCurrentTask` function in the task detail view follows the same pattern. It clears the current task, calls `getTask(taskId)`, and on failure sets `refreshError` from `ownerFailureKey` with the `task.readFailed` fallback.
Sources: [apps/web/src/modules/tasks/task-detail.tsx:311-322](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L311-L322)
