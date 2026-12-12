# Tasks and Due Dates

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [modules/tasks/models.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py)
- [modules/tasks/schemas.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py)
- [modules/tasks/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py)
- [apps/web/src/modules/tasks/due-label.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/due-label.ts)
- [apps/web/src/modules/tasks/task-list.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx)
</details>

# Tasks and Due Dates

The tasks subsystem in Umwelt-OS manages user tasks with optional due dates, and exposes them through a paginated REST listing endpoint, an assistant tool surface, and an automation trigger that fires when a task becomes due. Due-date filtering is handled server-side with both calendar-date and datetime bounds, using a configurable timezone that defaults to `Asia/Ho_Chi_Minh`.

This page covers the list endpoint and its query contract, the task tool definitions and their safety rules, the `task_due` automation trigger, and the automation rule editor's task action. The provided excerpts do not include the task models, schemas, due-label formatting, or task-list UI implementation, so those components are not described in detail here.

## Task Listing API

The `GET /tasks` route returns a `TaskPage` and marks the response as non-cacheable. It accepts filters for view, status, goal, entity, due date ranges, and text search, plus cursor-based pagination. Sources: [modules/tasks/routes.py:52-92](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L52-L92)

### Query Parameters

| Parameter | Type | Constraints / Default | Purpose |
|---|---|---|---|
| `view` | `TaskView` | optional | Predefined task view |
| `status` | `TaskStatus` | optional, alias of `task_status` | Filter by status |
| `goal_id` | `UUID` | optional | Filter by goal |
| `entity_id` | `UUID` | optional | Filter by entity |
| `due_date_from` / `due_date_to` | `date` | optional | Calendar-date due range |
| `due_at_from` / `due_at_to` | `datetime` | optional | Instant-based due range |
| `q` | `str` | max length 300 | Text search |
| `timezone` | `str` | max length 64, default `Asia/Ho_Chi_Minh` | Timezone for date interpretation |
| `limit` | `int` | 1 to 100, default 50 | Page size |
| `cursor` | `str` | max length 512 | Pagination cursor |

Sources: [modules/tasks/routes.py:52-92](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L52-L92)

### Error Mapping

Domain conflicts return HTTP 409 with a structured `code`, `message`, and `details`. `ValueError` is mapped to HTTP 422 with code `invalid_task_request`. Sources: [modules/tasks/routes.py:52-92](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L52-L92)

```python
except ValueError as exc:
    raise HTTPException(
        status_code=422,
        detail={"code": "invalid_task_request", "message": str(exc), "details": {}},
    ) from exc
```

Sources: [modules/tasks/routes.py:52-92](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L52-L92)

## Assistant Tool Surface

Tasks are exposed to tooling through a registry helper, `add(...)`, which binds each tool to a schema, handler, and risk profile. Sources: [modules/tasks/tools.py:153-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L153-L178)

| Tool | Access | Notes |
|---|---|---|
| `tasks.list` | Read-only | Filters: `view`, `status`, `goal_id`, and text search |
| `tasks.complete` | Write | Requires `task_id` and `expected_revision` |
| `tasks.delete` | Write | Requires `task_id` and `expected_revision`, and explicit owner approval |

Sources: [modules/tasks/tools.py:153-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L153-L178), [modules/tasks/tools.py:216-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L216-L235)

### Write Tool Policy

Write tools are assigned `ToolRisk.INTERNAL_WRITE`, require confirmation, and need the `tasks.write` permission. Read tools use `ToolRisk.READ_ONLY` and `tasks.read`. Write results are capped at 8,192 bytes, while read results are capped at 256,000 bytes. Both have a 30-second timeout and a 64,000-byte argument limit. Sources: [modules/tasks/tools.py:153-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L153-L178)

```python
risk=ToolRisk.INTERNAL_WRITE if write else ToolRisk.READ_ONLY,
confirmation_required=write,
timeout_seconds=30,
max_arguments_bytes=64_000,
max_result_bytes=8_192 if write else 256_000,
permissions=("tasks.write",) if write else ("tasks.read",),
```

Sources: [modules/tasks/tools.py:153-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L153-L178)

Deletion and completion use optimistic concurrency. Both require `expected_revision`, and `additionalProperties` is disabled. Sources: [modules/tasks/tools.py:216-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L216-L235)

## Due-Date Automation Trigger

The automation producer emits a `task_due` run for tasks approaching their due time. For each task and lead time, it builds a deterministic trigger key and skips the run if one already exists. This makes repeated scans idempotent. Sources: [modules/automations/producers.py:290-310](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/producers.py#L290-L310)

```mermaid
graph TD
    A[Scan due tasks in window] --> B[Build key task id due lead]
    B --> C{Run already exists?}
    C -->|Yes| D[Skip task]
    C -->|No| E[Resolve task origin]
    E --> F[Plan task_due run]
    F --> G[Increment created count]
```

Sources: [modules/automations/producers.py:290-310](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/producers.py#L290-L310)

The producer resolves the task origin, then calls `plan_run` with `trigger_type="task_due"`, a `trigger_key` of the form `task:{task_id}:{due}:{lead}`, and a `trigger_event_id` of `{task_id}:{due}`. Sources: [modules/automations/producers.py:290-310](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/producers.py#L290-L310)

The scan uses a lead window (`timedelta(minutes=lead)`), a `DUE_GRACE` period, and a `BATCH` size. Sources: [modules/automations/producers.py:290-310](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/producers.py#L290-L310)

## Automation Rule Editor: Create Task Action

In the web automation editor, the `create_task` action exposes three fields. The title is limited to 500 characters. `due_in_days` is a numeric input constrained to 0 through 365 and is cleared to `null` when empty. The description is optional and becomes `null` when blank. Sources: [apps/web/src/modules/automations/rule-editor.tsx:767-796](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/rule-editor.tsx#L767-L796)

```tsx
<Input
  aria-label={t('dueInDays')}
  type="number"
  min={0}
  max={365}
  value={action.due_in_days ?? ''}
  onChange={(e) => setAction(index, { due_in_days: e.target.value === '' ? null : Number(e.target.value) })}
/>
```

Sources: [apps/web/src/modules/automations/rule-editor.tsx:767-796](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/rule-editor.tsx#L767-L796)

```mermaid
graph TD
    A[Rule editor create_task] --> B[Title max 500]
    A --> C[due_in_days 0 to 365]
    A --> D[Optional description]
    B --> E[Automation action payload]
    C --> E
    D --> E
```

Sources: [apps/web/src/modules/automations/rule-editor.tsx:767-796](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/rule-editor.tsx#L767-L796)

## Summary

Tasks and Due Dates connects three layers. The REST listing API provides validated, paginated due-date and status filtering. The tool registry gates reads and writes with explicit permissions, confirmation, and revision checks. The automation layer turns due dates into idempotent `task_due` runs, and the rule editor lets users create tasks with a relative due offset of up to one year.