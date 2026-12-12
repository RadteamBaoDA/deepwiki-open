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

This component is the owner task management module in the web app. It lets a signed-in owner list, view, create, edit, delete, and toggle the completion status of actionable tasks. It also provides the client API wrapper and the form and detail UI for those operations. It is one of the feature modules under `apps/web`, not the backend domain itself. Its backend counterpart is the tasks module, which owns the REST routes and agent tools. Related pages: [Tasks Module (modules/tasks)](component--modules-tasks), [Architecture](architecture), and [Overview](overview).

Sources: [apps/web/src/modules/tasks/index.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/index.ts)

Within the repository, the module lives at `apps/web/src/modules/tasks`. The web app mirrors the backend's modular layout, so each domain has a matching feature module for its UI and client API layers. The list view in `task-list.tsx` handles browsing and filtering, while the form and detail components handle create, edit, and view flows. Other modules import from this directory only through its public entry point.

Sources: [apps/web/src/modules/tasks/task-list.tsx:1-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L1-L434)

## Responsibilities

- Lists owner tasks in a view selector (inbox, today, upcoming, blocked, completed, all), filters them by keywords, and loads pages through a query hook. Selected-ID lookups are capped at 100 entries.
Sources: [apps/web/src/modules/tasks/task-list.tsx:1-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L1-L434); [apps/web/src/modules/tasks/task-list.tsx:45-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L45-L69)

- Shows a task's detail view with a read-only summary and Edit and Delete actions. Administrator viewers get a read-only view.
Sources: [apps/web/src/modules/tasks/task-detail.tsx:74-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L74-L112); [apps/web/src/modules/tasks/task-detail.tsx:137-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L137-L156)

- Creates and edits tasks through a controlled form covering title, description, goal and entity references, status, and date-only and instant deadlines. The save mutation sends an expected revision on update.
Sources: [apps/web/src/modules/tasks/task-form.tsx:38-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L38-L115); [apps/web/src/modules/tasks/task-form.tsx:184-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L184-L226)

- Deletes a task through a confirmation dialog. The delete request carries the expected revision, and the mutation refreshes task, goal, and related queries on success.
Sources: [apps/web/src/modules/tasks/task-detail.tsx:268-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L268-L299)

- Toggles completion from a list checkbox. A revision conflict (HTTP 409) reloads the latest task for review.
Sources: [apps/web/src/modules/tasks/task-list.tsx:345-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L345-L373)

- Wraps the tasks REST endpoints in client functions (`fetchTasks`, `getTask`, `createTask`, `updateTask`, `deleteTask`) and resolves a bounded set of IDs in batches of four through `fetchTasksByIds`.
Sources: [apps/web/src/modules/tasks/api.ts:1-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L1-L91); [apps/web/src/modules/tasks/api.ts:38-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L38-L68)

- Formats compact relative due labels (overdue, today, short weekday within six days, or short month and day) from calendar day strings.
Sources: [apps/web/src/modules/tasks/due-label.ts:1-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/due-label.ts#L1-L38)

- Defines the shared task types, including status, list views, the task projection, create and update payloads, lookup results, filters, and pages.
Sources: [apps/web/src/modules/tasks/types.ts:1-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L1-L73)

## Key Files and Symbols

The public entry point for the tasks module is `apps/web/src/modules/tasks/index.ts`. It re-exports the module's public API and the `TaskDetail`, `TaskForm`, and `TaskList` components, so other modules import only from this file.

Sources: [apps/web/src/modules/tasks/index.ts:1-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/index.ts#L1-L5)

The `fetchTasks` function in `apps/web/src/modules/tasks/api.ts` is the client-side call that lists tasks. It copies each key in `TASK_FILTER_KEYS` from the optional `TaskFilter` into a `URLSearchParams` object, skipping falsy values. It then sends a request through `apiRequest` to `/api/v1/tasks`, adding the query string only when one exists. It returns a `Promise<TaskPage>`.

Sources: [apps/web/src/modules/tasks/api.ts:21-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L21-L30)

## Interfaces and Dependencies

The tasks module in `apps/web` reaches the backend through its client API wrapper.

Sources: [apps/web/src/modules/tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29), [apps/web/src/modules/tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34), [apps/web/src/modules/tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60), [apps/web/src/modules/tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72), [apps/web/src/modules/tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)

| Operation | Method and path | Defined at |
|---|---|---|
| List tasks | GET /api/v1/tasks | apps/web/src/modules/tasks/api.ts:29-29 |
| View a task | GET /api/v1/tasks/{id} | apps/web/src/modules/tasks/api.ts:34-34 |
| Create a task | POST /api/v1/tasks | apps/web/src/modules/tasks/api.ts:60-60 |
| Edit a task | PATCH /api/v1/tasks/{id} | apps/web/src/modules/tasks/api.ts:72-72 |
| Delete a task | DELETE /api/v1/tasks/{id} | apps/web/src/modules/tasks/api.ts:85-85 |

Sources: [apps/web/src/modules/tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29), [apps/web/src/modules/tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34), [apps/web/src/modules/tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60), [apps/web/src/modules/tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72), [apps/web/src/modules/tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)

The five calls cover listing, viewing, creating, editing, and deleting tasks. The context also does not list events emitted by this component or other modules it imports.

Sources: [apps/web/src/modules/tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29), [apps/web/src/modules/tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)

## Data and State

The web client models a task as a `Task` type with `id`, `owner_id`, `title`, `description`, `status` (typed as `TaskStatus`), `due_date`, `due_at`, `completed_at`, `goal_id`, `entity_ids`, `revision`, `created_at`, and `updated_at`. Optional fields such as `description`, `due_date`, `due_at`, `completed_at`, and `goal_id` are nullable. `entity_ids` is a string list.
Sources: [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

The backend persists the same entity in a `tasks` table. Its primary key `id` is a UUID with a `uuid7` default, and each row is scoped by `workspace_id` and `owner_id`. Per-row defaults include `status` set to `inbox`, `entity_ids` set to an empty list, `revision` set to 1, and `created_at` and `updated_at` set to the current time. The model also carries a `deleted_at` timestamp. The table has association relations to the owner, goals, and workspaces.
Sources: [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106)

The web tasks module's public API file only re-exports the API client functions and task types. It lets data and helper code import these without loading the React component graph. It holds no state of its own.
Sources: [apps/web/src/modules/tasks/public-api.ts:1-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/public-api.ts#L1-L4)

## Error Handling

The task form blocks submission in `handleSubmit` when the form cannot be saved. The guard returns an error without calling the mutation if any of these hold: `canSave` is false, `mutation.isPending` is true, the trimmed `title` is empty, or `instant` is set without a trailing `Z` or `±HH:MM` offset.

Sources: [apps/web/src/modules/tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287)

The form enforces these field rules:

| Target | Constraint | Value | Location |
|---|---|---|---|
| `title` | required (UI layer) | non-empty | `task-form.tsx:54` |
| `title` | max length | 500 | `task-form.tsx:54` |
| `description` | max length | 10000 | `task-form.tsx:58` |
| `dueAt` | pattern (submit guard) | `(Z\|[+-]\d{2}:\d{2})$` | `task-form.tsx:287` |

Sources: [apps/web/src/modules/tasks/task-form.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L54-L54), [apps/web/src/modules/tasks/task-form.tsx:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L58-L58), [apps/web/src/modules/tasks/task-form.tsx:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L108-L108), [apps/web/src/modules/tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287)

The `dueAt` pattern at line 108 is case-insensitive, while the submit guard at line 287 has no `i` flag. Both require a timezone designator at the end of the value.

The form's refresh action guards against a missing task. `refreshCurrentTask` returns early when there is no `task`. On failure, it clears the current task, stores a translated message in `refreshError` through `ownerFailureKey`, and always resets `refreshing` in `finally`.

Sources: [apps/web/src/modules/tasks/task-form.tsx:269-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L269-L281)

The detail view reports read failures in `TaskReadStatus`. While the query is fetching, it shows a status message. On error, it shows an alert with the mapped message (`task.ownerMissing` or `task.readFailed`) and a retry button that is disabled during fetching.

Sources: [apps/web/src/modules/tasks/task-detail.tsx:115-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L115-L134)

`TaskDeleteError` handles delete failures. When `conflict` is true, it shows the `task.deleteConflict` message and a refresh button. Otherwise, it shows the mapped delete error. After a refresh, it displays the current task revision and offers a button to reuse that revision for the delete, so the retry is based on the latest state.

Sources: [apps/web/src/modules/tasks/task-detail.tsx:159-206](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L159-L206)

The detail view's own refresh, `refreshCurrentTask`, follows the same pattern as the form. It sets `refreshing`, clears the current task, fetches with `getTask(taskId)`, and maps any error to a translated `refreshError`.

Sources: [apps/web/src/modules/tasks/task-detail.tsx:311-322](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L311-L322)
