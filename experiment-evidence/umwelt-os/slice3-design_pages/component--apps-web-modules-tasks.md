# Web Tasks Feature Module (apps/web/modules/tasks)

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

The `apps/web/src/modules/tasks` module implements the web UI and client logic for owner task management. It lists, filters, views, creates, edits, and deletes tasks, and it calls the task HTTP API. It is one feature module in the web app, and the module's own page metadata labels it as `apps/web/modules/tasks`.

Other parts of the web app reach this module only through its public entry point. `index.ts` re-exports `TaskDetail`, `TaskForm`, `TaskList`, and the public API, and `public-api.ts` exposes the API client functions and task types without loading the React component graph.

Sources: [apps/web/src/modules/tasks/index.ts:1-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/index.ts#L1-L5) [apps/web/src/modules/tasks/public-api.ts:1-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/public-api.ts#L1-L4) [apps/web/src/modules/tasks/task-list.tsx:1-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L1-L434)

## Responsibilities

- Load task pages from the API, with view selection (inbox, today, upcoming, blocked, completed, all), keyword filters, and optional selected-ID lookup (`TaskList`, `fetchTasks`, `fetchTasksByIds`).
- Show task rows with completion checkboxes and toggle status with revision-based conflict handling (`TaskRows`, `useTaskToggle`).
- Show a task's details, with Edit and Delete actions and a read-only view for administrator viewers (`TaskDetail`, `TaskReadView`).
- Create and edit tasks through a controlled form with draft state and conflict recovery (`TaskForm`, `useTaskSaveMutation`).
- Delete tasks behind a confirmation dialog that checks owner verification and the current revision (`DeleteTaskDialog`, `useTaskDeleteMutation`).
- Format compact due labels from calendar days (`dueLabel`).

Sources: [apps/web/src/modules/tasks/task-list.tsx:83-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L83-L99) [apps/web/src/modules/tasks/task-list.tsx:169-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L169-L204) [apps/web/src/modules/tasks/task-detail.tsx:327-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L327-L424) [apps/web/src/modules/tasks/task-form.tsx:184-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L184-L226) [apps/web/src/modules/tasks/task-detail.tsx:212-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L212-L261) [apps/web/src/modules/tasks/due-label.ts:29-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/due-label.ts#L29-L38)

## Key Files and Symbols

| File | Role | Key symbols |
|---|---|---|
| `task-list.tsx` | List page, query hook, toggle mutation, view and keyword helpers | `TaskList`, `TaskRows`, `TaskViewSelect`, `TaskListNotices`, `useTaskListQuery`, `useTaskToggle`, `matchesSelectedView`, `matchesKeywords`, `calendarDay`, `isOpenTask` |
| `task-detail.tsx` | Detail view, delete flow, and error panels | `TaskDetail`, `TaskDetailHeader`, `TaskSummary`, `TaskActions`, `TaskReadView`, `TaskDeleteError`, `DeleteTaskDialog`, `useTaskDeleteMutation`, `useTaskReview` |
| `task-form.tsx` | Create and edit form, save mutation, submit guard | `TaskFields`, `TaskSaveError`, `useTaskSaveMutation`, `TaskForm`, `handleSubmit`, `refreshCurrentTask` |
| `api.ts` | HTTP client wrapper for task CRUD and batch lookup | `fetchTasks`, `getTask`, `fetchTasksByIds`, `createTask`, `updateTask`, `deleteTask` |
| `types.ts` | Frontend task types, payloads, filters, and pages (no executable code) | `TaskStatus`, task projection, create and update payloads |
| `due-label.ts` | Pure due-label formatting | `dueLabel`, `dayDiff` |
| `index.ts`, `public-api.ts` | Module boundary exports | Public components and API functions |

Sources: [apps/web/src/modules/tasks/task-list.tsx:1-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L1-L434) [apps/web/src/modules/tasks/task-detail.tsx:1-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L1-L424) [apps/web/src/modules/tasks/task-form.tsx:1-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L1-L328) [apps/web/src/modules/tasks/api.ts:1-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L1-L91) [apps/web/src/modules/tasks/types.ts:1-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L1-L73) [apps/web/src/modules/tasks/due-label.ts:1-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/due-label.ts#L1-L38) [apps/web/src/modules/tasks/index.ts:1-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/index.ts#L1-L5)

## Interfaces and Dependencies

The module calls these REST endpoints under `/api/v1/tasks`:

| Method | Path | Client function |
|---|---|---|
| GET | `/api/v1/tasks` | `fetchTasks` |
| GET | `/api/v1/tasks/{id}` | `getTask` (also used by `fetchTasksByIds`) |
| POST | `/api/v1/tasks` | `createTask` |
| PATCH | `/api/v1/tasks/{id}` | `updateTask` |
| DELETE | `/api/v1/tasks/{id}` | `deleteTask`, which sends `expected_revision` as a query parameter |

Write calls send the CSRF token through `csrfHeaders`. Each function delegates to `apiRequest`. `fetchTasksByIds` caps the lookup at 100 unique IDs and runs requests in batches of 4. A 404 marks an ID as missing, and other errors are rethrown.

The module invalidates the `tasks`, `goals`, and `goal` query keys after saves and deletes, and it writes the `task` key directly. The provided source does not show this module emitting or subscribing to the `task.created`, `task.updated`, or `task.deleted` events.

Sources: [apps/web/src/modules/tasks/api.ts:21-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L21-L30) [apps/web/src/modules/tasks/api.ts:33-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L33-L35) [apps/web/src/modules/tasks/api.ts:59-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L59-L68) [apps/web/src/modules/tasks/api.ts:71-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L71-L80) [apps/web/src/modules/tasks/api.ts:83-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L83-L91) [apps/web/src/modules/tasks/api.ts:38-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L38-L56) [apps/web/src/modules/tasks/task-form.tsx:184-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L184-L226)

```mermaid
sequenceDiagram
  participant D as TaskDetail
  participant M as DeleteTaskDialog
  participant R as useTaskDeleteMutation
  participant A as deleteTask
  participant S as Tasks API
  D->>M: open with deleteIntent (id, revision)
  M->>R: onConfirm when owner verified and intent matches
  R->>A: remove.mutate(intent)
  A->>S: DELETE /api/v1/tasks/id with expected_revision
  S-->>R: success, or 409 conflict
  R-->>D: invalidate tasks, goals, goal; remove task cache
```

Sources: [apps/web/src/modules/tasks/task-detail.tsx:327-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L327-L424) [apps/web/src/modules/tasks/task-detail.tsx:212-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L212-L261) [apps/web/src/modules/tasks/task-detail.tsx:268-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L268-L299) [apps/web/src/modules/tasks/api.ts:83-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L83-L91)

## Data and State

The frontend `Task` type has these fields: `id`, `owner_id`, `title`, `description`, `status` (`TaskStatus`), `due_date`, `due_at`, `completed_at`, `goal_id`, `entity_ids`, `revision`, `created_at`, and `updated_at`. The backend `tasks` table also has `workspace_id`, `deleted_at`, and relations to owner, goals, and workspaces. The frontend type does not include `workspace_id` or `deleted_at`. The backend defaults `status` to `inbox`, while the form defaults a new task's status to `todo`.

Client state is held in React hooks. `useTaskListQuery` keeps the view, the active page index, and any conflicted task in state. Its infinite query key combines the view, timezone, cache scope, bounded IDs, filters, and limit. The task form keeps its own draft fields and `expectedRevision`, so a conflict does not discard the draft. `TaskDetail` tracks `expectedRevision`, `confirmDelete`, and a `deleteIntent` snapshot of the ID, revision, and title. Its `ownerVerified` flag is true only after a fresh read succeeds.

Sources: [apps/web/src/modules/tasks/types.ts:1-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L1-L73) [apps/web/src/modules/tasks/task-form.tsx:1-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L1-L328) [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106) [apps/web/src/modules/tasks/task-list.tsx:275-342](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L275-L342) [apps/web/src/modules/tasks/task-detail.tsx:327-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L327-L424)

## Error Handling

Form validation runs in the UI layer. `handleSubmit` returns without saving when the form cannot be saved, the mutation is pending, the title is blank, or a due instant lacks a `Z` or `±HH:MM` offset. The submit button uses the same checks to disable itself, and an alert appears when the instant has no offset.

| Target | Constraint | Limit or pattern | Source |
|---|---|---|---|
| `title` | required, max length | 500 characters | `task-form.tsx:54` |
| `description` | max length | 10000 characters | `task-form.tsx:58` |
| `dueAt` | pattern | `(Z\|[+-]\d{2}:\d{2})$` (case-insensitive) | `task-form.tsx:108`, `task-form.tsx:287` |

Sources: [apps/web/src/modules/tasks/task-form.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L54-L54) [apps/web/src/modules/tasks/task-form.tsx:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L58-L58) [apps/web/src/modules/tasks/task-form.tsx:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L108-L108) [apps/web/src/modules/tasks/task-form.tsx:284-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L284-L289)

Server and state guards are handled as follows:

- **Save conflicts (409):** `TaskForm` shows a conflict message and lets the user load the current revision and keep the draft.
- **Delete conflicts (409):** `TaskDetail` shows a conflict message and offers a refresh. The delete dialog's confirm button stays disabled unless the owner is verified and the intent matches the current revision.
- **Read and write failures:** messages are chosen by `ownerFailureKey`, with separate fallbacks for missing owner, read, write, and delete failures.
- **Toggle conflicts:** `useTaskToggle` reloads the latest task on 409 and shows it.
- **List errors:** a 403 shows an unsupported-filter message, and other errors show a load failure with retry.
- **Administrator viewers:** the edit and delete controls are hidden, and checkboxes are disabled.
- **Selected IDs:** the list truncates the selection to 100 IDs and reports missing IDs.

Sources: [apps/web/src/modules/tasks/task-form.tsx:118-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L118-L176) [apps/web/src/modules/tasks/task-detail.tsx:159-206](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L159-L206) [apps/web/src/modules/tasks/task-detail.tsx:268-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L268-L299) [apps/web/src/modules/tasks/task-list.tsx:345-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L345-L373) [apps/web/src/modules/tasks/task-list.tsx:124-162](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L124-L162) [apps/web/src/modules/tasks/task-detail.tsx:115-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L115-L134) [apps/web/src/modules/tasks/api.ts:38-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L38-L56)