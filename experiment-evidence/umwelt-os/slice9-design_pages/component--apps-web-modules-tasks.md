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

The Web Tasks Module provides the browser UI for owner task management. It covers listing, viewing, creating, editing, deleting, and completing tasks. It also holds the client API wrapper and the shared task types that the rest of the web app uses. The module lives in `apps/web/src/modules/tasks` and is one of the feature modules in the web frontend.


The module is the web-side counterpart of the Tasks Backend Module (`modules/tasks`). It calls the backend task REST API under `/api/v1/tasks` through its client wrapper in `apps/web/src/modules/tasks/api.ts`. Other modules import from the public entry point `apps/web/src/modules/tasks/index.ts` only, which re-exports the public API and the `TaskDetail`, `TaskForm`, and `TaskList` components.

Sources: [apps/web/src/modules/tasks/index.ts:1-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/index.ts#L1-L5) [apps/web/src/modules/tasks/api.ts:1-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L1-L91) [apps/web/src/modules/tasks/types.ts:1-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L1-L73) [apps/web/src/modules/tasks/task-list.tsx:1-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L1-L434) [apps/web/src/modules/tasks/task-detail.tsx:1-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L1-L424) [apps/web/src/modules/tasks/task-form.tsx:1-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L1-L328)

Within the wider repository, this component is the task-facing part of the web frontend. It works alongside the goal management flows and the task and goal reconciliation features documented in the related pages. Its scope stops at the UI, the client calls, and the browser-side validation. Persistence and business rules are handled by the backend module.

Sources: [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106)

## Responsibilities

- Lists owner tasks with a view selector, keyword and exclude filters, selected-ID lookup, and cursor-based paging.
- Renders task rows with completion checkboxes and toggles task status, reloading the latest task on revision conflicts.
- Shows task details with a read-only summary and Edit and Delete actions. Administrator viewers get a read-only view.
- Creates and edits tasks through a controlled form that requires a title and an explicit UTC offset on any due instant. Saves send the expected revision.
- Deletes tasks through a confirmation dialog. The delete intent carries the current revision, and the module handles revision conflicts.
- Wraps the task REST calls (`fetchTasks`, `getTask`, `fetchTasksByIds`, `createTask`, `updateTask`, `deleteTask`) and caps batch lookups at 100 IDs.
- Formats relative due labels such as overdue, today, weekday, or short date from calendar day strings.
- Defines the shared task types for status, views, the task projection, payloads, lookup results, and pages.

Sources: [apps/web/src/modules/tasks/task-list.tsx:376-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L376-L434), [apps/web/src/modules/tasks/task-list.tsx:45-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L45-L60), [apps/web/src/modules/tasks/task-list.tsx:63-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L63-L69)

Sources: [apps/web/src/modules/tasks/task-list.tsx:169-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L169-L204), [apps/web/src/modules/tasks/task-list.tsx:345-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L345-L373)

Sources: [apps/web/src/modules/tasks/task-detail.tsx:41-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L41-L71), [apps/web/src/modules/tasks/task-detail.tsx:74-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L74-L97), [apps/web/src/modules/tasks/task-detail.tsx:100-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L100-L112)

Sources: [apps/web/src/modules/tasks/task-form.tsx:38-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L38-L115), [apps/web/src/modules/tasks/task-form.tsx:184-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L184-L226), [apps/web/src/modules/tasks/task-form.tsx:284-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L284-L289)

Sources: [apps/web/src/modules/tasks/task-detail.tsx:268-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L268-L299)

Sources: [apps/web/src/modules/tasks/api.ts:33-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L33-L35), [apps/web/src/modules/tasks/api.ts:38-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L38-L56), [apps/web/src/modules/tasks/api.ts:59-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L59-L68), [apps/web/src/modules/tasks/api.ts:71-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L71-L80), [apps/web/src/modules/tasks/api.ts:83-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L83-L91)

Sources: [apps/web/src/modules/tasks/due-label.ts:14-16](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/due-label.ts#L14-L16), [apps/web/src/modules/tasks/due-label.ts:29-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/due-label.ts#L29-L38)

Sources: [apps/web/src/modules/tasks/types.ts:1-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L1-L73)

## Key Files and Symbols

The public entry point is `apps/web/src/modules/tasks/index.ts`. It re-exports the module's public API together with the `TaskDetail`, `TaskForm`, and `TaskList` components, so other modules import from this file only.

Sources: [apps/web/src/modules/tasks/index.ts:1-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/index.ts#L1-L5)

`fetchTasks` in `apps/web/src/modules/tasks/api.ts` is the client call for listing tasks. It takes an optional `TaskFilter`, copies each key in `TASK_FILTER_KEYS` whose value is truthy into a `URLSearchParams`, and sends a request through `apiRequest<TaskPage>` to `/api/v1/tasks`, appending the query string when one is present.

Sources: [apps/web/src/modules/tasks/api.ts:21-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L21-L30)

## Interfaces and Dependencies

The tasks web module uses the backend task REST API through its client wrapper in `apps/web/src/modules/tasks/api.ts`.

Sources: [apps/web/src/modules/tasks/api.ts:29-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L85)

| Symbol | Method | Path | Source |
|---|---|---|---|
| `fetchTasks` | GET | `/api/v1/tasks` | [apps/web/src/modules/tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) |
| `getTask` | GET | `/api/v1/tasks/{id}` | [apps/web/src/modules/tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34) |
| `createTask` | POST | `/api/v1/tasks` | [apps/web/src/modules/tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) |
| `updateTask` | PATCH | `/api/v1/tasks/{id}` | [apps/web/src/modules/tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |
| `deleteTask` | DELETE | `/api/v1/tasks/{id}` | [apps/web/src/modules/tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) |

Sources: [apps/web/src/modules/tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29), [apps/web/src/modules/tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34), [apps/web/src/modules/tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60), [apps/web/src/modules/tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72), [apps/web/src/modules/tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)

## Data and State

The web module describes a task with a `Task` type. It has `id`, `owner_id`, `title`, `description`, `status` (typed as `TaskStatus`), `due_date`, `due_at`, `completed_at`, `goal_id`, `entity_ids`, `revision`, `created_at`, and `updated_at`. Several fields are nullable: `description`, `due_date`, `due_at`, `completed_at`, and `goal_id`. The `entity_ids` field is a string array, and the timestamps are strings.

Sources: [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

The backend stores tasks in the `tasks` table. Its fields mirror the client type with server-side types and defaults. `id` is a UUID defaulting to `uuid7`, `owner_id` is an integer, and `status` is a string defaulting to `inbox`. `due_date` is a date, while `due_at` and `completed_at` are datetimes. `entity_ids` defaults to an empty list, `revision` defaults to 1, and `created_at` and `updated_at` default to `now()`.

Sources: [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106)

The backend row also holds fields the client type does not carry. These are `workspace_id` (a UUID) and a nullable `deleted_at` datetime, which suggests tasks are marked as deleted rather than removed. The model declares associations to `owner`, `goals`, and `workspaces`. The client type declares no relations and only holds `goal_id` as a reference.

Sources: [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106)

Both sides track changes with `revision`, which starts at 1.

Sources: [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

The file `apps/web/src/modules/tasks/public-api.ts` is a non-component entry point. It re-exports the API client functions and task types, so data and helper code can import them without loading the React component graph. The file declares no functions or state of its own.

Sources: [apps/web/src/modules/tasks/public-api.ts:1-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/public-api.ts#L1-L4)

## Error Handling

The task form validates input in the browser before it calls the API. `handleSubmit` in `apps/web/src/modules/tasks/task-form.tsx` returns early, without submitting, when any of these hold: the form cannot be saved (`!canSave`), a mutation is already pending (`mutation.isPending`), the title is blank after trimming (`!title.trim()`), or an `instant` value is present but has no UTC `Z` or `±HH:MM` offset suffix.

Sources: [apps/web/src/modules/tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287)

The same form fields also carry their own constraints in `TaskFields`. These are the rules in the form layer:

| Field | Constraint | Value | Where enforced |
|---|---|---|---|
| `title` | required (UI layer) | non-empty | `handleSubmit` and `TaskFields` |
| `title` | max length | 500 | `TaskFields` |
| `description` | max length | 10000 | `TaskFields` |
| `dueAt` | pattern | `(Z\|[+-]\d{2}:\d{2})$` | `handleSubmit` |

Sources: [apps/web/src/modules/tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287) [apps/web/src/modules/tasks/task-form.tsx:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L58-L58) [apps/web/src/modules/tasks/task-form.tsx:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L108-L108) [apps/web/src/modules/tasks/task-form.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L54-L54)

Failures from the API are shown to the user rather than thrown further. `refreshCurrentTask` in the task form sets `refreshError` when `getTask` fails. The message key comes from `ownerFailureKey`, which falls back to `task.ownerMissing` or `task.readFailed`. The task detail view has its own `refreshCurrentTask` with the same pattern.

Sources: [apps/web/src/modules/tasks/task-form.tsx:269-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L269-L281) [apps/web/src/modules/tasks/task-detail.tsx:311-322](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L311-L322)

`TaskReadStatus` in the task detail view renders a `role="alert"` block when the read query fails. The block shows a message from `ownerFailureKey` (`task.ownerMissing` or `task.readFailed`) and a retry button that calls `query.refetch()`. While the query is fetching, it shows a `role="status"` loading line.

Sources: [apps/web/src/modules/tasks/task-detail.tsx:115-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L115-L134)

`TaskDeleteError` shows a `role="alert"` block for failed deletes. When the failure is a conflict, it displays `task.deleteConflict` and a refresh button. Otherwise it uses the same `ownerFailureKey` fallback as the read path. After a refresh, it shows the current task revision and offers a button that reuses that revision for the delete.

Sources: [apps/web/src/modules/tasks/task-detail.tsx:159-206](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L159-L206)
