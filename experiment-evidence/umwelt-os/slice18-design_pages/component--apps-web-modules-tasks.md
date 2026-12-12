# Web tasks module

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

The module covers the task list, the task detail view, the create and edit form, a client API wrapper, and the task types. The task list supports a view selector, keyword and selected-ID filtering, paging, and a completion checkbox on each row.

Sources: [apps/web/src/modules/tasks/task-list.tsx:104-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L104-L120) [apps/web/src/modules/tasks/task-list.tsx:169-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L169-L204) [apps/web/src/modules/tasks/task-list.tsx:376-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L376-L434)

The module lives in `apps/web/src/modules/tasks/` within the web app's feature modules. The repository follows a modular layout in which each feature has a web UI module and a backend module. The backend counterpart is the `modules/tasks` backend module, which is documented separately. The `Task` type in the web module models the task data that the UI uses for lists, details, and forms.

Sources: [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

## Responsibilities

- Lists owner tasks with a view selector, keyword and selected-ID filtering, paging, and a completion checkbox per row. Finished tasks sort to the bottom of the displayed copy.
Sources: [apps/web/src/modules/tasks/task-list.tsx:104-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L104-L120) [apps/web/src/modules/tasks/task-list.tsx:169-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L169-L204) [apps/web/src/modules/tasks/task-list.tsx:376-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L376-L434)

- Shows loading, error, missing-ID, and empty-state notices for the task list, with a retry action on load failure.
Sources: [apps/web/src/modules/tasks/task-list.tsx:124-162](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L124-L162)

- Renders the task detail view with a read-only summary, Edit and Delete actions, and a delete confirmation dialog. Administrator viewers get a read-only view.
Sources: [apps/web/src/modules/tasks/task-detail.tsx:74-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L74-L97) [apps/web/src/modules/tasks/task-detail.tsx:100-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L100-L112) [apps/web/src/modules/tasks/task-detail.tsx:137-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L137-L156)

- Creates and edits tasks through a controlled form covering title, description, goal and entity references, status, and date-only and instant deadlines.
Sources: [apps/web/src/modules/tasks/task-form.tsx:38-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L38-L115)

- Saves tasks through a mutation hook that sends an expected revision on update and refreshes the cached task and related lists on success.
Sources: [apps/web/src/modules/tasks/task-form.tsx:184-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L184-L226)

- Gates form submission on a non-empty title and an explicit UTC offset when a due instant is set.
Sources: [apps/web/src/modules/tasks/task-form.tsx:284-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L284-L289)

- Sends delete requests with the current revision and reloads the current task owner projection during conflict review.
Sources: [apps/web/src/modules/tasks/task-detail.tsx:268-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L268-L299) [apps/web/src/modules/tasks/task-detail.tsx:305-324](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L305-L324)

- Wraps the task REST calls (`fetchTasks`, `getTask`, `createTask`, `updateTask`, `deleteTask`) and a bounded batch lookup by ID (`fetchTasksByIds`, at most 100 IDs in batches of 4).
Sources: [apps/web/src/modules/tasks/api.ts:33-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L33-L35) [apps/web/src/modules/tasks/api.ts:38-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L38-L56) [apps/web/src/modules/tasks/api.ts:59-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L59-L68) [apps/web/src/modules/tasks/api.ts:71-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L71-L80) [apps/web/src/modules/tasks/api.ts:83-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L83-L91)

- Derives compact relative due labels (overdue, today, short weekday within six days, or short month and day) and classifies tasks by calendar day, view, and keywords.
Sources: [apps/web/src/modules/tasks/due-label.ts:29-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/due-label.ts#L29-L38) [apps/web/src/modules/tasks/task-list.tsx:21-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L21-L27) [apps/web/src/modules/tasks/task-list.tsx:45-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L45-L69)

- Defines the task lifecycle status, list views, projection, create and update payloads, lookup results, and paginated page types.
Sources: [apps/web/src/modules/tasks/types.ts:1-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L1-L73)

## Key Files and Symbols

The barrel file `apps/web/src/modules/tasks/index.ts` is the public entry point for the tasks module. It re-exports the public API and the `TaskDetail`, `TaskForm`, and `TaskList` components, so other modules import only from this file.

Sources: [apps/web/src/modules/tasks/index.ts:1-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/index.ts#L1-L5)

The client wrapper `fetchTasks` in `apps/web/src/modules/tasks/api.ts` builds the query string from an optional `TaskFilter`. It copies only the keys listed in `TASK_FILTER_KEYS` and skips falsy values. It then calls `apiRequest` on `/api/v1/tasks` and returns a `TaskPage`.

Sources: [apps/web/src/modules/tasks/api.ts:21-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L21-L30)

## Interfaces and Dependencies

The tasks client API wrapper in `apps/web/src/modules/tasks/api.ts` calls five REST endpoints under `/api/v1/tasks`. Each function maps to one HTTP method and path.

| Symbol | Method | Path | Source |
|---|---|---|---|
| `fetchTasks` | GET | /api/v1/tasks | [apps/web/src/modules/tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) |
| `getTask` | GET | /api/v1/tasks/{id} | [apps/web/src/modules/tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34) |
| `createTask` | POST | /api/v1/tasks | [apps/web/src/modules/tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) |
| `updateTask` | PATCH | /api/v1/tasks/{id} | [apps/web/src/modules/tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |
| `deleteTask` | DELETE | /api/v1/tasks/{id} | [apps/web/src/modules/tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) |

Sources: [apps/web/src/modules/tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29), [apps/web/src/modules/tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34), [apps/web/src/modules/tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60), [apps/web/src/modules/tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72), [apps/web/src/modules/tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)

Its only listed dependency is the HTTP contract above. The backend side of these endpoints is covered on the backend tasks module page.

Sources: [apps/web/src/modules/tasks/api.ts:29-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L85)

## Data and State

The web module models a task as the `Task` type, which the client uses for list, detail, and form data. It declares `id` and `goal_id` as strings and `owner_id` as a number. `status` is typed as `TaskStatus`, and `due_date`, `due_at`, and `completed_at` are nullable strings. `entity_ids` is a string array. `revision` is a number that the UI relies on for conflict handling and owner gating. `created_at` and `updated_at` are strings.
Sources: [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

The backend persists the same entity in the `tasks` table, through the `Task` model. Its primary key `id` is a UUID with a `uuid7` default. Each row is scoped by `workspace_id` (UUID) and `owner_id` (int). `status` defaults to `'inbox'`, and `entity_ids` defaults to an empty list. `revision` is an integer that defaults to `1`. The model adds a nullable `deleted_at`, which suggests soft deletion. `created_at` and `updated_at` default to `now()`. The model declares associations to `owner`, `goals`, and `workspaces`.
Sources: [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106)

The web and backend shapes differ in a few places. The web type uses `string` for `id` and `goal_id`, while the backend uses UUIDs. The web type omits `workspace_id` and `deleted_at`. The web `due_date` and `due_at` are plain strings, while the backend uses `date` and `datetime`. The web module does not hold a separate state store for tasks. Its data flows through the client API wrapper and the types above.
Sources: [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23), [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106)

The public barrel `apps/web/src/modules/tasks/public-api.ts` re-exports the API client functions and task types. It has no functions or logic of its own. Data and helper code can import these types without loading the React component graph.
Sources: [apps/web/src/modules/tasks/public-api.ts:1-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/public-api.ts#L1-L4)

## Error Handling

The `handleSubmit` function in the task form blocks a save when any of several conditions holds: `canSave` is false, `mutation.isPending` is true, `title.trim()` is empty, or `instant` is set but has no UTC `Z` or `±hh:mm` offset.
Sources: [apps/web/src/modules/tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287)

The form's field component, `TaskFields`, declares the input constraints. `title` is required at the UI layer and is capped at 500 characters. `description` is capped at 10000 characters. `dueAt` must match the pattern `/(Z|[+-]\d{2}:\d{2})$/i`, which requires a timezone designator at the end of the value.
Sources: [apps/web/src/modules/tasks/task-form.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L54-L54), [apps/web/src/modules/tasks/task-form.tsx:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L58-L58), [apps/web/src/modules/tasks/task-form.tsx:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L108-L108)

The same `dueAt` pattern is enforced a second time in `handleSubmit`, so a value that bypasses field-level input is still rejected before the mutation runs. The required-title check also applies at submit time.
Sources: [apps/web/src/modules/tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287)

The `refreshCurrentTask` function in the task form clears the current task, fetches it again with `getTask`, and on failure stores a translated message in `refreshError`. The key is chosen by `ownerFailureKey`, which falls back to `task.ownerMissing` or `task.readFailed`.
Sources: [apps/web/src/modules/tasks/task-form.tsx:269-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L269-L281)

`TaskDeleteError` in the task detail view handles failed deletes. When the failure is a revision conflict, it shows `task.deleteConflict` and a refresh button. Otherwise it shows a message chosen by `ownerFailureKey`, with `task.deleteFailed` as the fallback. When a current task has been loaded, the component also offers a control that reuses its revision for the delete.
Sources: [apps/web/src/modules/tasks/task-detail.tsx:159-206](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L159-L206)

`TaskReadStatus` shows a loading status while the query is fetching. When the query fails, it shows an alert with a message from `ownerFailureKey` (`task.ownerMissing` or `task.readFailed`) and a retry button that is disabled while fetching.
Sources: [apps/web/src/modules/tasks/task-detail.tsx:115-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L115-L134)

The `refreshCurrentTask` function in the task detail view follows the same pattern as the form version. It resets the state, calls `getTask(taskId)`, and on failure sets `refreshError` using the same `ownerFailureKey` mapping.
Sources: [apps/web/src/modules/tasks/task-detail.tsx:311-322](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L311-L322)
