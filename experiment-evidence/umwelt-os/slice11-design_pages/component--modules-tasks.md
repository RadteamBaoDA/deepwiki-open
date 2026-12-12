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

The tasks module (`modules/tasks`) is a feature module that provides owner-scoped task persistence. Its facade is `modules/tasks/public.py`, which contains the validated create, update, delete, and export paths. The facade also lazily re-exports `register_task_tools`, which connects the module to agent tools. The module exposes five REST routes under `/api/v1/tasks`, and each route is served by a handler in `modules/tasks/routes.py`. In the repository it sits beside the goals module (`modules/goals`) as a peer feature module, on top of the core platform layer (`core/auth`), with its matching web UI under `apps/web/modules/tasks`.

Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125)

## Responsibilities

- Owns owner-scoped task persistence, including `create_task_in_uow`, `update_task`, `delete_task`, and `export_page`, all bound to the caller's workspace.
  Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125)

- Validates task input before it is written. `TaskCreate` and `TaskUpdate` reject simultaneous `due_date` and `due_at` values, and `TaskFilter` requires timezone-aware instant bounds.
  Sources: [modules/tasks/schemas.py:34-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L34-L41); [modules/tasks/schemas.py:67-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L67-L82); [modules/tasks/schemas.py:162-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L162-L168)

- Enforces revision-fenced writes. `update_task` and `delete_task` compare the caller's `expected_revision` with the stored revision and raise `TaskConflict` on mismatch. Deletion is a soft delete that sets `deleted_at`.
  Sources: [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665); [modules/tasks/public.py:776-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L776-L853)

- Exposes protected REST routes under `/api/v1/tasks` for list, create, get, update, and delete. `_call` translates `TaskMissing`, `TaskConflict`, and `ValueError` into HTTP 404, 409, and 422 responses.
  Sources: [modules/tasks/routes.py:1-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L1-L195); [modules/tasks/routes.py:39-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L39-L60)

- Exports owner task pages with a bounded snapshot. `export_page` returns a paged result, and `validate_export_fences` rechecks ownership, deletion state, and content digests before publication.
  Sources: [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208); [modules/tasks/public.py:211-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L211-L262)

- Serves goal-linked task reads and checks for the goals module. `linked_task_completion`, `accepted_task_results`, and `validate_linked_tasks` keep milestone links workspace-local, and `update_task` and `delete_task` call `reconcile_task_milestone` when a goal link is affected.
  Sources: [modules/tasks/public.py:902-928](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L902-L928); [modules/tasks/public.py:856-899](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L856-L899); [modules/tasks/public.py:931-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L931-L965)

- Registers agent tools through `register_task_tools`. It exposes one read-only `_list` tool and write tools for create, update, complete, and delete, and it registers only the names the allowed set declares.
  Sources: [modules/tasks/tools.py:1-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L1-L234); [modules/tasks/tools.py:42-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L42-L51); [modules/tasks/tools.py:74-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L74-L132)

- Seeds demo data through `ensure_demo_tasks` and publishes module registration and erasure metadata.
  Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125); [modules/tasks/seed.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L34-L34)

## Key Files and Symbols

`modules/tasks/public.py` is the facade for the tasks module. It contains the export and write paths. Its key symbols are `export_page`, `validate_export_fences`, `_admit`, `_task_export_scope`, `_encode_task_export_cursor`, and `_decode_task_export_cursor`, which cover owner-scoped export pages validated by fences. It also lazily re-exports `register_task_tools`.
Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125); [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114); [modules/tasks/public.py:132-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L132-L139)

`_to_task_read` maps stored tasks to the read model. The module also provides read and filtered paginated queries, soft delete with revision fencing, linked and accepted task lookups, goal task detach, and the `TaskService` wrapper. The `list_due_within` helper serves the automations sweep.
Sources: [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208); [modules/tasks/public.py:211-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L211-L262)

`_current_entity_projection` keeps only the entity links that still resolve through the knowledge entities read API. It calls `get_entity_refs` for each entity ID, skips any ID that raises `LookupError`, and removes duplicates from the result while preserving order.
Sources: [modules/tasks/public.py:284-310](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L284-L310)

`modules/tasks/seed.py` seeds fictional demo tasks into the owner's workspace. Its key symbols are `ensure_demo_tasks`, which skips rows that already exist, `_admit_seed`, which validates the workspace scope, and `_ws_id`, which derives stable per-workspace IDs. New rows are flushed without committing the caller's transaction.
Sources: [modules/tasks/seed.py:1-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L1-L150); [modules/tasks/seed.py:17-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L17-L36); [modules/tasks/seed.py:106-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L106-L150)

`modules/tasks/erasure.py` declares which database tables belong to the tasks module for account-deletion ownership. It registers the module's ORM models and exposes the table tuple to the erasure owner.
Sources: [modules/tasks/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L1-L14)

`modules/tasks/__init__.py` is a single-line file with no symbols of its own.
Sources: [modules/tasks/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/__init__.py#L1-L1)

## Interfaces and Dependencies

The tasks module exposes five REST routes under `/api/v1/tasks`. Each route is served by a handler in `modules/tasks/routes.py`.

| Method | Path | Handler |
|---|---|---|
| POST | /api/v1/tasks | `create_task` |
| GET | /api/v1/tasks | `list_tasks` |
| GET | /api/v1/tasks/{task_id} | `get_task` |
| PATCH | /api/v1/tasks/{task_id} | `update_task` |
| DELETE | /api/v1/tasks/{task_id} | `delete_task` |

Sources: [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64), [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119), [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139), [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155), [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177)

The module declares three events in its descriptor: `task.created`, `task.updated`, and `task.deleted`. These are declared only. No emit call for them was found, so the module does not currently publish them at runtime.

Sources: [modules/tasks/descriptor.py:25-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L25-L25)

The descriptor provides the module's registration metadata for core registration: id, version, dependencies, routes, events, and tools. It defines no functions and performs no I/O at import time beyond creating a module-level descriptor instance.

Sources: [modules/tasks/descriptor.py:1-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L1-L41)

The public facade in `modules/tasks/public.py` includes `detach_goal_tasks`, which the goals side can use to unlink a goal's tasks. It takes an `AsyncSession`, a `Scope`, and a `multi_workspace_enabled` flag. It locks the workspace's linked tasks, sets their `goal_id` to `None`, and increments each task's `revision`. It does not commit, so the caller owns the transaction.

Sources: [modules/tasks/public.py:968-994](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L968-L994)

The module's dependency on core workspace authorization runs through the private `_admit` helper. It wraps `core.workspaces.admission.admit_scope` with the `task workspace` label and treats admin viewers as read-only on lock. It also requires owner scope before any task or goal lock is taken. Callers must respect this lock ordering.

Sources: [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114)

## Data and State

The `Task` entity is persisted in the `tasks` table through the SQLAlchemy model `Task`. Its columns include `workspace_id`, a UUID `id` with a `uuid7` default, `owner_id`, `title`, `description`, `status` (default `inbox`), `due_date`, `due_at`, `completed_at`, `goal_id`, `entity_ids` (default `[]`), `revision` (default `1`), `deleted_at`, `created_at`, and `updated_at`. The model declares associations to the owner, goals, and workspaces.

Sources: [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106)

The web client mirrors the `Task` shape in `apps/web/src/modules/tasks/types.ts`, using the same fields for display and editing. The web type does not carry the workspace scope or the `deleted_at` tombstone.

Sources: [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

Request payloads are validated by Pydantic v2 DTOs in `modules/tasks/schemas.py`. These DTOs enforce timezone-aware datetimes, mutually exclusive due fields, and entity ID limits before any data reaches persistence. The module performs no I/O.

Sources: [modules/tasks/schemas.py:1-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L1-L176)

Creation runs in `create_task`. It takes a locked admission fence, locks the linked goal IDs, and calls `create_task_in_uow`, which adds the new row with `session.add(task)`. If a goal is linked, the task milestone is reconciled through the goals module. The write then commits atomically through `commit_with_replay`, and the function returns the stored task through `get_task`.

Sources: [modules/tasks/public.py:448-484](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L448-L484)

Each update increments `revision` on the row (`task.revision += 1`), so a changed task can be distinguished from its earlier state. Entity references in `entity_ids` are locked and checked for writes by `validate_entity_references_for_write`, which delegates to the knowledge entities module. Missing or unwriteable references fail with a validation error.

Sources: [modules/tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639), [modules/tasks/public.py:340-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L340-L365)

Deletion is a soft delete. `delete_task` reads the live row, sets `deleted_at` to `datetime.now(UTC)`, and keeps the row as a tombstone. Reads filter on `deleted_at IS NULL`, so `get_task` and `list_tasks` never return tombstoned rows.

Sources: [modules/tasks/public.py:788-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L788-L794), [modules/tasks/public.py:831-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L832), [modules/tasks/public.py:668-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L668-L684)

`list_tasks` returns owner-fenced pages ordered by `created_at` descending and then `id` descending. It fetches `limit + 1` rows to determine whether a next cursor exists. Date-only views are computed from the caller's IANA timezone. `export_page` and `validate_export_fences` read the same live task set for exports.

Sources: [modules/tasks/public.py:736-773](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L736-L773), [modules/tasks/public.py:176-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L176-L183), [modules/tasks/public.py:245-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L245-L252)

Goal linkage is read without locking through `_task_goal_locator`. The function checks that a live task exists in the workspace and raises `TaskMissing` when it does not, so goal locks can be taken before the task row is locked.

Sources: [modules/tasks/public.py:525-545](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L525-L545)

Demo seeding in `ensure_demo_tasks` uses stable workspace-scoped IDs. It inserts only the rows that are missing, and it leaves existing live or tombstoned rows unchanged, including their edits and revision. It flushes but never commits, leaving the transaction to the caller.

Sources: [modules/tasks/seed.py:106-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L106-L150)

The table below summarizes how each operation touches the `Task` entity.

| Operation | Access | Effect on `Task` |
|---|---|---|
| `create_task_in_uow` | read, create | `session.scalar` check, then `session.add(task)` |
| `update_task` | update | `revision` incremented |
| `delete_task` | read, update | `deleted_at` set to current UTC time |
| `list_tasks`, `export_page` | read | Live rows only, paged by cursor |
| `ensure_demo_tasks` | read, create | Missing seed rows added and flushed |

Sources: [modules/tasks/public.py:416-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L416-L443), [modules/tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639), [modules/tasks/public.py:788-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L788-L832), [modules/tasks/seed.py:123-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L123-L147)

## Error Handling

Input validation is split between Pydantic schema validators and service-level guards. Schema validators reject malformed payloads before any database work starts. Text fields have length limits: `TaskCreate.title` must be 1 to 500 characters and `TaskCreate.description` is capped at 10000 characters. Instant fields such as `due_at` and `completed_at` must carry a timezone offset, and `TaskFilter` applies the same awareness check to its due filters. `TaskCreate` rejects `due_date` and `due_at` set together, and rejects `entity_ids` that contain duplicates or more than 100 items.
Sources: [modules/tasks/schemas.py:18-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L18-L19) [modules/tasks/schemas.py:26-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L26-L32) [modules/tasks/schemas.py:37-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L37-L40) [modules/tasks/schemas.py:59-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L59-L65) [modules/tasks/schemas.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L166-L167)

`TaskUpdate` applies the same exclusivity and awareness rules to its optional fields. It also rejects an explicit `None` for `title` or `status`, and rejects an update whose only supplied field is `expected_revision`, because there is nothing to change. `TaskUpdate` also rejects `due_date` and `due_at` set together, and rejects an oversized or duplicated `entity_ids` list. Explicit `null` is still allowed for `due_at` and `completed_at` to clear them.
Sources: [modules/tasks/schemas.py:63-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L63-L81)

Revision and state guards in `update_task` and `delete_task` protect against lost updates. `_require_update_revision` raises `TaskConflict` with the code `stale_revision` when the goal link has moved since the unlocked read or when `expected_revision` does not match the stored revision. It raises `TaskConflict` with the code `revision_exhausted` when the revision has reached `MAX_REVISION`. `delete_task` applies the same revision checks and raises when the task does not exist. It also rejects a delete when no live task remains for a goal-less request. `update_task` rejects a missing task and rejects a `completed_at` value unless the next status is `done`. It also rejects a title that is `None` and a request that sets both due fields.
Sources: [modules/tasks/public.py:548-566](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L548-L566) [modules/tasks/public.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L599-L600) [modules/tasks/public.py:613-614](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L613-L614) [modules/tasks/public.py:626-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L626-L629) [modules/tasks/public.py:795-828](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L795-L828)

Goal links and entity references are checked before writes. `validate_entity_references_for_write` raises when an entity reference lookup fails with `LookupError`. `_task_goal_locator` raises when the locator is missing and no matching goal exists. `create_task_in_uow` rejects a `goal_id` mismatch, an empty or over-128-character idempotency key, and a position outside 0 to 99, and it raises when a matching task already exists. `validate_linked_tasks` and `linked_task_completion` reject more than 100 IDs and duplicate IDs. `validate_linked_tasks` also rejects requests whose set of found IDs differs from the requested set, and rejects soft-deleted rows that were not explicitly allowed. `accepted_task_results` caps accepted task IDs at 100. `detach_goal_tasks` raises when any row has reached `MAX_REVISION`.
Sources: [modules/tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365) [modules/tasks/public.py:412-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L426) [modules/tasks/public.py:537-544](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L537-L544) [modules/tasks/public.py:869-870](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L869-L870) [modules/tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917) [modules/tasks/public.py:942-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L942-L965) [modules/tasks/public.py:990-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L990-L991)

Export paths check their scope and fences before returning data. `export_page` in the tasks module raises when the owner ID does not match the actor, when `record_kind` is not `tasks`, when the limit is outside 1 to 100, or when the owner does not exist. The goals module applies the same scope and limit checks to `goals`. `validate_export_fences` in the tasks module raises when the actor or record kind is wrong, or when more than 100 fences are supplied. `TaskExportFence.content_digest` must match a 64-character lowercase hex pattern, and `TaskExportPage` caps `items` and `fences` at 100 each. The fence validators do not raise for stale data. They return a status result instead. A missing owner gives `owner_unavailable`, a count mismatch gives a mismatch result, and a changed row gives `record_changed`. Callers must read those returned statuses rather than expect an exception.
Sources: [modules/tasks/public.py:154-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L154-L157) [modules/tasks/public.py:224-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L224-L229) [modules/tasks/public.py:240-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L240-L256) [modules/goals/public.py:173-174](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L173-L174) [modules/goals/public.py:247-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L247-L250) [modules/tasks/schemas.py:113-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L113-L113) [modules/tasks/schemas.py:125-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L125-L126)

Demo seeding is admitted only for trusted scopes. `_admit_seed` requires an explicit `WorkspaceContext` or `InternalJobScope`, and it raises `ForbiddenError` when the workspace role is not `owner`. It also requires the multi-workspace feature flag to be a boolean before it checks the workspace read fence.
Sources: [modules/tasks/seed.py:17-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L17-L31)

Route handlers translate domain exceptions into HTTP responses. The `_call` wrapper in the task routes re-raises `TaskMissing`, `TaskConflict`, and `ValueError` in their mapped forms. `list_tasks` converts a `ValidationError` raised while building `TaskFilter` into a request error. The public `list_tasks` function raises when the requested timezone cannot be resolved by `ZoneInfo`.
Sources: [modules/tasks/routes.py:43-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L60) [modules/tasks/routes.py:99-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L99-L107) [modules/tasks/public.py:746-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L746-L747)
