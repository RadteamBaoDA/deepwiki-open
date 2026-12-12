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

The Tasks Module (`modules/tasks`) provides owner-scoped task management. It covers creating, reading, updating, and soft-deleting tasks, along with export, filtered listing, REST routes, agent tools, demo seeding, and persistence and validation. Updates and deletes require the caller's current revision, so stale writes are rejected.
Sources: [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665); [modules/tasks/public.py:776-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L776-L853)

The module's facade is `modules/tasks/public.py`. Most of the export and write logic lives there, including `export_page` and `validate_export_fences`. Its REST routes are defined in `modules/tasks/routes.py`, and its persistence model, the `Task` class mapped to the `tasks` table, is in `modules/tasks/models.py`. The repository uses a modular monorepo layout with per-feature modules that expose public surfaces, and this module follows that pattern.
Sources: [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106)

Goal management is documented on the Goals Module page, and the web-side feature that calls these tasks is documented on the Web Tasks Feature page. The text does not describe the function of the `apps/web` component beyond it being a user-interface component.
Sources: [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665)

## Responsibilities

- Creates, reads, updates, and soft-deletes owner-scoped tasks. Updates and deletes require the caller's current revision (`update_task`, `delete_task`).
  Sources: [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665); [modules/tasks/public.py:776-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L776-L853)

- Creates tasks inside a caller's unit of work, so goal acceptance can add server-identified tasks under its own fence (`create_task_in_uow`).
  Sources: [modules/tasks/public.py:390-445](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L390-L445)

- Lists tasks with status, view, goal, entity, date, and text filters, and lists due-soon tasks (`list_tasks`, `list_due_within`).
  Sources: [modules/tasks/routes.py:63-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L115); [modules/tasks/public.py:1075-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1075-L1075)

- Produces bounded export pages with content digests and validates their fences before publication (`export_page`, `validate_export_fences`).
  Sources: [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208); [modules/tasks/public.py:211-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L211-L262)

- Exposes protected REST routes under `/api/v1/tasks` and maps domain exceptions to HTTP statuses (`_call`).
  Sources: [modules/tasks/routes.py:39-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L39-L60); [modules/tasks/routes.py:118-135](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L135); [modules/tasks/routes.py:154-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L173); [modules/tasks/routes.py:176-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L195)

- Registers agent tools: one read-only list tool, and approval-gated create, update, complete, and delete tools (`register_task_tools`).
  Sources: [modules/tasks/tools.py:1-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L1-L234); [modules/tasks/tools.py:42-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L42-L51); [modules/tasks/tools.py:74-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L74-L132)

- Validates request payloads, such as mutually exclusive due fields, unique entity IDs, and non-clearable titles and statuses (`TaskCreate`, `TaskUpdate`, `TaskFilter`).
  Sources: [modules/tasks/schemas.py:34-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L34-L41); [modules/tasks/schemas.py:67-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L67-L82); [modules/tasks/schemas.py:162-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L162-L168)

- Seeds demo tasks for local use (`ensure_demo_tasks`).
  Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125); [modules/tasks/seed.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L34-L34)

## Key Files and Symbols

`modules/tasks/public.py` is the module's facade. It holds most of the logic for export and write paths. Its key symbols are `export_page` and `validate_export_fences`, which handle owner-scoped export pages with fence validation. `_admit`, `_task_export_scope`, `_encode_task_export_cursor`, and `_decode_task_export_cursor` support admission and cursor handling for those exports. `_to_task_read` and `create_task_in_uow` cover task reads and creation. The file also provides a lazy re-export of `register_task_tools`, along with the `TaskService` wrapper.

Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125); [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208); [modules/tasks/public.py:211-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L211-L262); [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114); [modules/tasks/public.py:132-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L132-L139)

Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125)

The same facade implements task update and create with goal reconciliation, validated entity and goal references, and read and filtered paginated queries. It also handles soft delete with revision fencing, linked and accepted task lookups, and goal task detach. The `list_due_within` helper serves the automations sweep.

`_current_entity_projection` (in `modules/tasks/public.py`) filters a task's `entity_ids` so that only links still resolving through the knowledge entities read API remain. It calls `get_entity_refs` for each ID, skips any ID that raises `LookupError`, and removes duplicates while preserving order.

Sources: [modules/tasks/public.py:284-310](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L284-L310)

`modules/tasks/seed.py` seeds fictional demo tasks into the owner's workspace and skips rows that already exist. Its key symbol is `ensure_demo_tasks`, which is the entry point for seeding. `_admit_seed` validates the workspace scope before seeding, and `_ws_id` derives stable per-workspace IDs. New rows are flushed without committing the caller's transaction.

Sources: [modules/tasks/seed.py:1-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L1-L150); [modules/tasks/seed.py:106-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L106-L150); [modules/tasks/seed.py:17-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L17-L31); [modules/tasks/seed.py:34-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L34-L36)

`modules/tasks/erasure.py` declares which database tables belong to the tasks module for account-deletion ownership. It registers the module's ORM models and exposes the table tuple to the erasure owner. It defines no named functions.

Sources: [modules/tasks/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L1-L14)

`modules/tasks/__init__.py` is a one-line package file with no symbols of its own.

Sources: [modules/tasks/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/__init__.py#L1-L1)

## Interfaces and Dependencies

The module exposes five REST routes under `/api/v1/tasks`. Each route is bound to a handler in `modules/tasks/routes.py`:

| Method | Path | Handler |
|---|---|---|
| POST | /api/v1/tasks | `create_task` |
| GET | /api/v1/tasks | `list_tasks` |
| GET | /api/v1/tasks/{task_id} | `get_task` |
| PATCH | /api/v1/tasks/{task_id} | `update_task` |
| DELETE | /api/v1/tasks/{task_id} | `delete_task` |

Sources: [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119) [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64) [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139) [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155) [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177)

The module declares three messaging producer topics in its descriptor: `task.created`, `task.updated`, and `task.deleted`. These are declared only. No emit call for them was found, so the module publishes no events at runtime.

Sources: [modules/tasks/descriptor.py:25-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L25-L25) [modules/tasks/descriptor.py:1-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L1-L41)

The module's descriptor metadata (id, version, dependencies, routes, events, tools) is what core uses for registration. Importing the descriptor performs no I/O beyond creating a module-level instance.

Sources: [modules/tasks/descriptor.py:1-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L1-L41)

`detach_goal_tasks` in `modules/tasks/public.py` is a public module function. It detaches only the current workspace's tasks linked to a given goal. It first calls `_admit` with a lock, then selects the matching tasks with `FOR UPDATE`. If any task's revision has reached `MAX_REVISION`, it raises `TaskConflict("revision_exhausted", ...)`. Otherwise it sets each task's `goal_id` to `None` and increments its `revision`.

Sources: [modules/tasks/public.py:968-994](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L968-L994)

`_admit` is a private wrapper around `core.workspaces.admission.admit_scope`. It passes the `task workspace` scope label and sets admin viewers to read-only on lock. It does not commit, so the caller owns the transaction and the lock ordering.

Sources: [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114)

## Data and State

The `Task` persistence model maps to the `tasks` table. Its columns are `workspace_id`, `id` (UUID, default `uuid7`), `owner_id`, `title`, `description`, `status` (default `inbox`), `due_date`, `due_at`, `completed_at`, `goal_id`, `entity_ids` (default `[]`), `revision` (default `1`), `deleted_at`, `created_at`, and `updated_at`. The model declares association relations to the owner, goals, and workspaces.
Sources: [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106)

The web client mirrors the task shape as a `Task` type with the same core fields. It declares no relations, so the browser holds a read-side copy and does not persist tasks itself.
Sources: [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

The module's data effects are summarized below.

| Operation | Access | Via | Location |
|---|---|---|---|
| `create_task_in_uow` | read, then create | `session.scalar`, then `session.add(task)` | `modules/tasks/public.py:416-421`, `:443-443` |
| `update_task` | update | `task.revision += 1` | `modules/tasks/public.py:639-639` |
| `delete_task` | read, then update | `session.scalar`, then `deleted_at` assignment | `modules/tasks/public.py:788-794`, `:831-832` |
| `list_tasks` | read | `session.scalars` | `modules/tasks/public.py:760-760` |
| `export_page` | read | `session.scalars` | `modules/tasks/public.py:176-183` |
| `validate_export_fences` | read | `session.scalar` | `modules/tasks/public.py:245-252` |
| `ensure_demo_tasks` | read, then create | `session.scalar`, then `session.add` | `modules/tasks/seed.py:123-128`, `:132-147` |

Creation is atomic. `create_task` takes an access fence with `lock=True` and locks the referenced goal IDs. It then calls `create_task_in_uow`, which adds the new `Task` row. If the task links to goals, the goals module reconciles the milestone. The function then commits through `commit_with_replay` and re-reads the task with `get_task`.
Sources: [modules/tasks/public.py:448-484](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L448-L484)

Sources: [modules/tasks/public.py:416-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L416-L421), [modules/tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443), [modules/tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639), [modules/tasks/public.py:788-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L788-L794), [modules/tasks/public.py:831-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L832), [modules/tasks/public.py:760-760](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L760-L760), [modules/tasks/public.py:176-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L176-L183), [modules/tasks/public.py:245-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L245-L252), [modules/tasks/seed.py:123-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L123-L128), [modules/tasks/seed.py:132-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L132-L147)

Each update increments `revision` on the row, which is the basis for optimistic revision checks. Deletion is a soft delete. `delete_task` sets `deleted_at` to the current UTC time rather than removing the row, and this tombstone is the only state transition the rule set records for `Task`.
Sources: [modules/tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639), [modules/tasks/public.py:831-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L831)

Reads exclude tombstones. `get_task` and `list_tasks` both filter on `Task.deleted_at.is_(None)` and on the caller's `workspace_id`, so an owner never sees rows from another workspace or soft-deleted rows. `list_tasks` pages with keyset pagination ordered by `created_at` descending and `id` descending. It fetches `limit + 1` rows to decide whether a `next_cursor` is needed.
Sources: [modules/tasks/public.py:668-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L668-L684), [modules/tasks/public.py:736-773](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L736-L773)

Goal linkage is read ahead of locking. `_task_goal_locator` reads `goal_id` without a row lock, so goal locks can be taken before the task row is locked. It raises `TaskMissing` when no live task exists in the workspace.
Sources: [modules/tasks/public.py:525-545](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L525-L545)

Entity references in `entity_ids` are not stored as free text. `validate_entity_references_for_write` delegates to the knowledge entities public contract with `for_write=True`, which locks the referenced rows. Missing or unwritable references surface as a `ValueError`.
Sources: [modules/tasks/public.py:340-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L340-L365)

Validation is separate from persistence. The Pydantic v2 schemas in `schemas.py` perform no I/O. They enforce timezone-aware datetimes, mutually exclusive due fields, entity ID limits, and field constraints for create, update, read, export, and filter inputs.
Sources: [modules/tasks/schemas.py:1-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L1-L176)

Demo seeding is idempotent per workspace. `ensure_demo_tasks` looks up each seed by its workspace-scoped ID and skips existing rows, whether live or tombstoned, so their edits and revisions are preserved. New rows start at `revision=1`. The function flushes its inserts but never commits, leaving the transaction to the caller.
Sources: [modules/tasks/seed.py:106-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L106-L150)

## Error Handling

Pydantic schemas reject malformed input before any service code runs. `TaskCreate` caps `title` at 1 to 500 characters and `description` at 10000 characters.
Sources: [modules/tasks/schemas.py:18-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L18-L19)

Sources: [modules/tasks/schemas.py:30-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L30-L31)

`TaskCreate.due_fields_are_exclusive` rejects a payload that sets both `due_date` and `due_at`. It also rejects duplicate `entity_ids` and lists longer than 100 entries.
Sources: [modules/tasks/schemas.py:37-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L37-L38) [modules/tasks/schemas.py:39-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L39-L40)

`TaskUpdate.instants_must_be_aware` applies the same timezone check to `due_at` and `completed_at`. An explicit null is allowed and clears the field.
Sources: [modules/tasks/schemas.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L63-L64)

`TaskUpdate` rejects a payload with no fields other than `expected_revision`. It also rejects a null `title` or `status`, a payload that sets both `due_date` and `due_at`, and an invalid `entity_ids` list.
Sources: [modules/tasks/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L71) [modules/tasks/schemas.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L72-L73) [modules/tasks/schemas.py:74-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L74-L75) [modules/tasks/schemas.py:76-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L76-L77) [modules/tasks/schemas.py:78-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L78-L81)

`TaskFilter.due_filters_must_be_aware` rejects naive datetime filters. `list_tasks` also rejects a filter whose `timezone` cannot be resolved by `ZoneInfo`, and the routes map the resulting `ValidationError` to a client error.
Sources: [modules/tasks/schemas.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L166-L167) [modules/tasks/public.py:746-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L746-L747) [modules/tasks/routes.py:99-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L99-L107)

The export page schemas cap `items` and `fences` at 100 entries. `TaskExportFence.content_digest` must match a 64-character lowercase hexadecimal pattern.
Sources: [modules/tasks/schemas.py:113-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L113-L113) [modules/tasks/schemas.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L125-L125) [modules/tasks/schemas.py:126-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L126-L126)

Service-level guards in `update_task` reject a missing task, a null `title`, a `completed_at` value on a task whose next status is not `done`, and a due date and due instant set together.
Sources: [modules/tasks/public.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L599-L600) [modules/tasks/public.py:626-627](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L626-L627) [modules/tasks/public.py:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L628-L629) [modules/tasks/public.py:613-614](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L613-L614)

`_task_goal_locator` raises when the goal locator is missing and no live goal matches. `_require_update_revision` raises `TaskConflict` when the goal link moved since the unlocked read, when the revision is stale, or when the revision has reached `MAX_REVISION`. The conflict carries the current revision so the caller can retry.
Sources: [modules/tasks/public.py:537-544](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L537-L544) [modules/tasks/public.py:548-566](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L548-L566)

`delete_task` raises when the task is missing, when a goal-less delete finds no live task, when `expected_revision` does not match, or when the revision is exhausted. `get_task` raises when the task is missing.
Sources: [modules/tasks/public.py:795-802](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L795-L802) [modules/tasks/public.py:815-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L815-L816) [modules/tasks/public.py:817-822](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L817-L822) [modules/tasks/public.py:823-828](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L823-L828) [modules/tasks/public.py:680-681](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L680-L681)

`detach_goal_tasks` raises when any affected row has reached `MAX_REVISION`.
Sources: [modules/tasks/public.py:990-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L990-L991)

`TaskConflict`, `TaskMissing`, and `ValueError` are translated by the route guards in `_call`. `TaskConflict` and `TaskMissing` are re-raised as HTTP-level failures, and `ValueError` is re-raised after mapping.
Sources: [modules/tasks/routes.py:43-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L47) [modules/tasks/routes.py:48-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L55) [modules/tasks/routes.py:56-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L60)

`create_task_in_uow` rejects a payload whose `goal_id` differs from the target goal, an empty or over-long idempotency key (over 128 characters), or a `position` outside 0 to 99. It also rejects a duplicate task that already exists for the same key.
Sources: [modules/tasks/public.py:412-413](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L413) [modules/tasks/public.py:415-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L415-L426)

`validate_linked_tasks` and `linked_task_completion` reject more than 100 task IDs or duplicate IDs. `validate_linked_tasks` also rejects a set of IDs that does not match the stored rows, or any soft-deleted row that is not in `allow_deleted_ids`.
Sources: [modules/tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365) [modules/tasks/public.py:942-943](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L942-L943) [modules/tasks/public.py:944-945](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L944-L945) [modules/tasks/public.py:960-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L960-L965) [modules/tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917)

`accepted_task_results` raises when more than 100 task IDs are passed.
Sources: [modules/tasks/public.py:869-870](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L869-L870)

`export_page` raises when the owner, record kind, or page limit is invalid, or when the owner does not exist. The goals module applies the same limit check for `goals`.
Sources: [modules/tasks/public.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L154-L155) [modules/tasks/public.py:156-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L156-L157) [modules/goals/public.py:173-174](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L173-L174)

`validate_export_fences` raises when the owner or record kind is wrong, or when more than 100 fences are supplied. Count and owner mismatches, and changed rows, make it return an error result instead of raising. Its exit is a return, so the caller receives the result and nothing is thrown.
Sources: [modules/tasks/public.py:224-225](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L224-L225) [modules/tasks/public.py:226-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L226-L229) [modules/tasks/public.py:240-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L240-L243) [modules/tasks/public.py:253-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L253-L256) [modules/goals/public.py:247-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L247-L250)

`_admit_seed` gates demo seeding. It rejects a scope that is neither a `WorkspaceContext` nor an `InternalJobScope`, a non-owner workspace role, and a multi-workspace flag that is not a boolean. Only after these checks does it run the workspace read-access fence.
Sources: [modules/tasks/seed.py:17-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L17-L31) [modules/tasks/seed.py:21-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L21-L22) [modules/tasks/seed.py:23-24](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L23-L24) [modules/tasks/seed.py:25-26](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L25-L26)
