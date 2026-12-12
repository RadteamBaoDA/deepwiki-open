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

This component is the owner task management user interface and client-side data layer in the web app's tasks feature module, `apps/web/src/modules/tasks`. It covers listing, viewing, creating, editing, and deleting owner tasks, and it handles revision-based conflicts when a task changes after it was loaded. It sits in the web app's feature-module layout, alongside the backend Tasks Module (`modules/tasks`), and other code reaches it through the module's index entry point.

Sources: [apps/web/src/modules/tasks/task-list.tsx:1-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L1-L434); [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

## Responsibilities

- Lists owner tasks with a view selector (`TaskViewSelect`), loading, error, and missing-ID notices (`TaskListNotices`), and task rows with completion checkboxes (`TaskRows`).
- Filters the loaded tasks by selected view (`matchesSelectedView`) and by title or description keywords (`matchesKeywords`).
Sources: [apps/web/src/modules/tasks/task-list.tsx:1-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L1-L434); [apps/web/src/modules/tasks/task-list.tsx:45-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L45-L60); [apps/web/src/modules/tasks/task-list.tsx:63-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L63-L69); [apps/web/src/modules/tasks/task-list.tsx:104-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L104-L120); [apps/web/src/modules/tasks/task-list.tsx:124-162](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L124-L162); [apps/web/src/modules/tasks/task-list.tsx:169-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L169-L204)

- Toggles task completion through `useTaskToggle`, which sends the task's current revision. On a 409 response it reloads the latest task and shows it as the conflicted task.
Sources: [apps/web/src/modules/tasks/task-list.tsx:345-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L345-L373)

- Loads individual tasks and performs bounded batch lookup by ID through `fetchTasksByIds`, which deduplicates IDs, caps them at 100, and reports 404 results as missing.
Sources: [apps/web/src/modules/tasks/api.ts:21-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L21-L35); [apps/web/src/modules/tasks/api.ts:38-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L38-L56)

- Wraps task CRUD calls (`fetchTasks`, `getTask`, `createTask`, `updateTask`, `deleteTask`) for the `/api/v1/tasks` routes, sending CSRF headers on writes and `expected_revision` on update and delete.
Sources: [apps/web/src/modules/tasks/api.ts:59-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L59-L68); [apps/web/src/modules/tasks/api.ts:71-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L71-L80); [apps/web/src/modules/tasks/api.ts:83-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L83-L91)

- Creates and edits tasks in `TaskForm`, which builds the payload in `useTaskSaveMutation`. Submission requires a title and, when a due instant is set, an explicit UTC offset.
Sources: [apps/web/src/modules/tasks/task-form.tsx:38-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L38-L115); [apps/web/src/modules/tasks/task-form.tsx:184-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L184-L226); [apps/web/src/modules/tasks/task-form.tsx:284-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L284-L289)

- Shows task details in `TaskDetail` with Edit and Delete actions. Delete uses the revision from the confirmed intent, and administrator viewers get a read-only view.
Sources: [apps/web/src/modules/tasks/task-detail.tsx:74-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L74-L97); [apps/web/src/modules/tasks/task-detail.tsx:100-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L100-L112); [apps/web/src/modules/tasks/task-detail.tsx:137-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L137-L156); [apps/web/src/modules/tasks/task-detail.tsx:268-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L268-L299)

- Formats due dates as compact relative labels (overdue, today, short weekday, or short month and day) with `dueLabel`, a pure function with no I/O.
Sources: [apps/web/src/modules/tasks/due-label.ts:14-16](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/due-label.ts#L14-L16); [apps/web/src/modules/tasks/due-label.ts:29-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/due-label.ts#L29-L38)

- Defines the task status, view, projection, payload, lookup, and page types that the other files in this module share (`types.ts` contains no executable code).
Sources: [apps/web/src/modules/tasks/types.ts:1-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L1-L73)

## Key Files and Symbols

The module entry point is `apps/web/src/modules/tasks/index.ts`. It re-exports the public API and the `TaskDetail`, `TaskForm` and `TaskList` components, so other modules import only from this file.

Sources: [apps/web/src/modules/tasks/index.ts:1-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/index.ts#L1-L5)

The client request function `fetchTasks` in `apps/web/src/modules/tasks/api.ts` builds a query string from the keys in `TASK_FILTER_KEYS`, copying each truthy filter value into the URL parameters. It then calls `apiRequest` with a `TaskPage` result type against `/api/v1/tasks`, appending the query string only when it is non-empty.

Sources: [apps/web/src/modules/tasks/api.ts:21-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L21-L30)

## Interfaces and Dependencies

The tasks feature consumes five REST endpoints under `/api/v1/tasks`. Each is called from the client API layer in `api.ts`.

| Symbol | Method | Path |
|---|---|---|
| `fetchTasks` | GET | /api/v1/tasks |
| `getTask` | GET | /api/v1/tasks/{id} |
| `createTask` | POST | /api/v1/tasks |
| `updateTask` | PATCH | /api/v1/tasks/{id} |
| `deleteTask` | DELETE | /api/v1/tasks/{id} |

Sources: [apps/web/src/modules/tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [apps/web/src/modules/tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34) [apps/web/src/modules/tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) [apps/web/src/modules/tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) [apps/web/src/modules/tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)

## Data and State

It types each task with the `Task` interface, which carries the fields returned by the API. The fields are `id`, `owner_id`, `title`, `description`, `status` (typed as `TaskStatus`), `due_date`, `due_at`, `completed_at`, `goal_id`, `entity_ids`, `revision`, `created_at`, and `updated_at`. `Task` declares no relations.
Sources: [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

The backend persists the same entity in the `tasks` table, using the `Task` model. It adds fields that the web type does not declare: `workspace_id` (UUID) and `deleted_at` (datetime, nullable). Its `id` defaults to a `uuid7` value, `status` defaults to `'inbox'`, `revision` defaults to `1`, and `created_at` and `updated_at` default to `now()`. The model relates each task to an owner, to goals, and to workspaces through association relations.
Sources: [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106)

The `revision` field is the number the web layer carries for each task, and it is the value that revision-based conflict handling depends on. The `deleted_at` column indicates that the backend keeps rows after deletion.
Sources: [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

The module's `public-api.ts` file re-exports the API client functions and the task types. It lets data and helper code import these without loading the React component graph. The file declares no functions of its own.
Sources: [apps/web/src/modules/tasks/public-api.ts:1-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/public-api.ts#L1-L4)

## Error Handling

Form submission in `handleSubmit` is blocked by a guard. It returns an error when the form cannot be saved (`!canSave`), a mutation is already pending (`mutation.isPending`), the title is blank (`!title.trim()`), or a due instant is supplied without a timezone designator (`instant && !/(Z|[+-]\d{2}:\d{2})$/i.test(instant)`).

Sources: [apps/web/src/modules/tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287)

`handleSubmit` also enforces the title as required at the UI layer, so a blank title is rejected before any save is attempted.

Sources: [apps/web/src/modules/tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287)

The `TaskFields` component checks the input fields as they are entered:

- `title` is required at the UI layer and limited to 500 characters.
- `description` is limited to 10000 characters.
- `dueAt` must match the pattern `/(Z|[+-]\d{2}:\d{2})$/i`, which requires a timezone designator at the end of the value.

Sources: [apps/web/src/modules/tasks/task-form.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L54-L54)
Sources: [apps/web/src/modules/tasks/task-form.tsx:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L58-L58)
Sources: [apps/web/src/modules/tasks/task-form.tsx:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L108-L108)

The `dueAt` pattern is checked a second time in `handleSubmit`, so a value that bypasses the field-level check is still rejected.

Sources: [apps/web/src/modules/tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287)

When a task fails to load, `refreshCurrentTask` in the task form catches the error and stores a translated message in `refreshError`. The message is chosen by `ownerFailureKey`, which falls back to `task.ownerMissing` or `task.readFailed`. The current task is cleared before the request so that stale data is not shown.

Sources: [apps/web/src/modules/tasks/task-form.tsx:269-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L269-L281)

`TaskReadStatus` shows a loading status while the query is fetching. If the query fails, it shows an alert with a translated message from `ownerFailureKey` and a retry button that calls `refetch`.

Sources: [apps/web/src/modules/tasks/task-detail.tsx:115-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L115-L134)

`TaskDeleteError` handles failed deletes. When the failure is a revision conflict, it shows `task.deleteConflict` and a refresh button. Otherwise it shows a message chosen by `ownerFailureKey`. After a refresh, the user can reuse the current revision for the delete through `onUseRevision`.

Sources: [apps/web/src/modules/tasks/task-detail.tsx:159-206](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L159-L206)

The `refreshCurrentTask` function in the task detail view follows the same pattern as the form. It stores a failure message in `refreshError` and clears `refreshing` in `finally`.

Sources: [apps/web/src/modules/tasks/task-detail.tsx:311-322](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L311-L322)
