# Tasks Server Module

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

The tasks server module implements owner-scoped task management for the web app. It serves protected REST routes under `/api/v1/tasks`, persists tasks, validates request shape and due-date rules, registers agent tools, seeds demo data, and registers with core through its public facade. It also answers bounded task lookups that the goals module uses for milestones and accepted plans.

Sources: [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208); [modules/tasks/routes.py:39-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L39-L60); [modules/tasks/public.py:856-928](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L856-L928); [modules/tasks/tools.py:42-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L42-L51)

In the repository, the module sits at `modules/tasks/` under the top-level `modules/` directory, which holds server feature modules. This run covers two of the 23 folders there (goals and tasks). The web UI counterpart is at `apps/web/src/modules/tasks`, and it is separate from this server module.

Sources: [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208); [modules/tasks/seed.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py); [modules/tasks/erasure.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py); [modules/tasks/__init__.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/__init__.py)

## Responsibilities

- Exposes owner-scoped task reads and writes through the public facade, including `export_page` for bounded owner task pages. Sources: [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208)
- Serves protected REST routes under `/api/v1/tasks` (`list_tasks`, `create_task`, `get_task`, `update_task`, `delete_task`), and translates domain exceptions to HTTP statuses in `_call`. Sources: [modules/tasks/routes.py:39-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L39-L60); [modules/tasks/routes.py:63-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L115); [modules/tasks/routes.py:118-135](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L135); [modules/tasks/routes.py:154-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L173); [modules/tasks/routes.py:176-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L195)
- Creates tasks inside a caller's unit of work with server-generated identity through `create_task_in_uow`. Sources: [modules/tasks/public.py:390-445](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L390-L445)
- Applies revision-fenced updates and soft deletes, with coherent due and completion transitions in `update_task` and `delete_task`. Sources: [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665); [modules/tasks/public.py:776-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L776-L853)
- Validates request shape and due-date rules in the task schemas, including mutually exclusive due fields and timezone-aware instant filters. Sources: [modules/tasks/schemas.py:34-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L34-L41); [modules/tasks/schemas.py:67-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L67-L82); [modules/tasks/schemas.py:162-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L162-L168)
- Registers agent tools through `register_task_tools`: one read-only list tool and approval-gated create, update, complete, and delete tools. Sources: [modules/tasks/tools.py:42-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L42-L51); [modules/tasks/tools.py:74-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L74-L82); [modules/tasks/tools.py:85-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L85-L101); [modules/tasks/tools.py:116-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L116-L132); [modules/tasks/tools.py:1-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L1-L234)
- Supports goal integration by answering bounded task lookups for goal milestones and accepted plans (`linked_task_completion`, `validate_linked_tasks`, `accepted_task_results`). Sources: [modules/tasks/public.py:902-928](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L902-L928); [modules/tasks/public.py:931-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L931-L965); [modules/tasks/public.py:856-899](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L856-L899)

## Key Files and Symbols

The tasks module has four files in this run. `modules/tasks/public.py` is the facade and holds most of the logic. `modules/tasks/seed.py`, `modules/tasks/erasure.py`, and `modules/tasks/__init__.py` cover demo data, account-deletion ownership, and package setup.

| File | Role | Key symbols |
|---|---|---|
| `modules/tasks/public.py` | Public facade for task export and write paths | `export_page`, `validate_export_fences`, `_admit`, `_task_export_scope`, `_encode_task_export_cursor`, `_decode_task_export_cursor`, `_to_task_read`, `create_task_in_uow`, `TaskService` |
| `modules/tasks/seed.py` | Demo task seeding for an owner's workspace | `ensure_demo_tasks`, `_admit_seed`, `_ws_id` |
| `modules/tasks/erasure.py` | Account-deletion ownership for tasks tables | Table tuple and ORM model registration |
| `modules/tasks/__init__.py` | Package marker | None in this run |

Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125) [modules/tasks/seed.py:1-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L1-L150) [modules/tasks/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L1-L14) [modules/tasks/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/__init__.py#L1-L1)

`modules/tasks/public.py` is the main file. Its export helpers are `export_page`, `validate_export_fences`, `_admit`, and `_task_export_scope`, with cursor encoding and decoding in `_encode_task_export_cursor` and `_decode_task_export_cursor`.

Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125) [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114) [modules/tasks/public.py:132-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L132-L139)

The write and read paths live in the same file. `create_task_in_uow` creates tasks and reconciles goals, and it validates entity and goal references. `_to_task_read` maps stored rows to read models. The module also provides filtered, paginated reads, soft delete with revision fencing, linked and accepted task lookups, and goal task detach. `TaskService` wraps these operations. The `list_due_within` helper serves the automations sweep.

Sources: [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208) [modules/tasks/public.py:211-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L211-L262)

`_current_entity_projection` keeps only the entity links that still resolve through the knowledge entities read API. It calls `get_entity_refs` for each linked entity ID, drops any ID that raises `LookupError`, and removes duplicates while keeping the original order.

Sources: [modules/tasks/public.py:284-310](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L284-L310)

`modules/tasks/seed.py` provides `ensure_demo_tasks`, which seeds fictional demo tasks into the owner's workspace and skips rows that already exist. `_admit_seed` validates the workspace scope, and `_ws_id` derives stable per-workspace IDs. New rows are flushed but not committed, so the caller's transaction stays in control.

Sources: [modules/tasks/seed.py:1-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L1-L150) [modules/tasks/seed.py:17-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L17-L31) [modules/tasks/seed.py:34-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L34-L36)

`modules/tasks/erasure.py` declares which database tables belong to the tasks module for account-deletion ownership. It registers the module's ORM models and exposes the table tuple to the erasure owner.

Sources: [modules/tasks/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L1-L14)

`modules/tasks/__init__.py` is a one-line file.

Sources: [modules/tasks/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/__init__.py#L1-L1)

## Interfaces and Dependencies

The tasks server module exposes five REST routes under `/api/v1/tasks`. Each route maps to one handler in `modules/tasks/routes.py`:

| Method | Path | Handler |
|---|---|---|
| POST | `/api/v1/tasks` | `create_task` |
| GET | `/api/v1/tasks` | `list_tasks` |
| GET | `/api/v1/tasks/{task_id}` | `get_task` |
| PATCH | `/api/v1/tasks/{task_id}` | `update_task` |
| DELETE | `/api/v1/tasks/{task_id}` | `delete_task` |

Sources: [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119) [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64) [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139) [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155) [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177)

The module's descriptor declares three messaging producer events: `task.created`, `task.updated`, and `task.deleted`. These are declared metadata only. No emit call for them was found in this module, so the component does not currently publish them at runtime.

Sources: [modules/tasks/descriptor.py:25-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L25-L25) [modules/tasks/descriptor.py:1-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L1-L41)

The descriptor is the module's registration metadata (id, version, dependencies, routes, events, and tools) for core registration. It performs no I/O at import time beyond creating a module-level descriptor instance.

Sources: [modules/tasks/descriptor.py:1-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L1-L41)

The public facade function `detach_goal_tasks` is a cross-module entry point. It detaches only the current workspace's tasks linked to a given goal, sets each task's `goal_id` to `None`, and increments each task's `revision`. It locks the affected rows in `Task.id` order before it changes them. If any linked task has reached `MAX_REVISION`, it raises `TaskConflict` with the code `revision_exhausted`.

Sources: [modules/tasks/public.py:968-994](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L968-L994)

The module depends on core workspace admission. The private helper `_admit` is a thin wrapper over `core.workspaces.admission.admit_scope`. It passes the scope label `task workspace`, accepts all scope types, and makes admin viewers read-only when a lock is taken. It does not commit, so the caller owns the transaction and lock ordering.

Sources: [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114)

## Data and State

The `Task` entity is persisted in the `tasks` table through the SQLAlchemy model `Task`. Its columns include `workspace_id`, a UUID `id` defaulting to `uuid7`, `owner_id`, `title`, `description`, `status` (default `inbox`), `due_date`, `due_at`, `completed_at`, `goal_id`, `entity_ids` (default empty list), `revision` (default 1), `deleted_at`, `created_at`, and `updated_at`. The model declares associations to the owner, goals, and workspaces.

Sources: [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106) [modules/tasks/models.py:1-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L1-L106)

The web app mirrors the same fields in its `Task` type, but that mirror omits `workspace_id` and `deleted_at`. The Pydantic DTOs in `modules/tasks/schemas.py` are pure validation with no I/O. They enforce timezone-aware datetimes, mutually exclusive due fields (`TaskCreate.due_fields_are_exclusive`, `TaskUpdate.due_fields_are_exclusive`), and entity ID limits before any write reaches persistence.

Sources: [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23) [modules/tasks/schemas.py:1-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L1-L176) [modules/tasks/schemas.py:34-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L34-L41) [modules/tasks/schemas.py:26-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L26-L32)

Creation runs through `create_task`. It first calls `_admit` with a lock, then locks the linked goal IDs. `create_task_in_uow` performs a lookup and then calls `session.add(task)`. If a goal is linked, `goal_public.reconcile_task_milestone` updates goal state in the same unit of work. The function ends with `commit_with_replay`, and the returned value is re-read through `get_task`. Before a write, `validate_entity_references_for_write` resolves and locks referenced entities through the knowledge entities public contract. A `LookupError` becomes a `ValueError` with a stable message.

Sources: [modules/tasks/public.py:448-484](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L448-L484) [modules/tasks/public.py:416-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L416-L421) [modules/tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443) [modules/tasks/public.py:340-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L340-L365)

Updates change the row in place. `update_task` increments `task.revision` on each change, which gives callers an optimistic-concurrency counter.

Sources: [modules/tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639)

Deletion is a soft delete. `delete_task` loads the live row with `session.scalar`, then assigns `deleted_at` to `datetime.now(UTC)`. The row stays in the table as a tombstone, and every read path filters on `deleted_at IS NULL`.

Sources: [modules/tasks/public.py:788-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L788-L794) [modules/tasks/public.py:831-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L832) [modules/tasks/public.py:831-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L831)

Reads are scoped to the owner's workspace and exclude tombstones. `list_tasks` builds a bounded page ordered by `created_at` and `id` descending, with a keyset cursor and a local-day view. `get_task` returns one live row. `export_page` and `validate_export_fences` read task rows for export. `_task_goal_locator` reads `goal_id` without a lock so that goal locks can be taken before the task row lock.

Sources: [modules/tasks/public.py:736-773](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L736-L773) [modules/tasks/public.py:668-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L668-L684) [modules/tasks/public.py:176-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L176-L183) [modules/tasks/public.py:245-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L245-L252) [modules/tasks/public.py:525-545](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L525-L545)

Demo seeding in `ensure_demo_tasks` inserts fictional tasks with stable, workspace-scoped IDs. It counts existing rows and skips them, including tombstoned rows, so owner edits and revisions are kept. It calls `session.flush()` but never commits, which leaves the transaction to the caller.

Sources: [modules/tasks/seed.py:106-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L106-L150) [modules/tasks/seed.py:123-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L123-L128) [modules/tasks/seed.py:132-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L132-L147)

Agent tools in `modules/tasks/tools.py` change state only through the public facade. They map to `list_tasks` for reads, `create_task`, `update_task`, and `delete_task` for writes.

Sources: [modules/tasks/tools.py:45-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L45-L45) [modules/tasks/tools.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L82-L82) [modules/tasks/tools.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L94-L94) [modules/tasks/tools.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L125-L125)

## Error Handling

The module rejects bad input in two places. Pydantic schemas in `modules/tasks/schemas.py` enforce field constraints and timezone rules before any service code runs. Service functions in `modules/tasks/public.py` then reject invalid state with `raise`, and the route handlers in `modules/tasks/routes.py` map the resulting exceptions. Seed admission in `modules/tasks/seed.py` applies its own scope checks.

Sources: [modules/tasks/schemas.py:18-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L18-L19) [modules/tasks/public.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L154-L155) [modules/tasks/routes.py:43-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L60) [modules/tasks/seed.py:17-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L17-L31)

**Field constraints on schemas**

| Target | Constraint | Limit or message |
|---|---|---|
| `TaskCreate.title` | length | 1 to 500 characters |
| `TaskCreate.description` | max length | 10000 |
| `TaskCreate.entity_ids` | unique, max count | no duplicates, at most 100 |
| `TaskExportPage.owner_id` | minimum | 1 |
| `TaskExportPage.items` | max length | 100 |
| `TaskExportPage.fences` | max length | 100 |
| `TaskExportPage.max_payload_bytes` | range | 1 to 16777216 |
| `TaskExportFence.content_digest` | pattern | `^[0-9a-f]{64}$` |

Sources: [modules/tasks/schemas.py:18-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L18-L19) [modules/tasks/schemas.py:39-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L39-L40) [modules/tasks/schemas.py:113-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L113-L113) [modules/tasks/schemas.py:121-121](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L121-L121) [modules/tasks/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L125-L128)

**Schema validators**

Timestamps must be timezone-aware. `TaskCreate.due_at_must_be_aware` rejects a naive `due_at` with the message "due_at must include a timezone offset". `TaskUpdate.instants_must_be_aware` applies the same check to `due_at` and `completed_at`, but allows an explicit null to clear them. `TaskFilter.due_filters_must_be_aware` applies the check to filter values.

`TaskCreate` and `TaskUpdate` both reject a payload that sets both `due_date` and `due_at`. `TaskUpdate` also rejects a payload whose only set field is `expected_revision`, rejects an explicit null `title` or `status`, and rejects duplicate or more than 100 `entity_ids`.

Sources: [modules/tasks/schemas.py:30-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L30-L31) [modules/tasks/schemas.py:37-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L37-L38) [modules/tasks/schemas.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L63-L64) [modules/tasks/schemas.py:70-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L81) [modules/tasks/schemas.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L166-L167)

**Service guards that raise**

| Function | Rejects when | Lines |
|---|---|---|
| `create_task_in_uow` | `goal_id` mismatches, the key is empty or over 128 characters, or `position` is outside 0 to 99 | `public.py:412-413` |
| `create_task_in_uow` | a matching existing row is found | `public.py:415-426` |
| `validate_entity_references_for_write` | the entity lookup raises `LookupError` | `public.py:364-365` |
| `_task_goal_locator` | the locator is `None` and the lookup finds no matching row | `public.py:537-544` |
