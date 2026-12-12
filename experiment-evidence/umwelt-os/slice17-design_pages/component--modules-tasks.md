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

The tasks module owns the task domain of the personal goal and task management application. It defines the `Task` persistence model, the `TaskCreate`, `TaskUpdate`, and `TaskFilter` validation DTOs, and the public facade that other modules call for task work. That facade covers owner-scoped export, task create and update with goal reconciliation, filtered paginated reads, and soft delete with revision fencing.


In the repository, the module lives at `modules/tasks/`, one of the two `modules/` folders covered in this run, alongside `goals`. Its main entry point is `modules/tasks/public.py`, its REST handlers are in `modules/tasks/routes.py`, and its DTOs are in `modules/tasks/schemas.py`. The browser-side counterpart is described in the Web Tasks Feature page, and the wider system layout is described in the Architecture page.

Sources: [modules/tasks/models.py:1-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L1-L106), [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125), [modules/tasks/routes.py:1-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L1-L195), [modules/tasks/schemas.py:1-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L1-L176)

## Responsibilities

- Owns the task domain: the `Task` persistence model, the `TaskCreate`, `TaskUpdate`, and `TaskFilter` validation DTOs, and the public facade that other modules call.

Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125); [modules/tasks/schemas.py:34-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L34-L41)

- Exposes owner-scoped REST routes under `/api/v1/tasks` (`list_tasks`, `create_task`, `get_task`, `update_task`, `delete_task`). Each route applies workspace dependencies and delegates to the tasks service.

Sources: [modules/tasks/routes.py:1-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L1-L195); [modules/tasks/routes.py:63-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L115)

- Translates domain exceptions to HTTP responses through `_call`: `TaskMissing` becomes 404, `TaskConflict` becomes 409, and `ValueError` becomes 422.

Sources: [modules/tasks/routes.py:39-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L39-L60)

- Runs write paths through the facade: `create_task_in_uow` for goal-acceptance writes, `update_task` for revision-fenced patches, and `delete_task` for revision-fenced soft deletes that keep lifecycle history.

Sources: [modules/tasks/public.py:390-445](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L390-L445); [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665); [modules/tasks/public.py:776-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L776-L853)

- Supports goal integration by reading linked task state (`linked_task_completion`), resolving accepted-plan task IDs (`accepted_task_results`), and validating milestone links (`validate_linked_tasks`).

Sources: [modules/tasks/public.py:902-928](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L902-L928); [modules/tasks/public.py:856-899](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L856-L899); [modules/tasks/public.py:931-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L931-L965)

- Produces owner task export pages and re-validates their fences before publication (`export_page`, `validate_export_fences`).

Sources: [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208); [modules/tasks/public.py:211-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L211-L262)

- Registers agent tools on the `ToolRegistry`: one read-only list tool, and approval-gated create, update, complete, and delete tools. Only tools named in the allowed set are registered.

Sources: [modules/tasks/tools.py:1-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L1-L234); [modules/tasks/tools.py:135-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L135-L234)

- Seeds demo tasks for local use through `ensure_demo_tasks`, which derives deterministic workspace IDs from seed identifiers.

Sources: [modules/tasks/seed.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L34-L34)

## Key Files and Symbols

The tasks module's main file is `modules/tasks/public.py`. It is the facade for task export and write paths. It covers owner-scoped export pages with fence validation, task create and update with goal reconciliation, validated entity and goal references, filtered paginated reads, and soft delete with revision fencing. It also covers linked and accepted task lookups, goal task detach, and the `TaskService` wrapper.

Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125)

The most important export and write symbols in that facade are:

- `export_page` and `validate_export_fences`, which build owner-scoped export pages and check their fences.
- `_admit`, `_task_export_scope`, `_encode_task_export_cursor`, and `_decode_task_export_cursor`, which scope exports and handle their cursors.
- `_to_task_read`, which maps persistence rows to read DTOs.
- `create_task_in_uow`, which creates tasks inside a caller's unit of work.

Sources: [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208); [modules/tasks/public.py:211-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L211-L262)

`_current_entity_projection` filters a task's `entity_ids` so that only links that still resolve through the knowledge entity owner's read API remain. It calls `get_entity_refs` for each ID, drops any ID that raises `LookupError`, and removes duplicates while keeping order.

Sources: [modules/tasks/public.py:284-310](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L284-L310)

The facade also includes a `list_due_within` helper, which serves the automations sweep. It exposes a lazy re-export of `register_task_tools`, which connects the task agent tools to the ToolRegistry.

Sources: [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114); [modules/tasks/public.py:132-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L132-L139)

The other files in the module have narrower roles:

| File | Role | Key symbols |
|---|---|---|
| `modules/tasks/public.py` | Facade for export, writes, reads, and soft delete | `export_page`, `validate_export_fences`, `create_task_in_uow`, `TaskService` |
| `modules/tasks/seed.py` | Seeds fictional demo tasks into an owner's workspace | `ensure_demo_tasks`, `_admit_seed`, `_ws_id` |
| `modules/tasks/erasure.py` | Declares the module's tables for account-deletion ownership | Registers the ORM models and exposes their table tuple |
| `modules/tasks/__init__.py` | Module entry file | None |

Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125); [modules/tasks/seed.py:1-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L1-L150); [modules/tasks/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L1-L14); [modules/tasks/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/__init__.py#L1-L1)

`ensure_demo_tasks` seeds demo tasks, skipping rows that already exist. It validates the workspace scope through `_admit_seed` and derives stable per-workspace IDs with `_ws_id`. New rows are flushed but not committed, so the caller's transaction stays in control.

Sources: [modules/tasks/seed.py:1-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L1-L150); [modules/tasks/seed.py:17-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L17-L31); [modules/tasks/seed.py:34-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L34-L36); [modules/tasks/seed.py:106-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L106-L150)

`modules/tasks/erasure.py` registers the module's ORM models and exposes their table tuple to the account-erasure owner. This lets the erasure process know which tables belong to tasks.

Sources: [modules/tasks/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L1-L14)

## Interfaces and Dependencies

The tasks module exposes five REST routes under `/api/v1/tasks`. Each route maps to a handler in `modules/tasks/routes.py`.

| Kind | Name | Method and path | Handler |
|---|---|---|---|
| HTTP provides | list tasks | GET `/api/v1/tasks` | `list_tasks` |
| HTTP provides | create task | POST `/api/v1/tasks` | `create_task` |
| HTTP provides | get task | GET `/api/v1/tasks/{task_id}` | `get_task` |
| HTTP provides | update task | PATCH `/api/v1/tasks/{task_id}` | `update_task` |
| HTTP provides | delete task | DELETE `/api/v1/tasks/{task_id}` | `delete_task` |

Sources: [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64) [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119) [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139) [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155) [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177)

The descriptor declares three messaging producers: `task.created`, `task.updated`, and `task.deleted`. These are declared only. No emit call was found for any of them, so the module does not currently publish these events.

Sources: [modules/tasks/descriptor.py:25-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L25-L25)

The module's descriptor metadata (id, version, dependencies, routes, events, and tools) is used for core registration. Creating the descriptor instance at module level is the only work done at import time. The descriptor defines no functions.

Sources: [modules/tasks/descriptor.py:1-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L1-L41)

The private `_admit` helper in the public facade is a thin wrapper over `core.workspaces.admission.admit_scope`. It applies the `task workspace` scope label, allows all scope types, and makes admin viewers read-only when a lock is taken. It does not commit, so the caller owns the transaction and the lock ordering.

Sources: [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114)

The public facade function `detach_goal_tasks` is a call that other parts of the system can use. It takes an `AsyncSession`, a `goal_id`, and a `Scope`, and it also takes a `multi_workspace_enabled` flag. It first calls `_admit` with a lock. It then locks the workspace's tasks linked to the goal and sets their `goal_id` to `None`, advancing each task's `revision`. If any linked task's revision has reached `MAX_REVISION`, it raises `TaskConflict` with `revision_exhausted`.

Sources: [modules/tasks/public.py:968-994](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L968-L994)

## Data and State

The `Task` persistence model maps to the `tasks` table. Each row is scoped to a workspace through `workspace_id` and to an owner through `owner_id`. The primary key `id` is a UUID with a `uuid7` default. Tasks carry a `status` string that defaults to `inbox`, optional `due_date` and `due_at` values, an optional `completed_at`, and an optional `goal_id` link. The `entity_ids` column is a list of strings that defaults to empty. The `revision` column is an integer that starts at 1. The model has relations to owner, goals, and workspaces.

Sources: [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106) [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

The frontend `Task` type mirrors the backend fields, including `revision`, `created_at`, and `updated_at`, but does not expose `workspace_id` or `deleted_at`. Those fields exist only on the persistence side.

Sources: [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23) [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106)

Deletion is a soft delete. `delete_task` reads the live row with `session.scalar` and then sets `deleted_at` to `datetime.now(UTC)`, which acts as a tombstone. Rows with a non-null `deleted_at` are excluded from every live read path. `list_tasks`, `get_task`, and the goal locator all filter on `deleted_at IS NULL`.

Sources: [modules/tasks/public.py:788-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L788-L794) [modules/tasks/public.py:831-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L832) [modules/tasks/public.py:831-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L831) [modules/tasks/public.py:736-773](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L736-L773) [modules/tasks/public.py:668-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L668-L684)

Creation runs through `create_task_in_uow`, which reads the goal link and then calls `session.add(task)`. The public `create_task` takes a lock during admission and locks the referenced goal IDs before the insert. It reconciles milestones when a goal is linked, then commits through `commit_with_replay`. Before the write, `validate_entity_references_for_write` resolves and locks `entity_ids` through the knowledge module's `get_entity_refs` with `for_write=True`. A missing or unwriteable reference becomes a `ValueError`.

Sources: [modules/tasks/public.py:416-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L416-L421) [modules/tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443) [modules/tasks/public.py:448-484](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L448-L484) [modules/tasks/public.py:340-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L340-L365)

Updates increment the row's `revision` counter (`task.revision += 1`) so that later writes can be fenced against stale revisions. 

Sources: [modules/tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639) [modules/tasks/public.py:530-536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L530-L536) [modules/tasks/public.py:537-543](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L537-L543)

Export paths only read. `export_page` loads task rows with `session.scalars`, and `validate_export_fences` checks fences with `session.scalar`. Neither changes task data.

Sources: [modules/tasks/public.py:176-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L176-L183) [modules/tasks/public.py:245-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L245-L252)

Agent tools are thin wrappers over the public facade. `_list` reads through `public.list_tasks`, while `_create`, `_update`, and `_delete` write through `public.create_task`, `public.update_task`, and `public.delete_task`. Write paths therefore inherit the same revision and tombstone behavior as the REST routes.

Sources: [modules/tasks/tools.py:45-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L45-L45) [modules/tasks/tools.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L82-L82) [modules/tasks/tools.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L94-L94) [modules/tasks/tools.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L125-L125)

Demo seeding is idempotent per workspace. `ensure_demo_tasks` computes stable IDs from the workspace scope and checks for existing rows by `id` and `workspace_id`. It inserts only missing rows, leaves existing live or tombstoned rows unchanged, and calls `session.flush()` without committing. The caller owns the outer transaction.

Sources: [modules/tasks/seed.py:123-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L123-L128) [modules/tasks/seed.py:132-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L132-L147) [modules/tasks/seed.py:106-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L106-L150)

The DTOs in `schemas.py` are pure Pydantic validation with no I/O. They enforce timezone-aware datetimes, mutually exclusive due fields, and filter constraints before any session work begins. Stored state is therefore changed only by the facade functions above.

Sources: [modules/tasks/schemas.py:1-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L1-L176) [modules/tasks/schemas.py:34-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L34-L41) [modules/tasks/schemas.py:26-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L26-L32) [modules/tasks/schemas.py:67-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L67-L82) [modules/tasks/schemas.py:59-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L59-L65)

## Error Handling

Input validation runs in the Pydantic DTOs in `modules/tasks/schemas.py` before any service call. Service and route guards then check ownership, revisions, and link state.

- **Title and description limits:** `TaskCreate` requires `title` to be 1 to 500 characters and caps `description` at 10000 characters.
- **Timezone-aware instants:** `TaskCreate.due_at_must_be_aware`, `TaskUpdate.instants_must_be_aware`, and `TaskFilter.due_filters_must_be_aware` reject naive datetimes. A missing offset raises `ValueError`.
- **Exclusive due fields:** `TaskCreate` and `TaskUpdate` reject a request that sets both `due_date` and `due_at`.
- **Entity reference limits:** `entity_ids` must be unique and contain at most 100 items.
- **Update shape:** `TaskUpdate` rejects an update whose only field is `expected_revision`. It also rejects explicit null for `title` and `status`, while null is allowed for `due_at` and `completed_at` to clear them.

Sources: [modules/tasks/schemas.py:18-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L18-L19) [modules/tasks/schemas.py:30-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L30-L31) [modules/tasks/schemas.py:37-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L37-L40) [modules/tasks/schemas.py:63-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L63-L81) [modules/tasks/schemas.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L166-L167)

The `TaskCreate` and `TaskUpdate` validators and the `TaskExportFence` and `TaskExportPage` constraints are declared on the DTOs:

| Target | Constraint |
|---|---|
| `TaskExportFence.content_digest` | Pattern `^[0-9a-f]{64}$` |
| `TaskExportPage.owner_id` | Minimum 1 |
| `TaskExportPage.items` | Maximum 100 |
| `TaskExportPage.fences` | Maximum 100 |
| `TaskExportPage.max_payload_bytes` | Range 1 to 16777216 |

Sources: [modules/tasks/schemas.py:113-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L113-L113) [modules/tasks/schemas.py:121-121](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L121-L121) [modules/tasks/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L125-L128)

The REST layer in `modules/tasks/routes.py` maps service exceptions to responses through `_call`:

- `TaskMissing` is re-raised for a missing task.
- `TaskConflict` is re-raised for a stale or exhausted revision.
- `ValueError` is re-raised for other rejected values.
- A `ValidationError` raised while building `TaskFilter` in `list_tasks` is re-raised as well.

Sources: [modules/tasks/routes.py:43-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L47) [modules/tasks/routes.py:48-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L55) [modules/tasks/routes.py:56-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L60) [modules/tasks/routes.py:99-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L99-L107)

Service guards in `modules/tasks/public.py` reject bad input or state before writing:

- **Export paging:** `export_page` rejects a mismatched owner, a `record_kind` other than `tasks`, or a `limit` outside 1 to 100. It also rejects an owner that does not exist.
- **Export fences:** `validate_export_fences` rejects a mismatched owner, a `record_kind` other than `tasks`, or more than 100 fences.
- **Task creation:** `create_task_in_uow` rejects a `goal_id` mismatch, an empty or over-128-character idempotency key, or a `position` outside 0 to 99. It also rejects a duplicate task that already exists.
- **Entity references:** `validate_entity_references_for_write` raises when `entities.get_entity_refs` raises `LookupError`.
- **Completion rules:** `update_task` rejects a `completed_at` value unless the next status is `done`. It also rejects a `title` set to null and a request that combines both due fields.

Sources: [modules/tasks/public.py:154-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L154-L157) [modules/tasks/public.py:224-225](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L224-L225) [modules/tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365) [modules/tasks/public.py:412-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L426) [modules/tasks/public.py:613-614](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L613-L614) [modules/tasks/public.py:626-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L626-L629)

Lookup and revision guards cover single-task reads and writes:

- `_task_goal_locator` raises when the goal locator is missing and no live goal matches.
- `_require_update_revision` raises `TaskConflict` with `stale_revision` if the goal link has moved, or if `expected_revision` does not match the stored revision. It raises with `revision_exhausted` if the revision has reached `MAX_REVISION`.
- `update_task` and `get_task` raise when the task is not found.

Sources: [modules/tasks/public.py:537-544](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L537-L544) [modules/tasks/public.py:548-566](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L548-L566) [modules/tasks/public.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L599-L600) [modules/tasks/public.py:680-681](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L680-L681)

`delete_task` checks in this order:

1. Confirm that a goal-scoped delete targets a live task.
2. Confirm that the task exists.
3. Compare `expected_revision` with the stored revision.
4. Stop the delete when the revision has reached `MAX_REVISION`.

Sources: [modules/tasks/public.py:795-802](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L795-L802) [modules/tasks/public.py:815-828](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L815-L828)

Some export guards return early instead of raising. `validate_export_fences` returns early when the owner is unavailable, when a fenced record has changed since the fence was created or last updated, or when the number of matching records differs from the expected snapshot count. These checks report a result. They do not raise.

Sources: [modules/tasks/public.py:226-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L226-L229) [modules/tasks/public.py:240-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L240-L243) [modules/tasks/public.py:253-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L253-L256)

Bulk and linked-task operations enforce size and membership limits:

- `accepted_task_results` rejects more than 100 task IDs.
- `linked_task_completion` rejects more than 100 IDs or any duplicate ID.
- `validate_linked_tasks` rejects more than 100 IDs or duplicate IDs. It also rejects a set of IDs that does not match the stored rows, and any soft-deleted row whose ID is not in `allow_deleted_ids`. It further rejects `allow_deleted_ids` values that are not a subset of the requested IDs.
- `detach_goal_tasks` rejects the operation when any row has reached `MAX_REVISION`.

Sources: [modules/tasks/public.py:869-870](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L869-L870) [modules/tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917) [modules/tasks/public.py:942-945](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L942-L945) [modules/tasks/public.py:960-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L960-L965) [modules/tasks/public.py:990-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L990-L991)

The demo seeding guard `_admit_seed` in `modules/tasks/seed.py` runs before any demo rows are inspected or created. It rejects:

- a scope that is neither a `WorkspaceContext` nor an `InternalJobScope`, with a `TypeError`
- a `WorkspaceContext` whose role is not `owner`, with a `ForbiddenError`
- a multi-workspace flag that is not a boolean, with a `TypeError`

Sources: [modules/tasks/seed.py:17-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L17-L31)
