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

The tasks module is the backend domain for actionable tasks in the personal productivity app. It covers task persistence, validation DTOs, owner-scoped REST routes, agent tools, demo seeding, and the public service facade that other code uses for task reads and writes. Each task is scoped to a workspace and an owner, and it can link to a goal.

Sources: [modules/tasks/models.py:1-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L1-L106); [modules/tasks/schemas.py:34-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L34-L41)

In the repository, this module sits under `modules/` as one of the feature modules that own a backend domain. It is paired with `modules/goals`, which covers strategic goals, and with the web-side `apps/web/modules/tasks`, which provides the UI and client API layers for tasks. The module's public facade, `modules/tasks/public.py`, is the entry point that other code uses rather than reaching into the persistence model directly.

Sources: [modules/tasks/schemas.py:67-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L67-L82)

## Responsibilities

- Defines the task persistence model and validation DTOs, including `TaskCreate`, `TaskUpdate`, and `TaskFilter`, which reject mutually exclusive due fields, duplicate or oversized `entity_ids`, and clearing of required fields.
Sources: [modules/tasks/schemas.py:34-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L34-L41); [modules/tasks/schemas.py:67-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L67-L82)

- Exposes owner-scoped REST routes under `/api/v1/tasks` for listing, creating, reading, updating, and soft-deleting tasks, and translates domain exceptions into HTTP 404, 409, and 422 responses.
Sources: [modules/tasks/routes.py:39-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L39-L60); [modules/tasks/routes.py:63-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L115)

- Provides the public service facade that other code uses for task reads and writes, including `create_task_in_uow`, `update_task`, `delete_task`, `list_due_within`, and `linked_task_completion`.
Sources: [modules/tasks/public.py:390-445](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L390-L445); [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665); [modules/tasks/public.py:776-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L776-L853)

- Enforces optimistic revision control on updates and deletes, and keeps deleted tasks as tombstones so accepted-plan identity is retained.
Sources: [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665); [modules/tasks/public.py:776-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L776-L853)

- Registers agent tools on the tool registry: one read-only list tool and approval-gated create, update, complete, and delete tools that delegate to the public service.
Sources: [modules/tasks/tools.py:42-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L42-L51); [modules/tasks/tools.py:74-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L74-L101); [modules/tasks/tools.py:116-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L116-L132)

- Produces bounded owner task export pages and validates their content fences before publication.
Sources: [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208); [modules/tasks/public.py:211-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L211-L262)

- Seeds demo task data for the application.
Sources: [modules/tasks/seed.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L34-L34)

## Key Files and Symbols

The main file is `modules/tasks/public.py`. It is the public facade that other code uses for task reads and writes, and it also holds the owner-scoped export path. Its key symbols are:

- `export_page`, `validate_export_fences`, `_admit`, `_task_export_scope`, `_encode_task_export_cursor`, and `_decode_task_export_cursor` handle owner-scoped export pages. They validate fences before a page is returned.
- `create_task_in_uow` creates tasks and reconciles goal links. `_to_task_read` maps stored tasks to the `TaskRead` DTO.
- Read and filtered paginated queries, soft delete with revision fencing, and linked and accepted task lookups are also served from this file.
- `list_due_within` is a helper for the automations sweep.
- `TaskService` is a wrapper around the facade.
- `register_task_tools` is re-exported lazily.
- `_current_entity_projection` keeps only entity links that still resolve through the knowledge entities read API. It calls `get_entity_refs` with the caller's scope and workspace flag, skips any ID that raises `LookupError`, and removes duplicate IDs while keeping their order.

Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125) [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208) [modules/tasks/public.py:211-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L211-L262) [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114) [modules/tasks/public.py:132-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L132-L139) [modules/tasks/public.py:284-310](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L284-L310)

`modules/tasks/seed.py` seeds fictional demo tasks into the owner's workspace. It skips rows that already exist. Its main symbols are `ensure_demo_tasks`, which performs the seeding, `_admit_seed`, which validates the workspace scope, and `_ws_id`, which derives stable per-workspace IDs. New rows are flushed but not committed, so the caller's transaction stays in control.

Sources: [modules/tasks/seed.py:1-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L1-L150) [modules/tasks/seed.py:106-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L106-L150) [modules/tasks/seed.py:17-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L17-L31) [modules/tasks/seed.py:34-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L34-L36)

`modules/tasks/erasure.py` lists which database tables belong to the tasks module for account-deletion ownership. It registers the module's ORM models and exposes the table tuple to the erasure owner.

Sources: [modules/tasks/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L1-L14)

`modules/tasks/__init__.py` is a one-line package marker. It defines no symbols of its own.

Sources: [modules/tasks/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/__init__.py#L1-L1)

## Interfaces and Dependencies

The tasks module exposes five REST routes under `/api/v1/tasks`. Each route maps to one handler in `modules/tasks/routes.py`.

| Method | Path | Handler |
|---|---|---|
| GET | `/api/v1/tasks` | `list_tasks` |
| POST | `/api/v1/tasks` | `create_task` |
| GET | `/api/v1/tasks/{task_id}` | `get_task` |
| PATCH | `/api/v1/tasks/{task_id}` | `update_task` |
| DELETE | `/api/v1/tasks/{task_id}` | `delete_task` |

Sources: [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64), [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119), [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139), [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155), [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177)

The descriptor declares three event topics: `task.created`, `task.updated`, and `task.deleted`. These are declared only. No emit call for them was found in the module, so the module does not currently publish these events.

Sources: [modules/tasks/descriptor.py:25-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L25-L25)

The descriptor in `modules/tasks/descriptor.py` holds the module's metadata (id, version, dependencies, routes, events, and tools) for core registration. It defines no functions and performs no I/O at import time beyond creating a module-level descriptor instance.

Sources: [modules/tasks/descriptor.py:1-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L1-L41)

The public service facade in `modules/tasks/public.py` is the entry point other code uses for task writes. For example, `detach_goal_tasks` takes a goal ID and a `Scope`, admits the caller, and locks the workspace's tasks linked to that goal. It then sets each task's `goal_id` to `None` and increments its `revision`. If any linked task has reached `MAX_REVISION`, it raises `TaskConflict` with the code `revision_exhausted`.

Sources: [modules/tasks/public.py:968-994](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L968-L994)

The private helper `_admit` is a thin wrapper over `core.workspaces.admission.admit_scope`. It applies the scope label "task workspace" and makes admin viewers read-only when a lock is taken. It does not commit, so the calling code owns the transaction and the lock ordering.

Sources: [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114)

## Data and State

The `Task` persistence model in `modules/tasks/models.py` maps to the `tasks` table. Each row is scoped to a `workspace_id` and an `owner_id`, and it uses a UUID primary key that defaults to `uuid7`. Tasks can link to a goal through `goal_id`, and they carry `entity_ids` (defaulting to an empty list), a `revision` counter (defaulting to 1), and a nullable `deleted_at` tombstone. The status defaults to `inbox`.
Sources: [modules/tasks/models.py:1-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L1-L106)

Sources: [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106)

The web client mirrors this shape as a `Task` type in `apps/web/src/modules/tasks/types.ts`. That mirror is a client-side representation only and holds no persisted state of its own.
Sources: [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

Validation runs before any state change. The `schemas.py` DTOs enforce timezone-aware datetimes, mutually exclusive due fields, and entity ID limits. The module performs no I/O. Entity references for writes are resolved and locked through the entity owner's contract. Missing or unwriteable references are rejected as a `ValueError`.
Sources: [modules/tasks/schemas.py:1-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L1-L176)

Sources: [modules/tasks/public.py:340-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L340-L365)

Creation runs in `create_task`, which admits the scope with a lock, locks any linked goal IDs, and adds the new row through `create_task_in_uow`. If a goal is linked, the goals module reconciles the task milestone. The change is then committed atomically through `commit_with_replay`, and the task is re-read.
Sources: [modules/tasks/public.py:448-484](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L448-L484)

Sources: [modules/tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443)

Updates increment `revision` in place on the existing row. Deletion is a soft delete: `delete_task` sets `deleted_at` to `datetime.now(UTC)` instead of removing the row. Before deleting, it reads the task's `goal_id` to coordinate with the goal. Every read path filters on `workspace_id` and `deleted_at IS NULL`, so tombstoned rows are invisible to `list_tasks` and `get_task`. The `list_tasks` function also reads with cursor paging, and it reads `goal_id` through `_task_goal_locator` without locking.
Sources: [modules/tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639)

Sources: [modules/tasks/public.py:831-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L832)

Sources: [modules/tasks/public.py:831-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L831)

Sources: [modules/tasks/public.py:736-773](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L736-L773)

Sources: [modules/tasks/public.py:668-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L668-L684)

Sources: [modules/tasks/public.py:525-545](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L525-L545)

Sources: [modules/tasks/public.py:788-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L788-L794)

Demo seeding in `ensure_demo_tasks` inserts only missing rows. Each seed task gets a stable, workspace-scoped ID. Existing rows, whether live or tombstoned, keep their edits and revision, and rows are never adopted across workspaces. The function flushes its inserts but never commits, leaving the transaction to the caller.
Sources: [modules/tasks/seed.py:106-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L106-L150)

Sources: [modules/tasks/public.py:176-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L176-L183)

Sources: [modules/tasks/public.py:245-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L245-L252)

Sources: [modules/tasks/tools.py:45-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L45-L45)

## Error Handling

The `TaskCreate` and `TaskUpdate` schemas reject bad input before any service code runs. `TaskCreate.title` must be 1 to 500 characters, and `TaskCreate.description` is capped at 10000 characters. `TaskCreate.entity_ids` must be unique and contain no more than 100 entries. `due_at` must include a timezone offset, and the `due_at_must_be_aware` validator enforces this. `TaskCreate` also rejects a payload that sets both `due_date` and `due_at`. `TaskUpdate` rejects an empty patch, where the only field set is `expected_revision`. It also rejects explicit null for `title` and `status`, and it applies the same unique-and-limit check to `entity_ids`. The `instants_must_be_aware` validator rejects naive `due_at` and `completed_at` values, but it still allows explicit null to clear them. `TaskFilter` applies the aware-datetime check to its due filters.

Sources: [modules/tasks/schemas.py:18-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L18-L19) [modules/tasks/schemas.py:30-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L30-L31) [modules/tasks/schemas.py:37-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L37-L40) [modules/tasks/schemas.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L63-L64) [modules/tasks/schemas.py:70-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L81) [modules/tasks/schemas.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L166-L167)

The service layer in `modules/tasks/public.py` checks state that schema validation cannot see. `_require_update_revision` rejects an update when the goal link changed since the unlocked read, when `expected_revision` is stale, or when the revision has reached `MAX_REVISION`. In each case it raises `TaskConflict` with the task's current revision. The delete path applies the same revision checks and also raises when the task is missing or was already removed. Other state guards cover a cleared `title`, `completed_at` set on a task that is not `done`, and simultaneous `due_date` and `due_at` updates. Reads and writes that find no task raise an error.

Sources: [modules/tasks/public.py:548-566](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L548-L566) [modules/tasks/public.py:795-828](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L795-L828) [modules/tasks/public.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L599-L600) [modules/tasks/public.py:613-614](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L613-L614) [modules/tasks/public.py:626-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L626-L629) [modules/tasks/public.py:680-681](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L680-L681)

Creation and linking have their own checks. `create_task_in_uow` rejects an idempotency key that is missing, longer than 128 characters, or paired with a mismatched `goal_id`, and it also rejects a `position` outside 0 to 99. It also rejects a task ID that is already occupied. `validate_entity_references_for_write` turns a `LookupError` from the entity lookup into a rejection. Linked-task validation enforces a limit of 100 IDs with no duplicates, rejects tombstoned tasks unless they are explicitly allowed, and caps `accepted_task_results` manifests at 100 entries.

Sources: [modules/tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365) [modules/tasks/public.py:412-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L426) [modules/tasks/public.py:869-870](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L869-L870) [modules/tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917) [modules/tasks/public.py:942-945](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L942-L945) [modules/tasks/public.py:960-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L960-L965)

Export paging and fence validation are stricter about bounds. `TaskExportPage` limits `items` and `fences` to 100 entries each and limits `max_payload_bytes` to 1 to 16777216. `TaskExportFence.content_digest` must match a 64-character lowercase hex pattern. `export_page` rejects a mismatched owner, a record kind other than `tasks`, a limit outside 1 to 100, and an owner that does not exist. `validate_export_fences` returns an error result instead of raising when the owner is unavailable, when the count has changed, or when a record's timestamps differ from the fence.

Sources: [modules/tasks/schemas.py:113-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L113-L113) [modules/tasks/schemas.py:121-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L121-L128) [modules/tasks/public.py:154-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L154-L157) [modules/tasks/public.py:224-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L224-L229) [modules/tasks/public.py:240-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L240-L256)

The routes map domain exceptions and validation errors into responses.

| Exception or check | Raised or returned when | Source |
|---|---|---|
| `TaskMissing` | The task does not exist for the caller | [modules/tasks/routes.py:43-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L47) |
| `TaskConflict` | A stale or exhausted revision is detected | [modules/tasks/routes.py:48-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L55) |
| `ValueError` | A domain value is invalid | [modules/tasks/routes.py:56-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L60) |
| `ValidationError` in `list_tasks` | `TaskFilter` construction fails | [modules/tasks/routes.py:99-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L99-L107) |
| Invalid `filter.timezone` | `ZoneInfo` lookup fails in `list_tasks` | [modules/tasks/public.py:746-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L746-L747) |

Sources: [modules/tasks/routes.py:43-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L60) [modules/tasks/routes.py:99-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L99-L107) [modules/tasks/public.py:746-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L746-L747)

Demo seeding admits only an explicit workspace or internal job scope. `_admit_seed` raises `TypeError` for any other scope type. It raises `ForbiddenError` when a workspace scope does not have the `owner` role. It also raises `TypeError` when the multi-workspace feature flag is not a boolean. Only after these checks does it run the workspace read-access fence.

Sources: [modules/tasks/seed.py:17-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L17-L31)
