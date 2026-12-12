# Tasks Backend Module (modules/tasks)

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

The tasks backend module (`modules/tasks`) owns owner-scoped task persistence. It provides validated create, read, update, and soft-delete paths, along with export, REST routes under `/api/v1/tasks`, agent tools, demo seeding, and registration metadata. The `Task` data is scoped to both the owner and the workspace. The module sits on the backend side of the repository, as a feature module next to the goals backend (`modules/goals`). The web task module (`apps/web/modules/tasks`) is its frontend counterpart.

Input rules for task payloads are enforced by the Pydantic schemas in `modules/tasks/schemas.py`.

Sources: [modules/tasks/public.py:390-445](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L390-L445); [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665); [modules/tasks/public.py:776-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L776-L853)

Sources: [modules/tasks/schemas.py:18-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L18-L19); [modules/tasks/schemas.py:30-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L30-L31); [modules/tasks/schemas.py:37-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L37-L40)

## Responsibilities

- Persists owner-scoped tasks and runs their create, read, update, and soft-delete paths. `create_task_in_uow` adds tasks, `update_task` applies revision-fenced patches, and `delete_task` marks rows deleted while keeping their history.
  Sources: [modules/tasks/public.py:390-445](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L390-L445); [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665); [modules/tasks/public.py:776-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L776-L853)

- Validates task input and cross-references before writes. `TaskCreate` and `TaskUpdate` enforce field rules, `validate_linked_tasks` checks milestone links to a goal, and `validate_entity_references_for_write` checks entity references.
  Sources: [modules/tasks/schemas.py:34-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L34-L41); [modules/tasks/schemas.py:67-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L67-L82); [modules/tasks/public.py:931-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L931-L965)

- Serves live accepted-plan task lookups for goal workflows through `accepted_task_results`, and returns absent IDs without recreating them.
  Sources: [modules/tasks/public.py:856-899](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L856-L899)

- Produces bounded owner task export pages with `export_page`, and rechecks their content and snapshot count with `validate_export_fences` before publication.
  Sources: [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208); [modules/tasks/public.py:211-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L211-L262)

- Exposes protected REST routes under `/api/v1/tasks` for listing, creating, reading, updating, and deleting tasks. The `_call` helper maps `TaskMissing`, `TaskConflict`, and `ValueError` to HTTP 404, 409, and 422.
  Sources: [modules/tasks/routes.py:39-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L39-L60); [modules/tasks/routes.py:63-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L115); [modules/tasks/routes.py:118-135](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L135); [modules/tasks/routes.py:154-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L173); [modules/tasks/routes.py:176-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L195)

- Registers agent tools on the `ToolRegistry` through `register_task_tools`. The read-only `_list` tool is always separate from the write tools `_create`, `_update`, and `_delete`, which are gated by approval and register only the names in the allowed set.
  Sources: [modules/tasks/tools.py:42-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L42-L51); [modules/tasks/tools.py:74-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L74-L82); [modules/tasks/tools.py:85-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L85-L101); [modules/tasks/tools.py:116-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L116-L132); [modules/tasks/tools.py:135-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L135-L234)

- Keeps goal progress consistent with tasks. `_locked_goal_ids` locks linked goal rows before task rows, and the write paths call `reconcile_task_milestone` in `modules/goals/public.py` to recompute affected goals.
  Sources: [modules/tasks/public.py:368-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L368-L387); [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665); [modules/goals/public.py:486-486](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L486-L486)

- Seeds demo task data for development through the helper `_ws_id`, which maps seed identifiers to workspace-scoped UUIDs.
  Sources: [modules/tasks/seed.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L34-L34)

## Key Files and Symbols

`modules/tasks/public.py` is the facade for the tasks module. It holds the owner-scoped export pages with fence validation and a lazy re-export of `register_task_tools`. It also covers task create and update with goal reconciliation, validated entity and goal references, read and filtered paginated queries, soft delete with revision fencing, linked and accepted task lookups, goal task detach, and the `TaskService` wrapper. The `list_due_within` helper serves the automations sweep.

The most important symbols in `public.py` are:

- Export: `export_page`, `validate_export_fences`, `_task_export_scope`, `_encode_task_export_cursor`, `_decode_task_export_cursor`.
- Write and read paths: `_admit`, `_to_task_read`, `create_task_in_uow`.
- Entity projection: `_current_entity_projection` keeps only entity links that still resolve through the entity owner's read API. It calls `entities.get_entity_refs` for each entity ID and skips any ID that raises `LookupError`, then removes duplicates while keeping order.

Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125)

Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125)

Sources: [modules/tasks/public.py:284-310](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L284-L310)

`modules/tasks/seed.py` seeds fictional demo tasks into the owner's workspace and skips rows that already exist. Its key symbols are `ensure_demo_tasks`, which runs the seeding, `_admit_seed`, which validates the workspace scope, and `_ws_id`, which derives stable per-workspace IDs. New rows are flushed without committing the caller's transaction.

Sources: [modules/tasks/seed.py:1-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L1-L150)

`modules/tasks/erasure.py` declares which database tables belong to the tasks module for account-deletion ownership. It registers the module's ORM models and exposes the table tuple to the erasure owner. The summary lists no separate key symbols for this file.

Sources: [modules/tasks/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L1-L14)

`modules/tasks/__init__.py` is the package initializer.

Sources: [modules/tasks/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/__init__.py#L1-L1)

## Interfaces and Dependencies

The tasks module exposes five REST endpoints under `/api/v1/tasks`. Each one maps to a handler in `modules/tasks/routes.py`.

| Method | Path | Handler |
|---|---|---|
| GET | /api/v1/tasks | `list_tasks` |
| POST | /api/v1/tasks | `create_task` |
| GET | /api/v1/tasks/{task_id} | `get_task` |
| PATCH | /api/v1/tasks/{task_id} | `update_task` |
| DELETE | /api/v1/tasks/{task_id} | `delete_task` |

Sources: [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64), [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119), [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139), [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155), [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177)

The descriptor declares three producer events: `task.created`, `task.updated`, and `task.deleted`. These events are declared only. No emit call for them was found in the module, so the component publishes none of them at runtime.

Sources: [modules/tasks/descriptor.py:25-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L25-L25)

The descriptor holds the module's metadata (id, version, dependencies, routes, events, and tools) for core registration. It defines no functions and performs no I/O at import time beyond creating a module-level descriptor instance.

Sources: [modules/tasks/descriptor.py:1-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L1-L41)

`detach_goal_tasks` is a public function in `modules/tasks/public.py` that other code can call. It detaches only the linked tasks in the caller's workspace from a given goal, clears their `goal_id`, and advances each task's `revision`. It requires owner scope and locks the affected rows before changing them.

Sources: [modules/tasks/public.py:968-994](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L968-L994)

`_admit` is the private scope gate that the module's operations use. It wraps `core.workspaces.admission.admit_scope` and labels scopes as "task workspace". Admin viewers are read-only when a lock is taken. The function does not commit, so the caller owns the transaction and the lock ordering.

Sources: [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114)

## Data and State

The `Task` model in `modules/tasks/models.py` maps to the `tasks` table. Its columns include a UUID `id` with a `uuid7` default, an integer `owner_id`, a `workspace_id` that scopes every row, `title`, `description`, `status` (default `inbox`), `due_date`, `due_at`, `completed_at`, an optional `goal_id`, `entity_ids` (default `[]`), `revision` (default 1), `deleted_at`, and `created_at` and `updated_at`. The model declares associations to the owner, goals, and workspaces.

Sources: [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106)

The frontend mirrors this shape in the `Task` type in `apps/web/src/modules/tasks/types.ts`, but it omits `workspace_id` and `deleted_at`. The Pydantic DTOs in `modules/tasks/schemas.py` (`TaskCreate`, `TaskUpdate`, `TaskFilter`) validate input before any persistence happens, and the module performs no I/O at that stage.

Sources: [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23), [modules/tasks/schemas.py:1-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L1-L176)

Creation runs through `create_task`, which admits the request with a lock, resolves the goal IDs, and calls `create_task_in_uow`. That function reads existing state with `session.scalar` and then adds the new row with `session.add(task)`. When the task is linked to a goal, `create_task` calls `goal_public.reconcile_task_milestone` in the same transaction. The work then commits through `commit_with_replay`. Before the row is written, `validate_entity_references_for_write` resolves and locks the referenced entity IDs. Missing or unwriteable references raise a `ValueError`.

Sources: [modules/tasks/public.py:448-484](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L448-L484), [modules/tasks/public.py:416-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L416-L421), [modules/tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443), [modules/tasks/public.py:340-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L340-L365)

Updates modify the existing row and increment `revision` in `update_task`, which gives callers an optimistic-concurrency token. Deletion is a soft delete. `delete_task` reads the live row with `session.scalar`, then sets `deleted_at` to `datetime.now(UTC)` as a tombstone. The row is not removed, and every read path filters on `deleted_at IS NULL`. Those paths include `get_task`, `list_tasks`, and `_task_goal_locator`.

Sources: [modules/tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639), [modules/tasks/public.py:788-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L788-L794), [modules/tasks/public.py:831-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L832), [modules/tasks/public.py:668-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L668-L684), [modules/tasks/public.py:736-773](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L736-L773), [modules/tasks/public.py:525-545](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L525-L545)

The `_task_goal_locator` helper reads `goal_id` without a lock, so goal locks can be acquired before the task row. Export and fence validation are read-only: `export_page` uses `session.scalars` and `validate_export_fences` uses `session.scalar`.

Sources: [modules/tasks/public.py:530-543](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L530-L543), [modules/tasks/public.py:176-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L176-L183), [modules/tasks/public.py:245-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L245-L252)

Demo seeding in `ensure_demo_tasks` is idempotent. It derives a workspace-scoped ID for each seed, checks whether a row with that ID already exists in the same workspace, and inserts only missing rows through `session.add`. Existing rows, including tombstoned ones, keep their edits and revision. The function calls `flush` but never commits, so the caller owns the transaction.

Sources: [modules/tasks/seed.py:106-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L106-L150), [modules/tasks/seed.py:123-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L123-L128), [modules/tasks/seed.py:132-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L132-L147)

Agent tools call the same public functions rather than writing to the table directly. `_list` reads through `list_tasks`, while `_create`, `_update`, and `_delete` route to `create_task`, `update_task`, and `delete_task`.

Sources: [modules/tasks/tools.py:45-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L45-L45), [modules/tasks/tools.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L82-L82), [modules/tasks/tools.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L94-L94), [modules/tasks/tools.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L125-L125)

## Error Handling

Input validation for task payloads lives in the Pydantic schemas. `TaskCreate.title` must be 1 to 500 characters and `TaskCreate.description` is capped at 10000 characters. `TaskCreate.due_at_must_be_aware` rejects naive datetimes, and `TaskCreate.due_fields_are_exclusive` rejects a payload that sets both `due_date` and `due_at`. `TaskCreate.entity_ids` must contain no duplicates and no more than 100 entries.
Sources: [modules/tasks/schemas.py:18-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L18-L19) [modules/tasks/schemas.py:30-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L30-L31) [modules/tasks/schemas.py:37-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L37-L40)

`TaskUpdate` applies similar checks to partial updates. `instants_must_be_aware` rejects naive `due_at` and `completed_at` values but still accepts explicit null to clear them. Explicit null is rejected for `title` and `status`. The guard named `TaskUpdate.due_fields_are_exclusive` rejects both due fields together, and a separate check rejects `entity_ids` that repeat values or exceed 100 items. A payload whose only set field is `expected_revision` is also rejected by a guard in the same class.
Sources: [modules/tasks/schemas.py:59-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L59-L65) [modules/tasks/schemas.py:70-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L81)

`TaskFilter.due_filters_must_be_aware` rejects naive filter datetimes. In `list_tasks`, a `ValidationError` raised while building `TaskFilter` is turned into an error response by the route. An invalid `filter.timezone`, which makes `ZoneInfo` raise `ZoneInfoNotFoundError` or `ValueError`, is also rejected.
Sources: [modules/tasks/schemas.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L166-L167) [modules/tasks/routes.py:99-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L99-L107) [modules/tasks/public.py:746-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L746-L747)

The REST layer maps service exceptions to responses in `_call`. A `TaskMissing` is re-raised for the not-found path, a `TaskConflict` is re-raised for revision or link conflicts, and a `ValueError` is re-raised as well.
Sources: [modules/tasks/routes.py:43-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L47) [modules/tasks/routes.py:48-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L55) [modules/tasks/routes.py:56-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L60)

Creation is guarded in `create_task_in_uow`. The call throws if the payload's `goal_id` does not match the target goal, if the idempotency key is empty or longer than 128 characters, or if `position` is outside 0 to 99. It also throws if a live task already matches the lookup. `validate_entity_references_for_write` throws when `entities.get_entity_refs` raises `LookupError`.
Sources: [modules/tasks/public.py:412-413](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L413) [modules/tasks/public.py:415-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L415-L426) [modules/tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365)

Updates pass through several guards. `update_task` throws when the task is missing, when `title` is null, when `completed_at` is set on a task whose next status is not `done`, or when both due fields are set. `_task_goal_locator` throws when the goal locator is missing or refers to a goal that no longer exists. `_require_update_revision` throws a `TaskConflict` when the goal link changed since the unlocked read, when `expected_revision` is stale (`stale_revision`), or when the revision has reached `MAX_REVISION` (`revision_exhausted`).
Sources: [modules/tasks/public.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L599-L600) [modules/tasks/public.py:613-614](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L613-L614) [modules/tasks/public.py:626-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L626-L629) [modules/tasks/public.py:537-544](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L537-L544) [modules/tasks/public.py:548-566](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L548-L566)

Deletion has its own checks in `delete_task`. The call throws when the task is missing and when a goal-less deletion finds no live task to act on. It also throws on a stale `expected_revision` and when the revision has reached `MAX_REVISION`. `detach_goal_tasks` throws when any affected row has reached `MAX_REVISION`.
Sources: [modules/tasks/public.py:795-802](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L795-L802) [modules/tasks/public.py:815-822](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L815-L822) [modules/tasks/public.py:823-828](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L823-L828) [modules/tasks/public.py:990-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L990-L991)

Reads and bulk operations are also bounded. `get_task` throws when the task is missing. `accepted_task_results` throws when more than 100 task IDs are passed. `linked_task_completion` throws when the list exceeds 100 IDs or contains duplicates. `validate_linked_tasks` throws when the IDs are over the limit or duplicated, when the fetched rows do not match the requested IDs, when a soft-deleted row is not in `allow_deleted_ids`, or when `allow_deleted_ids` is not a subset of the requested IDs.
Sources: [modules/tasks/public.py:680-681](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L680-L681) [modules/tasks/public.py:869-870](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L869-L870) [modules/tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917) [modules/tasks/public.py:942-945](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L942-L945) [modules/tasks/public.py:960-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L960-L965)

Export is checked by `export_page` and `validate_export_fences`. `export_page` throws when the owner does not match the actor, when `record_kind` is not `tasks`, when `limit` is outside 1 to 100, or when the owner does not exist. `validate_export_fences` throws when the owner does not match, when `record_kind` is wrong, or when more than 100 fences are supplied. Its other failures are reported as error results rather than raised. These cover an unavailable owner, a count that differs from `expected_snapshot_count`, and a record whose `created_at` or `updated_at` no longer matches its fence. The schema also limits `TaskExportPage.items` and `TaskExportPage.fences` to 100 each, and requires `TaskExportFence.content_digest` to be 64 lowercase hex characters.
Sources: [modules/tasks/public.py:154-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L154-L157) [modules/tasks/public.py:224-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L224-L229) [modules/tasks/public.py:240-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L240-L243) [modules/tasks/public.py:253-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L253-L256) [modules/tasks/schemas.py:113-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L113-L113) [modules/tasks/schemas.py:125-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L125-L126)

Seed admission is handled by `_admit_seed`, which runs before any demo rows are read or created. It raises `TypeError` when the scope is not an explicit workspace or internal job scope, and raises `ForbiddenError` when a workspace scope has a role other than `owner`. It also raises `TypeError` when the multi-workspace flag is not a boolean.
