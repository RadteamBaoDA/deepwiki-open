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

The Tasks Module owns the tasks domain of the backend. It persists owner-scoped tasks, exposes them through protected REST routes under `/api/v1/tasks`, and validates task payloads with Pydantic DTOs in `modules/tasks/schemas.py` before any service code runs. Other components reach tasks through the module's cross-module surface.

Sources: [modules/tasks/routes.py:1-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L1-L195)

Route handlers translate domain exceptions into HTTP errors through `_call`.

Sources: [modules/tasks/routes.py:39-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L39-L60)

## Responsibilities

- Exposes protected REST routes under `/api/v1/tasks` for listing, creating, reading, updating, and soft-deleting owner tasks, and translates domain exceptions into HTTP errors through `_call`.
  Sources: [modules/tasks/routes.py:1-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L1-L195); [modules/tasks/routes.py:39-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L39-L60)

- Applies revision-fenced updates and soft deletes in `update_task` and `delete_task`, keeping status and completion history while hiding deleted tasks from live views.
  Sources: [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665); [modules/tasks/public.py:776-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L776-L853)

- Registers the task agent tools on the `ToolRegistry` through `register_task_tools`: one read-only list tool and approval-gated write tools for create, update, complete, and delete.
  Sources: [modules/tasks/tools.py:1-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L1-L234)

- Validates task input and filters with Pydantic schemas, including mutually exclusive due fields, the 100-entry limit on `entity_ids`, and timezone-aware instant bounds.
  Sources: [modules/tasks/schemas.py:34-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L34-L41); [modules/tasks/schemas.py:67-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L67-L82); [modules/tasks/schemas.py:162-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L162-L168)

- Provides the cross-module surface used by the goals domain, including `create_task_in_uow`, `linked_task_completion`, `validate_linked_tasks`, and `accepted_task_results`.
  Sources: [modules/tasks/public.py:390-445](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L390-L445); [modules/tasks/public.py:856-899](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L856-L899); [modules/tasks/public.py:902-928](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L902-L928); [modules/tasks/public.py:931-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L931-L965)

- Produces bounded owner task export pages and validates their fences before publication.
  Sources: [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208); [modules/tasks/public.py:211-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L211-L262)

- Seeds demo task data through the seed helpers, including `_ws_id`, which derives workspace-scoped identifiers.
  Sources: [modules/tasks/seed.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L34-L34)

## Key Files and Symbols

`modules/tasks/public.py` is the main facade for the tasks module. It covers owner-scoped export pages with fence validation, along with task create and update (including goal reconciliation), validated entity and goal references, read and filtered paginated queries, soft delete with revision fencing, and goal task detach. Key symbols include `export_page`, `validate_export_fences`, `_admit`, `_task_export_scope`, `_encode_task_export_cursor`, `_decode_task_export_cursor`, `_to_task_read`, and `create_task_in_uow`. It also provides the `TaskService` wrapper, a lazy re-export of `register_task_tools`, and the `list_due_within` helper used by the automations sweep.

Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125); [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208); [modules/tasks/public.py:211-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L211-L262); [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114); [modules/tasks/public.py:132-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L132-L139)

`_current_entity_projection` (lines 284-310) filters a `TaskRead` result so that `entity_ids` keeps only links that still resolve. It calls `get_entity_refs` from the knowledge entities public API with the caller's `scope` and `multi_workspace_enabled`, skips any ID that raises `LookupError`, and removes duplicates while preserving order.

Sources: [modules/tasks/public.py:284-310](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L284-L310)

`modules/tasks/seed.py` seeds fictional demo tasks into the owner's workspace and skips rows that already exist. The main symbols are `ensure_demo_tasks`, `_admit_seed`, and `_ws_id`. The module validates the workspace scope, derives stable per-workspace IDs, and flushes new rows without committing the caller's transaction.

Sources: [modules/tasks/seed.py:1-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L1-L150); [modules/tasks/seed.py:106-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L106-L150); [modules/tasks/seed.py:17-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L17-L31); [modules/tasks/seed.py:34-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L34-L36)

`modules/tasks/erasure.py` declares which database tables belong to the tasks module for account-deletion ownership. It registers the module's ORM models and exposes the table tuple to the erasure owner. It defines no functions of its own.

Sources: [modules/tasks/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L1-L14)

`modules/tasks/__init__.py` is the package initializer.

Sources: [modules/tasks/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/__init__.py#L1-L1)

## Interfaces and Dependencies

The tasks module exposes five REST endpoints under `/api/v1/tasks`. Each route handler lives in `modules/tasks/routes.py`.

| Kind | Name | Method and path | Handler |
|---|---|---|---|
| HTTP provides | create task | POST `/api/v1/tasks` | `create_task` |
| HTTP provides | list tasks | GET `/api/v1/tasks` | `list_tasks` |
| HTTP provides | get task | GET `/api/v1/tasks/{task_id}` | `get_task` |
| HTTP provides | update task | PATCH `/api/v1/tasks/{task_id}` | `update_task` |
| HTTP provides | delete task | DELETE `/api/v1/tasks/{task_id}` | `delete_task` |

Sources: [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119) [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64) [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139) [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155) [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177)

The module declares three messaging producer events in its descriptor: `task.created`, `task.updated`, and `task.deleted`. These are declared only. No emit call for any of them was found, so the module does not currently publish them at runtime.

Sources: [modules/tasks/descriptor.py:25-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L25-L25)

The descriptor holds the module's metadata (id, version, dependencies, routes, events, and tools) for core registration. It performs no I/O at import time beyond creating a module-level descriptor instance.

Sources: [modules/tasks/descriptor.py:1-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L1-L41)

The cross-module surface is in `modules/tasks/public.py`. `detach_goal_tasks` is a public call that detaches only the current workspace's tasks linked to a goal, and it advances each task's revision. Other components use it. It takes a `Scope` and a `multi_workspace_enabled` flag.

Sources: [modules/tasks/public.py:968-994](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L968-L994)

The private `_admit` helper is a thin wrapper over `core.workspaces.admission.admit_scope`. It applies the task workspace scope label, allows all scope types, and makes admin viewers read-only on lock. It does not commit, so the caller owns the transaction and lock ordering.

Sources: [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114)

```mermaid
graph TD
    A[Core registration] --> B[modules/tasks/descriptor.py]
    C[Tasks REST routes] --> D[modules/tasks/public.py]
    E[Other components] --> D
    D --> F[core.workspaces.admission.admit_scope]
```

Sources: [modules/tasks/descriptor.py:1-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L1-L41) [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114)

## Data and State

The tasks module persists every task in a single `tasks` table, mapped by the SQLAlchemy model `Task`. Each row carries a `workspace_id` and `owner_id`, so every read and write is fenced to the caller's workspace. The primary key `id` is a UUID with a `uuid7` default. Status defaults to `inbox`, `entity_ids` defaults to an empty list, and `revision` starts at 1. The model also has a `deleted_at` column that acts as a deletion tombstone.

Sources: [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106)

The web client mirrors this shape in a `Task` TypeScript type. That type has the same core fields, including `status`, `goal_id`, `entity_ids`, and `revision`, but it omits `workspace_id` and `deleted_at`. The backend model is the authoritative store.

Sources: [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

Task creation runs inside a locked, fenced transaction. `create_task` admits the caller with a lock, locks the linked goal IDs, and then calls `create_task_in_uow`. That helper checks the goal link and adds the new `Task` with `session.add(task)`. If the task is linked to a goal, `goal_public.reconcile_task_milestone` runs in the same unit of work. `commit_with_replay` then commits the whole change, and the function returns a fresh read through `get_task`.

Sources: [modules/tasks/public.py:448-484](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L448-L484), [modules/tasks/public.py:416-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L416-L421), [modules/tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443)

Updates use optimistic revision counting. `update_task` increments `task.revision += 1` on each change. This gives callers a version number they can compare against.

Sources: [modules/tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639)

Deletion is a soft delete. `delete_task` loads the live row, assigns `deleted_at` to `datetime.now(UTC)`, and keeps the row in the table. Every read path filters on `deleted_at IS NULL`, including `list_tasks`, `get_task`, and the goal locator. The table below summarizes how each function touches task data.

Sources: [modules/tasks/public.py:788-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L788-L794), [modules/tasks/public.py:831-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L832), [modules/tasks/public.py:831-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L831), [modules/tasks/public.py:736-773](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L736-L773)

| Function | Operation on `Task` | How it is accessed |
|---|---|---|
| `create_task_in_uow` | Read, then create | `session.scalar`, then `session.add(task)` |
| `update_task` | Update | Increments `revision` |
| `delete_task` | Read, then update | `session.scalar`, then sets `deleted_at` |
| `list_tasks` | Read | `session.scalars` with a keyset cursor |
| `export_page` | Read | `session.scalars` |
| `validate_export_fences` | Read | `session.scalar` |
| `_task_goal_locator` | Read | `session.scalar` on `goal_id`, with a fallback existence check |
| `ensure_demo_tasks` | Read, then create | `session.scalar` to check, then `session.add` |

Sources: [modules/tasks/public.py:416-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L416-L443), [modules/tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639), [modules/tasks/public.py:788-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L788-L832), [modules/tasks/public.py:736-773](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L736-L773), [modules/tasks/public.py:176-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L176-L183), [modules/tasks/public.py:245-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L245-L252), [modules/tasks/public.py:525-545](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L525-L545), [modules/tasks/seed.py:106-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L106-L150)

Demo seeding is idempotent and workspace-scoped. `ensure_demo_tasks` computes a stable ID for each seed, checks whether a row with that ID already exists in the same workspace, and inserts only the missing ones. Existing rows, including tombstoned ones, are left untouched. The function calls `session.flush()` but never commits, so the caller owns the outer transaction.

Sources: [modules/tasks/seed.py:123-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L123-L128), [modules/tasks/seed.py:132-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L132-L147)

Entity references in `entity_ids` are not stored as task-owned data. Before a write, `validate_entity_references_for_write` asks the knowledge module to resolve and lock those references with `for_write=True`. A missing or unwriteable reference raises a `ValueError`, so the task row never stores a dangling entity link.

Sources: [modules/tasks/public.py:340-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L340-L365)

## Error Handling

Task payloads are checked by Pydantic DTOs in `modules/tasks/schemas.py` before any service code runs. `TaskCreate.title` must be between 1 and 500 characters, and `TaskCreate.description` is capped at 10000 characters.

Sources: [modules/tasks/schemas.py:18-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L18-L19)

Datetime fields must carry a timezone offset. `TaskCreate.due_at_must_be_aware` and `TaskUpdate.instants_must_be_aware` raise `ValueError` for naive values. `TaskUpdate.instants_must_be_aware` also allows explicit null to clear `due_at` or `completed_at`. `TaskFilter.due_filters_must_be_aware` applies the same check to filter values.

Sources: [modules/tasks/schemas.py:30-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L30-L31) [modules/tasks/schemas.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L63-L64) [modules/tasks/schemas.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L166-L167)

Conflicting or malformed fields are rejected at the schema level. `TaskCreate.due_fields_are_exclusive` rejects a payload that sets both `due_date` and `due_at`, or that has duplicate or more than 100 `entity_ids`. `TaskUpdate` applies the same due-field and `entity_ids` rules, and also rejects an explicit null `title` or `status`. An update whose only field is `expected_revision` is rejected too.

Sources: [modules/tasks/schemas.py:37-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L37-L40) [modules/tasks/schemas.py:70-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L81)

Export page inputs are bounded. `TaskExportFence.content_digest` must match a 64-character lowercase hex pattern. `TaskExportPage` requires `owner_id` of at least 1, limits `items` and `fences` to 100 entries each, and accepts `max_payload_bytes` only in the range 1 to 16777216.

Sources: [modules/tasks/schemas.py:113-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L113-L113) [modules/tasks/schemas.py:121-121](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L121-L121) [modules/tasks/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L125-L128)

Service-level guards in `modules/tasks/public.py` check state that a schema cannot see. `create_task_in_uow` rejects a payload whose `goal_id` does not match, an invalid idempotency key, or a position outside 0 to 99, and it also rejects a duplicate task. `update_task` raises when the task is missing, when `title` is null, when `completed_at` is set on a task whose next status is not `done`, or when both due fields are set. `get_task` raises when the task is missing. `list_tasks` raises when the timezone in `filter.timezone` cannot be resolved by `ZoneInfo`.

Sources: [modules/tasks/public.py:412-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L426) [modules/tasks/public.py:599-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L599-L629) [modules/tasks/public.py:680-681](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L680-L681) [modules/tasks/public.py:746-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L746-L747)

Revision checks protect concurrent edits. `_require_update_revision` raises `TaskConflict` with `stale_revision` when the goal link has moved or the revision differs from `expected_revision`. It raises `TaskConflict` with `revision_exhausted` when the revision has reached `MAX_REVISION`. `delete_task` applies the same revision limit and also raises when the task is missing or when a goal-less delete has no live task.

Sources: [modules/tasks/public.py:548-566](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L548-L566) [modules/tasks/public.py:795-828](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L795-L828)

Goal links and linked-task batches have their own guards. `validate_entity_references_for_write` raises when `entities.get_entity_refs` raises `LookupError`. `validate_linked_tasks` raises when there are more than 100 IDs, when IDs are duplicated, when a requested ID is missing, or when a soft-deleted row is not in `allow_deleted_ids`. `linked_task_completion` and `accepted_task_results` apply the same size and duplicate limits. `detach_goal_tasks` raises when any row has reached `MAX_REVISION`.

Sources: [modules/tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365) [modules/tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917) [modules/tasks/public.py:869-870](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L869-L870) [modules/tasks/public.py:942-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L942-L965) [modules/tasks/public.py:990-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L990-L991)

Export validation raises for malformed requests and returns early for stale state. `export_page` and `validate_export_fences` raise when the owner or record kind is wrong or when the page size is out of range. They also raise when the owner does not exist. `owner_unavailable` returns early when the owner is missing. `validate_export_fences` returns early when the snapshot count changed, and `record_changed` returns early when a fenced row's timestamps no longer match.

Sources: [modules/tasks/public.py:154-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L154-L157) [modules/tasks/public.py:224-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L224-L229) [modules/tasks/public.py:240-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L240-L243) [modules/tasks/public.py:253-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L253-L256)

Demo seeding is restricted to an explicit owner scope. `_admit_seed` raises `TypeError` when no explicit scope is given, and `ForbiddenError` when a workspace context is not the owner role. It also raises `TypeError` when the multi-workspace feature flag is not a boolean.

Sources: [modules/tasks/seed.py:17-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L17-L31)

Routes translate domain exceptions. In `modules/tasks/routes.py`, the `_call` helper branches on the exception type. `TaskMissing`, `TaskConflict`, and `ValueError` each have their own branch and are re-raised for the caller to handle. `list_tasks` wraps `ValidationError` raised while building `TaskFilter`.

Sources: [modules/tasks/routes.py:43-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L60) [modules/tasks/routes.py:99-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L99-L107)
