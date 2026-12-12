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

The tasks module (`modules/tasks`) is the owner-scoped task backend for the application. It persists tasks per workspace and owner, validates task input, serves filtered reads and bounded exports, exposes REST routes under `/api/v1/tasks`, registers agent tools for task changes, and seeds demo tasks.

Sources: [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208) [modules/tasks/routes.py:39-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L39-L60) [modules/tasks/tools.py:1-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L1-L234) [modules/tasks/seed.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L34-L34)

Within the repository, the module is reached through its facade, `modules/tasks/public.py`, and other modules must import through that facade. Goal acceptance and goal-task linking depend on it, so it works closely with the Goals module ([Goals Module (modules/goals)](component--modules-goals)). The web client counterpart is [Web Tasks Feature (apps/web/modules/tasks)](component--apps-web-modules-tasks). For the wider system, see [Architecture](architecture), [Key Flows](key_flows), and [Overview](overview).

Sources: [modules/tasks/public.py:368-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L368-L387) [modules/tasks/public.py:390-445](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L390-L445)

The module's data lives in the `tasks` table, mapped by the `Task` model. Its scope covers the backend only: the web UI and the internals of the Goals module are documented on their own pages.

Sources: [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106)

## Responsibilities

- Persists owner-scoped tasks, using revision-fenced updates and soft deletes that keep accepted-plan identity. Sources: [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665) [modules/tasks/public.py:776-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L776-L853)
- Validates task input: `due_date` and `due_at` are mutually exclusive, `entity_ids` are capped at 100 unique IDs, and `title` and `status` cannot be cleared. Sources: [modules/tasks/schemas.py:34-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L34-L41) [modules/tasks/schemas.py:67-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L67-L82)
- Lists tasks with status, view, date, and text filters, and provides bounded export pages with fences that are rechecked before publication. Sources: [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208) [modules/tasks/public.py:211-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L211-L262)
- Exposes protected REST routes under `/api/v1/tasks` and translates domain exceptions into HTTP 404, 409, and 422 responses. Sources: [modules/tasks/routes.py:39-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L39-L60) [modules/tasks/routes.py:63-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L115)
- Registers agent tools: one read-only list tool, and approval-gated create, update, complete, and delete tools. Sources: [modules/tasks/tools.py:1-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L1-L234)
- Coordinates goal links by locking goals before task rows, reconciling milestones, and validating linked tasks. Sources: [modules/tasks/public.py:368-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L368-L387) [modules/tasks/public.py:931-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L931-L965)
- Creates tasks inside a caller's unit of work for goal acceptance, with deterministic IDs, and seeds demo tasks. Sources: [modules/tasks/public.py:390-445](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L390-L445) [modules/tasks/seed.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L34-L34)

## Key Files and Symbols

`modules/tasks/public.py` is the facade for the tasks module. Other modules must go through it. It covers owner-scoped export pages with fence validation (`export_page`, `validate_export_fences`), and it lazily re-exports `register_task_tools`. Its write path handles task create and update with goal reconciliation (`create_task_in_uow`), and it validates entity and goal references. Its read path includes filtered, paginated queries and linked and accepted task lookups. Soft delete uses revision fencing, and the module also provides a goal-task detach path and the `TaskService` wrapper. Export internals include `_admit`, `_task_export_scope`, `_encode_task_export_cursor`, `_decode_task_export_cursor`, and `_to_task_read`.

Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125); [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208); [modules/tasks/public.py:211-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L211-L262); [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114); [modules/tasks/public.py:132-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L132-L139)

`_current_entity_projection` in `modules/tasks/public.py` filters a task's `entity_ids` down to the links that still resolve through the knowledge entities read API. It calls `get_entity_refs` with the caller's scope, skips entries that raise `LookupError`, and removes duplicates while keeping order. This means a task never exposes entity links that the owner can no longer see.

Sources: [modules/tasks/public.py:284-310](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L284-L310)

`list_due_within` in `modules/tasks/public.py` serves the due-task sweep used by the automations module. It is part of the same facade rather than a separate file.

Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125)

`modules/tasks/seed.py` seeds fictional demo tasks into the owner's workspace. The entry point is `ensure_demo_tasks`, which skips rows that already exist. `_admit_seed` validates that the workspace scope is allowed, and `_ws_id` derives stable per-workspace IDs. New rows are flushed but not committed, so the caller's transaction stays in control.

Sources: [modules/tasks/seed.py:1-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L1-L150); [modules/tasks/seed.py:106-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L106-L150); [modules/tasks/seed.py:17-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L17-L31); [modules/tasks/seed.py:34-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L34-L36)

`modules/tasks/erasure.py` declares which database tables belong to the tasks module for account-deletion ownership. It registers the module's ORM models and exposes the table tuple to the erasure owner. It defines no functions of its own.

Sources: [modules/tasks/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L1-L14)

`modules/tasks/__init__.py` is a one-line package marker with no exported symbols. Callers should import from `modules/tasks/public.py`, not from the package root.

Sources: [modules/tasks/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/__init__.py#L1-L1)

## Interfaces and Dependencies

The tasks module exposes five REST routes under `/api/v1/tasks`. Each route maps to a handler in `modules/tasks/routes.py`.

| Method | Path | Handler |
|---|---|---|
| GET | /api/v1/tasks | `list_tasks` |
| POST | /api/v1/tasks | `create_task` |
| GET | /api/v1/tasks/{task_id} | `get_task` |
| PATCH | /api/v1/tasks/{task_id} | `update_task` |
| DELETE | /api/v1/tasks/{task_id} | `delete_task` |

Sources: [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64) [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119) [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139) [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155) [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177)

The descriptor declares three producer topics: `task.created`, `task.updated`, and `task.deleted`. These are declared only. No emit call for them was found in the module, so the module publishes no events at runtime as far as this source shows.

Sources: [modules/tasks/descriptor.py:25-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L25-L25)

`modules/tasks/descriptor.py` holds the module's descriptor metadata (id, version, dependencies, routes, events, and tools) for core registration. It defines no functions and performs no I/O at import time beyond creating a module-level descriptor instance.

Sources: [modules/tasks/descriptor.py:1-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L1-L41)

The public facade `detach_goal_tasks` is the entry point for detaching a goal's linked tasks within one workspace. It takes `session`, `goal_id`, `scope`, and `multi_workspace_enabled`, and it locks the matching rows with `with_for_update()`. For each row it clears `goal_id` and increments `revision`. Callers must go through this facade rather than importing internals.

Sources: [modules/tasks/public.py:968-994](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L968-L994)

`_admit` is a private wrapper over `core.workspaces.admission.admit_scope`. It requires owner scope, labels scopes as `task workspace`, and treats admin viewers as read-only when a lock is taken. It does not commit, so the caller owns the transaction and the lock ordering.

Sources: [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114)

## Data and State

The `Task` SQLAlchemy model in `modules/tasks/models.py` maps to the `tasks` table. Each row is scoped to a workspace through `workspace_id`, and `owner_id` records the owning account. Primary keys are UUIDs with a `uuid7` default. Status defaults to `inbox`, `entity_ids` defaults to an empty list, and `revision` starts at 1. Rows also carry `deleted_at` as a tombstone, plus `created_at` and `updated_at`. The model declares association relations to the owner, goals, and workspaces.
Sources: [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106); [modules/tasks/models.py:1-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L1-L106)

The web client mirrors this shape in `Task` (`apps/web/src/modules/tasks/types.ts`). It exposes the same core fields as the server, but `due_date`, `due_at`, `completed_at`, and `goal_id` are typed as optional strings, and the client type has no `workspace_id` or `deleted_at`.
Sources: [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

Input and output shapes are defined in `modules/tasks/schemas.py` as Pydantic v2 DTOs. Validators in that file enforce timezone-aware datetimes, mutually exclusive due fields, entity ID limits, and field constraints. This layer performs no I/O, so persisted state changes only in the public functions.
Sources: [modules/tasks/schemas.py:1-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L1-L176); [modules/tasks/schemas.py:34-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L34-L41); [modules/tasks/schemas.py:26-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L26-L32); [modules/tasks/schemas.py:67-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L67-L82); [modules/tasks/schemas.py:59-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L59-L65)

**Creation.** `create_task` takes the workspace admission lock, resolves the linked goal IDs, and calls `create_task_in_uow`, which adds the new `Task` to the session. If a goal is linked, it calls `reconcile_task_milestone` in the goals module. It then commits atomically through `commit_with_replay` and returns the result from `get_task`. Entity references are checked first by `validate_entity_references_for_write`, which takes write locks through the knowledge entities contract.
Sources: [modules/tasks/public.py:448-484](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L448-L484); [modules/tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443); [modules/tasks/public.py:340-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L340-L365); [modules/tasks/tools.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L82-L82)

**Updates.** Each update increments `task.revision` by one, which provides a revision counter for optimistic concurrency. The agent tool `update_task` reaches this path through the public module.
Sources: [modules/tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639); [modules/tasks/tools.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L94-L94)

**Deletion.** Deletion is a soft delete. `delete_task` reads the linked `goal_id` first, then sets `deleted_at` to `datetime.now(UTC)`. Rows are never physically removed in this path, and all reads filter on `deleted_at IS NULL`.
Sources: [modules/tasks/public.py:788-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L788-L794); [modules/tasks/public.py:831-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L832); [modules/tasks/public.py:831-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L831); [modules/tasks/tools.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L125-L125)

**Reads.** `list_tasks` returns a bounded page scoped to the workspace and excludes tombstoned rows. It orders by `created_at` and `id` descending and uses a cursor built from those two values. It fetches `limit + 1` rows to detect a next page. `get_task` returns a single live row. `_task_goal_locator` reads a task's `goal_id` without locking so that goal locks can be taken before the task row. The export path and the export fence validation also read tasks directly.
Sources: [modules/tasks/public.py:736-773](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L736-L773); [modules/tasks/public.py:668-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L668-L684); [modules/tasks/public.py:525-545](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L525-L545); [modules/tasks/public.py:176-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L176-L183); [modules/tasks/public.py:245-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L245-L252); [modules/tasks/tools.py:45-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L45-L45)

**Demo seeding.** `ensure_demo_tasks` inserts fictional tasks for the trusted owner. It matches rows by workspace-scoped stable IDs, so existing live or tombstoned rows keep their edits and revision. It flushes the session but never commits, leaving the transaction to the caller.
Sources: [modules/tasks/seed.py:106-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L106-L150); [modules/tasks/seed.py:123-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L123-L128); [modules/tasks/seed.py:132-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L132-L147)

## Error Handling

Input validation for task requests lives in the Pydantic schemas. `TaskCreate` requires a `title` of 1 to 500 characters and caps `description` at 10000 characters. Its `entity_ids` must be unique and no more than 100 in number. Its `due_at` must carry a timezone offset, and it cannot be combined with `due_date`.
Sources: [modules/tasks/schemas.py:18-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L18-L19), [modules/tasks/schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L31-L31), [modules/tasks/schemas.py:37-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L37-L40)

Naive datetimes are rejected in the `due_at` and `completed_at` validators, which raise `ValueError`. Explicit null is allowed to clear those instants. `TaskFilter` applies the same timezone-awareness rule to its due filters.
Sources: [modules/tasks/schemas.py:26-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L26-L32), [modules/tasks/schemas.py:59-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L59-L65), [modules/tasks/schemas.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L166-L167)

`TaskUpdate` rejects a patch that contains only `expected_revision`. It also rejects an explicit null `title` or `status`, combined `due_date` and `due_at` values, and an invalid `entity_ids` list.
Sources: [modules/tasks/schemas.py:70-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L81)

In the update path, `public.py` rejects a `completed_at` value unless the next status is `done`, and it rejects any attempt to clear the title. It also rejects a request that sets both `next_due_date` and `next_due_at`. When the task cannot be loaded, the update fails with a missing-task error.
Sources: [modules/tasks/public.py:613-614](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L613-L614), [modules/tasks/public.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L599-L600), [modules/tasks/public.py:626-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L626-L629)

Before an update is written, `_require_update_revision` checks three things. The goal link must not have changed since the unlocked read. The `expected_revision` must match the stored revision. The revision must still be below `MAX_REVISION`. Any failure raises `TaskConflict` with the current revision attached, using the codes `stale_revision` or `revision_exhausted`.
Sources: [modules/tasks/public.py:548-566](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L548-L566), [modules/tasks/public.py:537-544](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L537-L544)

Deletion follows the same pattern. A missing task raises a missing-task error, and a stale `expected_revision` raises `TaskConflict` with `stale_revision`. A task whose revision has reached `MAX_REVISION` raises `TaskConflict` with `revision_exhausted`. When a goal is named but no live task matches it, the delete is rejected as well.
Sources: [modules/tasks/public.py:795-828](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L795-L828)

Creation is guarded by an idempotency check. The payload's `goal_id` must match the target goal, the idempotency key must be present and at most 128 characters, and `position` must fall in the range 0 to 99. A task whose ID is already occupied is also rejected. Writes that reference entities fail when `entities.get_entity_refs` raises `LookupError`.
Sources: [modules/tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365), [modules/tasks/public.py:412-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L426)

Reads and filters have their own guards. Fetching a missing task raises a missing-task error. An invalid IANA timezone in a list filter, which fails `ZoneInfo` construction, is also rejected.
Sources: [modules/tasks/public.py:680-681](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L680-L681), [modules/tasks/public.py:746-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L746-L747)

Linked-task and bulk operations have limits as well. They reject more than 100 task IDs and any duplicate IDs. Tombstoned tasks, meaning those with a `deleted_at` value, are rejected unless they are explicitly allowed. Accepted task results reject manifests with more than 100 entries. Batch revision updates stop when any row has reached `MAX_REVISION`.
Sources: [modules/tasks/public.py:869-870](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L869-L870), [modules/tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917), [modules/tasks/public.py:942-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L942-L965), [modules/tasks/public.py:990-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L990-L991)

Export paging rejects a request when the owner ID does not match the caller, when the record kind is not `tasks`, or when the limit falls outside 1 to 100. It also rejects a missing owner. Fence validation returns an error result, rather than raising, when the owner is unavailable, the snapshot count has changed, or a record's timestamps no longer match its fence. The schema bounds `items` and `fences` to 100 entries each, `content_digest` to a 64-character lowercase hex pattern, and `max_payload_bytes` to 1 through 16777216.
Sources: [modules/tasks/public.py:154-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L154-L157), [modules/tasks/public.py:224-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L224-L256), [modules/tasks/schemas.py:113-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L113-L128), [modules/tasks/schemas.py:141-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L141-L141)

Route handlers translate domain exceptions into responses. `TaskMissing`, `TaskConflict`, and `ValueError` each have a dedicated branch, and `list_tasks` converts a Pydantic `ValidationError` raised while building `TaskFilter`. The excerpts do not show the HTTP status codes these branches return.
Sources: [modules/tasks/routes.py:43-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L60), [modules/tasks/routes.py:99-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L99-L107)

Demo seeding checks its scope before it touches any rows. A scope that is neither a workspace context nor an internal job scope raises `TypeError`. A workspace context whose role is not `owner` raises `ForbiddenError`. A `multi_workspace_enabled` value that is not a boolean also raises `TypeError`.
Sources: [modules/tasks/seed.py:17-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L17-L31)
