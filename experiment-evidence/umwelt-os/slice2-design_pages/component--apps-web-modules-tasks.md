# Web Tasks UI Module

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

The Web Tasks UI Module is the owner task interface in the web app. It covers listing, viewing, creating, editing, completing, and deleting tasks, and it handles revision-based conflicts on the client. The module lives in `apps/web/src/modules/tasks`. It calls the backend REST routes under `/api/v1/tasks` and does not own the server-side logic, which sits in the Tasks Backend Module.

The module's public entry point is `index.ts`, which re-exports `TaskDetail`, `TaskForm`, and `TaskList` so other modules import only from there. `public-api.ts` exposes the API client functions and task types without loading the React component graph.

Sources: [apps/web/src/modules/tasks/index.ts:1-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/index.ts#L1-L5), [apps/web/src/modules/tasks/public-api.ts:1-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/public-api.ts#L1-L4), [apps/web/src/modules/tasks/api.ts:1-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L1-L91)

## Responsibilities

- Render the task list with a view selector, loading, error, and missing-ID notices, and rows with completion checkboxes.
- Load task pages with `fetchTasks` and resolve selected IDs in bounded batches with `fetchTasksByIds`.
- Create and edit tasks through a controlled form that tracks an expected revision.
- Show task detail with Edit and Delete actions, and a delete confirmation dialog.
- Toggle task completion with an expected revision and handle conflicts.
- Build compact relative due labels from calendar day strings.

Sources: [apps/web/src/modules/tasks/task-list.tsx:83-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L83-L99), [apps/web/src/modules/tasks/task-list.tsx:124-162](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L124-L162), [apps/web/src/modules/tasks/task-list.tsx:169-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L169-L204), [apps/web/src/modules/tasks/task-list.tsx:345-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L345-L373), [apps/web/src/modules/tasks/task-form.tsx:230-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L230-L328), [apps/web/src/modules/tasks/task-detail.tsx:327-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L327-L424), [apps/web/src/modules/tasks/api.ts:21-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L21-L30), [apps/web/src/modules/tasks/api.ts:38-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L38-L56), [apps/web/src/modules/tasks/due-label.ts:29-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/due-label.ts#L29-L38)

## Key Files and Symbols

| File | Role | Key symbols |
|---|---|---|
| `index.ts` | Public component entry point | Re-exports of `TaskDetail`, `TaskForm`, `TaskList` |
| `public-api.ts` | Non-component public surface | API functions and types |
| `api.ts` | HTTP client wrappers | `fetchTasks`, `getTask`, `fetchTasksByIds`, `createTask`, `updateTask`, `deleteTask` |
| `types.ts` | Type contracts | Task status, views, task projection, payloads, pages |
| `task-list.tsx` | List UI and toggle logic | `TaskList`, `TaskRows`, `TaskViewSelect`, `TaskListNotices`, `useTaskListQuery`, `useTaskToggle`, `matchesSelectedView`, `matchesKeywords` |
| `task-form.tsx` | Create and edit form | `TaskForm`, `TaskFields`, `TaskSaveError`, `useTaskSaveMutation`, `handleSubmit`, `refreshCurrentTask` |
| `task-detail.tsx` | Detail view and delete flow | `TaskDetail`, `TaskDetailHeader`, `TaskSummary`, `TaskActions`, `TaskDeleteError`, `DeleteTaskDialog`, `useTaskDeleteMutation` |
| `due-label.ts` | Pure due-date formatting | `dueLabel`, `dayDiff` |

Sources: [apps/web/src/modules/tasks/index.ts:1-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/index.ts#L1-L5), [apps/web/src/modules/tasks/public-api.ts:1-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/public-api.ts#L1-L4), [apps/web/src/modules/tasks/api.ts:1-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L1-L91), [apps/web/src/modules/tasks/types.ts:1-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L1-L73), [apps/web/src/modules/tasks/task-list.tsx:1-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L1-L434), [apps/web/src/modules/tasks/task-form.tsx:1-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L1-L328), [apps/web/src/modules/tasks/task-detail.tsx:1-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L1-L424), [apps/web/src/modules/tasks/due-label.ts:1-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/due-label.ts#L1-L38)

## Interfaces and Dependencies

The module calls the following backend endpoints through `apiRequest`. Mutations send a CSRF header.

| Function | Method and path |
|---|---|
| `fetchTasks` | GET /api/v1/tasks |
| `getTask` | GET /api/v1/tasks/{id} |
| `createTask` | POST /api/v1/tasks |
| `updateTask` | PATCH /api/v1/tasks/{id} |
| `deleteTask` | DELETE /api/v1/tasks/{id} (with `expected_revision` query parameter) |

Sources: [apps/web/src/modules/tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29), [apps/web/src/modules/tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34), [apps/web/src/modules/tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60), [apps/web/src/modules/tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72), [apps/web/src/modules/tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85), [apps/web/src/modules/tasks/api.ts:21-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L21-L30), [apps/web/src/modules/tasks/api.ts:71-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L71-L80), [apps/web/src/modules/tasks/api.ts:83-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L83-L91)

The UI also depends on shared query-cache keys. Successful saves and deletes invalidate the `tasks`, `goals`, and `goal` query keys and update or remove the `task` entry.

Sources: [apps/web/src/modules/tasks/task-form.tsx:184-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L184-L226), [apps/web/src/modules/tasks/task-detail.tsx:268-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L268-L299), [apps/web/src/modules/tasks/task-list.tsx:345-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L345-L373)

## Data and State

The UI type `Task` includes `id`, `owner_id`, `title`, `description`, `status`, `due_date`, `due_at`, `completed_at`, `goal_id`, `entity_ids`, `revision`, `created_at`, and `updated_at`. The backend table also stores `workspace_id`, `deleted_at`, and the relations to owner, goals, and workspaces, which the UI type does not expose.

Sources: [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23), [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106)

Every write carries an `expected_revision`. The form uses the revision it loaded, and the toggle uses the task's current revision. The list query key includes view, timezone, cache scope, bounded IDs, filters, and limit. The module caps selected IDs at 100 and resolves them in batches of 4 requests. Missing IDs (404) are reported separately from loaded tasks.

Sources: [apps/web/src/modules/tasks/task-list.tsx:275-342](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L275-L342), [apps/web/src/modules/tasks/task-form.tsx:230-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L230-L262), [apps/web/src/modules/tasks/api.ts:38-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L38-L56)

Save flow with a revision conflict:

```mermaid
sequenceDiagram
  participant Form as TaskForm
  participant Api as api.ts
  participant Server as Tasks API
  Form->>Api: updateTask with expected_revision
  Api->>Server: PATCH /api/v1/tasks/{id}
  alt Revision matches
    Server-->>Api: Saved task
    Api-->>Form: Invalidate caches and set task
  else Revision conflict (409)
    Server-->>Api: Conflict
    Api-->>Form: TaskSaveError shown
    Form->>Api: getTask for latest revision
    Api->>Server: GET /api/v1/tasks/{id}
    Server-->>Form: Latest task, draft kept
  end
```

Sources: [apps/web/src/modules/tasks/task-form.tsx:184-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L184-L226), [apps/web/src/modules/tasks/task-form.tsx:118-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L118-L176), [apps/web/src/modules/tasks/task-form.tsx:269-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L269-L281), [apps/web/src/modules/tasks/api.ts:71-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L71-L80)

## Error Handling

- **Title:** required in the UI and capped at 500 characters. The submit button stays disabled while the title is blank.
- **Description:** capped at 10000 characters.
- **Due instant:** must end with a `Z` or an explicit `±HH:MM` offset. The form shows an alert, and `handleSubmit` returns early without calling the mutation when the offset is missing.
- **Save conflict (409):** shows a retained-draft message, offers a reload of the current task, and lets the user adopt the current revision while keeping the draft.
- **Delete conflict (409):** shows a conflict message and offers a refresh. Delete is enabled only when the owner is verified and the delete intent matches the current revision.
- **Toggle conflict (409):** the toggle reloads the latest task and stores it as the conflicted task.
- **Filter errors (403):** the list shows an unsupported-filter message instead of a generic load failure.
- **Admin viewers:** the detail view is read-only, with edit and delete actions hidden and the checkboxes disabled.

Sources: [apps/web/src/modules/tasks/task-form.tsx:38-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L38-L115), [apps/web/src/modules/tasks/task-form.tsx:284-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L284-L289), [apps/web/src/modules/tasks/task-form.tsx:118-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L118-L176), [apps/web/src/modules/tasks/task-detail.tsx:159-206](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L159-L206), [apps/web/src/modules/tasks/task-detail.tsx:212-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L212-L261), [apps/web/src/modules/tasks/task-list.tsx:345-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L345-L373), [apps/web/src/modules/tasks/task-list.tsx:124-162](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L124-L162), [apps/web/src/modules/tasks/task-detail.tsx:327-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L327-L424)