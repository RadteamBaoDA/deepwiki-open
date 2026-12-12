# Web Tasks Module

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

This component is the web tasks module. It lets an owner list, filter, view, create, edit, toggle, and delete tasks in the web app. It sits in the repository under `apps/web/src/modules/tasks/`, alongside the other web feature modules.
Sources: [apps/web/src/modules/tasks/task-list.tsx:1-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L1-L434)

The module's list view applies a view selector (inbox, today, upcoming, blocked, completed, all) and keyword filtering through `TaskList`, `matchesSelectedView`, and `matchesKeywords`.
Sources: [apps/web/src/modules/tasks/task-list.tsx:45-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L45-L60); [apps/web/src/modules/tasks/task-list.tsx:63-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L63-L69)

Server-side task behavior is documented on the Tasks Module page, and the wider context is described in Architecture and Overview.
Sources: [apps/web/src/modules/tasks/task-list.tsx:1-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L1-L434)

## Responsibilities

- Lists owner tasks with a view selector (inbox, today, upcoming, blocked, completed, all) and keyword filtering through `TaskList`, `matchesSelectedView`, and `matchesKeywords`.
  Sources: [apps/web/src/modules/tasks/task-list.tsx:1-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L1-L434); [apps/web/src/modules/tasks/task-list.tsx:45-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L45-L60); [apps/web/src/modules/tasks/task-list.tsx:63-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L63-L69)

- Renders task rows with completion checkboxes and compact due labels, sinking finished tasks to the bottom of a display copy through `TaskRows` and `dueLabel`.
  Sources: [apps/web/src/modules/tasks/task-list.tsx:169-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L169-L204); [apps/web/src/modules/tasks/due-label.ts:29-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/due-label.ts#L29-L38)

- Toggles completion with `useTaskToggle`, which sends the current revision and, on a 409 response, reloads the latest task for the user.
  Sources: [apps/web/src/modules/tasks/task-list.tsx:345-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L345-L373)

- Shows task details through `TaskDetail`, `TaskDetailHeader`, and `TaskSummary`, with Edit and Delete actions in `TaskActions`. Administrator viewers get a read-only view.
  Sources: [apps/web/src/modules/tasks/task-detail.tsx:1-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L1-L424); [apps/web/src/modules/tasks/task-detail.tsx:41-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L41-L71); [apps/web/src/modules/tasks/task-detail.tsx:74-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L74-L97); [apps/web/src/modules/tasks/task-detail.tsx:100-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L100-L112)

- Creates and edits tasks with `TaskForm` and `useTaskSaveMutation`. Submission requires a title and, when a due instant is set, an explicit UTC offset.
  Sources: [apps/web/src/modules/tasks/task-form.tsx:1-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L1-L328); [apps/web/src/modules/tasks/task-form.tsx:184-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L184-L226); [apps/web/src/modules/tasks/task-form.tsx:284-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L284-L289)

- Deletes tasks through `DeleteTaskDialog` and `useTaskDeleteMutation`. Deletion is gated on owner verification and an intent that matches the current revision, and a revision conflict on delete is handled.
  Sources: [apps/web/src/modules/tasks/task-detail.tsx:268-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L268-L299)

- Wraps task CRUD and bounded batch lookup in the client API layer (`fetchTasks`, `getTask`, `fetchTasksByIds`, `createTask`, `updateTask`, `deleteTask`), where each function builds a request and delegates to `apiRequest`.
  Sources: [apps/web/src/modules/tasks/api.ts:1-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L1-L91); [apps/web/src/modules/tasks/api.ts:38-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L38-L56)

## Key Files and Symbols

The entry point `apps/web/src/modules/tasks/index.ts` is the public surface of the tasks module. It re-exports the public API along with the `TaskDetail`, `TaskForm` and `TaskList` components, so other modules import only from this file.

Sources: [apps/web/src/modules/tasks/index.ts:1-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/index.ts#L1-L5)

The file `apps/web/src/modules/tasks/api.ts` holds the client-side request layer for task reads. The function `fetchTasks` builds a query string from the keys in `TASK_FILTER_KEYS`, copying only truthy filter values. It then calls `apiRequest` against `/api/v1/tasks` and returns a `TaskPage`.

Sources: [apps/web/src/modules/tasks/api.ts:21-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L21-L30)

## Interfaces and Dependencies

The web tasks client in `apps/web/src/modules/tasks/api.ts` consumes five HTTP endpoints of the task REST API. Each one is exposed as a named function, and the collection path `/api/v1/tasks` is used for listing and creating, while `/api/v1/tasks/{id}` is used for reading, updating, and deleting a single task.

Sources: [apps/web/src/modules/tasks/api.ts:29-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L85)

| Symbol | Method | Path | Source |
|---|---|---|---|
| `fetchTasks` | GET | /api/v1/tasks | [apps/web/src/modules/tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) |
| `getTask` | GET | /api/v1/tasks/{id} | [apps/web/src/modules/tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34) |
| `createTask` | POST | /api/v1/tasks | [apps/web/src/modules/tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) |
| `updateTask` | PATCH | /api/v1/tasks/{id} | [apps/web/src/modules/tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |
| `deleteTask` | DELETE | /api/v1/tasks/{id} | [apps/web/src/modules/tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) |

Sources: [apps/web/src/modules/tasks/api.ts:29-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L85)

The available context does not list any events, other modules this component calls, or endpoints it exposes to other parts of the web app, so those dependencies are not described here.

Sources: [apps/web/src/modules/tasks/api.ts:29-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L85)

## Data and State

The web tasks module models each task as a `Task` record. The client-side type is declared in `apps/web/src/modules/tasks/types.ts`. It has `id`, `owner_id`, `title`, `description`, `status` (typed as `TaskStatus`), `due_date`, `due_at`, `completed_at`, `goal_id`, `entity_ids`, `revision`, `created_at`, and `updated_at`. Dates are strings, `description`, `due_date`, `due_at`, `completed_at`, and `goal_id` may be `null`, and `entity_ids` is a string array. The type declares no relations.

Sources: [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

The server-side `Task` model in `modules/tasks/models.py` maps to the `tasks` table and holds more fields than the client type. It adds `workspace_id` (UUID) and `deleted_at`, which is nullable. `id` is a UUID generated with `uuid7`. `status` defaults to `inbox`, `entity_ids` defaults to an empty list, and `revision` defaults to `1`. `created_at` and `updated_at` default to `now()`. The model declares associations to `owner`, `goals`, and `workspaces`. The client type omits `workspace_id` and `deleted_at`, so the web layer receives only the subset of fields it uses.

Sources: [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106)

The module's public entry point, `apps/web/src/modules/tasks/public-api.ts`, holds no state. It re-exports the API client functions and task types so that data and helper code can import them without loading the React component graph. Task data therefore lives in the server record and in whatever the UI components fetch and hold, and changes reach the server through the client API functions that this entry point exposes.

Sources: [apps/web/src/modules/tasks/public-api.ts:1-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/public-api.ts#L1-L4)

## Error Handling

The `handleSubmit` function in the task form returns early with an error when any of four conditions holds: the form cannot be saved (`!canSave`), a mutation is already pending (`mutation.isPending`), the title is blank after trimming, or a due instant is present but lacks a `Z` or `±HH:MM` offset suffix.

Sources: [apps/web/src/modules/tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287)

The `TaskFields` component and `handleSubmit` enforce the following field rules at the UI layer:

| Field | Function | Constraint | Value |
|---|---|---|---|
| `title` | `TaskFields` | required (ui) | non-empty |
| `title` | `TaskFields` | max length | 500 |
| `title` | `handleSubmit` | required (ui) | non-empty after trim |
| `description` | `TaskFields` | max length | 10000 |
| `dueAt` | `TaskFields` | pattern | `/(Z\|[+-]\d{2}:\d{2})$/i` |
| `dueAt` | `handleSubmit` | pattern | `(Z\|[+-]\d{2}:\d{2})$` |

Sources: [apps/web/src/modules/tasks/task-form.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L54-L54), [apps/web/src/modules/tasks/task-form.tsx:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L58-L58), [apps/web/src/modules/tasks/task-form.tsx:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L108-L108), [apps/web/src/modules/tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287)

When a refresh of the current task fails, `refreshCurrentTask` in the task form catches the error, clears the current task, and stores a translated message in `refreshError`. The message comes from `ownerFailureKey`, which falls back to `task.readFailed`. The task detail view has the same pattern in its own `refreshCurrentTask`.

Sources: [apps/web/src/modules/tasks/task-form.tsx:269-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L269-L281), [apps/web/src/modules/tasks/task-detail.tsx:311-322](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L311-L322)

`TaskReadStatus` shows a `role="alert"` block when a task query fails. The block displays a read-failure message mapped through `ownerFailureKey` and a retry button that calls `query.refetch()`, which is disabled while the query is fetching.

Sources: [apps/web/src/modules/tasks/task-detail.tsx:115-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L115-L134)

`TaskDeleteError` shows a `role="alert"` block when a delete fails. If the failure is a conflict, it shows the `task.deleteConflict` message and a refresh button. Otherwise it shows a message mapped through `ownerFailureKey` with the fallback `task.deleteFailed`. After a conflict, if the current revision has been loaded, the component shows it with an action that reuses that revision for the delete.

Sources: [apps/web/src/modules/tasks/task-detail.tsx:159-206](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L159-L206)
