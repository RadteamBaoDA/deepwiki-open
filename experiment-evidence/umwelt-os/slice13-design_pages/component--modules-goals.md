# Goals Module

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [modules/goals/public.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py)
- [modules/goals/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py)
- [modules/goals/tools.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py)
- [modules/goals/seed.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py)
- [modules/goals/schemas.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py)
- [modules/goals/models.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py)
- [modules/goals/descriptor.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py)
- [modules/goals/erasure.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py)
- [modules/goals/__init__.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/__init__.py)
</details>

## Purpose and Scope

The goals module is the backend feature module for owner-scoped strategic goals. It handles goal create, read, update, and delete, along with milestone-to-task reconciliation, idempotent acceptance of AI-proposed plans, and bounded export snapshots. It also provides the protected `/api/v1/goals` REST routes, goal agent tools, demo seed data, and account-erasure ownership declarations.
Sources: [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726) [modules/goals/public.py:486-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L486-L537) [modules/goals/public.py:1036-1123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1036-L1123) [modules/goals/public.py:161-223](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L161-L223) [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185) [modules/goals/tools.py:156-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L156-L253) [modules/goals/seed.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L35-L35)

The module lives under `modules/goals/` and follows the repository's modular layered architecture. Each feature module owns its services, REST routes, agent tools, and registration metadata, while the web UI consumes these capabilities through its client API layers.
Sources: [modules/goals/descriptor.py:1-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L1-L42)

The goals module's persistent state is confined to the `goals` table, and its account-erasure participation is declared in `modules/goals/erasure.py`. Task completion updates from milestone links are reconciled into goals, so the boundary with task management is covered in the [Tasks Module](component--modules-tasks) page. Overall system context, request flows, and configuration are documented in [Architecture](architecture), [Key Flows](key_flows), and [Configuration](configuration).
Sources: [modules/goals/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L1-L14) [modules/goals/public.py:486-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L486-L537)

## Responsibilities

- Manages owner-scoped goals through `list_goals`, `get_goal`, `create_goal`, `update_goal`, and `delete_goal`, with revision checks (`stale_revision`, `revision_exhausted`) guarding writes. Sources: [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726) [modules/goals/public.py:729-791](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L729-L791) [modules/goals/public.py:794-836](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L794-L836)
- Reconciles milestone-linked task completion and progress into each affected goal through `reconcile_task_milestone`, bounded to two goals per call. Sources: [modules/goals/public.py:486-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L486-L537)
- Accepts AI-proposed plans idempotently through `accept_plan`, binding each proposal to a content hash and replaying the stored task manifest when the same `proposal_id` returns. Sources: [modules/goals/public.py:1036-1123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1036-L1123) [modules/goals/public.py:851-892](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L851-L892)
- Produces bounded owner export snapshots with `export_page` and rechecks their digests and counts with `validate_export_fences` before publication. Sources: [modules/goals/public.py:161-223](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L161-L223) [modules/goals/public.py:226-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L226-L279)
- Exposes the protected `/api/v1/goals` REST routes (list, create, get, update, delete, accept plan), mapping domain exceptions to HTTP responses. Sources: [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185)
- Registers goal agent tools: read tools `goals.list` and `goals.get`, and approval-gated write tools `goals.create`, `goals.update`, and `goals.delete`. Sources: [modules/goals/tools.py:156-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L156-L253)
- Seeds demo goal data through `ensure_demo_goals` and declares account-erasure table ownership through `AccountErasureOwner`, which callers must validate against the persisted deletion operation before acting. Sources: [modules/goals/seed.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L35-L35) [modules/goals/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L1-L14)

## Key Files and Symbols

`modules/goals/descriptor.py` declares the goals module's descriptor metadata for core registration: module id, version, dependencies, routes, events, tools, and erasure settings. It also creates a module-level descriptor instance that core uses when it registers the module.
Sources: [modules/goals/descriptor.py:1-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L1-L42)

`modules/goals/__init__.py` is a one-line package file.
Sources: [modules/goals/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/__init__.py#L1-L1)

`lock_owned_goal_links` in `modules/goals/public.py` is the locking helper for task mutations that link goals. It accepts at most two distinct goal IDs and raises `ValueError` if the list has more than two entries or contains duplicates. It then selects the matching goals filtered by `scope.workspace_id`, orders them by `Goal.id`, and takes row locks with `with_for_update()`, so goal locks are always acquired in a stable order before task locks. If any requested goal is missing or belongs to another workspace, it raises `ValueError`.
Sources: [modules/goals/public.py:424-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L424-L450)

`GoalRead.references_fit_goal_bound` in `modules/goals/schemas.py` is an after-validator on the public goal read projection. It counts milestones, distinct linked task IDs, and entity IDs together and raises `ValueError` if the total exceeds 100, matching the persisted aggregate bound.
Sources: [modules/goals/schemas.py:130-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L130-L138)

## Interfaces and Dependencies

The goals module exposes six HTTP routes under `/api/v1/goals`. Each handler is registered in `modules/goals/routes.py`.

| Method | Path | Handler |
|---|---|---|
| GET | /api/v1/goals | `list_goals` |
| POST | /api/v1/goals | `create_goal` |
| GET | /api/v1/goals/{goal_id} | `get_goal` |
| PATCH | /api/v1/goals/{goal_id} | `update_goal` |
| DELETE | /api/v1/goals/{goal_id} | `delete_goal` |
| POST | /api/v1/goals/{goal_id}/accept-plan | `accept_plan` |

Sources: [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63) [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87) [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107) [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123) [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145) [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167)

The private helper `_admit` in `modules/goals/public.py` is the module's authorization entry point. It requires owner scope and captures or locks authorization before any goal or task locks are taken. It is a thin wrapper over `core.workspaces.admission.admit_scope`, using the scope label "goal workspace" and making admin viewers read-only when locking. It does not commit, so the caller owns the transaction and the lock ordering.

Sources: [modules/goals/public.py:88-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L88-L111)

## Data and State

The goals module keeps all persistent goal data in one table, `goals`, mapped by the private SQLAlchemy model `Goal`. The model has no relations to other tables. Each row is scoped by `workspace_id` and `owner_id`, and the `id` column defaults to a `uuid7` value. Progress, status, and planning data live on the row itself. `milestones` is a JSON list of dictionaries, and `entity_ids` and `accepted_proposals` are also stored as JSON. `revision` starts at 1 and `progress` at 0.0. `manual_progress` is a boolean that defaults to false. Timestamps `created_at` and `updated_at` default to `func.now()`.

Sources: [modules/goals/models.py:30-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L30-L112), [modules/goals/models.py:1-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L1-L112)

Changes to goal rows happen only through the `GoalService` facade in `modules/goals/public.py`, which wraps an async SQLAlchemy session. Most writes are row-level operations:

- `create_goal` adds a new `Goal` to the session.
- `update_goal` applies changes through `commit_with_replay`.
- `delete_goal` removes the row with `session.delete`.
- `accept_plan` replaces `goal.milestones` with the accepted milestone values.
- `reconcile_task_milestone` updates `goal.milestones` and `goal.progress` when a linked task changes.

Reads use `get_goal` (a single `session.scalar`), `list_goals` (`session.scalars`), and `lock_owned_goal_links`, which reads owned goal links. `list_deadlines_within` is a bounded read of goals with near deadlines.

Sources: [modules/goals/public.py:1089-1089](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1089-L1089), [modules/goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537), [modules/goals/public.py:734-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L734-L736), [modules/goals/public.py:770-770](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L770-L770), [modules/goals/public.py:436-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L436-L447), [modules/goals/public.py:1240-1251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1240-L1251)

The agent tools in `modules/goals/tools.py` do not touch the table directly. `_list`, `_get`, `_create`, `_update`, and `_delete` delegate to the matching `public` functions (`list_goals`, `get_goal`, `create_goal`, `update_goal`, `delete_goal`), so tool calls follow the same ownership and revision rules as the service layer.

Sources: [modules/goals/public.py:564-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L564-L581), [modules/goals/public.py:716-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L716-L722), [modules/goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829)

```mermaid
graph TD
    A[Agent tools _list _get _create _update _delete] --> B[public GoalService functions]
    C[REST routes] --> B
    B --> D[AsyncSession]
    D --> E[goals table via Goal model]
```

Sources: [modules/goals/tools.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L63-L63), [modules/goals/tools.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L76-L76), [modules/goals/tools.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L115-L115), [modules/goals/tools.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L127-L127), [modules/goals/tools.py:146-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L146-L146)

Export snapshots are built in pages. `export_page` returns bounded goal pages with content digests, and `validate_export_fences` re-checks those digests before a snapshot is published. Export models in the schemas hold the revision fences and validation results.

Sources: [modules/goals/public.py:161-223](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L161-L223), [modules/goals/public.py:226-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L226-L279)

Demo data is written by `ensure_demo_goals` in `modules/goals/seed.py`. For each fixture it computes a stable workspace-scoped ID, reads for an existing row, and inserts a `Goal` only if none exists. Existing rows are left untouched, including their revisions. The function calls `flush` but never `commit`, so the linked tasks and the completion receipt stay in one transaction. A durable coordinator receipt stops the seed from running again after hard deletion.

Sources: [modules/goals/seed.py:122-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L122-L127), [modules/goals/seed.py:131-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L131-L155), [modules/goals/seed.py:104-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L104-L158)

Input validation happens before any data is stored. The Pydantic models in `modules/goals/schemas.py` check bounds on milestones, entity references, and proposal size, and they perform no I/O. For example, `GoalCreate.references_fit_goal_bound` caps milestones plus entity IDs at 100, and `PlanProposal.references_fit_proposal_bound` caps proposal milestones plus tasks at 100 and unique entities at 100.

Sources: [modules/goals/schemas.py:130-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L130-L138), [modules/goals/schemas.py:52-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L52-L59), [modules/goals/schemas.py:200-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L200-L208)

## Error Handling

Pydantic schema constraints and model validators reject malformed payloads before any service code runs. `GoalCreate.title` must be 1 to 500 characters, `GoalCreate.progress` must be in the range 0.0 to 100.0, and `GoalCreate.milestones` allows at most 100 entries.

Sources: [modules/goals/schemas.py:33-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L33-L40)

`GoalExportFence.revision` must be between 1 and 9007199254740991, and `GoalExportFence.content_digest` must match `^[0-9a-f]{64}$`. `GoalExportPage` requires `owner_id` of at least 1, caps `items` and `fences` at 100 entries each, and caps `payload_bytes` at 16777216.

Sources: [modules/goals/schemas.py:249-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L249-L264)

`GoalCreate` validators reject duplicate milestone IDs, and reject payloads whose combined milestone and entity references exceed 100 or whose `entity_ids` contain duplicates.

`GoalUpdate.patch_has_mutation` rejects a patch that only sets `expected_revision`. It also rejects clearing `title`, `status`, or `manual_progress`, duplicate `entity_ids`, and combined milestone and entity references above 100. A separate `GoalUpdate.unique_milestones` validator rejects duplicate milestone IDs. `GoalRead.references_fit_goal_bound` applies the same 100-reference limit to responses.

Sources: [modules/goals/schemas.py:48-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L48-L58), [modules/goals/schemas.py:78-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L78-L98), [modules/goals/schemas.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L105-L106), [modules/goals/schemas.py:134-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L134-L136)

`PlanProposal` validators reject duplicate proposal milestone IDs and naive datetimes. A task's `due_at` must carry a timezone offset. A task cannot set both `due_at` and `due_date`. Task entity references must be unique and capped at 100. Combined milestones and tasks, and the union of entity references, are each capped at 100.

Sources: [modules/goals/schemas.py:181-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L181-L207), [modules/goals/schemas.py:190-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L190-L193)

`create_goal` rejects any milestone that already links a task, because a new goal cannot link tasks before it exists. It also rejects more than 100 combined milestone and entity references.

Sources: [modules/goals/public.py:548-551](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L548-L551)

Lookup and locking guards reject missing or foreign rows. `_lock_goal` raises when the row is missing. `require_active_goal_link` rejects task links to goals that are missing, owned by another workspace, or not `active`. `lock_owned_goal_links` rejects more than two goal IDs, duplicate IDs, and any mismatch between the locked rows and the requested IDs. `reconcile_task_milestone` rejects more than two locked goals.

Sources: [modules/goals/public.py:400-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L421), [modules/goals/public.py:432-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L432-L450), [modules/goals/public.py:497-498](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L497-L498)

Revision and concurrency guards protect writes. `update_goal` rejects a stale `expected_revision`, an exhausted revision at `MAX_REVISION`, attempts to clear `title` or `status`, and more than 100 combined references. `delete_goal` applies the same stale-revision and exhausted-revision checks. `get_goal` raises when the goal does not exist. `reconcile_task_milestone` also rejects exhausted revisions.

Sources: [modules/goals/public.py:656-691](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L656-L691), [modules/goals/public.py:737-738](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L737-L738), [modules/goals/public.py:809-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L820)

Plan acceptance is guarded at several levels. `_require_plan_acceptable` rejects a goal that is not `active`, a stale `expected_revision`, an exhausted revision, and a manifest of 1000 or more entries. `accept_plan` rejects more than 100 entity locks. `_replay_accepted_plan` raises when a repeated idempotent request carries a different content hash. `_check_plan_bounds` rejects manifests of 1000 or more entries, more than 100 total references, a `task_index` outside `proposal.tasks`, and duplicate milestone IDs.

Sources: [modules/goals/public.py:1016-1033](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1016-L1033), [modules/goals/public.py:1073-1074](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1073-L1074), [modules/goals/public.py:867-872](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L867-L872), [modules/goals/public.py:905-938](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L905-L938)

Export guards restrict access and page size. `export_page` raises when the owner does not match the actor, when `record_kind` is wrong, or when `limit` is outside 1 to 100. The same rule appears in the tasks module. `validate_export_fences` raises for an owner mismatch, a wrong `record_kind`, or more than 100 fences. When the observed count differs from `expected_snapshot_count`, it returns a mismatch result without raising. The tasks module applies the same count check.

Sources: [modules/goals/public.py:173-174](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L173-L174), [modules/tasks/public.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L154-L155), [modules/goals/public.py:239-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L239-L250), [modules/tasks/public.py:240-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L240-L243)

Seed admission in `_admit_seed` runs before any demo rows are inspected or created.
