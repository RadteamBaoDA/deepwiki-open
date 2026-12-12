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

This component is the backend module for owner-scoped task management in the personal productivity web app. It lives under `modules/tasks/` and covers the task REST routes under `/api/v1/tasks`, agent tools, task persistence, validation, export, seeding, module registration, and task-related messaging through a public facade. Other modules, such as the goals backend and the web tasks UI, reach it through that facade rather than its internals.

Sources: [modules/tasks/routes.py:1-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L1-L195); [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125); [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106)

## Responsibilities

- Exposes owner task routes under `/api/v1/tasks` for listing, creating, reading, updating, and soft-deleting tasks, and translates domain exceptions into HTTP errors.
  Sources: [modules/tasks/routes.py:1-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L1-L195); [modules/tasks/routes.py:39-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L39-L60)

- Registers task agent tools: one read-only list tool and approval-gated create, update, complete, and delete tools that delegate to the tasks public service.
  Sources: [modules/tasks/tools.py:1-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L1-L234); [modules/tasks/tools.py:135-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L135-L234)

- Applies revision-fenced task updates and deletes, rejecting stale revisions with conflict errors that report the current revision.
  Sources: [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665); [modules/tasks/public.py:776-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L776-L853)

- Validates task input, including mutually exclusive due fields, non-clearable title and status, and the 100-entry limit on `entity_ids`.
  Sources: [modules/tasks/schemas.py:34-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L34-L41); [modules/tasks/schemas.py:67-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L67-L82)

- Coordinates goal links by locking goal rows before task rows, validating milestone task links, and reconciling goal milestones after task changes.
  Sources: [modules/tasks/public.py:368-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L368-L387); [modules/tasks/public.py:931-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L931-L965)

- Creates accepted-plan tasks inside a caller's unit of work, using deterministic IDs derived from the goal, idempotency key, and position, and returns accepted task results while excluding deleted or foreign IDs.
  Sources: [modules/tasks/public.py:390-445](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L390-L445); [modules/tasks/public.py:856-899](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L856-L899)

- Produces bounded, digest-checked export pages of owner tasks and revalidates ownership, deletion state, content digests, and snapshot counts before publication.
  Sources: [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208); [modules/tasks/public.py:211-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L211-L262)

## Key Files and Symbols

`modules/tasks/public.py` is the facade for the module's export and write paths. Its export side provides `export_page` and `validate_export_fences`, which serve owner-scoped export pages and check fences. `_admit`, `_task_export_scope`, `_encode_task_export_cursor`, and `_decode_task_export_cursor` handle admission and export cursors. `_to_task_read` maps stored tasks to read models, and `create_task_in_uow` creates tasks and reconciles them with goals. The file also lazily re-exports `register_task_tools`, provides `list_due_within` for the automations sweep, and includes a `TaskService` wrapper.
Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125)

`_current_entity_projection` in the same file filters a task's entity links before they are returned. For each entity ID, it asks the knowledge entities read API (`get_entity_refs`) whether the link still resolves. Links that raise `LookupError` are dropped, and the remaining IDs are de-duplicated while keeping their order.
Sources: [modules/tasks/public.py:284-310](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L284-L310)

`modules/tasks/seed.py` provides demo data. `ensure_demo_tasks` seeds fictional tasks into the owner's workspace and skips rows that already exist. `_admit_seed` validates the workspace scope, and `_ws_id` derives stable per-workspace IDs. New rows are flushed but not committed, so the caller controls the transaction.
Sources: [modules/tasks/seed.py:1-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L1-L150); [modules/tasks/seed.py:17-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L17-L36)

`modules/tasks/erasure.py` declares which database tables belong to the tasks module for account-deletion ownership. It registers the module's ORM models and exposes the table tuple to the erasure owner. The summary lists no function symbols for this file.
Sources: [modules/tasks/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L1-L14)

`modules/tasks/__init__.py` is a one-line package file. No key symbols are recorded for it.
Sources: [modules/tasks/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/__init__.py#L1-L1)

## Interfaces and Dependencies

The tasks module exposes five REST endpoints under `/api/v1/tasks`. Each is registered to a handler in `modules/tasks/routes.py`.

| Method and path | Handler |
|---|---|
| `POST /api/v1/tasks` | `create_task` |
| `GET /api/v1/tasks` | `list_tasks` |
| `GET /api/v1/tasks/{task_id}` | `get_task` |
| `PATCH /api/v1/tasks/{task_id}` | `update_task` |
| `DELETE /api/v1/tasks/{task_id}` | `delete_task` |

Sources: [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119), [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64), [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139), [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155), [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177)

The module publishes three task lifecycle events, each declared as a messaging producer: `task.created`, `task.updated`, and `task.deleted`. The module's descriptor in `modules/tasks/descriptor.py` declares its metadata, including its routes, events, and tools, for core registration.

Sources: [modules/tasks/descriptor.py:25-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L25-L25), [modules/tasks/descriptor.py:1-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L1-L41)

Other code reaches the module through its public facade in `modules/tasks/public.py`. The facade's `detach_goal_tasks` function unlinks a goal's tasks within the caller's workspace, sets each task's `goal_id` to empty, and increments each task's revision. It takes row locks and fails with `TaskConflict` if a revision counter has reached its limit.

Sources: [modules/tasks/public.py:968-994](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L968-L994)

The private `_admit` helper, which the facade uses to check scope before it takes locks, is a thin wrapper over `core.workspaces.admission.admit_scope`. It requires a task workspace scope, makes admin viewers read-only when locking, and leaves the transaction to the caller.

Sources: [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114)

## Data and State

The tasks module persists every task in the `tasks` table through the SQLAlchemy `Task` model. Each row carries a `workspace_id` and an `owner_id`, a UUID primary key that defaults to `uuid7`, and the task fields: `title`, `description`, `status` (default `inbox`), `due_date`, `due_at`, `completed_at`, `goal_id`, and `entity_ids` (default empty list). The row also holds `revision` (default 1), a nullable `deleted_at` tombstone, and `created_at` and `updated_at` timestamps. The model declares association relations to the owner, goals, and workspaces.
Sources: [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106)

The web client keeps a TypeScript mirror of the task shape in `Task`. It omits the server-only `workspace_id` and `deleted_at` fields, so the client sees only the fields it renders and edits.
Sources: [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

Task creation runs in `create_task`. It first admits the request with a lock, then locks the referenced goal IDs. `create_task_in_uow` adds the new `Task` to the session, and if a goal is linked, the goals public facade reconciles the task milestone. The function then commits through `commit_with_replay` and returns the task re-read through `get_task`. The agent tool `create_task` in `tools.py` reaches the same path.
Sources: [modules/tasks/public.py:448-484](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L448-L484)
Sources: [modules/tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443)
Sources: [modules/tasks/tools.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L82-L82)

Updates change the row in place and bump the `revision` counter at each change, which lets callers detect stale writes. Deletion is a soft delete. `delete_task` first reads the task's `goal_id`, then sets `deleted_at` to the current UTC time instead of removing the row. Every read path filters on `deleted_at IS NULL`, so tombstoned tasks disappear from the API while staying in the table.
Sources: [modules/tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639)
Sources: [modules/tasks/public.py:788-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L788-L794)
Sources: [modules/tasks/public.py:831-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L832)
Sources: [modules/tasks/public.py:831-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L831)
Sources: [modules/tasks/tools.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L94-L94)
Sources: [modules/tasks/tools.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L125-L125)

Reads are scoped to the caller's workspace and exclude deleted rows. `list_tasks` orders results by `created_at` and `id` descending and uses a cursor with a `limit + 1` probe to detect the next page. `get_task` returns one live task. `_task_goal_locator` reads the goal link without a row lock so that goal locks can be taken before the task row. The export path reads tasks page by page, and `validate_export_fences` re-reads a task to check its fence.
Sources: [modules/tasks/public.py:736-773](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L736-L773)
Sources: [modules/tasks/public.py:668-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L668-L684)
Sources: [modules/tasks/public.py:525-545](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L525-L545)
Sources: [modules/tasks/public.py:176-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L176-L183)
Sources: [modules/tasks/public.py:245-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L245-L252)
Sources: [modules/tasks/tools.py:45-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L45-L45)

Demo seeding is idempotent per workspace. `ensure_demo_tasks` derives a stable task ID for each seed, skips any ID already present in the workspace, and inserts only missing rows at revision 1. It flushes the session but never commits, leaving the transaction to the caller. Existing rows, including tombstones, keep their edits and revision.
Sources: [modules/tasks/seed.py:106-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L106-L150)
Sources: [modules/tasks/seed.py:123-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L123-L128)
Sources: [modules/tasks/seed.py:132-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L132-L147)

Entity references in `entity_ids` are not stored as task-owned data. Before a write, `validate_entity_references_for_write` asks the knowledge entities facade to lock the referenced canonical entities. Missing or deleted references raise a validation error.
Sources: [modules/tasks/public.py:340-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L340-L365)

## Error Handling

Input validation happens in three layers: Pydantic schemas reject malformed payloads, route handlers translate service exceptions, and service functions in `modules/tasks/public.py` guard persisted state. Schema constraints are checked first, so most malformed input never reaches the service layer.

Sources: [modules/tasks/schemas.py:18-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L18-L19) [modules/tasks/schemas.py:37-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L37-L40) [modules/tasks/schemas.py:49-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L49-L57) [modules/tasks/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L71) [modules/tasks/schemas.py:157-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L157-L168)

Task text and timing fields are bounded. `TaskCreate.title` must be 1 to 500 characters and `TaskCreate.description` is capped at 10000. `TaskUpdate.title` follows the same 1 to 500 rule. The `TaskCreate.due_at` and `TaskFilter.due_at_from` and `due_at_to` validators require a timezone offset, and the `due_at_must_be_aware` validator rejects naive instants. `TaskCreate` also rejects a payload that sets both `due_date` and `due_at`. `TaskCreate.entity_ids` is limited to 100 items. A `TaskUpdate` whose only field is `expected_revision` is rejected as an empty patch.

Sources: [modules/tasks/schemas.py:26-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L26-L32) [modules/tasks/schemas.py:37-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L37-L38) [modules/tasks/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L71) [modules/tasks/schemas.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L166-L167)

Filters and revision values have their own bounds. `TaskFilter.limit` must be between 1 and 100, `TaskFilter.cursor` is capped at 512 characters, `TaskFilter.q` at 300, and `TaskFilter.timezone` at 64. `TaskUpdate.expected_revision` must fall within 1 to 9007199254740991. The `delete_task` route applies the same revision range. The `list_tasks` route caps `cursor` at 512 characters and converts a `ValidationError` raised while building `TaskFilter` into a rejection.

Sources: [modules/tasks/schemas.py:57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L57) [modules/tasks/schemas.py:157-160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L157-L160) [modules/tasks/routes.py:80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L80) [modules/tasks/routes.py:99-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L99-L107) [modules/tasks/routes.py:183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L183)

Route handlers map service exceptions to responses. `TaskMissing` and `TaskConflict` are handled explicitly, and `ValueError` gets its own branch.

Sources: [modules/tasks/routes.py:43-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L47) [modules/tasks/routes.py:48-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L55) [modules/tasks/routes.py:56-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L60)

Service functions reject writes that would break task state. A title cannot be cleared, and `completed_at` may only be set when the next status is `done`. Due date and due instant are mutually exclusive on update. A task that is missing after load, or missing on get, raises an error. Locator checks in `delete_task` reject a task that is absent or no longer linked to the given goal.

Sources: [modules/tasks/public.py:613-614](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L613-L614) [modules/tasks/public.py:626-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L626-L629) [modules/tasks/public.py:537-544](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L537-L544) [modules/tasks/public.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L599-L600) [modules/tasks/public.py:680-681](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L680-L681) [modules/tasks/public.py:795-802](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L795-L802) [modules/tasks/public.py:815-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L815-L816)

Revision checks protect concurrent edits. `_require_update_revision` raises `TaskConflict` with `stale_revision` when the goal link has moved, when `expected_revision` does not match the stored revision, or with `revision_exhausted` when the revision has reached `MAX_REVISION`. `delete_task` applies the same stale-revision and exhausted-revision checks.

Sources: [modules/tasks/public.py:548-566](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L548-L566) [modules/tasks/public.py:817-828](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L817-L828)

Task creation rejects an invalid idempotency context. It fails if the key is missing, longer than 128 characters, or does not match the goal, or if the position is outside 0 to 99. It also fails if the task ID is already occupied. Reference validation converts a `LookupError` from entity lookup into a rejection.

Sources: [modules/tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365) [modules/tasks/public.py:412-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L426)

Export and batch operations apply their own limits. Export pages require an owner that exists, the `tasks` record kind, and a limit between 1 and 100. Fence validation returns an error instead of raising when the owner is unavailable, the record count has changed, or a record's timestamps no longer match the fence. `accepted_task_results` rejects more than 100 task IDs. Linked-task validation rejects more than 100 IDs or duplicate IDs, rejects IDs that are missing or deleted unless they are explicitly allowed as tombstones, and rejects batches containing a task at `MAX_REVISION`.

Sources: [modules/tasks/public.py:154-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L154-L157) [modules/tasks/public.py:226-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L226-L229) [modules/tasks/public.py:240-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L240-L256) [modules/tasks/public.py:869-870](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L869-L870) [modules/tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917) [modules/tasks/public.py:942-945](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L942-L945) [modules/tasks/public.py:960-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L960-L965) [modules/tasks/public.py:990-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L990-L991)

Seed admission runs before any demo rows are inspected or created. It rejects a missing or non-explicit scope, a workspace context whose role is not `owner`, and a multi-workspace feature flag that is not a boolean.

Sources: [modules/tasks/seed.py:21-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L21-L22) [modules/tasks/seed.py:23-24](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L23-L24) [modules/tasks/seed.py:25-26](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L25-L26)
