# Tasks Module (modules/tasks)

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

The tasks module (`modules/tasks`) is the backend component that manages strategic tasks for an individual owner. Every task operation is scoped to the signed-in owner. The module serves the goal and task workspace, which also includes authentication, sessions, and account lifecycle management in the wider application.

The REST and agent-tool layers call this facade instead of reaching into task internals. Its responsibilities include owner-scoped task create, read, update, and delete, along with goal reconciliation and export support. Within the repository, the backend sits alongside `core/auth` and `modules/goals`, and the web frontend lives in `apps/web`. The module works with the goals module, which owns the goals that tasks can be linked to.

Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125)

## Responsibilities

- Manages owner-scoped tasks through `list_tasks`, `create_task`, `get_task`, `update_task`, and `delete_task` on the tasks public service.
  Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125)

- Applies revision-fenced updates, so `update_task` and `delete_task` reject a stale `expected_revision` before changing a row.
  Sources: [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665); [modules/tasks/public.py:776-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L776-L853)

- Soft-deletes tasks by setting `deleted_at` and keeping status and completion history, so deleted tasks are hidden from live views.
  Sources: [modules/tasks/public.py:776-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L776-L853)

- Produces bounded owner export pages with `export_page`, and rechecks snapshot count and per-record digests with `validate_export_fences` before publication.
  Sources: [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208); [modules/tasks/public.py:211-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L211-L262)

- Exposes protected REST routes under `/api/v1/tasks` that delegate to the public service and translate domain exceptions into HTTP responses.
  Sources: [modules/tasks/routes.py:1-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L1-L195); [modules/tasks/routes.py:39-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L39-L60)

- Registers agent tools with `register_task_tools`: one read-only list tool and approval-gated create, update, complete, and delete tools.
  Sources: [modules/tasks/tools.py:1-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L1-L234); [modules/tasks/tools.py:135-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L135-L234)

- Keeps linked goals consistent by locking goal rows before task rows and calling `reconcile_task_milestone` after task mutations.
  Sources: [modules/tasks/public.py:368-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L368-L387); [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665)

- Creates tasks inside a caller's unit of work for accepted goal plans through `create_task_in_uow`, using deterministic IDs derived from the goal, key, and position.
  Sources: [modules/tasks/public.py:390-445](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L390-L445)

- Seeds demo tasks for new owners through `ensure_demo_tasks`.
  Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125)

## Key Files and Symbols

`modules/tasks/public.py` is the facade for the tasks module. Other modules and the REST and agent-tool layers call it instead of reaching into task internals. Its main symbols are `export_page`, `validate_export_fences`, `_admit`, `_task_export_scope`, `_encode_task_export_cursor`, `_decode_task_export_cursor`, `_to_task_read`, `create_task_in_uow`, and `TaskService`.

Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125)

The export path is the most involved part of the facade. `export_page` returns one owner-scoped page of task export data. `validate_export_fences` checks the fence values before a page is served, and `_admit` gates the request. `_task_export_scope` sets the owner scope, and the cursor helpers `_encode_task_export_cursor` and `_decode_task_export_cursor` carry pagination state between pages. `_to_task_read` converts stored rows into the `TaskRead` shape returned to callers.

Sources: [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208); [modules/tasks/public.py:211-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L211-L262)

The `list_due_within` helper is also in this file. It serves the automations sweep, so it is a read path that other background work depends on, not only the UI or REST routes.

Sources: [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114)

`_current_entity_projection` filters a task's `entity_ids` down to the links that still resolve through the knowledge entities read API. Links to entities that can no longer be resolved are dropped from the result, and duplicates are removed while keeping order. A `LookupError` from the lookup is handled by skipping that entity, not by failing the request.

Sources: [modules/tasks/public.py:284-310](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L284-L310)

`modules/tasks/public.py` also holds the goal-reconciliation and detach logic. Goal task detach and the `TaskService` wrapper are exposed from this module as well.

Sources: [modules/tasks/public.py:132-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L132-L139)

`modules/tasks/seed.py` seeds fictional demo tasks into an owner's workspace. `ensure_demo_tasks` is the entry point. It skips rows that already exist, and `_admit_seed` checks that the workspace scope is valid before anything is written. `_ws_id` derives stable per-workspace IDs, so repeated seeding produces the same identifiers. New rows are flushed but not committed, which leaves the transaction boundary with the caller.

Sources: [modules/tasks/seed.py:1-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L1-L150); [modules/tasks/seed.py:106-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L106-L150); [modules/tasks/seed.py:17-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L17-L31); [modules/tasks/seed.py:34-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L34-L36)

`modules/tasks/erasure.py` declares which database tables belong to the tasks module for account-deletion ownership. It registers the module's ORM models and exposes the table tuple to the erasure owner, so the account-deletion flow knows which task data to remove.

Sources: [modules/tasks/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L1-L14)

`modules/tasks/__init__.py` is the package marker for the module. It contains no logic of its own.

Sources: [modules/tasks/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/__init__.py#L1-L1)

## Interfaces and Dependencies

The module exposes five REST routes under `/api/v1/tasks`. Each route maps to a handler in `modules/tasks/routes.py`.

| Operation | Method and path | Handler | Source |
|---|---|---|---|
| List tasks | GET `/api/v1/tasks` | `list_tasks` | [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64) |
| Create task | POST `/api/v1/tasks` | `create_task` | [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119) |
| Get task | GET `/api/v1/tasks/{task_id}` | `get_task` | [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139) |
| Update task | PATCH `/api/v1/tasks/{task_id}` | `update_task` | [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155) |
| Delete task | DELETE `/api/v1/tasks/{task_id}` | `delete_task` | [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177) |

Sources: [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64), [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119), [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139), [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155), [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177)

The descriptor declares three messaging producer events: `task.created`, `task.updated`, and `task.deleted`. These events are declared only. No emit call for them was found, so the module does not currently publish them at runtime.

Sources: [modules/tasks/descriptor.py:25-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L25-L25)

The descriptor file declares the module's metadata (id, version, dependencies, routes, events, and tools) for core registration. It defines no functions and performs no I/O at import time beyond creating a module-level descriptor instance.

Sources: [modules/tasks/descriptor.py:1-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L1-L41)

The private `_admit` helper is a thin wrapper over `core.workspaces.admission.admit_scope`. It requires owner scope, labels the scope as `task workspace`, and treats admin viewers as read-only when a lock is taken. It does not commit, so the caller owns the transaction and the lock ordering.

Sources: [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114)

It first calls `_admit` with a lock, then selects the workspace's tasks linked to the goal with `FOR UPDATE`. If any linked task's `revision` has reached `MAX_REVISION`, it raises `TaskConflict` with the code `revision_exhausted`. Otherwise it clears each task's `goal_id` and increments its `revision`.

Sources: [modules/tasks/public.py:968-994](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L968-L994)

## Data and State

The `Task` persistence model maps to the `tasks` table. Its columns include `workspace_id`, `id` (a UUID with a `uuid7` default), `owner_id`, `title`, `description`, `status` (default `inbox`), `due_date`, `due_at`, `completed_at`, `goal_id`, `entity_ids` (default `[]`), `revision` (default 1), `deleted_at`, `created_at`, and `updated_at`. It declares association relations to `owner`, `goals`, and `workspaces`.

Sources: [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106) [modules/tasks/models.py:1-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L1-L106)

The frontend `Task` type in `apps/web/src/modules/tasks/types.ts` mirrors most of these fields, with `status` typed as `TaskStatus` and `entity_ids` as `string[]`. It omits `workspace_id` and `deleted_at`, and it declares no relations.

Sources: [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

Writes to tasks go through the module's public functions. `create_task` first takes an access fence through `_admit` with locking, then locks referenced goals through `_locked_goal_ids`. It calls `create_task_in_uow`, which adds the new row with `session.add(task)`. When the task has a goal, it calls `reconcile_task_milestone` on the goals public facade. It finishes with `commit_with_replay`, then reloads the row through `get_task`.

Sources: [modules/tasks/public.py:448-484](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L448-L484) [modules/tasks/public.py:416-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L416-L421) [modules/tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443)

`update_task` changes a row in place and increments `revision` (`task.revision += 1`), which gives callers a version counter for each change.

Sources: [modules/tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639) [modules/tasks/tools.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L94-L94)

Deletion is a soft delete. `delete_task` loads the live row with `session.scalar`, then sets `deleted_at` to `datetime.now(UTC)`. The row remains as a tombstone instead of being removed. Read paths such as `get_task` and `list_tasks` filter on `Task.deleted_at.is_(None)`, so tombstones do not appear in results.

Sources: [modules/tasks/public.py:788-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L788-L794) [modules/tasks/public.py:831-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L832) [modules/tasks/public.py:668-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L668-L684) [modules/tasks/tools.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L125-L125)

```mermaid
graph TD
    A[create_task: row inserted, revision 1] --> B[Live row: deleted_at NULL]
    B -->|update_task: revision += 1| B
    B -->|delete_task: deleted_at set| C[Tombstone row]
    C -->|get_task and list_tasks filter it out| D[Hidden from owner reads]
```

`list_tasks` reads through `session.scalars`. It scopes the query to the workspace, excludes tombstones, orders by `created_at` and `id` descending, and pages with a cursor. Each returned row is projected through `_current_entity_projection`. `export_page` and `validate_export_fences` also read `Task` rows, and `_task_goal_locator` reads only `goal_id` without locking, so goal locks can be taken before the task row.

Sources: [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106), [modules/tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639), [modules/tasks/public.py:831-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L831), [modules/tasks/public.py:736-773](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L736-L773), [modules/tasks/public.py:176-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L176-L183), [modules/tasks/public.py:245-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L245-L252), [modules/tasks/public.py:525-545](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L525-L545)

`ensure_demo_tasks` seeds fictional tasks for the trusted owner. For each seed, it checks for an existing row with the same stable workspace-scoped ID. If none exists, it adds a new `Task` with `revision=1` and flushes the session. Existing rows, live or tombstoned, keep their edits and revision. The function never commits, so the caller owns the outer transaction.

Sources: [modules/tasks/seed.py:106-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L106-L150) [modules/tasks/seed.py:123-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L123-L128) [modules/tasks/seed.py:132-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L132-L147)

Entity references in `entity_ids` are resolved before a write. `validate_entity_references_for_write` calls the knowledge entities public contract with `for_write=True`, which locks the canonical rows. A `LookupError` from that call is re-raised as a `ValueError`.

Sources: [modules/tasks/public.py:340-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L340-L365)

Input and output shapes are checked in `modules/tasks/schemas.py`. That module is pure validation with no I/O, and it enforces timezone-aware datetimes and mutually exclusive due fields before any state changes.

Sources: [modules/tasks/schemas.py:1-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L1-L176) [modules/tasks/schemas.py:34-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L34-L41)

## Error Handling

Input validation for tasks runs in the Pydantic schemas before any service code executes. `TaskCreate.title` must be between 1 and 500 characters, and `TaskCreate.description` is capped at 10000 characters.
Sources: [modules/tasks/schemas.py:18-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L18-L19)

Datetime fields must carry a timezone offset. `TaskCreate.due_at_must_be_aware` raises `ValueError` for a naive `due_at`. `TaskUpdate.instants_must_be_aware` applies the same check to `due_at` and `completed_at`, but it still allows an explicit null to clear either field. `TaskFilter.due_filters_must_be_aware` rejects naive filter bounds.
Sources: [modules/tasks/schemas.py:30-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L30-L31) [modules/tasks/schemas.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L63-L64) [modules/tasks/schemas.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L166-L167)

Due fields are mutually exclusive. `TaskCreate.due_fields_are_exclusive` and `TaskUpdate.due_fields_are_exclusive` raise when both `due_date` and `due_at` are supplied. `TaskUpdate` also raises when the payload contains only `expected_revision`, because there is nothing to change. Its `title` and `status` fields cannot be set to null.
Sources: [modules/tasks/schemas.py:37-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L37-L38) [modules/tasks/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L71) [modules/tasks/schemas.py:72-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L72-L75) [modules/tasks/schemas.py:76-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L76-L77)

Goal-link lists are bounded. Both `TaskCreate` and `TaskUpdate` reject `entity_ids` that contain duplicates or more than 100 entries.
Sources: [modules/tasks/schemas.py:39-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L39-L40) [modules/tasks/schemas.py:78-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L78-L81)

Export payloads are also bounded. `TaskExportPage` limits `items` and `fences` to 100 entries each, and `TaskExportFence.content_digest` must match the pattern `^[0-9a-f]{64}$`.
Sources: [modules/tasks/schemas.py:113-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L113-L113) [modules/tasks/schemas.py:125-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L125-L126)

Entity references are checked before a write. `validate_entity_references_for_write` raises when `entities.get_entity_refs` raises `LookupError`.
Sources: [modules/tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365)

Task creation is guarded in `create_task_in_uow`. It raises when the goal id does not match, when the idempotency key is missing or longer than 128 characters, or when the position falls outside 0 to 99. It also raises when a matching live task already exists.
Sources: [modules/tasks/public.py:412-413](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L413) [modules/tasks/public.py:415-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L415-L426)

Goal-link resolution is guarded by `_task_goal_locator`. It raises when the locator is missing and the lookup finds no matching task.
Sources: [modules/tasks/public.py:537-544](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L537-L544)

Updates use optimistic concurrency through `_require_update_revision`. It raises `TaskConflict` with `stale_revision` when the goal link changed after the unlocked read, or when `expected_revision` differs from the stored revision. It raises `TaskConflict` with `revision_exhausted` when the revision has reached `MAX_REVISION`. Each conflict carries the task's current revision.
Sources: [modules/tasks/public.py:548-566](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L548-L566)

`update_task` has its own guards. It raises when the task is missing, when both due fields are set, when `title` is null, and when `completed_at` is set while the next status is not `done`.
Sources: [modules/tasks/public.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L599-L600) [modules/tasks/public.py:613-614](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L613-L614) [modules/tasks/public.py:626-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L626-L629)

`get_task` raises when the task does not exist.
Sources: [modules/tasks/public.py:680-681](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L680-L681)

`list_tasks` raises when `ZoneInfo(filter.timezone)` fails with `ZoneInfoNotFoundError` or `ValueError`. The route layer raises when a `ValidationError` occurs while it builds `TaskFilter`.
Sources: [modules/tasks/public.py:746-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L746-L747) [modules/tasks/routes.py:99-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L99-L107)

`delete_task` is guarded in four places. It raises when the task is missing, when `goal_id` is absent and no live task matches, when `task.revision` differs from `expected_revision`, and when `task.revision` has reached `MAX_REVISION`.
Sources: [modules/tasks/public.py:795-802](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L795-L802) [modules/tasks/public.py:815-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L815-L816) [modules/tasks/public.py:817-822](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L817-L822) [modules/tasks/public.py:823-828](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L823-L828)

Bulk and goal-level operations apply their own limits. `accepted_task_results` raises when more than 100 task ids are passed. `linked_task_completion` and `validate_linked_tasks` raise on more than 100 ids or on duplicate ids. `validate_linked_tasks` also raises when the fetched rows do not match the requested ids, or when a soft-deleted row is not in `allow_deleted_ids`. `detach_goal_tasks` raises when any row has reached `MAX_REVISION`.
Sources: [modules/tasks/public.py:869-870](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L869-L870) [modules/tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917) [modules/tasks/public.py:942-945](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L942-L945) [modules/tasks/public.py:960-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L960-L965) [modules/tasks/public.py:990-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L990-L991)

Export paging is validated in `export_page`. It raises when the owner id does not match the actor, when `record_kind` is not `tasks`, when the limit falls outside 1 to 100, or when the owner does not exist.
Sources: [modules/tasks/public.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L154-L155) [modules/tasks/public.py:156-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L156-L157)

`validate_export_fences` raises when the owner id does not match the actor, when `record_kind` is not `tasks`, or when more than 100 fences are supplied. Its other checks do not raise. When the owner is missing, when the live row count differs from `expected_snapshot_count`, or when a row's `created_at` or `updated_at` no longer matches its fence, the function returns a result to the caller rather than raising.
Sources: [modules/tasks/public.py:224-225](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L224-L225) [modules/tasks/public.py:226-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L226-L229) [modules/tasks/public.py:240-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L240-L243) [modules/tasks/public.py:253-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L253-L256)

Seed admission checks run before any demo rows are read or created. `_admit_seed` raises `TypeError` when the scope is not a `WorkspaceContext` or `InternalJobScope`. It raises `ForbiddenError` when a workspace scope does not have the owner role. It raises `TypeError` when the multi-workspace flag is not a boolean.
Sources: [modules/tasks/seed.py:21-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L21-L22) [modules/tasks/seed.py:23-24](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L23-L24) [modules/tasks/seed.py:25-26](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L25-L26)

The REST routes translate service exceptions. `TaskMissing` and `TaskConflict` are re-raised through `_call` after being matched, and `ValueError` is handled the same way.
