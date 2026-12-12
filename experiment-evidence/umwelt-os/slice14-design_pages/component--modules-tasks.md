# Tasks Backend Module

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

The tasks backend module provides owner-scoped task create, read, update, and soft delete. It also covers paginated export, agent tooling over tasks, demo seeding, module registration, and ownership of the task table during account erasure.

Sources: [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208); [modules/tasks/public.py:211-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L211-L262)

In the repository, the module lives at `modules/tasks`. It is one of the backend feature modules, alongside `modules/goals`, and it sits next to the core platform layer in `core/auth`. Its main facade is `modules/tasks/public.py`, and the web UI for tasks is in the per-feature modules under `apps/web/modules/*`.

Sources: [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208); [modules/tasks/public.py:211-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L211-L262)

## Responsibilities

- Provides owner-scoped task create, read, update, and soft delete, with export paging through `export_page` and `validate_export_fences`.
  Sources: [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208); [modules/tasks/public.py:211-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L211-L262)

- Creates tasks through `create_task_in_uow`, which runs without committing the caller's transaction so goal acceptance can use it under the goal fence.
  Sources: [modules/tasks/public.py:390-445](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L390-L445)

- Applies revision-fenced updates through `update_task` and soft deletes through `delete_task`. Deletion sets `deleted_at` and keeps status and completion history.
  Sources: [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665); [modules/tasks/public.py:776-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L776-L853)

- Exposes protected REST routes under `/api/v1/tasks` (`list_tasks`, `create_task`, `get_task`, `update_task`, `delete_task`) that delegate to the tasks service.
  Sources: [modules/tasks/routes.py:63-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L115); [modules/tasks/routes.py:118-135](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L135); [modules/tasks/routes.py:154-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L173); [modules/tasks/routes.py:176-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L195)

- Translates domain exceptions into HTTP errors in `_call`.
  Sources: [modules/tasks/routes.py:39-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L39-L60)

- Registers task agent tools on the `ToolRegistry` through `register_task_tools`: one read-only list tool and approval-gated create, update, complete, and delete tools.
  Sources: [modules/tasks/tools.py:1-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L1-L234); [modules/tasks/tools.py:42-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L42-L51); [modules/tasks/tools.py:74-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L74-L132)

- Validates input and state before writes, including mutually exclusive due fields, unique `entity_ids` limits, and non-clearable `title` and `status`.
  Sources: [modules/tasks/schemas.py:34-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L34-L41); [modules/tasks/schemas.py:67-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L67-L82)

- Supports goal milestone links by checking that linked tasks are live, or are tombstones retained for that goal, in the admitted workspace.
  Sources: [modules/tasks/public.py:931-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L931-L965)

- Provides demo seeding, module registration, and ownership of account-erasure tables for the tasks module.
  Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125); [modules/tasks/seed.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L34-L34)

## Key Files and Symbols

`modules/tasks/public.py` is the main facade for the tasks module. It holds the export and write paths. Its export code covers owner-scoped paginated pages with fence validation, and its write code covers task create and update with goal reconciliation. It also provides read and filtered queries, soft delete with revision fencing, and goal task detach. A `TaskService` wrapper sits on top of these paths, and `list_due_within` serves the automations sweep. The module re-exports `register_task_tools` lazily.

Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125) [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208) [modules/tasks/public.py:211-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L211-L262) [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114) [modules/tasks/public.py:132-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L132-L139)

| File | Key symbols | Role |
|---|---|---|
| `modules/tasks/public.py` | `export_page`, `validate_export_fences`, `_admit`, `_task_export_scope` | Owner-scoped export pages and fence checks before data is returned |
| `modules/tasks/public.py` | `_encode_task_export_cursor`, `_decode_task_export_cursor`, `_to_task_read` | Export cursor encoding and decoding, and conversion of rows to the `TaskRead` shape |
| `modules/tasks/public.py` | `create_task_in_uow` | Task creation within a unit of work, including goal reconciliation |
| `modules/tasks/public.py` | `TaskService`, `list_due_within` | Service wrapper for callers, and the due-task helper used by the automations sweep |
| `modules/tasks/seed.py` | `ensure_demo_tasks`, `_admit_seed`, `_ws_id` | Demo task seeding into the owner's workspace |
| `modules/tasks/erasure.py` | Table tuple for the module | Declares the tasks module's tables for account-deletion ownership |
| `modules/tasks/__init__.py` | None | Package marker with no exported symbols |

Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125) [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208) [modules/tasks/public.py:211-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L211-L262) [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114) [modules/tasks/public.py:132-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L132-L139) [modules/tasks/seed.py:1-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L1-L150) [modules/tasks/seed.py:17-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L17-L31) [modules/tasks/seed.py:34-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L34-L36) [modules/tasks/seed.py:106-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L106-L150) [modules/tasks/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L1-L14) [modules/tasks/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/__init__.py#L1-L1)

`_current_entity_projection` is a private helper in `modules/tasks/public.py` that filters a task's `entity_ids` before they are returned. For each linked entity, it calls `entities.get_entity_refs` from the knowledge module, using the caller's scope and the multi-workspace flag. Entity IDs that raise `LookupError` are dropped. The remaining canonical IDs are de-duplicated in order and written back to the result.

Sources: [modules/tasks/public.py:284-310](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L284-L310)

`modules/tasks/seed.py` adds fictional demo tasks to the owner's workspace and skips rows that already exist. `ensure_demo_tasks` is the entry point. `_admit_seed` validates the workspace scope, and `_ws_id` derives stable per-workspace IDs. New rows are flushed but not committed, so the caller controls the transaction.

Sources: [modules/tasks/seed.py:1-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L1-L150) [modules/tasks/seed.py:17-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L17-L31) [modules/tasks/seed.py:34-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L34-L36) [modules/tasks/seed.py:106-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L106-L150)

`modules/tasks/erasure.py` is the account-deletion hook for this module. It registers the module's ORM models and exposes their table tuple to the erasure owner, so the module's tables are handled during account erasure.

Sources: [modules/tasks/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L1-L14)

## Interfaces and Dependencies

The tasks module exposes five REST routes under `/api/v1/tasks`. Each route is bound to a handler function in `modules/tasks/routes.py`.

| Method | Path | Handler |
|---|---|---|
| POST | `/api/v1/tasks` | `create_task` |
| GET | `/api/v1/tasks` | `list_tasks` |
| GET | `/api/v1/tasks/{task_id}` | `get_task` |
| PATCH | `/api/v1/tasks/{task_id}` | `update_task` |
| DELETE | `/api/v1/tasks/{task_id}` | `delete_task` |

Sources: [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119), [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64), [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139), [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155), [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177)

The module declares three messaging producer topics in its descriptor: `task.created`, `task.updated`, and `task.deleted`. These are declared only. No emit call for them was found, so the module does not currently publish these events at runtime.

Sources: [modules/tasks/descriptor.py:25-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L25-L25)

The descriptor file registers the module's metadata (id, version, dependencies, routes, events, and tools) with core registration. It defines no functions and performs no I/O at import time beyond creating a module-level descriptor instance.

Sources: [modules/tasks/descriptor.py:1-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L1-L41)

Internally, the module's public service functions depend on the core workspace admission layer. The private `_admit` helper is a thin wrapper over `core.workspaces.admission.admit_scope`. It applies the `task workspace` scope label, allows all scope types, and makes admin viewers read-only when locking. It does not commit, so the caller owns the transaction and lock ordering.

Sources: [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114)

`detach_goal_tasks` is an example of a caller of this dependency. It admits the scope with a lock, then selects the workspace's tasks linked to a goal with `FOR UPDATE`. It clears each task's `goal_id` and increments its `revision`. It raises `TaskConflict` with `revision_exhausted` if any linked task has reached `MAX_REVISION`.

Sources: [modules/tasks/public.py:968-994](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L968-L994)

## Data and State

The `tasks` table is the single persistent store for this module. The SQLAlchemy model `Task` maps every column, including the workspace key, owner, status, due fields, goal link, `entity_ids`, `revision`, and the `deleted_at` tombstone. Ownership is an association to the owner, the goal, and the workspace.

Sources: [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106)

| Field group | Columns | Notes |
|---|---|---|
| Identity and scope | `workspace_id`, `id`, `owner_id` | `id` defaults to `uuid7`. Every read and write is fenced by `workspace_id`. |
| Content | `title`, `description`, `status` | `status` defaults to `inbox`. |
| Scheduling | `due_date`, `due_at`, `completed_at` | Due fields are validated as mutually exclusive and timezone-aware in the schemas. |
| Links | `goal_id`, `entity_ids` | `goal_id` is optional. `entity_ids` defaults to an empty list. |
| Lifecycle | `revision`, `deleted_at`, `created_at`, `updated_at` | `revision` starts at 1. `deleted_at` marks a soft-deleted row. |

Sources: [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106)

The schema layer is pure validation with no I/O. `TaskCreate`, `TaskUpdate`, and `TaskFilter` enforce timezone-aware instants, exclusive due fields, and entity ID limits before any row is touched.

Sources: [modules/tasks/schemas.py:1-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L1-L176)

Creation runs through `create_task`, which admits the scope with a lock, locks the referenced goal IDs, and then calls `create_task_in_uow`. That function reads the goal context and adds the new `Task` with `session.add(task)`. If goals were locked, `reconcile_task_milestone` in the goals module is called in the same unit of work. `commit_with_replay` then commits the work atomically and the function returns a fresh read via `get_task`.

Sources: [modules/tasks/public.py:448-484](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L448-L484), [modules/tasks/public.py:416-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L416-L443)

Updates modify the row in place and increment `revision` on each change. This gives callers an optimistic-concurrency marker without a separate version table.

Sources: [modules/tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639)

Deletion is a soft delete. `delete_task` loads the live row, then sets `deleted_at` to `datetime.now(UTC)`. The row remains in the table as a tombstone, and no physical delete occurs.

```mermaid
graph TD
    A[Live task: deleted_at NULL] -->|update_task: revision += 1| A
    A -->|delete_task: deleted_at = now UTC| B[Tombstone: deleted_at set]
    B -->|get_task, list_tasks, _task_goal_locator filter it out| C[Hidden from reads]
```

Sources: [modules/tasks/public.py:788-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L788-L794), [modules/tasks/public.py:831-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L832), [modules/tasks/public.py:831-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L831)

Every read path excludes tombstones by filtering on `deleted_at IS NULL` together with the workspace. `get_task` and `list_tasks` apply this filter. `list_tasks` also pages by `created_at` and `id` using a cursor, with a limit of `filter.limit + 1` to detect a next page. `_task_goal_locator` reads the goal link without a row lock, so goal locks can be taken before the task row.

Sources: [modules/tasks/public.py:736-773](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L736-L773), [modules/tasks/public.py:668-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L668-L684), [modules/tasks/public.py:525-545](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L525-L545)

Export and fencing reads are also owner-scoped. `export_page` reads a page of tasks, and `validate_export_fences` reads the task rows to check the snapshot fence.

Sources: [modules/tasks/public.py:176-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L176-L183), [modules/tasks/public.py:245-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L245-L252)

Demo seeding is idempotent per workspace. `ensure_demo_tasks` derives stable IDs from the workspace scope and checks each seed with a read. Missing seeds are added with `session.add` and then flushed. Existing rows, live or tombstoned, keep their edits and revision. The function never commits, so the caller owns the outer transaction.

Sources: [modules/tasks/seed.py:106-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L106-L150), [modules/tasks/seed.py:123-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L123-L147)

The agent tool wrappers in `ToolRegistry` map onto these same public functions. `_list` reads through `list_tasks`, `_create` writes through `create_task`, `_update` writes through `update_task`, and `_delete` writes through `delete_task`, so tools share the same state rules as the REST routes.

Sources: [modules/tasks/tools.py:45-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L45-L45), [modules/tasks/tools.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L82-L82), [modules/tasks/tools.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L94-L94), [modules/tasks/tools.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L125-L125)

## Error Handling

Pydantic validators in `modules/tasks/schemas.py` reject malformed task payloads before any storage work starts. `TaskCreate` requires `title` to be 1 to 500 characters and caps `description` at 10000 characters. `TaskCreate.due_at_must_be_aware`, `TaskUpdate.instants_must_be_aware` and `TaskFilter.due_filters_must_be_aware` raise `ValueError` for datetimes without a timezone offset. `TaskCreate` and `TaskUpdate` reject `entity_ids` lists that contain duplicates or exceed 100 items. `TaskUpdate` also rejects a null `title` or `status`, and rejects an update that sets no field other than `expected_revision`. `TaskFilter.cursor` is limited to 512 characters.

Sources: [modules/tasks/schemas.py:18-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L18-L19), [modules/tasks/schemas.py:26-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L26-L32), [modules/tasks/schemas.py:37-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L37-L40), [modules/tasks/schemas.py:59-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L59-L81), [modules/tasks/schemas.py:160-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L160-L168)

`update_task` in `modules/tasks/public.py` adds state checks on top of the schema rules. It rejects a null `title`, rejects `completed_at` when the resulting status is not `done`, and rejects a request that sets both `due_date` and `due_at`. It also raises when the task does not exist.

Sources: [modules/tasks/public.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L599-L600) [modules/tasks/public.py:613-614](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L613-L614) [modules/tasks/public.py:626-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L626-L629)

Revision and link checks protect against stale or exhausted writes. `_require_update_revision` raises `TaskConflict` with `stale_revision` when the task's goal link changed since the unlocked read, or when the stored revision differs from `expected_revision`. It raises `TaskConflict` with `revision_exhausted` when the revision has reached `MAX_REVISION`. `delete_task` applies the same revision and `MAX_REVISION` checks. It also raises when the task is missing, or when no live task matches the requested goal scope. The `_call` helper in `modules/tasks/routes.py` re-raises `TaskMissing`, `TaskConflict` and `ValueError` so that these failures reach the caller, and it re-raises `ValidationError` when a `TaskFilter` cannot be built.

Sources: [modules/tasks/public.py:537-566](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L537-L566) [modules/tasks/public.py:795-828](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L795-L828) [modules/tasks/routes.py:43-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L60) [modules/tasks/routes.py:99-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L99-L107)

Creation and linking guards reject invalid keys, positions and references. `create_task_in_uow` raises when the goal does not match, when the idempotency key is empty or longer than 128 characters, when `position` is outside 0 to 99, or when a matching task already exists. `validate_entity_references_for_write` raises when `entities.get_entity_refs` raises `LookupError`. `validate_linked_tasks` raises when there are more than 100 task IDs or duplicate IDs, when a referenced task is missing or soft-deleted without being allowed, or when `allow_deleted_ids` is not a subset of `task_ids`. `accepted_task_results` and `linked_task_completion` reject lists longer than 100, and `linked_task_completion` also rejects duplicate IDs. `detach_goal_tasks` raises when any affected row has reached `MAX_REVISION`.

Sources: [modules/tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365) [modules/tasks/public.py:412-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L426) [modules/tasks/public.py:869-870](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L869-L870) [modules/tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917) [modules/tasks/public.py:942-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L942-L965) [modules/tasks/public.py:990-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L990-L991)

Export and read guards limit paging and detect changed records. `export_page` raises when the owner does not match the actor, when `record_kind` is not `tasks`, when `limit` is outside 1 to 100, or when the owner does not exist. `validate_export_fences` raises for an owner or kind mismatch, or for more than 100 fences. It returns an error result, rather than raising, when the owner is unavailable, when the snapshot count differs from the expected count, or when a record's `created_at` or `updated_at` no longer matches its fence. `TaskExportPage` and `TaskExportFence` bound their fields, including a 64-character lowercase hex `content_digest`. `list_tasks` raises when the requested timezone cannot be resolved. `get_task` raises when the task is missing.

Sources: [modules/tasks/public.py:154-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L154-L157) [modules/tasks/public.py:224-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L224-L256) [modules/tasks/public.py:680-681](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L680-L681) [modules/tasks/public.py:746-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L746-L747) [modules/tasks/schemas.py:113-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L113-L141)

The seed admission guard in `_admit_seed` protects demo seeding.
