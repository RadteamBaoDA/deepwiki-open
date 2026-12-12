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

The Web Tasks Module provides owner task management in the web app. It covers the client-side API access, the task types, and the React UI for listing, viewing, creating, editing, and deleting tasks. The module lives under `apps/web/src/modules/tasks`. Other modules import it through its public entry point, `index.ts`, which re-exports the API and the `TaskDetail`, `TaskForm`, and `TaskList` components. Non-component helpers and API functions are exposed through `public-api.ts`, so data code can use them without loading the React component graph. [apps/web/src/modules/tasks/index.ts:1-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/index.ts#L1-L5)

Sources: [apps/web/src/modules/tasks/index.ts:1-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/index.ts#L1-L5); [apps/web/src/modules/tasks/public-api.ts:1-4](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/public-api.ts#L1-L4); [apps/web/src/modules/tasks/task-list.tsx:1-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L1-L434); [apps/web/src/modules/tasks/api.ts:1-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L1-L91)

## Responsibilities

- Wrap task CRUD calls and a bounded batch lookup by ID in a client-side API module. [apps/web/src/modules/tasks/api.ts:1-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L1-L91)
- Define the TypeScript types for task lifecycle status, list views, the task projection, and create and update payloads. [apps/web/src/modules/tasks/types.ts:1-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L1-L73)
- List tasks with a view selector, keyword filters, and cursor-based paging, and toggle completion with revision-based conflict handling. [apps/web/src/modules/tasks/task-list.tsx:83-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L83-L99)
- Create and edit tasks through a form that sends the expected revision and keeps the draft on conflict. [apps/web/src/modules/tasks/task-form.tsx:230-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L230-L328)
- Show a task's details and delete it through a confirmation dialog gated on owner verification and the current revision. [apps/web/src/modules/tasks/task-detail.tsx:327-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L327-L424)
- Format compact relative due labels from calendar day strings. [apps/web/src/modules/tasks/due-label.ts:29-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/due-label.ts#L29-L38)

Sources: [apps/web/src/modules/tasks/api.ts:1-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L1-L91); [apps/web/src/modules/tasks/types.ts:1-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L1-L73); [apps/web/src/modules/tasks/task-list.tsx:83-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L83-L99); [apps/web/src/modules/tasks/task-form.tsx:230-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L230-L328); [apps/web/src/modules/tasks/task-detail.tsx:327-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L327-L424); [apps/web/src/modules/tasks/due-label.ts:29-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/due-label.ts#L29-L38)

## Key Files and Symbols

- `apps/web/src/modules/tasks/api.ts`: `fetchTasks`, `getTask`, `fetchTasksByIds`, `createTask`, `updateTask`, `deleteTask`. Each function builds a request and delegates to `apiRequest`. [apps/web/src/modules/tasks/api.ts:1-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L1-L91)
- `apps/web/src/modules/tasks/types.ts`: task status, views, projection, payloads, lookup results, filters, and pages. The file contains no executable code. [apps/web/src/modules/tasks/types.ts:1-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L1-L73)
- `apps/web/src/modules/tasks/task-list.tsx`: `TaskList`, `TaskRows`, `TaskViewSelect`, `TaskListNotices`, `matchesSelectedView`, `matchesKeywords`, `calendarDay`, `isOpenTask`. [apps/web/src/modules/tasks/task-list.tsx:1-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L1-L434)
- `apps/web/src/modules/tasks/task-form.tsx`: `TaskFields`, `TaskSaveError`, `useTaskSaveMutation`, `TaskForm`, `handleSubmit`, `refreshCurrentTask`. [apps/web/src/modules/tasks/task-form.tsx:1-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L1-L328)
- `apps/web/src/modules/tasks/task-detail.tsx`: `TaskDetail`, `TaskDetailHeader`, `TaskSummary`, `TaskActions`, `TaskReadStatus`, `TaskReadView`, `TaskDeleteError`, `DeleteTaskDialog`. [apps/web/src/modules/tasks/task-detail.tsx:1-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L1-L424)
- `apps/web/src/modules/tasks/due-label.ts`: `dueLabel`, `dayDiff`. [apps/web/src/modules/tasks/due-label.ts:1-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/due-label.ts#L1-L38)

Sources: [apps/web/src/modules/tasks/api.ts:1-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L1-L91); [apps/web/src/modules/tasks/types.ts:1-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L1-L73); [apps/web/src/modules/tasks/task-list.tsx:1-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L1-L434); [apps/web/src/modules/tasks/task-form.tsx:1-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L1-L328); [apps/web/src/modules/tasks/task-detail.tsx:1-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L1-L424); [apps/web/src/modules/tasks/due-label.ts:1-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/due-label.ts#L1-L38)

## Interfaces and Dependencies

The module consumes five HTTP endpoints. Every write sends CSRF headers, and `deleteTask` passes the expected revision as the `expected_revision` query parameter.

| Endpoint | Method | Called by |
|---|---|---|
| `/api/v1/tasks` | GET | `fetchTasks` |
| `/api/v1/tasks` | POST | `createTask` |
| `/api/v1/tasks/{id}` | GET | `getTask` |
| `/api/v1/tasks/{id}` | PATCH | `updateTask` |
| `/api/v1/tasks/{id}` | DELETE | `deleteTask` |

Sources: [apps/web/src/modules/tasks/api.ts:21-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L21-L30); [apps/web/src/modules/tasks/api.ts:33-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L33-L35); [apps/web/src/modules/tasks/api.ts:59-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L59-L68); [apps/web/src/modules/tasks/api.ts:71-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L71-L80); [apps/web/src/modules/tasks/api.ts:83-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L83-L91)

The UI reaches these functions through the following path:

```mermaid
graph TD
  TaskList["TaskList"] --> useTaskListQuery["useTaskListQuery"]
  TaskList --> useTaskToggle["useTaskToggle"]
  useTaskListQuery --> fetchTasks["fetchTasks"]
  useTaskListQuery --> fetchTasksByIds["fetchTasksByIds"]
  useTaskToggle --> updateTask["updateTask"]
  TaskForm["TaskForm"] --> useTaskSaveMutation["useTaskSaveMutation"]
  useTaskSaveMutation --> createTask["createTask"]
  useTaskSaveMutation --> updateTask
  TaskDetail["TaskDetail"] --> deleteTask["deleteTask"]
  fetchTasksByIds --> getTask["getTask"]
  fetchTasks --> apiRequest["apiRequest"]
  getTask --> apiRequest
  createTask --> apiRequest
  updateTask --> apiRequest
  deleteTask --> apiRequest
```

Sources: [apps/web/src/modules/tasks/task-list.tsx:83-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L83-L99); [apps/web/src/modules/tasks/task-list.tsx:275-342](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L275-L342); [apps/web/src/modules/tasks/task-list.tsx:345-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L345-L373); [apps/web/src/modules/tasks/task-form.tsx:184-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L184-L226); [apps/web/src/modules/tasks/task-detail.tsx:327-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L327-L424); [apps/web/src/modules/tasks/api.ts:38-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L38-L56)

The module also depends on the shared UI and context hooks it imports: `useTranslations('taskGoal')` for labels, `useWorkspace` for the admin viewer flag, and `useDisplayPreferences` for locale and timezone. The evidence does not show this module emitting or subscribing to events.

Sources: [apps/web/src/modules/tasks/task-form.tsx:230-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L230-L328); [apps/web/src/modules/tasks/task-list.tsx:275-342](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L275-L342); [apps/web/src/modules/tasks/task-detail.tsx:327-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L327-L424)

## Data and State

The `Task` projection that the web client receives includes `id`, `owner_id`, `title`, `description`, `status`, `due_date`, `due_at`, `completed_at`, `goal_id`, `entity_ids`, `revision`, `created_at`, and `updated_at`. The backing `tasks` table adds `workspace_id`, `deleted_at`, and associations to `owner`, `goals`, and `workspaces`. The table defaults `status` to `inbox` and `revision` to `1`. [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

Sources: [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23); [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106)

Every update and delete carries the revision the user saw, which is how the server detects stale writes. The save mutation sends `expected_revision` as the form's revision or the task's current one. The toggle mutation sends the task's current revision. On success, saved tasks are written into the `['task', id]` cache key. Successful writes invalidate the `['tasks']`, `['goals']`, and `['goal']` query keys. A successful delete removes the `['task', id]` entry from the cache. [apps/web/src/modules/tasks/task-form.tsx:184-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L184-L226); [apps/web/src/modules/tasks/task-list.tsx:345-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L345-L373); [apps/web/src/modules/tasks/task-detail.tsx:268-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L268-L299)

The list view is paged with a cursor. `TaskList` keys its query by view, timezone, scope, bounded IDs, filters, and limit. The module filters the current page by view and keyword on the client, and it keeps the fetched order intact. Finished tasks are moved to the bottom of a sorted copy. Selected-ID lookups cap the list at 100 IDs. [apps/web/src/modules/tasks/task-list.tsx:275-342](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L275-L342); [apps/web/src/modules/tasks/task-list.tsx:169-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L169-L204); [apps/web/src/modules/tasks/task-list.tsx:376-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L376-L434)

Sources: [apps/web/src/modules/tasks/task-form.tsx:184-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L184-L226); [apps/web/src/modules/tasks/task-list.tsx:345-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L345-L373); [apps/web/src/modules/tasks/task-detail.tsx:268-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L268-L299); [apps/web/src/modules/tasks/task-list.tsx:275-342](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L275-L342); [apps/web/src/modules/tasks/task-list.tsx:169-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L169-L204); [apps/web/src/modules/tasks/task-list.tsx:376-434](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L376-L434)

## Error Handling

Input validation is enforced in the UI:

- `title` is required and capped at 500 characters. [apps/web/src/modules/tasks/task-form.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L54-L54)
- `description` is capped at 10000 characters. [apps/web/src/modules/tasks/task-form.tsx:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L58-L58)
- A due instant must end with a UTC offset (`Z` or `±HH:MM`). The form shows an alert when it does not. [apps/web/src/modules/tasks/task-form.tsx:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L108-L108)
- `handleSubmit` returns without saving when the form cannot save, a mutation is pending, the title is blank, or the due instant lacks an offset. The submit button is disabled under the same conditions. [apps/web/src/modules/tasks/task-form.tsx:284-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L284-L289)

Sources: [apps/web/src/modules/tasks/task-form.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L54-L54); [apps/web/src/modules/tasks/task-form.tsx:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L58-L58); [apps/web/src/modules/tasks/task-form.tsx:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L108-L108); [apps/web/src/modules/tasks/task-form.tsx:284-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L284-L289)

Conflict and failure handling:

- A 409 on save keeps the draft, shows a conflict message, and lets the user load the current task or adopt its revision. [apps/web/src/modules/tasks/task-form.tsx:118-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L118-L176)
- A 409 on a status toggle reloads the latest task and stores it as the conflicted task. [apps/web/src/modules/tasks/task-list.tsx:345-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L345-L373)
- A 409 on delete shows a conflict message and offers a refresh. Other errors show a delete failure message. [apps/web/src/modules/tasks/task-detail.tsx:159-206](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L159-L206)
- A 404 on a batch lookup marks that ID as missing instead of failing the batch. Other errors are rethrown. [apps/web/src/modules/tasks/api.ts:38-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L38-L56)
- A 403 on a list request shows an unsupported-filter message. [apps/web/src/modules/tasks/task-list.tsx:124-162](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L124-L162)

Sources: [apps/web/src/modules/tasks/task-form.tsx:118-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L118-L176); [apps/web/src/modules/tasks/task-list.tsx:345-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L345-L373); [apps/web/src/modules/tasks/task-detail.tsx:159-206](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L159-L206); [apps/web/src/modules/tasks/api.ts:38-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L38-L56); [apps/web/src/modules/tasks/task-list.tsx:124-162](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L124-L162)

Access guards:

- Delete is allowed only when the owner's task has been verified and the dialog's intent matches the current ID and revision. Otherwise the confirm button stays disabled. [apps/web/src/modules/tasks/task-detail.tsx:212-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L212-L261)
- Administrator viewers get read-only views. Edit and delete actions, the task form, and the delete dialog are hidden or disabled for them. [apps/web/src/modules/tasks/task-detail.tsx:327-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L327-L424)

Sources: [apps/web/src/modules/tasks/task-detail.tsx:212-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L212-L261); [apps/web/src/modules/tasks/task-detail.tsx:327-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L327-L424)