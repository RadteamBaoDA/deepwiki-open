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

The tasks module (`modules/tasks`) provides owner-scoped task management for the application. It covers create, read, update, and soft-delete operations, along with owner export, demo seeding, REST routes, agent tools, and validation DTOs. It also publishes task change events. Within the repository, it is a backend module that the wider system uses for the task side of owner planning. Its public facade is `modules/tasks/public.py`, and the module's REST routes sit under `/api/v1/tasks`.

Sources: [modules/tasks/models.py:1-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L1-L106), [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125), [modules/tasks/routes.py:1-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L1-L195)

The module's scope is limited to tasks. Goal behavior belongs to the goals module, and the web task screens are in a separate feature module under `apps/web/modules/tasks`. The tasks module keeps task-goal links consistent by validating linked goals, but it does not own goal lifecycle. It also declares which task tables are involved in account deletion, through `modules/tasks/erasure.py`.

Sources: [modules/tasks/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L1-L14), [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

## Responsibilities

- Manage owner-scoped tasks: create, read, list, update, and soft-delete, with revision-fenced updates and deletes.
- Expose protected REST routes under `/api/v1/tasks` and translate domain errors into HTTP responses.
- Keep task-goal links and entity references consistent by validating linked goals, milestone tasks, and tombstones.
- Produce bounded, paginated owner export pages with content digests, and validate those fences before publication.
- Register task agent tools: one read-only list tool and approval-gated create, update, complete, and delete tools.
- Seed demo tasks for development use.
- Publish task change events.

Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125) [modules/tasks/public.py:390-445](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L390-L445) [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665) [modules/tasks/public.py:776-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L776-L853) [modules/tasks/routes.py:39-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L39-L60) [modules/tasks/routes.py:63-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L115) [modules/tasks/public.py:931-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L931-L965) [modules/tasks/public.py:902-928](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L902-L928) [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208) [modules/tasks/public.py:211-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L211-L262) [modules/tasks/tools.py:42-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L42-L51) [modules/tasks/tools.py:74-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L74-L132) [modules/tasks/seed.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L34-L34)

## Key Files and Symbols

The module's most important code lives in a few files. `modules/tasks/public.py` is the facade for export and write paths, and it holds most of the behavior. `modules/tasks/seed.py` handles demo data, `modules/tasks/erasure.py` declares table ownership for account deletion, and `modules/tasks/__init__.py` is effectively empty.

| File | Role |
|------|------|
| `modules/tasks/public.py` | Facade for task export, create, update, read, delete, and lookup paths |
| `modules/tasks/seed.py` | Seeds fictional demo tasks into an owner's workspace |
| `modules/tasks/erasure.py` | Declares the module's ORM models and table tuple for account deletion |
| `modules/tasks/__init__.py` | Package marker with no exported logic |

Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125) [modules/tasks/seed.py:1-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L1-L150) [modules/tasks/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L1-L14) [modules/tasks/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/__init__.py#L1-L1)

The export and query path in `public.py` centers on these symbols:

- `export_page` returns owner-scoped export pages, and `validate_export_fences` checks the fence values that guard them.
- `_admit` and `_task_export_scope` gate and scope export access.
- `_encode_task_export_cursor` and `_decode_task_export_cursor` handle pagination cursors.
- `_to_task_read` converts stored rows into the read model.

Sources: [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208) [modules/tasks/public.py:211-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L211-L262)

The write and lookup path uses these symbols:

- `create_task_in_uow` creates tasks and reconciles goal links within the unit of work.
- `TaskService` is a wrapper around the facade's write and read operations.
- `list_due_within` is a helper that serves the automations sweep.
- `_current_entity_projection` keeps only entity links that still resolve through the knowledge entities read API. It skips any entity that raises `LookupError` and removes duplicate IDs.

Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125) [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114) [modules/tasks/public.py:132-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L132-L139) [modules/tasks/public.py:284-310](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L284-L310)

The seed path is handled by `ensure_demo_tasks`, which skips existing rows. It relies on two helpers: `_admit_seed`, which validates the workspace scope, and `_ws_id`, which derives stable per-workspace IDs. New rows are flushed but not committed, so the caller controls the transaction.

Sources: [modules/tasks/seed.py:1-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L1-L150) [modules/tasks/seed.py:17-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L17-L31) [modules/tasks/seed.py:34-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L34-L36) [modules/tasks/seed.py:106-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L106-L150)

## Interfaces and Dependencies

The tasks module exposes five REST routes under `/api/v1/tasks`. Each route maps to a handler in `modules/tasks/routes.py`:

- `POST /api/v1/tasks` calls `create_task`.
- `GET /api/v1/tasks` calls `list_tasks`.
- `GET /api/v1/tasks/{task_id}` calls `get_task`.
- `PATCH /api/v1/tasks/{task_id}` calls `update_task`.
- `DELETE /api/v1/tasks/{task_id}` calls `delete_task`.

Sources: [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119), [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64), [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139), [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155), [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177)

The module publishes three events from `modules/tasks/descriptor.py`, one for each task change: `task.created`, `task.updated`, and `task.deleted`. They are emitted through the producer bindings `tasks.emit.task.created`, `tasks.emit.task.updated`, and `tasks.emit.task.deleted`.

Sources: [modules/tasks/descriptor.py:25-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L25-L25)

The module's descriptor declares its id, version, dependencies, routes, events, and tools. Core registration reads this descriptor. Importing the descriptor performs no I/O beyond creating a module-level instance.

Sources: [modules/tasks/descriptor.py:1-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L1-L41)

The public facade function `detach_goal_tasks` is an entry point for goal-related flows. It takes `session`, `goal_id`, and `scope`, and it detaches only the linked tasks in the caller's workspace. It locks those task rows, clears `goal_id` on each one, and increments each task's `revision`. If any linked task has reached `MAX_REVISION`, it raises `TaskConflict` with the code `revision_exhausted`.

Sources: [modules/tasks/public.py:968-994](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L968-L994)

Access checks go through the private `_admit` wrapper. It delegates to `core.workspaces.admission.admit_scope` with the label "task workspace" and sets admin viewers to read-only when a lock is taken. The wrapper does not commit, so the caller owns the transaction and the lock order.

Sources: [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114)

## Data and State

The module persists tasks in the `tasks` table through the SQLAlchemy `Task` model. Each row is scoped to a `workspace_id` and an `owner_id`, and carries `title`, `description`, `status` (default `inbox`), `due_date`, `due_at`, `completed_at`, `goal_id`, `entity_ids` (default `[]`), `revision` (default 1), `deleted_at`, and timestamps. The model declares association relations to the owner, goals, and workspaces. [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106) [modules/tasks/models.py:1-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L1-L106)

Sources: [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106) [modules/tasks/models.py:1-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L1-L106)

The web client mirrors this shape in the `Task` type, but that mirror has no `workspace_id` or `deleted_at` field and types `revision` as a plain number. [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

Sources: [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

`create_task` admits the caller under a lock, locks any referenced goal IDs, and inserts the row through `create_task_in_uow`, which adds the task with `session.add`. If a goal is linked, it calls the goals module to reconcile the milestone. The function then commits atomically through `commit_with_replay` and re-reads the result with `get_task`. The agent tool `create_task` routes into this same public function. [modules/tasks/public.py:448-484](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L448-L484) [modules/tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443) [modules/tasks/tools.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L82-L82)

Sources: [modules/tasks/public.py:448-484](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L448-L484) [modules/tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443) [modules/tasks/tools.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L82-L82)

Updates go through `update_task`, which increments `revision` on each change (`task.revision += 1`). The agent tool `update_task` uses this path. [modules/tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639) [modules/tasks/tools.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L94-L94)

Sources: [modules/tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639) [modules/tasks/tools.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L94-L94)

Deletion is a soft delete. `delete_task` reads the task's `goal_id`, then sets `deleted_at` to `datetime.now(UTC)` rather than removing the row. Every live-read path filters on `deleted_at IS NULL`, including `list_tasks`, `get_task`, and the goal locator `_task_goal_locator`, so tombstoned rows are invisible to owners. [modules/tasks/public.py:788-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L788-L794) [modules/tasks/public.py:831-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L832) [modules/tasks/public.py:831-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L831) [modules/tasks/public.py:668-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L668-L684) [modules/tasks/public.py:525-545](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L525-L545) [modules/tasks/tools.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L125-L125)

Sources: [modules/tasks/public.py:788-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L788-L794) [modules/tasks/public.py:831-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L832) [modules/tasks/public.py:831-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L831) [modules/tasks/public.py:668-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L668-L684) [modules/tasks/public.py:525-545](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L525-L545) [modules/tasks/tools.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L125-L125)

Reads use a bounded keyset-paginated query. `list_tasks` orders by `created_at` and `id` descending, fetches `limit + 1` rows to detect a next page, and computes local-day boundaries from the caller's IANA timezone. Export paging (`export_page`) and fence validation (`validate_export_fences`) also read tasks directly from the table. [modules/tasks/public.py:736-773](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L736-L773) [modules/tasks/public.py:176-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L176-L183) [modules/tasks/public.py:245-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L245-L252) [modules/tasks/tools.py:45-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L45-L45)

Sources: [modules/tasks/public.py:736-773](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L736-L773) [modules/tasks/public.py:176-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L176-L183) [modules/tasks/public.py:245-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L245-L252) [modules/tasks/tools.py:45-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L45-L45)

Demo seeding (`ensure_demo_tasks`) inserts fictional tasks whose IDs are stable per workspace. It skips any existing row in the same workspace, including tombstoned rows, and returns created and existing counts. It flushes but never commits, leaving the transaction to the caller. [modules/tasks/seed.py:106-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L106-L150) [modules/tasks/seed.py:123-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L123-L128) [modules/tasks/seed.py:132-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L132-L147)

Sources: [modules/tasks/seed.py:106-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L106-L150) [modules/tasks/seed.py:123-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L123-L128) [modules/tasks/seed.py:132-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L132-L147)

The schema module holds pure Pydantic v2 DTOs with no I/O. It enforces timezone-aware datetimes and mutually exclusive due fields. Referenced entity IDs are locked and validated for write through the knowledge entities module, and failures surface as `ValueError`. [modules/tasks/schemas.py:1-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L1-L176) [modules/tasks/public.py:340-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L340-L365)

Sources: [modules/tasks/schemas.py:1-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L1-L176) [modules/tasks/public.py:340-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L340-L365)

## Error Handling

Input is rejected at the schema layer first. `TaskCreate` requires a `title` of 1 to 500 characters and caps `description` at 10000 characters. Its `due_at` must carry a timezone offset, enforced by `due_at_must_be_aware`, and `entity_ids` must be unique and contain at most 100 items. `TaskCreate` also rejects a payload that sets both `due_date` and `due_at`.

Sources: [modules/tasks/schemas.py:18-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L18-L19) [modules/tasks/schemas.py:26-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L26-L32) [modules/tasks/schemas.py:37-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L37-L40)

`TaskUpdate` rejects an empty patch, meaning one whose only set field is `expected_revision`. It also rejects an explicit null for `title` or `status`, rejects `due_date` and `due_at` set together, and applies the same uniqueness and 100-item limit to `entity_ids`. The shared `instants_must_be_aware` validator rejects naive `due_at` and `completed_at` values but allows an explicit null, which clears the field. `TaskFilter` applies the awareness check to its due filters.

Sources: [modules/tasks/schemas.py:59-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L59-L65) [modules/tasks/schemas.py:70-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L81) [modules/tasks/schemas.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L166-L167)

The domain layer adds guards that depend on the stored state. `title` cannot be cleared, and `completed_at` may only be set when the next status is `done`. A merged update that would hold both `due_date` and `due_at` is rejected. If a task is missing after it was loaded, the operation fails.

Sources: [modules/tasks/public.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L599-L600) [modules/tasks/public.py:613-614](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L613-L614) [modules/tasks/public.py:626-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L626-L629)

Updates are guarded by `_require_update_revision`. It raises `TaskConflict` with the code `stale_revision` if the goal link changed since the unlocked read, or if `expected_revision` differs from the stored revision. It raises `TaskConflict` with `revision_exhausted` once the revision reaches `MAX_REVISION`. Each conflict carries the task's current revision so the caller can retry.

Sources: [modules/tasks/public.py:548-566](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L548-L566)

Deletion has its own guards. It fails when the task is missing under the row lock, when the task is missing for a given goal, when `expected_revision` is stale, or when the revision is exhausted.

Sources: [modules/tasks/public.py:795-802](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L795-L802) [modules/tasks/public.py:815-828](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L815-L828)

Creation rejects an idempotency key that is empty, longer than 128 characters, or inconsistent with the payload's `goal_id`, and rejects a `position` outside 0 to 99. It also rejects a create whose task ID is already occupied.

Sources: [modules/tasks/public.py:412-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L426)

Entity references are checked before a write. If the entity lookup raises `LookupError`, the write is rejected. Linked-task validation rejects more than 100 IDs or duplicate IDs. It also rejects a set of linked tasks that does not match the stored rows, and rejects deleted tasks unless they were explicitly allowed. Accepted-result manifests are limited to 100 task IDs.

Sources: [modules/tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365) [modules/tasks/public.py:869-870](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L869-L870) [modules/tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917) [modules/tasks/public.py:942-945](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L942-L945) [modules/tasks/public.py:960-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L960-L965)

Reads also reject bad input. `list_tasks` fails when the filter's timezone cannot be resolved by `ZoneInfo`. `get` fails when the task is not found.

Sources: [modules/tasks/public.py:680-681](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L680-L681) [modules/tasks/public.py:746-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L746-L747)

Export paging rejects a request for the wrong owner, a record kind other than `tasks`, or a limit outside 1 to 100. It also rejects an owner that does not exist. Schema bounds cap `items` and `fences` at 100 each, and `max_payload_bytes` at 16777216. `content_digest` must match a 64-character lowercase hex pattern. Fence validation does not raise. It returns an error when the owner is unavailable, when the observed count differs from `expected_snapshot_count`, or when a record's timestamps changed.

Sources: [modules/tasks/public.py:154-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L154-L157) [modules/tasks/public.py:226-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L226-L229) [modules/tasks/public.py:240-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L240-L256) [modules/tasks/schemas.py:113-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L113-L128)

Route handlers translate domain exceptions into responses. `TaskMissing`, `TaskConflict`, and `ValueError` are each caught and handled. A `ValidationError` raised while building `TaskFilter` in `list_tasks` is handled separately.

Sources: [modules/tasks/routes.py:43-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L60) [modules/tasks/routes.py:99-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L99-L107)

Demo seeding is guarded by `_admit_seed`, which runs before any demo rows are inspected or created. It raises `TypeError` for a scope that is neither a `WorkspaceContext` nor an `InternalJobScope`, and raises `ForbiddenError` when a workspace caller is not the owner. It raises `TypeError` when the multi-workspace feature flag is not a boolean.

Sources: [modules/tasks/seed.py:17-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L17-L31)
