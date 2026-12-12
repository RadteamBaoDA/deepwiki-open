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

The Web Tasks Feature is the owner task UI and client logic in the web app. It lists, views, creates, edits, completes, and deletes tasks. It also provides the shared task types and the API wrapper that these screens use. The component lives in the tasks module at `apps/web/src/modules/tasks`, and its main list screen is `TaskList`.
Sources: [apps/web/src/modules/tasks/index.ts:1-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/index.ts#L1-L5) [apps/web/src/modules/tasks/task-list.tsx:1-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L1-L434)


## Responsibilities

- Lists owner tasks in selectable views (inbox, today, upcoming, blocked, completed, all), filters them by keywords, and pages through owner results. Selected-ID lookups are capped at 100 items. The main symbols are `TaskList`, `matchesSelectedView`, and `matchesKeywords`.
Sources: [apps/web/src/modules/tasks/task-list.tsx:1-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L1-L434) [apps/web/src/modules/tasks/task-list.tsx:45-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L45-L60) [apps/web/src/modules/tasks/task-list.tsx:376-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L376-L434)

- Renders task rows with completion checkboxes and toggles task status using the task's revision. On a 409 conflict it reloads the latest task. The main symbols are `TaskRows`, `TaskListNotices`, and `useTaskToggle`.
Sources: [apps/web/src/modules/tasks/task-list.tsx:169-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L169-L204) [apps/web/src/modules/tasks/task-list.tsx:124-162](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L124-L162) [apps/web/src/modules/tasks/task-list.tsx:345-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L345-L373)

- Shows a task detail view with a read-only summary, Edit and Delete actions, and a delete confirmation dialog. Administrator viewers get a read-only view. The main symbols are `TaskDetail`, `TaskSummary`, `TaskActions`, and `DeleteTaskDialog`.
Sources: [apps/web/src/modules/tasks/task-detail.tsx:1-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L1-L424) [apps/web/src/modules/tasks/task-detail.tsx:74-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L74-L112)

- Creates and edits tasks through a controlled form covering title, description, goal and entity references, status, and date-only or instant deadlines. It requires a title and an explicit UTC offset on any due instant, and it sends the expected revision on updates. The main symbols are `TaskForm`, `TaskFields`, and `useTaskSaveMutation`.
Sources: [apps/web/src/modules/tasks/task-form.tsx:1-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L1-L328) [apps/web/src/modules/tasks/task-form.tsx:38-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L38-L115) [apps/web/src/modules/tasks/task-form.tsx:184-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L184-L226) [apps/web/src/modules/tasks/task-form.tsx:284-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L284-L289)

- Wraps the task REST calls in a client API module: `fetchTasks`, `getTask`, `createTask`, `updateTask`, and `deleteTask`. It also provides `fetchTasksByIds`, which performs a bounded batch lookup of up to 100 unique IDs in batches of four.
Sources: [apps/web/src/modules/tasks/api.ts:1-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L1-L91) [apps/web/src/modules/tasks/api.ts:33-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L33-L68) [apps/web/src/modules/tasks/api.ts:38-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L38-L56)

- Formats compact relative due labels (overdue, today, short weekday within six days, or short month and day) with the pure helper `dueLabel`.
Sources: [apps/web/src/modules/tasks/due-label.ts:1-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/due-label.ts#L1-L38)

- Defines the shared TypeScript contracts for task status, list views, the task projection, create and update payloads, lookup results, filters, and paginated pages. This file contains types only.
Sources: [apps/web/src/modules/tasks/types.ts:1-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L1-L73)

## Key Files and Symbols

The public entry point for the tasks module is `apps/web/src/modules/tasks/index.ts`. It re-exports the module's public API and the `TaskDetail`, `TaskForm` and `TaskList` components, so other modules import from this index rather than from individual files.
Sources: [apps/web/src/modules/tasks/index.ts:1-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/index.ts#L1-L5)

The `fetchTasks` function in `apps/web/src/modules/tasks/api.ts` is the main data-loading entry point. It takes an optional `TaskFilter`, copies each key listed in `TASK_FILTER_KEYS` into a `URLSearchParams` instance only when the value is truthy, and sends the request through `apiRequest<TaskPage>` to `/api/v1/tasks`, appending the query string when one is present.
Sources: [apps/web/src/modules/tasks/api.ts:21-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L21-L30)

## Interfaces and Dependencies

The Web Tasks Feature calls five task REST endpoints through the API wrapper in `apps/web/src/modules/tasks/api.ts`.

Sources: [apps/web/src/modules/tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29), [apps/web/src/modules/tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34), [apps/web/src/modules/tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60), [apps/web/src/modules/tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72), [apps/web/src/modules/tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)

| Client function | HTTP method | Path | Source |
|---|---|---|---|
| `fetchTasks` | GET | /api/v1/tasks | [apps/web/src/modules/tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) |
| `getTask` | GET | /api/v1/tasks/{id} | [apps/web/src/modules/tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34) |
| `createTask` | POST | /api/v1/tasks | [apps/web/src/modules/tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) |
| `updateTask` | PATCH | /api/v1/tasks/{id} | [apps/web/src/modules/tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |
| `deleteTask` | DELETE | /api/v1/tasks/{id} | [apps/web/src/modules/tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) |

Sources: [apps/web/src/modules/tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29), [apps/web/src/modules/tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34), [apps/web/src/modules/tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60), [apps/web/src/modules/tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72), [apps/web/src/modules/tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)

## Data and State

The web tasks module centers on one entity, `Task`. Its fields are `id` (string), `owner_id` (number), `title` (string), `description` (string or null), `status` (`TaskStatus`), `due_date` and `due_at` (string or null), `completed_at` (string or null), `goal_id` (string or null), `entity_ids` (string array), `revision` (number), `created_at`, and `updated_at`. The entity declares no relations, so a task refers to its owner and optional goal only through stored identifiers.

Sources: [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

The module's public API file re-exports the API client functions and task types. Data and helper code can import these without loading the React component graph. The file declares no functions of its own.

Sources: [apps/web/src/modules/tasks/public-api.ts:1-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/public-api.ts#L1-L4), [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)



## Error Handling

The `handleSubmit` function in the task form rejects a save before any mutation runs. It returns early when `canSave` is false, when `mutation.isPending` is true, when the trimmed `title` is empty, or when `instant` is set but does not end in `Z` or a `±HH:MM` offset. This check is the form-level guard for required titles and timezone-qualified due times.

Sources: [apps/web/src/modules/tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287)

The `TaskFields` component enforces field-level rules on the title. The title is required at the UI layer, and its length is capped at 500 characters.

Sources: [apps/web/src/modules/tasks/task-form.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L54-L54)

The `TaskFields` component caps `description` at 10000 characters.

Sources: [apps/web/src/modules/tasks/task-form.tsx:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L58-L58)

The `TaskFields` component also checks `dueAt` against a pattern that requires a `Z` or `±HH:MM` suffix, matched case-insensitively. This matches the stricter check applied again in `handleSubmit`.

Sources: [apps/web/src/modules/tasks/task-form.tsx:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L108-L108)

The `refreshCurrentTask` function in the task form returns early when no task is loaded. If `getTask` fails, it stores a translated message in `refreshError`. The message key comes from `ownerFailureKey`, which falls back to `task.ownerMissing` or `task.readFailed`.

Sources: [apps/web/src/modules/tasks/task-form.tsx:269-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L269-L281)

The `TaskReadStatus` component shows a `role="alert"` message when the task query fails. The message uses the same `ownerFailureKey` mapping, and a retry button calls `query.refetch()`. While the query is fetching, a status message is shown instead.

Sources: [apps/web/src/modules/tasks/task-detail.tsx:115-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L115-L134)

The `TaskDeleteError` component displays delete failures in a `role="alert"` block. If the error is a conflict, it shows `task.deleteConflict` and a refresh button. Otherwise, it maps the error through `ownerFailureKey`. When a current revision has been loaded, the component offers an action to reuse that revision for the delete.

Sources: [apps/web/src/modules/tasks/task-detail.tsx:159-206](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L159-L206)

The `refreshCurrentTask` function in the task detail view follows the same pattern. It clears the current task, calls `getTask(taskId)`, and on failure sets `refreshError` through `ownerFailureKey`, using the `task.ownerMissing` or `task.readFailed` fallback keys.

Sources: [apps/web/src/modules/tasks/task-detail.tsx:311-322](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L311-L322)
