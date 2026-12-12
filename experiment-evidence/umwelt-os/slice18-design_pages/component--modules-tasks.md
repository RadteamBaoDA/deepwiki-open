# Backend tasks module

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

The backend tasks module implements owner-scoped task persistence, validated DTOs, REST routes under `/api/v1/tasks`, agent tools, demo seeding, and module registration and account-erasure metadata. Its core write paths handle revision-fenced updates in `update_task` and soft deletes in `delete_task`.
Sources: [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665) [modules/tasks/public.py:776-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L776-L853)

The module lives under `modules/tasks/` at the repository root. The `modules/` folder holds feature modules, and this partial view includes only the goals and tasks folders of its 23, so other modules are outside this page. The matching web UI module is documented in [Web tasks module](component--apps-web-modules-tasks), and the surrounding design appears in [Architecture](architecture) and [Overview](overview).
Sources: [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665)

## Responsibilities

- Persists owner-scoped tasks, with revision-fenced updates in `update_task` and soft deletes in `delete_task`.
  Sources: [modules/tasks/public.py:569-665](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L569-L665) [modules/tasks/public.py:776-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L776-L853)

- Serves protected REST routes under /api/v1/tasks and translates domain exceptions to HTTP statuses through `_call`.
  Sources: [modules/tasks/routes.py:39-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L39-L60) [modules/tasks/routes.py:63-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L115)

- Validates request input through the DTOs `TaskCreate`, `TaskUpdate`, and `TaskFilter`.
  Sources: [modules/tasks/schemas.py:34-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L34-L41) [modules/tasks/schemas.py:67-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L67-L82) [modules/tasks/schemas.py:162-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L162-L168)

- Builds bounded owner task exports with `export_page` and rechecks them with `validate_export_fences`.
  Sources: [modules/tasks/public.py:142-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L142-L208) [modules/tasks/public.py:211-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L211-L262)

- Supports goal integration: creates accepted-plan tasks with `create_task_in_uow`, validates milestone links, and reports linked completion state.
  Sources: [modules/tasks/public.py:390-445](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L390-L445) [modules/tasks/public.py:931-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L931-L965) [modules/tasks/public.py:902-928](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L902-L928)

- Exposes task agent tools through `register_task_tools`: one read-only list tool and approval-gated create, update, complete, and delete tools.
  Sources: [modules/tasks/tools.py:135-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L135-L234) [modules/tasks/tools.py:42-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L42-L51)

- Seeds demo tasks with `ensure_demo_tasks` and provides module registration and account-erasure metadata.
  Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125)

## Key Files and Symbols

`modules/tasks/public.py` is the facade for the tasks module. It handles export and write paths. Its main symbols are `export_page`, which serves owner-scoped export pages, and `validate_export_fences`, which validates the fences on those pages. `_admit`, `_task_export_scope`, `_encode_task_export_cursor`, and `_decode_task_export_cursor` support the export path. `_to_task_read` maps stored tasks to read DTOs, and `create_task_in_uow` creates tasks inside a unit of work. The file also covers task create and update with goal reconciliation, read and filtered paginated queries, soft delete with revision fencing, and goal task detach. A `TaskService` wrapper exposes these operations. `list_due_within` serves the automations sweep, and `register_task_tools` is re-exported lazily.

Sources: [modules/tasks/public.py:1-1125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L1-L1125)

`_current_entity_projection` in the same file narrows a task's `entity_ids` to the links that still resolve through the knowledge entities read API. It calls `get_entity_refs` for each ID, skips any ID that raises `LookupError`, and removes duplicates while keeping order.

Sources: [modules/tasks/public.py:284-310](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L284-L310)

`modules/tasks/seed.py` seeds fictional demo tasks into the owner's workspace. `ensure_demo_tasks` is the entry point. It skips rows that already exist. `_admit_seed` validates the workspace scope, and `_ws_id` derives stable per-workspace IDs. New rows are flushed but not committed, so the caller's transaction stays in control.

Sources: [modules/tasks/seed.py:1-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L1-L150); [modules/tasks/seed.py:17-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L17-L31); [modules/tasks/seed.py:34-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L34-L36); [modules/tasks/seed.py:106-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L106-L150)

`modules/tasks/erasure.py` declares which database tables belong to the tasks module for account-deletion ownership. It registers the module's ORM models and exposes the table tuple to the erasure owner. It defines no functions.

Sources: [modules/tasks/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/erasure.py#L1-L14)

`modules/tasks/__init__.py` is the package initializer.

Sources: [modules/tasks/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/__init__.py#L1-L1)

## Interfaces and Dependencies

The module exposes five REST endpoints under `/api/v1/tasks`. Each route handler is registered in `modules/tasks/routes.py`.

| Method | Path | Handler |
|---|---|---|
| POST | /api/v1/tasks | `create_task` |
| GET | /api/v1/tasks | `list_tasks` |
| GET | /api/v1/tasks/{task_id} | `get_task` |
| PATCH | /api/v1/tasks/{task_id} | `update_task` |
| DELETE | /api/v1/tasks/{task_id} | `delete_task` |

Sources: [modules/tasks/routes.py:118-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L118-L119) [modules/tasks/routes.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L63-L64) [modules/tasks/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L138-L139) [modules/tasks/routes.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L154-L155) [modules/tasks/routes.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L176-L177)

The descriptor declares three events, `task.created`, `task.updated`, and `task.deleted`. These are declared only. No emit call for them was found, so the module does not currently publish them at runtime.

Sources: [modules/tasks/descriptor.py:25-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L25-L25)

The descriptor holds the module's id, version, dependencies, routes, events, and tools for core registration. It defines no functions and performs no I/O at import time beyond creating a module-level descriptor instance.

Sources: [modules/tasks/descriptor.py:1-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/descriptor.py#L1-L41)

The public module defines `detach_goal_tasks`, which detaches only the current workspace's tasks linked to a given goal. It sets each task's `goal_id` to None and increments its revision. It takes a `Scope` and a `multi_workspace_enabled` flag, and it locks the affected rows in `Task` order before updating them.

Sources: [modules/tasks/public.py:968-994](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L968-L994)

The private `_admit` helper is the module's dependency on shared authorization. It is a thin wrapper over `core.workspaces.admission.admit_scope`, which applies the label "task workspace" and treats admin viewers as read-only when locking. It requires owner scope and captures or locks authorization before any task or goal lock is taken. It does not commit, so the caller owns the transaction.

Sources: [modules/tasks/public.py:91-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L91-L114)

## Data and State

The `Task` entity is persisted in the `tasks` table through the SQLAlchemy model. Every row is scoped by `workspace_id` and `owner_id`. Its columns include `id` (UUID, defaulting to uuid7), `title`, `description`, `status` (defaulting to `inbox`), `due_date`, `due_at`, `completed_at`, an optional `goal_id`, `entity_ids` (defaulting to an empty list), `revision` (defaulting to 1), a nullable `deleted_at`, and `created_at` and `updated_at`. The model declares association relations to `owner`, `goals`, and `workspaces`.

Sources: [modules/tasks/models.py:26-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L26-L106)

The web client holds a parallel `Task` shape with the same core fields, but it has no `workspace_id` or `deleted_at` and no declared relations.

Sources: [apps/web/src/modules/tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

`create_task` runs admission with a lock, locks the referenced goal IDs, and calls `create_task_in_uow`, which adds the new `Task` with `session.add(task)`. If the task links to a goal, `reconcile_task_milestone` runs in the same transaction. The function then calls `commit_with_replay` and returns the task read back through `get_task`. Reads that check for an existing task use `session.scalar`, and `_task_goal_locator` reads only `goal_id` so goal locks can be taken before the task row is locked.

Sources: [modules/tasks/public.py:448-484](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L448-L484), [modules/tasks/public.py:416-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L416-L421), [modules/tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443), [modules/tasks/public.py:530-543](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L530-L543)

`update_task` increments `task.revision` on each successful write. This is the optimistic concurrency token that the web client uses to detect conflicts.

Sources: [modules/tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639)

`delete_task` is a soft delete. It loads the live row with `session.scalar`, then sets `deleted_at` to `datetime.now(UTC)` by attribute assignment. The row is not removed. Every read path filters on `deleted_at IS NULL`, including `get_task`, `list_tasks`, and the goal locator.

Sources: [modules/tasks/public.py:788-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L788-L794), [modules/tasks/public.py:831-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L832), [modules/tasks/public.py:831-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L831)

`list_tasks` reads a bounded page with `session.scalars`. It filters by workspace and live status, orders by `created_at` and `id` descending, and uses a keyset cursor to fetch the next page. `export_page` and `validate_export_fences` also read tasks.

Sources: [modules/tasks/public.py:736-773](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L736-L773), [modules/tasks/public.py:176-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L176-L183), [modules/tasks/public.py:245-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L245-L252)

`ensure_demo_tasks` seeds fictional tasks for the owner workspace. It derives stable IDs per workspace and skips any row that already exists, whether live or tombstoned, so existing edits and revisions are preserved. New rows are inserted with `revision=1` and `entity_ids=[]`. The function flushes but never commits, leaving the transaction to the caller.

Sources: [modules/tasks/seed.py:106-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L106-L150), [modules/tasks/seed.py:123-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L123-L128), [modules/tasks/seed.py:132-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L132-L147)

The agent tools in `tools.py` do not touch the table directly. Each one delegates to the matching public function: create, update, delete, and list.

Sources: [modules/tasks/tools.py:82-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L82-L82), [modules/tasks/tools.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L94-L94), [modules/tasks/tools.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L125-L125), [modules/tasks/tools.py:45-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L45-L45)

The lifecycle of a task row is summarized below.

```mermaid
graph TD
    A[create_task: row inserted, revision 1] --> B[Live row: deleted_at NULL]
    B -->|update_task: revision += 1| B
    B -->|delete_task: deleted_at set| C[Tombstone: row kept, hidden from reads]
    D[ensure_demo_tasks: skips existing rows, live or tombstoned] --> B
```

Sources: [modules/tasks/public.py:448-484](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L448-L484), [modules/tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639), [modules/tasks/public.py:831-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L831), [modules/tasks/seed.py:106-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L106-L150)

## Error Handling

Input validation in the schema DTOs rejects malformed requests before they reach the service layer. `TaskCreate` requires a `title` of 1 to 500 characters and caps `description` at 10000 characters. Its `due_at_must_be_aware` validator raises `ValueError` ("due_at must include a timezone offset") for naive datetimes. Its exclusivity guard rejects requests that set both `due_date` and `due_at`, and its `entity_ids` guard rejects duplicate IDs or lists longer than 100.

Sources: [modules/tasks/schemas.py:18-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L18-L19), [modules/tasks/schemas.py:30-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L30-L31), [modules/tasks/schemas.py:37-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L37-L40)

`TaskUpdate` applies stricter checks. Its `instants_must_be_aware` validator rejects naive `due_at` and `completed_at` values, but it still allows an explicit null to clear them. An update with no fields besides `expected_revision` is rejected. Explicit null values for `title` and `status` are rejected, as are combined `due_date` and `due_at` values and `entity_ids` lists that contain duplicates or exceed 100 items.

Sources: [modules/tasks/schemas.py:59-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L59-L65), [modules/tasks/schemas.py:70-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L81)

`TaskFilter` rejects naive datetimes in its due-date filters, so filter bounds always identify a real instant.

Sources: [modules/tasks/schemas.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L166-L167)

The export DTOs bound their payloads. `TaskExportPage` limits `items` and `fences` to 100 entries each, requires `owner_id` to be at least 1, and restricts `max_payload_bytes` to the range 1 to 16777216. `TaskExportFence.content_digest` must match a 64-character lowercase hex pattern.

Sources: [modules/tasks/schemas.py:113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L113), [modules/tasks/schemas.py:121](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L121), [modules/tasks/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L125-L128)

The routes translate service exceptions into raised errors. In `list_tasks`, a `ValidationError` raised while building `TaskFilter` is re-raised. The `_call` helper branches on exception type: `TaskMissing`, `TaskConflict`, and `ValueError` are each re-raised.

Sources: [modules/tasks/routes.py:43-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L60), [modules/tasks/routes.py:99-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L99-L107)

The service layer enforces ownership, state, and revision rules with explicit guards:

| Guard | Rejects |
|---|---|
| `_admit_seed` | Non-workspace scopes (`TypeError`), non-owner roles (`ForbiddenError`), and non-boolean feature flags (`TypeError`) |
| `create_task_in_uow` | Mismatched `goal_id`, empty or over-long idempotency keys, out-of-range positions, and duplicate keys |
| `_task_goal_locator` | A missing goal link that cannot be found |
| `_require_update_revision` | A moved goal link, a stale `expected_revision`, or an exhausted revision (raised as `TaskConflict`) |
| `update_task` | A missing task, a null `title`, a `completed_at` set on a task whose next status is not `done`, and combined due fields |
| `get_task` | A missing task |
| `delete_task` | A missing task, a stale revision, an exhausted revision, and a goal-less task with no live task found |
| `validate_entity_references_for_write` | A `LookupError` from `entities.get_entity_refs` |
| `list_tasks` | A timezone that `ZoneInfo` cannot resolve |
| `export_page` | A mismatched owner or record kind, a `limit` outside 1 to 100, and an unknown owner |
| `validate_linked_tasks` | Over-100 or duplicate IDs, missing IDs, and soft-deleted rows not listed in `allow_deleted_ids` |
| `linked_task_completion` and `accepted_task_results` | Over-100 or duplicate IDs |
| `detach_goal_tasks` | Any row whose revision has reached `MAX_REVISION` |

Sources: [modules/tasks/seed.py:17-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L17-L31), [modules/tasks/seed.py:21-26](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/seed.py#L21-L26), [modules/tasks/public.py:154-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L154-L157), [modules/tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365), [modules/tasks/public.py:412-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L426), [modules/tasks/public.py:537-566](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L537-L566), [modules/tasks/public.py:599-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L599-L629), [modules/tasks/public.py:680-681](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L680-L681), [modules/tasks/public.py:746-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L746-L747), [modules/tasks/public.py:795-828](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L795-L828), [modules/tasks/public.py:869-870](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L869-L870), [modules/tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917), [modules/tasks/public.py:942-945](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L942-L945), [modules/tasks/public.py:960-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L960-L965), [modules/tasks/public.py:990-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L990-L991)

Export fence validation in `validate_export_fences` has two parts. Owner, record kind, and fence count checks raise on malformed input. Other checks exit through a return path rather than a raise: a missing owner, a count mismatch against `expected_snapshot_count`, and a record whose timestamps no longer match the fence. These return paths report the state without raising an exception.

Sources: [modules/tasks/public.py:224-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L224-L229), [modules/tasks/public.py:240-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L240-L243), [modules/tasks/public.py:253-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L253-L256)
