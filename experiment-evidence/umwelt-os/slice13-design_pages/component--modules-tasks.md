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

This component is the backend tasks feature. It provides owner-scoped task persistence, validation, and read, write, and export services. It also exposes REST routes, registers agent tools, seeds demo tasks, and provides module registration metadata. The main facade is `modules/tasks/public.py`, which exposes the module-level functions `list_tasks`, `create_task`, `get_task`, `update_task`, and `delete_task` through `TaskService`.
Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125)

The tasks module sits in the repository's modular layered architecture. It is one feature module among several, each owning its services, REST routes, agent tools, and registration metadata. It works with the goals module: it locks linked goals before task rows, reconciles milestone progress, and creates accepted-plan tasks through `create_task_in_uow`. On the client side, the matching web tasks module consumes its REST routes through a client API layer. The persisted `Task` model is defined in `modules/tasks/models.py`.
Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125) [modules/tasks/models.py:1-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L1-L106)

## Responsibilities

- Owns owner-scoped task persistence, validation, and read, write, and export services through `TaskService` and the module-level functions in `modules/tasks/public.py` (`list_tasks`, `create_task`, `get_task`, `update_task`, `delete_task`).
- Exposes protected REST routes under `/api/v1/tasks` for list, create, get, update, and delete. Each route delegates to the public service, and `_call` maps domain exceptions to HTTP statuses.
- Registers task agent tools through `register_task_tools`: one read-only list tool and approval-gated create, update, complete, and delete writes.
- Applies revision-fenced updates and soft deletes. Deletes set `deleted_at` and keep status and completion history.
- Validates task input, including mutually exclusive due fields, the 100-entry limit on `entity_ids`, the required timezone offset on instant filters, and the rule that a patch must contain a mutation.
- Produces bounded owner export pages and export fences (`export_page`, `validate_export_fences`) so exported records can be rechecked before publication.
- Coordinates with the goals module: it locks linked goals before task rows, reconciles milestone progress, validates milestone links, and creates accepted-plan tasks through `create_task_in_uow`.
- Seeds demo tasks through `ensure_demo_tasks` and provides module registration metadata.

Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125); [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208); [modules/tasks/public.py:211-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L211-L262); [modules/tasks/routes.py:1-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L1-L195); [modules/tasks/routes.py:39-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L39-L60); [modules/tasks/tools.py:1-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L1-L234)

## Key Files and Symbols

`modules/tasks/public.py` is the main facade for the tasks module. It covers export and write paths, and it includes the `export_page` and `validate_export_fences` functions for owner-scoped export pages. It also includes a lazy re-export of `register_task_tools`. The `_admit`, `_task_export_scope`, `_encode_task_export_cursor`, and `_decode_task_export_cursor` helpers support those paths, and `_to_task_read` maps stored tasks to read models.
Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125)

Create and update logic lives in the same facade. Read and filtered paginated queries, soft delete with revision fencing, linked and accepted task lookups, and goal task detach are also here. The `TaskService` wrapper exposes these operations to callers. The `list_due_within` helper serves the automations sweep.
Sources: [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208); [modules/tasks/public.py:211-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L211-L262)

`_current_entity_projection` filters a task's `entity_ids` so that only links that still resolve through the knowledge entities read API remain. Lookups that raise `LookupError` are dropped, and the remaining IDs are de-duplicated in order.
Sources: [modules/tasks/public.py:284-310](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L284-L310)

`modules/tasks/seed.py` seeds fictional demo tasks into an owner's workspace and skips rows that already exist. `ensure_demo_tasks` is the entry point. `_admit_seed` validates the workspace scope before any write, and `_ws_id` derives stable per-workspace IDs. New rows are flushed but not committed, so the caller's transaction stays in control.
Sources: [modules/tasks/seed.py:1-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L1-L150); [modules/tasks/seed.py:106-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L106-L150)

Seed scope checks and ID derivation are defined in the early part of the same file.
Sources: [modules/tasks/seed.py:17-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L17-L31); [modules/tasks/seed.py:34-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L34-L36)

`modules/tasks/erasure.py` declares which database tables belong to the tasks module for account-deletion ownership. It registers the module's ORM models and exposes the table tuple to the erasure owner.
Sources: [modules/tasks/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L1-L14)

`modules/tasks/__init__.py` is the package marker for the module and contains no symbols of its own.
Sources: [modules/tasks/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/__init__.py#L1-L1)

## Interfaces and Dependencies

The tasks module exposes five REST routes under `/api/v1/tasks`. Each route is registered with its handler function in `modules/tasks/routes.py`.

| Method | Path | Handler |
|---|---|---|
| POST | /api/v1/tasks | `create_task` |
| GET | /api/v1/tasks | `list_tasks` |
| GET | /api/v1/tasks/{task_id} | `get_task` |
| PATCH | /api/v1/tasks/{task_id} | `update_task` |
| DELETE | /api/v1/tasks/{task_id} | `delete_task` |

Sources: [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119) [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64) [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139) [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155) [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177)

The module declares three producer topics in its descriptor: `task.created`, `task.updated`, and `task.deleted`. These are declared only. No emit call for any of them was found, so the module publishes no task events at runtime.

Sources: [modules/tasks/descriptor.py:25-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L25-L25) [modules/tasks/descriptor.py:1-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L1-L41)

Other modules call the tasks module through `detach_goal_tasks` in `modules/tasks/public.py`. It takes a `session`, a `goal_id`, a `scope`, and a `multi_workspace_enabled` flag. It detaches only the tasks in the caller's workspace that are linked to the goal. For each such task, it clears `goal_id` and increments `revision`. The function does not commit, so the caller owns the transaction.

Sources: [modules/tasks/public.py:968-994](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L968-L994)

The module's private `_admit` helper is a thin wrapper over `core.workspaces.admission.admit_scope`. It applies the label "task workspace" and sets admin viewers to read-only when a lock is taken. Like `detach_goal_tasks`, it does not commit, and the caller controls lock ordering.

Sources: [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114)

## Data and State

The `Task` SQLAlchemy model in `modules/tasks/models.py` maps to the `tasks` table. Each row is scoped by `workspace_id` and `owner_id`, and its primary key `id` is a UUID with a `uuid7` default. Other columns include `title`, `description`, `status` (default `inbox`), `due_date`, `due_at`, `completed_at`, `goal_id`, `entity_ids` (default empty list), `revision` (default 1), `deleted_at`, `created_at`, and `updated_at`. The model declares association relations to the owner, goals, and workspaces.
Sources: [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106) [modules/tasks/models.py:1-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L1-L106)

The `Task` entity is also mirrored as a TypeScript shape in the web app. It uses the same core fields, with `due_at`, `completed_at`, and `goal_id` as nullable strings and `entity_ids` as a string array. This is a client-side type and does not persist anything.
Sources: [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

Pydantic DTOs in `modules/tasks/schemas.py` validate input and output but perform no I/O. Validators require timezone-aware datetimes, make the due fields mutually exclusive, and constrain entity IDs. Data reaches the database only through the service layer in `modules/tasks/public.py`.
Sources: [modules/tasks/schemas.py:1-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L1-L176) [modules/tasks/schemas.py:34-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L34-L41) [modules/tasks/schemas.py:26-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L26-L32) [modules/tasks/schemas.py:67-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L67-L82) [modules/tasks/schemas.py:59-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L59-L65)

Creation happens in `create_task`, which admits the request under a lock, locks the linked goal IDs, and calls `create_task_in_uow`. That function adds the new `Task` to the session. When a goal is linked, `reconcile_task_milestone` in the goals module runs in the same unit of work. `commit_with_replay` then commits the work atomically, and the result is re-read with `get_task`.
Sources: [modules/tasks/public.py:448-484](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L448-L484) [modules/tasks/public.py:416-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L416-L421) [modules/tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443)

Before a write, `validate_entity_references_for_write` resolves the `entity_ids` through the knowledge entities module with `for_write=True`. A missing or unwriteable reference raises a `ValueError`, so the task row itself never stores an unresolved reference.
Sources: [modules/tasks/public.py:340-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L340-L365)

Updates modify the existing row in place and increment `revision` by one on each change, which gives callers an optimistic concurrency marker. The `_task_goal_locator` helper reads `goal_id` without a row lock, so goal locks can be taken before the task row is locked. It raises `TaskMissing` when no live task exists in the workspace.
Sources: [modules/tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639) [modules/tasks/public.py:525-545](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L525-L545)

Deletion is a soft delete. `delete_task` reads the live row with `session.scalar`, then assigns `deleted_at` to `datetime.now(UTC)`, leaving a tombstone. Every read path filters on `deleted_at IS NULL`, including `get_task`, `list_tasks`, and the goal locator, so tombstoned rows are never returned.
Sources: [modules/tasks/public.py:788-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L788-L794) [modules/tasks/public.py:831-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L832) [modules/tasks/public.py:831-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L831) [modules/tasks/public.py:668-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L668-L684)

`list_tasks` reads through `session.scalars` with owner-fenced, cursor-paginated queries ordered by `created_at` and `id`. Export reads follow the same pattern: `export_page` loads rows with `session.scalars`, and `validate_export_fences` checks fences with `session.scalar`.
Sources: [modules/tasks/public.py:736-773](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L736-L773) [modules/tasks/public.py:760-760](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L760-L760) [modules/tasks/public.py:176-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L176-L183) [modules/tasks/public.py:245-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L245-L252)

Demo seeding in `ensure_demo_tasks` uses stable IDs derived per workspace. For each seed it checks whether the row exists in the same workspace and skips existing rows, so owner edits and revisions are preserved. Missing rows are added with `revision=1` and flushed. The function returns created and existing counts and never commits the caller's transaction.
Sources: [modules/tasks/seed.py:106-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L106-L150) [modules/tasks/seed.py:123-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L123-L128) [modules/tasks/seed.py:132-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L132-L147)

Agent tools reuse the same service functions. The read tool calls `public.list_tasks`, and the write tools call `public.create_task`, `public.update_task`, and `public.delete_task`, so they follow the same persistence and soft-delete rules as the REST routes.
Sources: [modules/tasks/tools.py:45-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L45-L45) [modules/tasks/tools.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L82-L82) [modules/tasks/tools.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L94-L94) [modules/tasks/tools.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L125-L125)

## Error Handling

Input validation happens in the Pydantic schemas before any service call. Field validators and model validators reject bad values with `ValueError`, which surfaces as a validation failure. Titles must be 1 to 500 characters and descriptions at most 10,000 characters. Due values must be timezone-aware, and `due_date` and `due_at` cannot both be set.

Sources: [modules/tasks/schemas.py:18-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L18-L19) [modules/tasks/schemas.py:30-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L30-L31) [modules/tasks/schemas.py:37-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L37-L38)

`TaskCreate` also limits `entity_ids` to 100 entries and rejects duplicates. `TaskUpdate` adds stricter checks for partial updates. A `title` or `status` that is explicitly `None` is rejected, and `due_at` and `completed_at` must be aware. Setting `due_at` and `completed_at` to `None` is allowed, since explicit null clears them.

Sources: [modules/tasks/schemas.py:39-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L39-L40) [modules/tasks/schemas.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L63-L64) [modules/tasks/schemas.py:72-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L72-L81)

`TaskFilter` requires timezone-aware due filters. `TaskExportFence.content_digest` must match a 64-character lowercase hex pattern, and `TaskExportPage` caps `items` and `fences` at 100 entries each.

Sources: [modules/tasks/schemas.py:113-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L113-L113) [modules/tasks/schemas.py:125-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L125-L126) [modules/tasks/schemas.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L166-L167)

Service-level guards in `modules/tasks/public.py` reject writes and reads that violate state or ownership rules:

| Guard | Rejects when | Source |
|---|---|---|
| `create_task_in_uow` | Goal mismatch, empty or over-long idempotency key, or position outside 0 to 99; or an existing live task matches the key | [modules/tasks/public.py:412-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L426) |
| `validate_entity_references_for_write` | An entity reference lookup raises `LookupError` | [modules/tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365) |
| `update_task` | Missing task, `title` set to `None`, `completed_at` set on a task whose next status is not `done`, or both due fields set | [modules/tasks/public.py:599-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L599-L629) |
| `get_task` | Task not found | [modules/tasks/public.py:680-681](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L680-L681) |
| `list_tasks` | Timezone name cannot be resolved by `ZoneInfo` | [modules/tasks/public.py:746-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L746-L747) |
| `delete_task` | Task not found, revision mismatch, revision at `MAX_REVISION`, or a goal-less delete with no live task | [modules/tasks/public.py:795-828](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L795-L828) |
| `detach_goal_tasks` | Any row's revision is at `MAX_REVISION` | [modules/tasks/public.py:990-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L990-L991) |

Revision checks are centralized in `_require_update_revision`. It raises `TaskConflict` with `stale_revision` when the goal link has moved or the expected revision does not match. It raises `TaskConflict` with `revision_exhausted` when the revision has reached `MAX_REVISION`. Both carry the task's current revision so callers can retry.

Sources: [modules/tasks/public.py:548-566](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L548-L566)

Linked-task operations are bounded. `accepted_task_results` and `linked_task_completion` reject more than 100 task IDs. Both also reject duplicate IDs. `validate_linked_tasks` raises when a task is missing, when a soft-deleted task is not in the allowed set, or when the allowed-deleted set is not a subset of the requested IDs.

Sources: [modules/tasks/public.py:869-870](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L869-L870) [modules/tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917) [modules/tasks/public.py:942-945](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L942-L945) [modules/tasks/public.py:960-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L960-L965)

Export validation in `export_page` and `validate_export_fences` rejects wrong owners, wrong record kinds, and page sizes outside the allowed range. An unknown owner also raises. Two checks in `validate_export_fences` exit by returning rather than raising. These cover a snapshot count mismatch, a missing owner, and a record whose timestamps have changed since the fence was taken.

Sources: [modules/tasks/public.py:154-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L154-L157) [modules/tasks/public.py:224-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L224-L229) [modules/tasks/public.py:240-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L240-L243) [modules/tasks/public.py:253-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L253-L256)

Seed admission in `_admit_seed` runs before any demo rows are read or created. It raises `TypeError` when the scope is not a `WorkspaceContext` or `InternalJobScope`, and `ForbiddenError` when a workspace scope is not the owner role. It also raises `TypeError` when the multi-workspace flag is not a boolean.

Sources: [modules/tasks/seed.py:17-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L17-L31)

At the route layer, `_call` re-raises `TaskMissing`, `TaskConflict`, and `ValueError` so that each can be mapped to its HTTP response. `list_tasks` converts a `ValidationError` raised while building `TaskFilter` into a rejection.

Sources: [modules/tasks/public.py:412-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L426), [modules/tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365), [modules/tasks/public.py:599-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L599-L629), [modules/tasks/public.py:680-681](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L680-L681), [modules/tasks/public.py:746-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L746-L747), [modules/tasks/public.py:795-828](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L795-L828), [modules/tasks/public.py:990-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L990-L991), [modules/tasks/routes.py:43-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L60), [modules/tasks/routes.py:99-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L99-L107)
