# component--modules-tasks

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

The tasks module is the part of the owner-scoped web and API application that manages tasks. It owns the task persistence model, the validated DTOs, the owner-scoped REST routes under `/api/v1/tasks`, and the public service facade that other code calls. It also supplies the task side of goal acceptance and milestone linkage, along with agent tools for task reads and approval-gated writes.

Sources: [modules/tasks/models.py:1-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L1-L106) [modules/tasks/schemas.py:18-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L18-L19)

In the repository, the module lives under `modules/tasks/` and follows the modular layout described in the architecture: a public facade (`modules/tasks/public.py`), a types-only entry point, and layered REST routes that delegate to the service. Other modules, including goals, reach task behavior through this facade rather than through the internal models. Related pages cover the goals module, the web-side tasks module, the overall architecture, and the key flows.

Sources: [modules/tasks/models.py:1-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L1-L106)

Input validation rules, revision fencing, and error translation are described in the sections that follow.

Sources: [modules/tasks/schemas.py:18-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L18-L19) [modules/tasks/schemas.py:26-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L26-L32)

## Responsibilities

- Owns the tasks domain persistence model, validated DTOs (`TaskCreate`, `TaskUpdate`, `TaskFilter`, `Task`), and the public service facade that other code calls (`TaskService`, `list_tasks`, `create_task`, `get_task`, `update_task`, `delete_task`).
- Exposes owner-scoped REST routes under `/api/v1/tasks` that validate input, apply workspace dependencies, and delegate to the public service.
- Translates domain exceptions into HTTP errors in `_call`, returning 404 for missing tasks, 409 for revision conflicts, and 422 for invalid requests.
- Enforces revision-fenced updates and soft deletes, so writes must supply the current `expected_revision`.
- Registers task agent tools through `register_task_tools`: one read-only list tool and approval-gated create, update, complete, and delete writes.
- Provides paginated task export with digest validation (`export_page`, `validate_export_fences`).
- Serves goal acceptance and milestone linkage through helpers such as `create_task_in_uow`, `linked_task_completion`, and `validate_linked_tasks`.
- Seeds demo tasks (`ensure_demo_tasks`) and holds module registration metadata.

Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125); [modules/tasks/routes.py:1-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L1-L195); [modules/tasks/tools.py:1-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L1-L234); [modules/tasks/schemas.py:34-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L34-L41); [modules/tasks/public.py:142-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L262); [modules/tasks/public.py:390-445](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L390-L445); [modules/tasks/public.py:902-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L902-L965); [modules/tasks/seed.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L34-L34)

## Key Files and Symbols

`modules/tasks/public.py` is the main facade for the tasks module. It covers owner-scoped task export pages with fence validation, along with task create and update paths that reconcile goals. It also handles validated entity and goal references, paginated and filtered reads, and soft delete with revision fencing. Its key symbols are `export_page`, `validate_export_fences`, `_admit`, `_task_export_scope`, `_encode_task_export_cursor`, `_decode_task_export_cursor`, `_to_task_read`, and `create_task_in_uow`. The file also provides a lazy re-export of `register_task_tools`, linked and accepted task lookups, goal task detach, the `TaskService` wrapper, and `list_due_within`, which serves the automations sweep.

Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125); [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208); [modules/tasks/public.py:211-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L211-L262); [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114); [modules/tasks/public.py:132-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L132-L139)

`_current_entity_projection` is a private helper in the same facade. It filters a `TaskRead` so that `entity_ids` keeps only links that still resolve through the knowledge entities read API (`get_entity_refs`). Links that raise `LookupError` are dropped, and the remaining IDs are de-duplicated in order.

Sources: [modules/tasks/public.py:284-310](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L284-L310)

`modules/tasks/seed.py` seeds fictional demo tasks into the owner's workspace. Its key symbols are `ensure_demo_tasks`, `_admit_seed`, and `_ws_id`. It validates the workspace scope, derives stable per-workspace IDs, and skips rows that already exist. New rows are flushed but not committed, so the caller's transaction stays in control.

Sources: [modules/tasks/seed.py:1-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L1-L150); [modules/tasks/seed.py:106-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L106-L150); [modules/tasks/seed.py:17-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L17-L31); [modules/tasks/seed.py:34-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L34-L36)

`modules/tasks/erasure.py` declares which database tables belong to the tasks module for account-deletion ownership. It registers the module's ORM models and exposes the table tuple to the erasure owner. It has no function symbols of its own.

Sources: [modules/tasks/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L1-L14)

`modules/tasks/__init__.py` is a single-line file. Its role as a package entry point is not described further here.

Sources: [modules/tasks/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/__init__.py#L1-L1)

## Interfaces and Dependencies

The tasks module exposes five owner-scoped REST endpoints under `/api/v1/tasks`. Each handler is defined in the routes module.

| Method | Path | Handler |
|---|---|---|
| GET | /api/v1/tasks | `list_tasks` |
| POST | /api/v1/tasks | `create_task` |
| GET | /api/v1/tasks/{task_id} | `get_task` |
| PATCH | /api/v1/tasks/{task_id} | `update_task` |
| DELETE | /api/v1/tasks/{task_id} | `delete_task` |

Sources: [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64) [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119) [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139) [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155) [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177)

The module descriptor declares three producer topics: `task.created`, `task.updated`, and `task.deleted`. These are declared only. No emit call was found, so the module does not currently publish these events at runtime.

Sources: [modules/tasks/descriptor.py:25-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L25-L25)

The descriptor holds the module metadata (id, version, dependencies, routes, events, tools) that core uses for registration. It defines no functions and performs no I/O at import time beyond creating a module-level descriptor instance.

Sources: [modules/tasks/descriptor.py:1-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L1-L41)

The public facade exposes `detach_goal_tasks`, which detaches only the current workspace's tasks linked to a goal. It locks the matching rows, clears `goal_id`, and increments each task's `revision`. It raises `TaskConflict` with reason `revision_exhausted` when a linked task's revision has reached `MAX_REVISION`.

Sources: [modules/tasks/public.py:968-994](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L968-L994)

The private `_admit` wrapper delegates to `core.workspaces.admission.admit_scope`. It requires a typed `Scope` and optionally an `AccessFence`, and it uses the label "task workspace" with read-only admin viewers when locking. It does not commit, so the caller owns the transaction and the lock ordering.

Sources: [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114)

## Data and State

The `Task` SQLAlchemy model maps the `tasks` table. Its columns include `workspace_id`, a UUID `id` with a `uuid7` default, `owner_id`, `title`, `description`, `status` (default `inbox`), `due_date`, `due_at`, `completed_at`, `goal_id`, `entity_ids` (default `[]`), and `revision` (default 1). The model also carries a `deleted_at` tombstone and `created_at` and `updated_at` timestamps defaulting to `now()`. The model declares association relations to the owner, goals, and workspaces.
Sources: [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106) [modules/tasks/models.py:1-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L1-L106)

The web client mirrors the record as a `Task` type. It has the same business fields and omits `workspace_id` and `deleted_at`, so the server-side tombstone never reaches the client.
Sources: [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

Input and output shapes are defined as Pydantic v2 DTOs in `modules/tasks/schemas.py`. These DTOs validate data before any write. They enforce timezone-aware datetimes, mutually exclusive due fields (`TaskCreate.due_fields_are_exclusive`, `TaskUpdate.due_fields_are_exclusive`), and entity ID limits. The module performs no I/O.
Sources: [modules/tasks/schemas.py:1-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L1-L176) [modules/tasks/schemas.py:34-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L34-L41) [modules/tasks/schemas.py:26-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L26-L32) [modules/tasks/schemas.py:67-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L67-L82) [modules/tasks/schemas.py:59-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L59-L65)

Each operation touches the `Task` entity in a specific way. The table below summarizes these effects.

| Operation | Effect on `Task` | Mechanism | Location |
|---|---|---|---|
| `create_task_in_uow` | create | `session.add(task)` | [modules/tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443) |
| `create_task_in_uow` | read | `session.scalar` before insert | [modules/tasks/public.py:416-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L416-L421) |
| `update_task` | update | `task.revision += 1` | [modules/tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639) |
| `delete_task` | read | `session.scalar` lookup | [modules/tasks/public.py:788-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L788-L794) |
| `delete_task` | update | `deleted_at` set to `datetime.now(UTC)` | [modules/tasks/public.py:831-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L832) |
| `list_tasks` | read | `session.scalars`, cursor-paginated | [modules/tasks/public.py:760-760](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L760-L760) |
| `export_page` | read | `session.scalars` | [modules/tasks/public.py:176-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L176-L183) |
| `validate_export_fences` | read | `session.scalar` | [modules/tasks/public.py:245-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L245-L252) |
| `ensure_demo_tasks` | read and create | `session.scalar`, then `session.add` | [modules/tasks/seed.py:123-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L123-L128) [modules/tasks/seed.py:132-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L132-L147) |

Creation is atomic. `create_task` takes an admission fence with `lock=True`, locks the referenced goal IDs, and calls `create_task_in_uow`. If a goal is linked, it calls `goal_public.reconcile_task_milestone`. The write then commits through `commit_with_replay`, which receives the access fence, and the function returns a fresh read through `get_task`.
Sources: [modules/tasks/public.py:448-484](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L448-L484)

Deletion is a soft delete. `delete_task` sets `deleted_at` to the current UTC time rather than removing the row. Reads treat tombstoned rows as absent: `get_task` and `list_tasks` both filter on `Task.deleted_at.is_(None)`, and `_task_goal_locator` applies the same filter. The goal locator reads `goal_id` without a row lock so that goal locks can be taken before the task row is locked.
Sources: [modules/tasks/public.py:831-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L831), [modules/tasks/public.py:668-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L668-L684), [modules/tasks/public.py:736-773](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L736-L773), [modules/tasks/public.py:525-545](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L525-L545), [modules/tasks/public.py:416-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L416-L421), [modules/tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443), [modules/tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639), [modules/tasks/public.py:788-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L788-L794), [modules/tasks/public.py:831-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L832), [modules/tasks/public.py:760-760](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L760-L760), [modules/tasks/public.py:176-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L176-L183), [modules/tasks/public.py:245-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L245-L252), [modules/tasks/seed.py:123-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L123-L128), [modules/tasks/seed.py:132-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L132-L147)

Each successful update increments `revision`, which supports the revision-aware conflict handling described in the main flows. Entity references in `entity_ids` are not stored as a separate table here. It locks the referenced entities and converts a `LookupError` into a `ValueError`.
Sources: [modules/tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639) [modules/tasks/public.py:340-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L340-L365)

Demo seeding is idempotent per workspace. `ensure_demo_tasks` derives each task ID from the workspace scope. It skips existing rows, whether live or tombstoned, and never adopts rows from another workspace. It inserts only missing rows, flushes the session, and returns created and existing counts. The caller owns the outer transaction, so the function never commits.
Sources: [modules/tasks/seed.py:106-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L106-L150)

## Error Handling

Request validation starts in the Pydantic schemas. `TaskCreate` caps `title` at 1 to 500 characters and `description` at 10000 characters. Its `due_at` validator rejects naive datetimes, so a deadline must carry a timezone offset. `TaskUpdate.instants_must_be_aware` applies the same offset rule to `due_at` and `completed_at`, but it still allows an explicit null to clear either field.
Sources: [modules/tasks/schemas.py:18-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L18-L19) [modules/tasks/schemas.py:26-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L26-L32) [modules/tasks/schemas.py:59-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L59-L65)

The schemas also reject mixed or oversized input. `TaskCreate` raises when `due_date` and `due_at` are both set, when `entity_ids` contains duplicates, or when it holds more than 100 entries. `TaskUpdate` raises when `title` or `status` is explicitly null, when it sets both due fields, when `entity_ids` is duplicated or too long, or when the only field present is `expected_revision`. `TaskFilter` rejects naive due-date filters. The export models limit `TaskExportPage.items` and `TaskExportPage.fences` to 100 entries, and `TaskExportFence.content_digest` must match a 64-character lowercase hex pattern.
Sources: [modules/tasks/schemas.py:37-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L37-L40) [modules/tasks/schemas.py:70-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L81) [modules/tasks/schemas.py:113-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L113-L113) [modules/tasks/schemas.py:125-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L125-L126) [modules/tasks/schemas.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L166-L167)

The following table summarizes the schema-level guards.

| Target | Rule | Outcome |
| --- | --- | --- |
| `TaskCreate.due_at` | Must include a timezone offset | Raises `ValueError` |
| `TaskCreate` | `due_date` and `due_at` are mutually exclusive | Raises |
| `TaskCreate.entity_ids` | No duplicates, at most 100 | Raises |
| `TaskUpdate` | `title` and `status` cannot be null when set | Raises |
| `TaskUpdate` | Only `expected_revision` supplied | Raises |
| `TaskFilter` due filters | Must be timezone-aware | Raises |

Sources: [modules/tasks/schemas.py:30-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L30-L31) [modules/tasks/schemas.py:37-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L37-L40) [modules/tasks/schemas.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L63-L64) [modules/tasks/schemas.py:70-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L81) [modules/tasks/schemas.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L166-L167)

The route layer translates service exceptions. The `_call` wrapper in `modules/tasks/routes.py` matches `TaskMissing`, `TaskConflict`, and `ValueError` and re-raises them. `list_tasks` also converts a `ValidationError` raised while building `TaskFilter` into the same re-raise path. Inside `list_tasks`, an unknown or invalid `filter.timezone` raises when `ZoneInfo` lookup fails.
Sources: [modules/tasks/routes.py:43-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L60) [modules/tasks/routes.py:99-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L99-L107) [modules/tasks/public.py:746-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L746-L747)

Revision handling is the main state guard. `_require_update_revision` rejects an update when the goal link has moved since the unlocked read, raising `TaskConflict` with `stale_revision`. It also rejects a stale `expected_revision`, and it rejects a task whose revision has reached `MAX_REVISION` with `revision_exhausted`. `delete_task` applies the same stale-revision and exhausted-revision checks, and it also raises when the task is missing or when a goal-less task has no live match.
Sources: [modules/tasks/public.py:548-566](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L548-L566) [modules/tasks/public.py:795-828](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L795-L828)

Field-level guards in `update_task` reject a null `title`, reject `completed_at` unless the next status is `done`, and reject setting both due fields at once. `update_task` and `get_task` raise when the task does not exist. `_task_goal_locator` raises when the locator is empty and no live task matches. `create_task_in_uow` rejects a `goal_id` mismatch, an empty or over-long idempotency key (more than 128 characters), and a position outside 0 to 99. It also rejects a duplicate match found by its lookup.
Sources: [modules/tasks/public.py:537-544](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L537-L544) [modules/tasks/public.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L599-L600) [modules/tasks/public.py:612-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L612-L629) [modules/tasks/public.py:680-681](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L680-L681) [modules/tasks/public.py:412-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L426)

Bulk and goal-linked operations have their own limits. `accepted_task_results` raises when more than 100 task IDs are passed. `linked_task_completion` and `validate_linked_tasks` raise on more than 100 IDs or on duplicate IDs. `validate_linked_tasks` also raises when a requested ID is missing or soft-deleted and not on the allow list. `validate_entity_references_for_write` raises when the entity lookup raises `LookupError`. `detach_goal_tasks` raises when any affected row has reached `MAX_REVISION`.
Sources: [modules/tasks/public.py:869-870](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L869-L870) [modules/tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917) [modules/tasks/public.py:942-945](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L942-L945) [modules/tasks/public.py:960-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L960-L965) [modules/tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365) [modules/tasks/public.py:990-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L990-L991)

Export paging validates its inputs before reading. `export_page` in `modules/tasks/public.py` raises when the owner does not match the actor, when `record_kind` is not `tasks`, when the page limit is outside 1 to 100, or when the owner row is absent. `validate_export_fences` raises on a wrong owner, a wrong record kind, or more than 100 fences. The export validators in both the tasks and goals modules also return from the function, rather than raising, when the owner is unavailable, when the observed count differs from the expected snapshot count, or when a record's `created_at` or `updated_at` no longer matches its fence.
Sources: [modules/tasks/public.py:154-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L154-L157) [modules/tasks/public.py:224-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L224-L229) [modules/tasks/public.py:240-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L240-L256) [modules/goals/public.py:173-174](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L173-L174) [modules/goals/public.py:247-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L247-L250)

Demo seeding is gated by `_admit_seed`, which runs before any demo rows are read or created. It raises `TypeError` when the scope is neither a `WorkspaceContext` nor an `InternalJobScope`, and it raises `ForbiddenError` when a workspace-context scope lacks the owner role. It also raises `TypeError` when the multi-workspace flag is not a boolean.
Sources: [modules/tasks/seed.py:17-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L17-L31)
