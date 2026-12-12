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

This component is the owner task management UI and client-side data layer. It lets an owner list, view, create, edit, toggle, and delete tasks. It also provides the formatting helpers and type contracts that these screens use.

Sources: [apps/web/src/modules/tasks/index.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/index.ts)

The component sits in the web app's module tree at `apps/web/src/modules/tasks/`. Web UI modules are kept separate from server modules, so the server side of tasks is documented on the [Tasks Server Module](component--modules-tasks) page. This page covers only the tasks folder under `apps/web/src/modules/`, not the other folders in that tree.

Sources: [apps/web/src/modules/tasks/api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts)

Other modules import only from this file.

Sources: [apps/web/src/modules/tasks/index.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/index.ts)

## Responsibilities

- Lists owner tasks with a view selector (inbox, today, upcoming, blocked, completed, all), keyword and exclude filters, and selected-ID lookup. The `TaskList` component and the helpers `matchesSelectedView` and `matchesKeywords` handle this.
  Sources: [apps/web/src/modules/tasks/task-list.tsx:45-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L45-L60), [apps/web/src/modules/tasks/task-list.tsx:63-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L63-L69), [apps/web/src/modules/tasks/task-list.tsx:376-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L376-L434)

- Toggles task completion from a row checkbox. The `useTaskToggle` hook sends a revision-bound update and reloads the latest task when the server reports a conflict.
  Sources: [apps/web/src/modules/tasks/task-list.tsx:345-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L345-L373)

- Shows a task detail view with a read-only summary and Edit and Delete actions. Administrator viewers get a read-only view. The `TaskDetail`, `TaskSummary`, and `TaskActions` components provide this.
  Sources: [apps/web/src/modules/tasks/task-detail.tsx:1-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L1-L424), [apps/web/src/modules/tasks/task-detail.tsx:74-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L74-L97), [apps/web/src/modules/tasks/task-detail.tsx:100-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L100-L112)

- Deletes a task only after a confirmation dialog. The `useTaskDeleteMutation` hook sends the revision from the delete intent and handles conflicts.
  Sources: [apps/web/src/modules/tasks/task-detail.tsx:268-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L268-L299)

- Creates and edits tasks through a form. The `TaskForm` component and the `useTaskSaveMutation` hook send the title, status, deadlines, goal reference, and entity references, and they include the expected revision on updates.
  Sources: [apps/web/src/modules/tasks/task-form.tsx:1-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L1-L328), [apps/web/src/modules/tasks/task-form.tsx:184-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L184-L226)

- Wraps the task REST calls for the web client. `fetchTasks`, `getTask`, `createTask`, `updateTask`, and `deleteTask` each build a request and delegate it to `apiRequest`. `fetchTasksByIds` looks up at most 100 unique IDs in batches of 4.
  Sources: [apps/web/src/modules/tasks/api.ts:1-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L1-L91), [apps/web/src/modules/tasks/api.ts:38-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L38-L56)

- Formats compact relative due labels, such as overdue, today, a short weekday, or a short month and day, with `dueLabel`. It is pure formatting with no I/O.
  Sources: [apps/web/src/modules/tasks/due-label.ts:29-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/due-label.ts#L29-L38)

- Defines the TypeScript contracts for task status, list views, the task projection, create and update payloads, lookup results, filters, and paginated pages.
  Sources: [apps/web/src/modules/tasks/types.ts:1-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L1-L73)

## Key Files and Symbols

The public entry point for the tasks module is `apps/web/src/modules/tasks/index.ts`. It re-exports the module's public API and the `TaskDetail`, `TaskForm` and `TaskList` components, so other modules import only from this file.

Sources: [apps/web/src/modules/tasks/index.ts:1-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/index.ts#L1-L5)

The `fetchTasks(filter?: TaskFilter): Promise<TaskPage>` function in `apps/web/src/modules/tasks/api.ts` is the main client-side read call. It copies each key in `TASK_FILTER_KEYS` from the filter into a query string, skipping falsy values. It then calls `apiRequest<TaskPage>` on `/api/v1/tasks`, with the query string appended when one is present.

Sources: [apps/web/src/modules/tasks/api.ts:21-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L21-L30)

## Interfaces and Dependencies

This component consumes five HTTP endpoints of the tasks REST API. Each call is made from the client API module `apps/web/src/modules/tasks/api.ts`, which is the component's only listed outbound dependency.

Sources: [apps/web/src/modules/tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [apps/web/src/modules/tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34) [apps/web/src/modules/tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) [apps/web/src/modules/tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) [apps/web/src/modules/tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)

| Kind | Symbol | Method | Path | Source |
|---|---|---|---|---|
| contract.http.consumes | `fetchTasks` | GET | `/api/v1/tasks` | [apps/web/src/modules/tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) |
| contract.http.consumes | `getTask` | GET | `/api/v1/tasks/{id}` | [apps/web/src/modules/tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34) |
| contract.http.consumes | `createTask` | POST | `/api/v1/tasks` | [apps/web/src/modules/tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) |
| contract.http.consumes | `updateTask` | PATCH | `/api/v1/tasks/{id}` | [apps/web/src/modules/tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |
| contract.http.consumes | `deleteTask` | DELETE | `/api/v1/tasks/{id}` | [apps/web/src/modules/tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) |

Sources: [apps/web/src/modules/tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [apps/web/src/modules/tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34) [apps/web/src/modules/tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) [apps/web/src/modules/tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) [apps/web/src/modules/tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)

## Data and State

The web tasks component holds a client-side `Task` type that mirrors the fields the server returns. The type includes `id`, `owner_id`, `title`, `description`, `status` (typed as `TaskStatus`), `due_date`, `due_at`, `completed_at`, `goal_id`, `entity_ids`, `revision`, `created_at`, and `updated_at`. Its nullable fields are typed as `string | null`, and `entity_ids` is a `string[]`. The type declares no relations.

Sources: [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

On the server, the `tasks` table is the persistent store for the same entity. Its `workspace_id` and `id` are UUIDs, and `id` defaults to `uuid7`. `status` defaults to `inbox`, `entity_ids` defaults to an empty list, and `revision` defaults to `1`. The server model also carries a `deleted_at` column, which the web `Task` type does not include. The model associates each task with an owner, with goals, and with workspaces.

Sources: [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106)

The web type and the server model differ in a few ways. The web type omits `workspace_id` and `deleted_at`, and it types dates as strings where the server uses `date` and `datetime`. The web client therefore receives serialized values and does not see the server's soft-delete column.

| Aspect | Web `Task` type | Server `tasks` model |
|---|---|---|
| Identifier | `id: string` | `id: UUID`, default `uuid7` |
| Workspace scope | not present | `workspace_id: UUID` |
| Soft delete | not present | `deleted_at: datetime \| None` |
| Status default | not stated | `inbox` |
| Revision default | not stated | `1` |

Sources: [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23) [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106)

The module's public entry point, `apps/web/src/modules/tasks/public-api.ts`, re-exports the API client functions and task types. It declares no functions and no state of its own, so data and helper code can import these pieces without loading the React component graph.

Sources: [apps/web/src/modules/tasks/public-api.ts:1-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/public-api.ts#L1-L4)

## Error Handling

`handleSubmit` in the task form rejects a save before any mutation runs. The guard returns an error outcome when any of these is true: the form cannot be saved (`canSave` is false), a mutation is already pending, `title` is empty after trimming, or `instant` is set but does not end in `Z` or a numeric offset such as `+02:00`.

Sources: [apps/web/src/modules/tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287)

`TaskFields` and `handleSubmit` also enforce field-level constraints:

| Target | Symbol | Constraint | Value or layer |
|---|---|---|---|
| `title` | `TaskFields` | required | ui |
| `title` | `TaskFields` | max length | 500 |
| `title` | `handleSubmit` | required | ui |
| `description` | `TaskFields` | max length | 10000 |
| `dueAt` | `TaskFields` | pattern | `/(Z\|[+-]\d{2}:\d{2})$/i` |
| `dueAt` | `handleSubmit` | pattern | `(Z\|[+-]\d{2}:\d{2})$` |

Sources: [apps/web/src/modules/tasks/task-form.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L54-L54), [apps/web/src/modules/tasks/task-form.tsx:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L58-L58), [apps/web/src/modules/tasks/task-form.tsx:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L108-L108), [apps/web/src/modules/tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287)

The `dueAt` pattern appears twice.

Both `refreshCurrentTask` functions catch failures from `getTask`. They clear the current task, store a message from `ownerFailureKey`, and fall back to `task.readFailed` or `task.ownerMissing` when the error does not match a more specific case. The refresh flag is reset in `finally`, so the UI can retry.

Sources: [apps/web/src/modules/tasks/task-form.tsx:269-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L269-L281), [apps/web/src/modules/tasks/task-detail.tsx:311-322](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L311-L322)

`TaskReadStatus` shows a `role="alert"` message when the read query fails. The message uses `ownerFailureKey` with the same fallback keys. A retry button calls `refetch` and is disabled while the query is fetching.

Sources: [apps/web/src/modules/tasks/task-detail.tsx:115-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L115-L134)

`TaskDeleteError` handles failed deletes in two ways. If the failure is a conflict, it shows `task.deleteConflict` and offers a refresh action. Otherwise, it shows a message from `ownerFailureKey` with the `task.deleteFailed` fallback. When a current revision has been loaded, it also offers to reuse that revision for the delete.

Sources: [apps/web/src/modules/tasks/task-detail.tsx:159-206](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L159-L206)
