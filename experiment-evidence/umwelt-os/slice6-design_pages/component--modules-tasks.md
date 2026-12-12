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

The Tasks Module (`modules/tasks`) is the server-side module for owner tasks. It handles task persistence, input validation, export, and the read and write paths. It exposes these through REST routes, agent tools, and a public facade that other modules call.
Sources: [modules/tasks/routes.py:1-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L1-L195) [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106)

In the repository, the module sits under `modules/` as the server-side counterpart to the web client's task code in `apps/web/src/modules/tasks`. The web `Task` type mirrors the same core fields but omits `workspace_id` and `deleted_at`. Other modules reach task behavior through `modules/tasks/public.py`, which is the facade for export and write paths.
Sources: [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23) [modules/tasks/routes.py:39-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L39-L60)

## Responsibilities

- Exposes protected REST routes under `/api/v1/tasks` for listing, creating, reading, updating, and deleting owner tasks. Each route delegates to the public service and maps domain errors to HTTP statuses through `_call`.
  Sources: [modules/tasks/routes.py:1-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L1-L195) [modules/tasks/routes.py:39-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L39-L60) [modules/tasks/routes.py:63-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L115)

- Updates and soft-deletes tasks under revision fences, so a write with a stale `expected_revision` is rejected. Updates and deletes also reconcile linked goal milestones through `reconcile_task_milestone`.
  Sources: [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665) [modules/tasks/public.py:776-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L776-L853)

- Creates tasks inside a caller's unit of work for goal plan acceptance. When an idempotency key is supplied, `create_task_in_uow` derives the task ID deterministically.
  Sources: [modules/tasks/public.py:390-445](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L390-L445)

- Validates input before persistence. `due_date` and `due_at` are mutually exclusive, entity IDs are limited to 100 unique values, deadline filters must be timezone-aware, and a patch must contain at least one mutation.
  Sources: [modules/tasks/schemas.py:34-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L34-L41) [modules/tasks/schemas.py:67-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L67-L82) [modules/tasks/schemas.py:162-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L162-L168)

- Produces bounded owner task export pages with per-record fences and a snapshot count. `validate_export_fences` rechecks those fences before publication.
  Sources: [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208) [modules/tasks/public.py:211-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L211-L262)

- Registers task agent tools on the `ToolRegistry`. The list tool is read-only, while create, update, complete, and delete are approval-gated write tools that delegate to the public service.
  Sources: [modules/tasks/tools.py:1-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L1-L234) [modules/tasks/tools.py:135-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L135-L234)

- Provides cross-module helpers for the goals module, including `linked_task_completion`, `accepted_task_results`, and `validate_linked_tasks`. These are scoped to the admitted workspace and bounded to 100 IDs.
  Sources: [modules/tasks/public.py:856-899](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L856-L899) [modules/tasks/public.py:902-928](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L902-L928) [modules/tasks/public.py:931-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L931-L965)

## Key Files and Symbols

`modules/tasks/public.py` is the main file in this component. It is the facade that other modules call for task export and write paths. It covers owner-scoped export pages with fence validation, task create and update with goal reconciliation, and read and filtered paginated queries. It also handles soft delete with revision fencing, linked and accepted task lookups, goal task detach, and a `TaskService` wrapper. Its key symbols are `export_page`, `validate_export_fences`, `_admit`, `_task_export_scope`, `_encode_task_export_cursor`, `_decode_task_export_cursor`, `_to_task_read`, and `create_task_in_uow`. It also lazily re-exports `register_task_tools`, and `list_due_within` serves the automations sweep.

Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125)

Export paging and fence checks are the most involved parts of the facade. `export_page` returns owner-scoped export pages, and `validate_export_fences` checks fences before a page is served. `_admit` gates access, `_task_export_scope` sets the export scope, and the `_encode_task_export_cursor` and `_decode_task_export_cursor` pair handles cursors. `_to_task_read` maps stored rows to the read model.

Sources: [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208)

Sources: [modules/tasks/public.py:211-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L211-L262)

`_current_entity_projection` keeps only entity links that still resolve through the knowledge module's entity read API. It calls `entities.get_entity_refs` for each linked entity ID. It skips any entity that raises `LookupError`, then removes duplicates while keeping order.

Sources: [modules/tasks/public.py:284-310](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L284-L310)

Sources: [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114)

Sources: [modules/tasks/public.py:132-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L132-L139)

`modules/tasks/seed.py` seeds fictional demo tasks into an owner's workspace. It skips rows that already exist. Its key symbols are `ensure_demo_tasks`, `_admit_seed`, and `_ws_id`. `_admit_seed` validates the workspace scope, and `_ws_id` derives stable per-workspace IDs. The file flushes new rows but does not commit the caller's transaction.

Sources: [modules/tasks/seed.py:1-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L1-L150)

Sources: [modules/tasks/seed.py:106-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L106-L150)

Sources: [modules/tasks/seed.py:17-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L17-L31)

Sources: [modules/tasks/seed.py:34-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L34-L36)

`modules/tasks/erasure.py` declares which database tables belong to the tasks module during account deletion. It registers the module's ORM models and exposes the table tuple to the erasure owner. It defines no named symbols in the available context.

Sources: [modules/tasks/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L1-L14)

`modules/tasks/__init__.py` is a one-line package file with no key symbols.

Sources: [modules/tasks/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/__init__.py#L1-L1)

## Interfaces and Dependencies

The module exposes five REST routes under `/api/v1/tasks`. Each route maps to one handler in `modules/tasks/routes.py`.

| Method | Path | Handler |
|---|---|---|
| GET | /api/v1/tasks | `list_tasks` |
| POST | /api/v1/tasks | `create_task` |
| GET | /api/v1/tasks/{task_id} | `get_task` |
| PATCH | /api/v1/tasks/{task_id} | `update_task` |
| DELETE | /api/v1/tasks/{task_id} | `delete_task` |

Sources: [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64), [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119), [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139), [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155), [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177)

The descriptor in `modules/tasks/descriptor.py` holds the module's metadata (id, version, dependencies, routes, events, tools) for core registration. It defines no functions and performs no I/O at import time, beyond creating a module-level descriptor instance.

Sources: [modules/tasks/descriptor.py:1-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L1-L41)

The module declares three event producers: `task.created`, `task.updated`, and `task.deleted`. These are declared only. No emit call for any of them was found, so the module does not currently publish these events at runtime.

Sources: [modules/tasks/descriptor.py:25-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L25-L25)

The public facade in `modules/tasks/public.py` exposes `detach_goal_tasks`. It detaches only the current workspace's tasks linked to a given goal, sets each task's `goal_id` to `None`, and increments each task's `revision`. Before it reads or changes rows, it takes the workspace lock through `_admit`. Other modules call this facade, so it is an interface, not just an internal helper.

Sources: [modules/tasks/public.py:968-994](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L968-L994)

`_admit` is a thin wrapper over `core.workspaces.admission.admit_scope`. It requires owner scope, labels scopes as "task workspace", treats admin viewers as read-only on locks, and captures or locks authorization before task and goal locks. It does not commit, so the caller owns the transaction and the lock ordering.

Sources: [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114)

## Data and State

The `tasks` table is persisted through the SQLAlchemy model `Task`. Each row is scoped to a `workspace_id` and carries an `owner_id`. Its `id` is a UUID with a `uuid7` default. Core fields include `title`, `description`, `status` (default `inbox`), `due_date`, `due_at`, `completed_at`, `goal_id`, and `entity_ids` (default `[]`). `revision` starts at 1, and `created_at` and `updated_at` default to `now()`. The model relates to an owner, to goals, and to workspaces. The web app mirrors the same fields in its `Task` type, but without `workspace_id` and `deleted_at`.
Sources: [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106) [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

Deletion is a soft delete. `delete_task` reads the task's `goal_id` first, then sets `deleted_at` to `datetime.now(UTC)` and does not remove the row. Every read path filters on `deleted_at IS NULL` and on the caller's `workspace_id`, so tombstoned tasks are invisible to the owner.
Sources: [modules/tasks/public.py:788-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L788-L794) [modules/tasks/public.py:831-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L832)

Creation runs in one transaction. `create_task` takes an access fence with a lock, locks the referenced goal IDs, and calls `create_task_in_uow`, which adds the row with `session.add(task)`. If the task has a goal, the goals module's `reconcile_task_milestone` is called. The change is then committed atomically with `commit_with_replay`, and the result is re-read through `get_task`.
Sources: [modules/tasks/public.py:448-484](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L448-L484) [modules/tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443)

Updates increment the `revision` counter on each change (`task.revision += 1`), which supports optimistic checks and export fence validation. Reads for listing, lookup, and export are made through `list_tasks`, `get_task`, `export_page`, and `validate_export_fences`. `list_tasks` returns a bounded page ordered by `created_at` and `id` descending, using an opaque cursor. Goal-link lookups use `_task_goal_locator`, which reads without locking so that goal locks can be taken before the task row.
Sources: [modules/tasks/public.py:736-773](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L736-L773) [modules/tasks/public.py:668-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L668-L684) [modules/tasks/public.py:525-545](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L525-L545) [modules/tasks/public.py:176-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L176-L183) [modules/tasks/public.py:245-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L245-L252) [modules/tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639)

Agent tools use the same public facade. The tool registrations call `create_task`, `update_task`, `delete_task`, and `list_tasks`, so writes made through agents follow the same persistence paths as REST writes.
Sources: [modules/tasks/tools.py:45-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L45-L45) [modules/tasks/tools.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L82-L82) [modules/tasks/tools.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L94-L94) [modules/tasks/tools.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L125-L125)

`entity_ids` are not stored as free-form data. Before a write, `validate_entity_references_for_write` resolves and locks the referenced entities through the knowledge module's public contract. Missing or unwriteable references are reported as a `ValueError`.
Sources: [modules/tasks/public.py:340-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L340-L365)

`ensure_demo_tasks` seeds fictional tasks with stable IDs per workspace. It checks for each seed by workspace, inserts only the missing rows, and calls `flush` without committing, leaving the transaction to the caller. Existing rows, including tombstoned ones, keep their content and revision.
Sources: [modules/tasks/seed.py:106-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L106-L150) [modules/tasks/seed.py:123-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L123-L128) [modules/tasks/seed.py:132-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L132-L147)

## Error Handling

Schema validators in `modules/tasks/schemas.py` reject malformed input before any write runs. `TaskCreate` requires a `title` of 1 to 500 characters and limits `description` to 10000 characters.

Sources: [modules/tasks/schemas.py:18-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L18-L19)

Instant fields must carry a timezone offset. `TaskCreate.due_at` raises "due_at must include a timezone offset", and `TaskFilter` rejects naive or offset-less due bounds. The shared instant validator also rejects naive `due_at` and `completed_at` values in `TaskUpdate`, while still allowing explicit null to clear them.

Sources: [modules/tasks/schemas.py:30-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L30-L31), [modules/tasks/schemas.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L63-L64), [modules/tasks/schemas.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L166-L167)

A task cannot have both a date-only and an instant deadline. `TaskCreate` and `TaskUpdate` reject a `due_date` and `due_at` supplied together, and the public write path repeats this check on the next values.

Sources: [modules/tasks/schemas.py:37-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L37-L38), [modules/tasks/schemas.py:76-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L76-L77), [modules/tasks/public.py:613-614](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L613-L614)

`TaskUpdate` rejects an empty patch, meaning one that contains only `expected_revision`. It also rejects an explicit null `title` or `status`, since neither can be cleared.

Sources: [modules/tasks/schemas.py:70-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L75)

The `entity_ids` list must contain no duplicates and at most 100 items. `validate_entity_references_for_write` converts a `LookupError` from the entity lookup into a rejection.

Sources: [modules/tasks/schemas.py:39-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L39-L40), [modules/tasks/schemas.py:78-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L78-L81), [modules/tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365)

`_require_update_revision` guards every update. It raises `TaskConflict` with reason `stale_revision` if the goal link changed since the unlocked read or if `expected_revision` does not match. It raises `TaskConflict` with reason `revision_exhausted` once the revision reaches `MAX_REVISION`. A missing locator for an existing task is also rejected.

Sources: [modules/tasks/public.py:548-566](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L548-L566), [modules/tasks/public.py:537-544](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L537-L544)

`delete_task` applies the same kinds of checks. It rejects a missing live task, whether found by lock or by goal, a stale `expected_revision`, and an exhausted revision counter.

Sources: [modules/tasks/public.py:795-802](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L795-L802), [modules/tasks/public.py:815-822](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L815-L822), [modules/tasks/public.py:823-828](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L823-L828)

Field-level rules on the update path also apply. `title` cannot be cleared, and `completed_at` is accepted only when the next status is `done`. Reading or reloading a task that no longer exists raises an error.

Sources: [modules/tasks/public.py:626-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L626-L629), [modules/tasks/public.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L599-L600), [modules/tasks/public.py:680-681](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L680-L681)

`create_task_in_uow` rejects an idempotency key that is empty or longer than 128 characters, a `position` outside 0 to 99, and a `goal_id` that differs from the payload. It also rejects a task ID that is already occupied.

Sources: [modules/tasks/public.py:412-413](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L413), [modules/tasks/public.py:415-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L415-L426)

Linked-task operations are bounded. `validate_linked_tasks` and the linked completion path reject more than 100 IDs or duplicate IDs. Validation also fails when a requested ID is missing, or when a tombstoned task is not in the allowed deleted set. A revision counter at the maximum blocks completion, and `accepted_task_results` caps its manifest at 100 task IDs.

Sources: [modules/tasks/public.py:942-945](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L942-L945), [modules/tasks/public.py:960-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L960-L965), [modules/tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917), [modules/tasks/public.py:990-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L990-L991), [modules/tasks/public.py:869-870](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L869-L870)

Export paging is validated in two stages. `export_page` rejects an owner that does not match the actor, a record kind other than `tasks`, a limit outside 1 to 100, and an owner that does not exist. `TaskExportPage` bounds the item and fence counts to 100, and its payload byte limits to 16777216. Each fence `content_digest` must match a 64-character lowercase hex pattern.

Sources: [modules/tasks/public.py:154-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L154-L157), [modules/tasks/public.py:224-225](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L224-L225), [modules/tasks/schemas.py:113-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L113-L113), [modules/tasks/schemas.py:121-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L121-L128)

`validate_export_fences` returns an error result instead of raising. It reports an unavailable owner, a snapshot count that changed, or a record whose `created_at` or `updated_at` no longer matches its fence.

Sources: [modules/tasks/public.py:226-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L226-L229), [modules/tasks/public.py:240-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L240-L243), [modules/tasks/public.py:253-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L253-L256)

`list_tasks` rejects a timezone that `ZoneInfo` cannot resolve. The REST route turns a `ValidationError` raised while building `TaskFilter` into a rejection.

Sources: [modules/tasks/public.py:746-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L746-L747), [modules/tasks/routes.py:99-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L99-L107)

The REST routes map domain exceptions to responses. `TaskMissing` and `TaskConflict` each have their own handler, and `ValueError` has a third.

Sources: [modules/tasks/routes.py:43-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L60)

`_admit_seed` checks the scope before it touches demo rows. It raises `TypeError` unless the scope is a `WorkspaceContext` or an `InternalJobScope`, and it raises `ForbiddenError` when a workspace context lacks the owner role. It also raises `TypeError` when the multi-workspace feature flag is not a boolean.

Sources: [modules/tasks/seed.py:17-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L17-L31)
