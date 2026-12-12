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

The Tasks Module is the backend task-management component of the platform. It exposes owner-scoped task list, create, get, update, and soft-delete operations over `/api/v1/tasks`. It also provides a public service facade, `TaskService` and module functions such as `create_task_in_uow`, `update_task`, `delete_task`, and `list_due_within`, that routes, agent tools, and the goals module call. Its validated DTOs, persistence model, and account-deletion handling for task-owned data are covered on this page.
Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125)

The module sits in the backend as one of the modular feature packages. Each package has its own REST routes, DTOs, and agent tools, and the tasks package is paired with a web counterpart, the Web Tasks Feature, which holds the UI. The Goals Module is a neighbouring consumer of the task facade. For the wider context, see [Architecture](architecture), [Overview](overview), and [Key Flows](key_flows).
Sources: [modules/tasks/schemas.py:18-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L18-L19)

## Responsibilities

- Expose owner-scoped task list, create, get, update, and soft-delete operations over `/api/v1/tasks`.
- Provide a public service facade (`TaskService` and module functions such as `create_task_in_uow`, `update_task`, `delete_task`, `list_due_within`) that routes, agent tools, and the goals module call.
- Register one read-only list tool and approval-gated write tools (create, update, complete, delete) through `register_task_tools`.

Sources: modules/tasks/routes.py:1-195, modules/tasks/public.py:1-1125, modules/tasks/tools.py:1-234

## Key Files and Symbols

`modules/tasks/public.py` is the main file in the tasks module. It is the facade for task export and write paths, and it holds most of the symbols that matter for the module. Its key symbols are `export_page`, `validate_export_fences`, `_admit`, `_task_export_scope`, `_encode_task_export_cursor`, `_decode_task_export_cursor`, `_to_task_read`, and `create_task_in_uow`. It also contains a lazy re-export of `register_task_tools`.
Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125)

The export path is owner-scoped. `export_page` returns paginated export pages and checks fences through `validate_export_fences`. `_task_export_scope` defines the scope, and the `_encode_task_export_cursor` and `_decode_task_export_cursor` pair handles the pagination cursor. `_to_task_read` converts stored rows into the read model.
Sources: [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208); [modules/tasks/public.py:211-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L211-L262)

The write path starts with `create_task_in_uow`, which creates tasks and reconciles goal links. `_admit` guards entry into the write path. The module also defines a `TaskService` wrapper, which gives callers a single service entry point. Task create and update, soft delete with revision fencing, and goal task detach are all handled in this file.
Sources: [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114); [modules/tasks/public.py:132-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L132-L139)

`_current_entity_projection` filters entity links on a task. It keeps only the IDs that still resolve through the knowledge entities read API (`get_entity_refs`), and it skips any ID that raises `LookupError`. The result is a de-duplicated list of canonical IDs.
Sources: [modules/tasks/public.py:284-310](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L284-L310)

`list_due_within` is a read helper in the same facade. It serves the automations sweep, so it is a key entry point for code outside the module.
Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125)

The remaining files are smaller. The table below lists them with their main symbols.

| File | Key symbols | Role |
|---|---|---|
| `modules/tasks/seed.py` | `ensure_demo_tasks`, `_admit_seed`, `_ws_id` | Seeds fictional demo tasks into the owner's workspace. It validates scope, derives stable per-workspace IDs, and flushes new rows without committing the caller's transaction. |
| `modules/tasks/erasure.py` | Table tuple (no named symbol) | Declares the tasks module's tables for account-deletion ownership and exposes them to the erasure owner. |
| `modules/tasks/__init__.py` | None | Package marker. |

Sources: [modules/tasks/seed.py:1-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L1-L150); [modules/tasks/seed.py:106-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L106-L150); [modules/tasks/seed.py:17-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L17-L31); [modules/tasks/seed.py:34-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L34-L36); [modules/tasks/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L1-L14); [modules/tasks/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/__init__.py#L1-L1)

## Interfaces and Dependencies

The tasks module exposes five HTTP endpoints under `/api/v1/tasks`.

| Operation | Method | Path | Handler |
|---|---|---|---|
| List | GET | `/api/v1/tasks` | `list_tasks` |
| Create | POST | `/api/v1/tasks` | `create_task` |
| Get | GET | `/api/v1/tasks/{task_id}` | `get_task` |
| Update | PATCH | `/api/v1/tasks/{task_id}` | `update_task` |
| Delete | DELETE | `/api/v1/tasks/{task_id}` | `delete_task` |

Sources: [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64) [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119) [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139) [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155) [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177)

The module declares three messaging producer topics: `task.created`, `task.updated`, and `task.deleted`. These are declared in the descriptor only. No emit call was found for any of them, so the module publishes no events at runtime.

Sources: [modules/tasks/descriptor.py:25-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L25-L25)

The module's descriptor is the metadata that core registration reads. It records the module id, version, dependencies, routes, events, and tools. It defines no functions and performs no I/O at import time beyond creating a module-level descriptor instance.

Sources: [modules/tasks/descriptor.py:1-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L1-L41)

The public service facade in `modules/tasks/public.py` is the entry point other modules use. `detach_goal_tasks` is one such call. The Goals module can use it to unlink a goal's tasks in the current workspace. It locks the matching task rows, raises `TaskConflict` with `revision_exhausted` if any row has reached `MAX_REVISION`, and then clears each row's `goal_id` and advances its `revision`.

Sources: [modules/tasks/public.py:968-994](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L968-L994)

Every facade call that needs authorization goes through the private `_admit` helper. `_admit` is a thin wrapper over `core.workspaces.admission.admit_scope`, which the module depends on for owner-scope checks. It passes the `task workspace` scope label and makes admin viewers read-only on lock. It does not commit, so the caller owns the transaction and lock ordering.

Sources: [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114)

## Data and State

The `Task` entity is persisted in the `tasks` table through the SQLAlchemy model `Task`. Its columns include `workspace_id`, `id` (UUID, default `uuid7`), `owner_id`, `title`, `description`, `status` (default `inbox`), `due_date`, `due_at`, `completed_at`, `goal_id`, `entity_ids` (default empty list), `revision` (default 1), `deleted_at`, `created_at`, and `updated_at`. The model declares associations to `owner`, `goals`, and `workspaces`. Every query scopes rows by `workspace_id`.

Sources: [modules/tasks/models.py:1-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L1-L106)

The web-side `Task` type mirrors the core fields (`id`, `owner_id`, `title`, `description`, `status` as `TaskStatus`, the due and completion fields, `goal_id`, `entity_ids`, `revision`, and timestamps). It has no relations and does not include `deleted_at`, so tombstoned rows never reach the client.

Sources: [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

Pydantic v2 DTOs in `modules/tasks/schemas.py` describe inputs and outputs for create, update, read, export, and filter operations. Their validators check timezone-aware datetimes, mutually exclusive due fields, and entity ID limits. This module performs no I/O, so it does not change stored state.

Sources: [modules/tasks/schemas.py:1-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L1-L176)

The table below summarizes how each public operation reads or changes `Task` rows.

| Operation | Effect on `Task` | Mechanism |
|---|---|---|
| `create_task` / `create_task_in_uow` | Insert, after reading and locking goal references | `session.add(task)` |
| `update_task` | Update and bump revision | `task.revision += 1` |
| `delete_task` | Soft delete (tombstone) | `deleted_at` set to `datetime.now(UTC)` |
| `list_tasks` | Read, owner-fenced and cursor-paged | `session.scalars` filtered by `deleted_at IS NULL` |
| `get_task` | Read one live task | `session.scalar` filtered by workspace and `deleted_at IS NULL` |
| `export_page` / `validate_export_fences` | Read for export | `session.scalars` / `session.scalar` |
| `ensure_demo_tasks` | Insert missing demo rows; read existing ones | `session.scalar` then `session.add` and `flush` |

Sources: [modules/tasks/public.py:176-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L176-L183); [modules/tasks/public.py:245-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L245-L252); [modules/tasks/public.py:416-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L416-L421); [modules/tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443); [modules/tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639); [modules/tasks/public.py:668-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L668-L684); [modules/tasks/public.py:760-760](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L760-L760); [modules/tasks/public.py:788-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L788-L794); [modules/tasks/public.py:831-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L832); [modules/tasks/seed.py:123-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L123-L147)

Writes go through the public facade, not directly from routes. `create_task` first admits the caller with a lock, then locks the referenced goal IDs and inserts the row. When a goal is linked, it reconciles the goal's milestone, and then it commits atomically with `commit_with_replay`. `_task_goal_locator` reads `goal_id` without locking so that goal locks can be taken before the task row. Entity references in `entity_ids` are resolved and locked for write through the knowledge entities contract.

Sources: [modules/tasks/public.py:448-484](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L448-L484); [modules/tasks/public.py:525-545](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L525-L545); [modules/tasks/public.py:340-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L340-L365)

Deletion is a soft delete. `delete_task` sets `deleted_at` to the current UTC time, and the row remains as a tombstone. Every read path filters on `deleted_at IS NULL`, so tombstoned tasks are invisible to listing, lookup, and export.

Sources: [modules/tasks/public.py:831-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L831); [modules/tasks/public.py:736-773](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L736-L773)

Agent tools call the same facade functions. `_list` reads through `public.list_tasks`, `_create` writes through `public.create_task`, `_update` through `public.update_task`, and `_delete` through `public.delete_task`.

Sources: [modules/tasks/tools.py:45-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L45-L45); [modules/tasks/tools.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L82-L82); [modules/tasks/tools.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L94-L94); [modules/tasks/tools.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L125-L125)

Demo seeding is idempotent. `ensure_demo_tasks` derives stable IDs per workspace, skips any row that already exists (live or tombstoned) so that its edits and revision are preserved, and inserts only missing rows. Rows are matched within the workspace and never adopted across workspaces. The function flushes but never commits, leaving the transaction to the caller.

Sources: [modules/tasks/seed.py:106-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L106-L150)

## Error Handling

Pydantic schemas in `TaskCreate` reject invalid input before any service code runs. `title` must be 1 to 500 characters and `description` at most 10000 characters. `due_at` must include a timezone offset, and `due_date` and `due_at` cannot both be set. `entity_ids` must be unique and contain at most 100 items.
Sources: [modules/tasks/schemas.py:18-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L18-L19) [modules/tasks/schemas.py:30-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L30-L31) [modules/tasks/schemas.py:37-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L37-L40)

`TaskUpdate` applies similar checks to partial updates. Explicit `due_at` and `completed_at` values must be timezone-aware, but `null` is allowed to clear them. A `title` or `status` key sent as `null` is rejected, and so is a payload that sets both `due_date` and `due_at`. An update that sets no fields other than `expected_revision` is also rejected, as are duplicate or more than 100 `entity_ids`.
Sources: [modules/tasks/schemas.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L63-L64) [modules/tasks/schemas.py:70-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L81)

`TaskFilter` requires timezone-aware datetime filters. In `list_tasks`, an unknown or invalid timezone name raises `ZoneInfoNotFoundError` or `ValueError`. The route layer turns a `ValidationError` raised while building `TaskFilter` into an error response.
Sources: [modules/tasks/schemas.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L166-L167) [modules/tasks/public.py:746-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L746-L747) [modules/tasks/routes.py:99-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L99-L107)

The routes map domain exceptions to responses through `_call`. `TaskMissing` is handled first, then `TaskConflict`, then `ValueError`.
Sources: [modules/tasks/routes.py:43-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L47) [modules/tasks/routes.py:48-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L55) [modules/tasks/routes.py:56-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L60)

Task creation in `create_task_in_uow` rejects a payload whose `goal_id` does not match the target goal, a missing or overlong idempotency key (over 128 characters), and a position outside 0 to 99. It also raises when a matching row already exists. `validate_entity_references_for_write` converts a `LookupError` from the entity lookup into a rejection, and `get_task` raises when the task is missing.
Sources: [modules/tasks/public.py:412-413](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L413) [modules/tasks/public.py:415-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L415-L426) [modules/tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365) [modules/tasks/public.py:680-681](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L680-L681)

Updates are guarded by revision fencing. `_task_goal_locator` raises when the goal locator is empty and no matching goal exists. `_require_update_revision` raises `TaskConflict` with `stale_revision` if the goal link changed after the unlocked read or the revision is stale. It raises `revision_exhausted` when the revision has reached `MAX_REVISION`. `update_task` also rejects a missing task, a null `title`, a `completed_at` on a task whose next status is not `done`, and a payload that sets both `next_due_date` and `next_due_at`.
Sources: [modules/tasks/public.py:537-544](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L537-L544) [modules/tasks/public.py:548-566](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L548-L566) [modules/tasks/public.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L599-L600) [modules/tasks/public.py:613-614](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L613-L614) [modules/tasks/public.py:626-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L626-L629)

`delete_task` uses the same fencing. It rejects a missing task, a `goal_id` that is `None` when no live task matches, a `revision` that differs from `expected_revision`, and a revision at or above `MAX_REVISION`.
Sources: [modules/tasks/public.py:795-802](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L795-L802) [modules/tasks/public.py:815-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L815-L816) [modules/tasks/public.py:817-822](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L817-L822) [modules/tasks/public.py:823-828](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L823-L828)

Bulk operations enforce size and identity limits. `accepted_task_results` rejects more than 100 task IDs. `linked_task_completion` and `validate_linked_tasks` reject more than 100 IDs or duplicate IDs. `validate_linked_tasks` also rejects requested IDs that are missing or soft-deleted unless they are listed in `allow_deleted_ids`, and it rejects an `allow_deleted_ids` list that is not a subset of the requested IDs. `detach_goal_tasks` raises when any row has reached `MAX_REVISION`.
Sources: [modules/tasks/public.py:869-870](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L869-L870) [modules/tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917) [modules/tasks/public.py:942-945](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L942-L945) [modules/tasks/public.py:960-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L960-L965) [modules/tasks/public.py:990-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L990-L991)

Export paging validates its inputs. `export_page` rejects an owner that does not match the actor, a wrong `record_kind`, a `limit` outside 1 to 100, and an owner ID that does not exist. The export fence check, `validate_export_fences`, does not raise. It returns an error result when the owner is unavailable, the fence count or snapshot count differs from what was expected, or a record's timestamps have changed. The matching goals check follows the same pattern.
Sources: [modules/tasks/public.py:154-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L154-L157) [modules/tasks/public.py:224-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L224-L229) [modules/tasks/public.py:240-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L240-L243) [modules/tasks/public.py:253-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L253-L256) [modules/goals/public.py:173-174](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L173-L174) [modules/goals/public.py:247-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L247-L250)

Export schemas also set limits. `TaskExportFence.content_digest` must match a 64-character lowercase hex pattern. `TaskExportPage` caps `items` and `fences` at 100 each and bounds `max_payload_bytes` and `payload_bytes` to 16777216. `owner_id` must be at least 1, and `snapshot_count` and `observed_snapshot_count` must be at least 0.
Sources: [modules/tasks/schemas.py:113-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L113-L113) [modules/tasks/schemas.py:121-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L121-L128) [modules/tasks/schemas.py:141-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L141-L141)

Demo seeding is guarded by `_admit_seed`, which runs before any demo rows are read or created. A scope that is neither a `WorkspaceContext` nor an `InternalJobScope` raises `TypeError`. A `WorkspaceContext` whose role is not `owner` raises `ForbiddenError`. A multi-workspace flag that is not a real `bool` raises `TypeError`.
Sources: [modules/tasks/seed.py:21-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L21-L22) [modules/tasks/seed.py:23-24](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L23-L24) [modules/tasks/seed.py:25-26](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L25-L26)
