# Tasks Module

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [modules/tasks/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py)
- [modules/tasks/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py)
- [modules/tasks/seed.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py)
- [modules/tasks/tools.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py)
- [modules/tasks/schemas.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py)
- [modules/tasks/models.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py)
- [modules/tasks/descriptor.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py)
- [modules/tasks/erasure.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py)
- [modules/tasks/__init__.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/__init__.py)
</details>

## Purpose and Scope

This page describes the Tasks Module, a backend feature module for tasks. It provides the task HTTP endpoints, handles task data, applies validation and state transition rules, and produces task events. The module's descriptor declares its metadata (id, version, dependencies, routes, events, tools) for core registration, and it performs no I/O at import time beyond creating a module-level descriptor instance.

Sources: none labeled in context for this paragraph.

The module sits in the repository under `modules/tasks`, where its data model is defined in `models.py` and its validation schemas in `schemas.py`. Its protected REST routes are mounted under `/api/v1/tasks`. Each route delegates to the tasks public service, so callers outside the module reach task behavior through that service rather than through internal code. The related pages cover the [Goals Module](component--modules-goals), the [Web Tasks Module](component--apps-web-modules-tasks), and the overall [Architecture](architecture).

Sources: [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106)

## Responsibilities

- Exposes protected REST routes for owner task management under `/api/v1/tasks`. Each route validates input, applies workspace dependencies, delegates to the tasks public service, and translates domain exceptions to HTTP errors through `_call`.

  Sources: [modules/tasks/routes.py:1-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L1-L195) [modules/tasks/routes.py:39-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L39-L60)

- Validates task payloads and filters before any state change. `TaskCreate` and `TaskUpdate` reject conflicting due fields and oversized `entity_ids` lists, and `TaskFilter` requires timezone-aware instant bounds.

  Sources: [modules/tasks/schemas.py:34-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L34-L41) [modules/tasks/schemas.py:67-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L67-L82) [modules/tasks/schemas.py:162-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L162-L168)

- Lists tasks through named views and filters that are limited to the owner's workspace. `_apply_task_view` handles inbox, today, and upcoming, and `_apply_task_filters` handles status, goal, entity, due range, and text search.

  Sources: [modules/tasks/public.py:687-706](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L687-L706) [modules/tasks/public.py:714-733](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L714-L733)

- Soft-deletes tasks under a revision fence. `delete_task` rejects stale or exhausted revisions and keeps status and completion history for accepted plans.

  Sources: [modules/tasks/public.py:776-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L776-L832)

- Provides bounded owner export pages and rechecks them before publication. `export_page` returns a snapshot-bound page, and `validate_export_fences` checks ownership, snapshot count, and per-record content digests.

  Sources: [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208) [modules/tasks/public.py:211-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L211-L262)

- Serves goal-related task operations. It materializes accepted-plan tasks, returns live accepted tasks, reports linked-task completion for goal progress, and validates milestone links. Goal rows are locked before task rows.

  Sources: [modules/tasks/public.py:368-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L368-L387) [modules/tasks/public.py:390-428](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L390-L428) [modules/tasks/public.py:856-899](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L856-L899) [modules/tasks/public.py:902-928](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L902-L928)

- Registers task agent tools on the `ToolRegistry`. The set includes one read-only list tool and approval-gated write tools for create, update, complete, and delete. Only tools named in the allowed set are registered.

  Sources: [modules/tasks/tools.py:1-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L1-L234) [modules/tasks/tools.py:135-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L135-L234)

## Purpose and Scope

This page describes the Tasks Module, a backend feature module for tasks. It provides the task HTTP endpoints, handles task data, applies validation and state transition rules, and produces task events. The module's descriptor declares its metadata (id, version, dependencies, routes, events, tools) for core registration, and it performs no I/O at import time beyond creating a module-level descriptor instance.

Sources: [modules/tasks/descriptor.py:1-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L1-L41)

## Responsibilities

- Expose task endpoints for listing, creating, reading, updating, and deleting tasks.
- Require owner scope and capture or lock authorization before task and goal locks are taken.
- Detach a goal's linked tasks within the current workspace and advance each task's revision.
- Emit task events (`task.created`, `task.updated`, `task.deleted`).

The context does not state the validation and state transition rules in detail, so those are covered only in Error Handling, and only as far as the evidence shows.

Sources: [modules/tasks/routes.py:63-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L177), [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114), [modules/tasks/public.py:968-976](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L968-L976), [modules/tasks/descriptor.py:25-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L25-L25)

## Key Files and Symbols

| File | Symbol | Role |
|---|---|---|
| `modules/tasks/routes.py` | `list_tasks`, `create_task`, `get_task`, `update_task`, `delete_task` | HTTP handlers for the task endpoints |
| `modules/tasks/public.py` | `_admit` | Wraps `core.workspaces.admission.admit_scope` for task scope admission |
| `modules/tasks/public.py` | `detach_goal_tasks` | Detaches a goal's linked tasks in this workspace |
| `modules/tasks/descriptor.py` | module descriptor | Registration metadata, including routes and events |

Sources: [modules/tasks/routes.py:63-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L177), [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114), [modules/tasks/public.py:968-976](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L968-L976), [modules/tasks/descriptor.py:1-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L1-L41)

## Interfaces and Dependencies

The module exposes five H

Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125)
Sources: [modules/tasks/routes.py:1-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L1-L195)

## Data and State

The tasks module stores each task as a row in the `tasks` table, mapped by the SQLAlchemy model `Task`. The model includes a workspace scope, an owner, a status defaulting to `inbox`, optional due date and time fields, an optional goal link, `entity_ids` defaulting to an empty list, a `revision` counter starting at 1, and a nullable `deleted_at` column. The model's docstring describes the execution lifecycle and the deletion tombstone behavior.
Sources: [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106)

The web client has a matching `Task` type with the same core fields, but it has no `workspace_id` or `deleted_at` and declares no relations.
Sources: [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

| Operation | Public symbol | Entity effect | Source |
|---|---|---|---|
| Read list | `list_tasks` | Reads live tasks with `session.scalars` | [modules/tasks/public.py:760-760](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L760-L760) |
| Read one | `get_task` | Reads one live task by ID and workspace | [modules/tasks/public.py:668-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L668-L684) |
| Create | `create_task` | Inserts a `Task` row | [modules/tasks/tools.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L82-L82) |
| Update | `update_task` | Updates a task row, including `revision` | [modules/tasks/tools.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L94-L94) |
| Delete | `delete_task` | Soft-deletes by setting `deleted_at` | [modules/tasks/tools.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L125-L125) |

Sources: [modules/tasks/public.py:668-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L668-L684); [modules/tasks/public.py:760-760](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L760-L760); [modules/tasks/tools.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L82-L82); [modules/tasks/tools.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L94-L94); [modules/tasks/tools.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L125-L125)

Deletion does not remove the row. `delete_task` first reads the task's `goal_id` to take goal locks before the task row, then sets `deleted_at` to `datetime.now(UTC)`. The row stays in the table as a tombstone, and later reads exclude it by filtering on `deleted_at IS NULL`.

```mermaid
graph TD
    A[Live task: deleted_at IS NULL] -->|delete_task| B[Tombstone: deleted_at set]
    B -->|reads filter out| C[Hidden from get_task and list_tasks]
```

Sources: [modules/tasks/public.py:788-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L788-L794); [modules/tasks/public.py:831-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L832); [modules/tasks/public.py:831-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L831); [modules/tasks/public.py:668-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L668-L684)

Reads are owner-fenced by `workspace_id`. `list_tasks` builds a query scoped to the workspace and live rows, computes local-day boundaries from the caller's IANA timezone, and orders results by `created_at` descending, then `id` descending. It pages with a cursor and a limit of `filter.limit + 1` to detect whether more rows exist.
Sources: [modules/tasks/public.py:736-773](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L736-L773)

Several other paths read task rows directly. Goal-link lookup in `_task_goal_locator` returns `None` for an unlinked task and raises `TaskMissing` when no live task exists. Export paths (`export_page.read_tasks` and `validate_export_fences.read_task`) and `create_task_in_uow` also read t

## Error Handling

The task schemas reject malformed input before any service logic runs. `TaskCreate` requires `title` to be 1 to 500 characters and caps `description` at 10000 characters. `due_at_must_be_aware` raises `ValueError` for naive datetimes, so stored deadlines always identify a real instant. A create payload that sets both `due_date` and `due_at` is also rejected, and `entity_ids` is limited to 100 entries.
Sources: [modules/tasks/schemas.py:18-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L18-L19) [modules/tasks/schemas.py:26-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L26-L32) [modules/tasks/schemas.py:37-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L37-L40)

`TaskUpdate` applies similar limits. `title` must be 1 to 500 characters, and `expected_revision` must fall between 1 and 9007199254740991. An update
