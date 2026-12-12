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

The module lets an owner list, create, read, update, and delete tasks within a workspace, and it keeps those tasks consistent with the goals they belong to.

Within the repository, the module sits in the backend layer of a modular application. Its public entry point is `modules/tasks/public.py`, which acts as the facade that other modules, the REST layer, and the agent layer use for task reads and writes. The sibling backend component is the Goals Backend Module, which the tasks module coordinates with when it changes goal links or milestone progress. The web-side counterpart is the Web Tasks Feature Module. For the wider system, see the Overview, Architecture, and Key Flows pages.

Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125)

## Responsibilities

- Persist owner-scoped tasks in the workspace, soft-deleting them and keeping a revision counter for optimistic concurrency.
- Validate task input and patch payloads through Pydantic DTOs before any write.
- Serve list, create, read, update, and delete operations through protected REST routes.
- Expose a read-only list tool and approval-gated create, update, complete, and delete tools to the agent registry.
- Coordinate with the goals module to lock goal rows, check goal links, and reconcile milestone progress when tasks change.
- Produce bounded, snapshot-consistent export pages and validate their fences before publication.
- Seed demo tasks and declare the task descriptor and data-erasure hooks.

Sources: [modules/tasks/routes.py:63-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L195); [modules/tasks/tools.py:42-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L42-L166); [modules/tasks/public.py:390-445](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L390-L445); [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665); [modules/tasks/public.py:142-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L262); [modules/tasks/seed.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L34-L34)

## Key Files and Symbols

`modules/tasks/public.py` is the facade for the tasks module. Other modules and the REST and agent layers reach task reads and writes through it. It covers owner-scoped export pages with fence validation, task create and update with goal reconciliation, validated entity and goal references, filtered paginated reads, soft delete with revision fencing, and the `TaskService` wrapper. It also exposes `list_due_within`, which serves the automations sweep. Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125)

The export path centers on `export_page`, `validate_export_fences`, and `_admit`. `_task_export_scope` sets the owner scope, and `_encode_task_export_cursor` and `_decode_task_export_cursor` handle the pagination cursor. Read results are shaped by `_to_task_read`, and the write path for new tasks runs through `create_task_in_uow`. Sources: [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208); [modules/tasks/public.py:211-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L211-L262); [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114); [modules/tasks/public.py:132-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L132-L139)

`_current_entity_projection` limits a task's `entity_ids` to links that still resolve through the knowledge module's read API (`get_entity_refs`). Links that raise `LookupError` are dropped, and the remaining IDs are de-duplicated in order before the task is returned. Sources: [modules/tasks/public.py:284-310](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L284-L310)

`modules/tasks/seed.py` seeds fictional demo tasks into an owner's workspace. `ensure_demo_tasks` is the entry point. It skips rows that already exist, and `_admit_seed` checks workspace scope. `_ws_id` derives stable per-workspace IDs. New rows are flushed but not committed, so the caller's transaction remains in control. Sources: [modules/tasks/seed.py:1-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L1-L150); [modules/tasks/seed.py:106-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L106-L150); [modules/tasks/seed.py:17-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L17-L31); [modules/tasks/seed.py:34-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L34-L36)

`modules/tasks/erasure.py` declares which database tables belong to the tasks module for account deletion. It registers the module's ORM models and exposes the table tuple to the erasure owner. Sources: [modules/tasks/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L1-L14)

`modules/tasks/__init__.py` is the package marker for the module. It contains no symbols of its own. Sources: [modules/tasks/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/__init__.py#L1-L1)

| File | Role | Key symbols |
|---|---|---|
| `modules/tasks/public.py` | Facade for task reads, writes, and export | `export_page`, `validate_export_fences`, `create_task_in_uow`, `TaskService`, `list_due_within` |
| `modules/tasks/seed.py` | Demo task seeding per workspace | `ensure_demo_tasks`, `_admit_seed`, `_ws_id` |
| `modules/tasks/erasure.py` | Account-deletion table ownership | Table tuple and registered ORM models |
| `modules/tasks/__init__.py` | Package marker | None |

Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125); [modules/tasks/seed.py:1-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L1-L150); [modules/tasks/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L1-L14); [modules/tasks/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/__init__.py#L1-L1)

## Interfaces and Dependencies

The tasks module exposes five HTTP routes under `/api/v1/tasks`. Each route maps to one handler in `modules/tasks/routes.py`.

| Method | Path | Handler |
|---|---|---|
| GET | /api/v1/tasks | `list_tasks` |
| POST | /api/v1/tasks | `create_task` |
| GET | /api/v1/tasks/{task_id} | `get_task` |
| PATCH | /api/v1/tasks/{task_id} | `update_task` |
| DELETE | /api/v1/tasks/{task_id} | `delete_task` |

Sources: [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64) [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119) [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139) [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155) [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177)

The descriptor in `modules/tasks/descriptor.py` declares three producer events: `task.created`, `task.updated`, and `task.deleted`. These topics are declared only. No emit call for them was found, so the module publishes no events at runtime.

Sources: [modules/tasks/descriptor.py:25-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L25-L25)

The descriptor also holds the module's metadata (id, version, dependencies, routes, events, tools) for core registration. It defines no functions and performs no I/O at import time beyond creating a module-level descriptor instance.

Sources: [modules/tasks/descriptor.py:1-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L1-L41)

The module's internal dependency is `_admit`, a thin wrapper over `core.workspaces.admission.admit_scope`. It requires owner scope and captures or locks authorization before task and goal locks are taken. It passes the label `task workspace` and treats admin viewers as read-only on lock. It does not commit, so the caller owns the transaction and lock ordering.

Sources: [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114)

`detach_goal_tasks` is a public entry point that detaches a goal's linked tasks within the current workspace. It calls `_admit` with locking, selects the matching `Task` rows with `with_for_update`, clears their `goal_id`, and increments each row's `revision`.

Sources: [modules/tasks/public.py:968-994](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L968-L994)

## Data and State

The `Task` model is the single persistence entity for this module. It maps to the `tasks` table and is scoped by `workspace_id` and `owner_id`. Its primary key is a UUID generated with `uuid7`. Columns include `title`, `description`, `status` (default `inbox`), `due_date`, `due_at`, `completed_at`, `goal_id`, `entity_ids` (default `[]`), `revision` (default `1`), `deleted_at`, `created_at`, and `updated_at`. The model declares association relations to `owner`, `goals`, and `workspaces`.

Sources: [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106) [modules/tasks/models.py:1-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L1-L106)

The web-side `Task` type mirrors the same fields in the browser, but it has no relations. The backend DTOs in `schemas.py` only validate input and output. They enforce timezone-aware datetimes, mutually exclusive due fields, and entity ID limits, and they perform no I/O.

Sources: [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23) [modules/tasks/schemas.py:1-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L1-L176)

Writes are owner-fenced and happen inside a caller-managed unit of work. `create_task` admits the scope with a lock, locks any linked goal, and calls `create_task_in_uow`, which adds the new row with `session.add(task)`. If a goal is linked, it calls `reconcile_task_milestone` in the goals module. It then commits atomically through `commit_with_replay` and returns the row through `get_task`.

Sources: [modules/tasks/public.py:448-484](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L448-L484) [modules/tasks/public.py:416-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L416-L421) [modules/tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443)

Updates use optimistic revisioning. `update_task` increments `task.revision` on each change, so the revision counter records how many times the row has changed.

Sources: [modules/tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639)

Deletion is a soft delete. `delete_task` reads the live row with `session.scalar` and sets `deleted_at` to `datetime.now(UTC)` as a tombstone. It does not remove the row. Every live read filters on `deleted_at IS NULL`, and the workspace condition is applied to all reads.

Sources: [modules/tasks/public.py:788-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L788-L794) [modules/tasks/public.py:831-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L832) [modules/tasks/public.py:831-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L831) [modules/tasks/public.py:760-760](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L760-L760)

The module's reads and writes are summarized below.

| Operation | Function | Effect on `Task` |
|---|---|---|
| Create | `create_task`, `create_task_in_uow` | Adds a row, after a uniqueness read |
| Read | `list_tasks`, `get_task`, `export_page` | Reads live rows in pages, with cursor paging |
| Read for fencing | `validate_export_fences` | Reads the row to check export fences |
| Update | `update_task` | Changes fields and increments `revision` |
| Delete | `delete_task` | Sets `deleted_at` (tombstone) |
| Goal lookup | `_task_goal_locator` | Reads `goal_id` without locking, so goal locks come first |
| Seed | `ensure_demo_tasks` | Adds missing demo rows and reads existing ones |

Sources: [modules/tasks/tools.py:45-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L45-L45) [modules/tasks/tools.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L82-L82) [modules/tasks/tools.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L94-L94) [modules/tasks/tools.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L125-L125) [modules/tasks/public.py:176-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L176-L183) [modules/tasks/public.py:245-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L245-L252) [modules/tasks/public.py:530-536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L530-L536) [modules/tasks/public.py:537-543](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L537-L543) [modules/tasks/seed.py:123-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L123-L128) [modules/tasks/seed.py:132-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L132-L147)

Demo seeding is idempotent. `ensure_demo_tasks` derives stable IDs per workspace and inserts only rows that are missing. Existing live or tombstoned rows keep their edits and revision, and rows are never adopted across workspaces. The function flushes its inserts, but it never commits, so the caller owns the outer transaction.

Sources: [modules/tasks/seed.py:106-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L106-L150)

## Error Handling

Input validation for tasks is declared on the Pydantic DTOs in `TaskCreate`, `TaskUpdate`, and `TaskFilter`. `TaskCreate.title` must be between 1 and 500 characters, and `TaskCreate.description` is capped at 10000 characters. `TaskCreate.due_at` must carry a timezone offset, otherwise `due_at_must_be_aware` raises `ValueError`. `TaskCreate` also rejects a payload that sets both `due_date` and `due_at` (`due_fields_are_exclusive`), and it rejects `entity_ids` that contain duplicates or more than 100 items.

Sources: [modules/tasks/schemas.py:18-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L18-L19) [modules/tasks/schemas.py:30-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L30-L31) [modules/tasks/schemas.py:37-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L37-L40)

`TaskUpdate` applies the same timezone rule to `due_at` and `completed_at` through `instants_must_be_aware`, but an explicit `null` is allowed there to clear the value. A payload whose only field is `expected_revision` is rejected, because it contains no change. `title` and `status` cannot be sent as explicit `null`. As in `TaskCreate`, `due_date` and `due_at` are mutually exclusive, and `entity_ids` must be unique and contain at most 100 items.

Sources: [modules/tasks/schemas.py:59-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L59-L65) [modules/tasks/schemas.py:70-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L81)

`TaskFilter` rejects naive due-date bounds, so filter values must be timezone-aware. The export schemas add their own limits: `TaskExportFence.content_digest` must match a 64-character lowercase hex pattern, and `TaskExportPage.items` and `TaskExportPage.fences` are each capped at 100 entries.

Sources: [modules/tasks/schemas.py:113-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L113-L113) [modules/tasks/schemas.py:125-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L125-L126) [modules/tasks/schemas.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L166-L167)

Route-level guards in `modules/tasks/routes.py` inspect the exception raised by the service call and re-raise it after classification. `TaskMissing` and `TaskConflict` are handled in `_call`, and `ValueError` is handled in the same way. In `list_tasks`, a `ValidationError` raised while building `TaskFilter` is also re-raised.

Sources: [modules/tasks/routes.py:43-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L47) [modules/tasks/routes.py:48-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L55) [modules/tasks/routes.py:56-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L60) [modules/tasks/routes.py:99-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L99-L107)

Service-level guards in `modules/tasks/public.py` enforce ownership, existence, and revision state. `_task_goal_locator` raises when the goal locator is `None` and the lookup finds no live goal. `_require_update_revision` raises `TaskConflict` with `stale_revision` when the goal link changed since the unlocked read or when `expected_revision` does not match, and with `revision_exhausted` when the revision has reached `MAX_REVISION`. `get_task` and `update_task` raise when the task is missing. `update_task` also rejects a `title` that is `None`, a payload that sets both due fields, and a `completed_at` value when the next status is not `done`.

Sources: [modules/tasks/public.py:537-544](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L537-L544) [modules/tasks/public.py:548-566](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L548-L566) [modules/tasks/public.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L599-L600) [modules/tasks/public.py:613-614](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L613-L614) [modules/tasks/public.py:626-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L626-L629) [modules/tasks/public.py:680-681](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L680-L681)

`delete_task` has four guards. It raises when the task is missing, when `expected_revision` does not match, and when the revision has reached `MAX_REVISION`. It also raises when no goal link is supplied and the lookup finds no live task.

Sources: [modules/tasks/public.py:795-802](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L795-L802) [modules/tasks/public.py:815-828](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L815-L828)

`create_task_in_uow` rejects a payload whose `goal_id` differs from the target goal, an idempotency key that is empty or longer than 128 characters, and a `position` outside 0 to 99. It also raises when a matching task already exists.

Sources: [modules/tasks/public.py:412-413](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L413) [modules/tasks/public.py:415-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L415-L426)

Linked-task operations cap batches at 100 IDs and reject duplicates. `accepted_task_results` and `linked_task_completion` apply these checks, and `validate_linked_tasks` does too. `validate_linked_tasks` also raises when any requested ID is missing, when a soft-deleted row is not in `allow_deleted_ids`, or when `allow_deleted_ids` is not a subset of `task_ids`. `validate_entity_references_for_write` converts a `LookupError` from the entity lookup into a raised error. `detach_goal_tasks` raises when any row has reached `MAX_REVISION`.
