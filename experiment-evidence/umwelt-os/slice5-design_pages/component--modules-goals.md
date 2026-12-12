# Goals Module (modules/goals)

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

The goals module (`modules/goals`) provides owner-scoped goal management for the application. It covers goal persistence, request validation, service operations, REST routes, agent tools, demo seeding, and the descriptor and erasure metadata for goals. Within the repository, it is one of the feature modules, and other modules must reach it through its public entry points and facades. The module's descriptor declares its metadata for core registration, including its id, version, dependencies, routes, events, tools, and erasure settings.

Sources: [modules/goals/schemas.py:43-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L43-L50) [modules/goals/schemas.py:100-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L100-L107)

This page covers the module's responsibilities for goal persistence and validation, including the `Goal`, `GoalCreate`, `GoalUpdate`, and `GoalRead` schemas and the rule that milestone IDs must be unique. The sibling Tasks module and the Key Flows, Architecture, Overview, and Configuration pages are linked from here, but they are outside this page's scope.

Sources: [modules/goals/schemas.py:43-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L43-L50) [modules/goals/schemas.py:100-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L100-L107)

## Responsibilities

- Defines goal persistence and request validation, including the `Goal`, `GoalCreate`, `GoalUpdate`, and `GoalRead` schemas and the rule that milestone IDs must be unique.
  Sources: [modules/goals/schemas.py:43-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L43-L50) [modules/goals/schemas.py:100-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L100-L107)

- Provides owner-scoped service operations (`create_goal`, `get_goal`, `list_goals`, `update_goal`, `delete_goal`) through the goals public contract.
  Sources: [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262)

- Enforces revision fencing on writes. Stale or exhausted revisions raise `GoalConflict`, and `update_goal` and `delete_goal` lock the goal row before changing it.
  Sources: [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726) [modules/goals/public.py:794-836](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L794-L836)

- Accepts AI plan proposals atomically and idempotently with `accept_plan`. A repeated `proposal_id` replays the stored manifest, and reused IDs with different content are rejected.
  Sources: [modules/goals/public.py:1036-1123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1036-L1123) [modules/goals/public.py:851-892](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L851-L892)

- Exposes protected REST routes under `/api/v1/goals` for listing, creating, reading, updating, deleting goals, and accepting plans.
  Sources: [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185)

- Registers goal agent tools on the `ToolRegistry`: read tools `goals.list` and `goals.get`, and approval-gated write tools `goals.create`, `goals.update`, and `goals.delete`.
  Sources: [modules/goals/tools.py:1-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L1-L253)

- Seeds demo goals for the owner through the seed helpers.
  Sources: [modules/goals/seed.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L35-L35)

- Produces bounded export pages with content digests, validates those fences before publication, and lists goals with near deadlines for the due-task sweep.
  Sources: [modules/goals/public.py:161-223](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L161-L223) [modules/goals/public.py:226-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L226-L279) [modules/goals/public.py:1221-1256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1221-L1256)

- Declares the `goals` table ownership for account erasure. The erasure coordinator must still validate the persisted deletion operation before acting on it.
  Sources: [modules/goals/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L1-L14)

## Key Files and Symbols

The goals module is described by a descriptor file, a package initializer, a public locking helper, and a read-schema validator. The descriptor declares the module's metadata for core registration: id, version, dependencies, routes, events, tools, and erasure settings. It also creates a module-level descriptor instance.

Sources: [modules/goals/descriptor.py:1-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L1-L42)

The package initializer `modules/goals/__init__.py` is a single line, so it carries no symbols of its own.

Sources: [modules/goals/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/__init__.py#L1-L1)

| Symbol | File | Role |
|---|---|---|
| `lock_owned_goal_links` | `modules/goals/public.py` | Locks up to two owner goals in stable ID order before task locks are taken. |
| `GoalRead.references_fit_goal_bound` | `modules/goals/schemas.py` | Model validator that enforces the aggregate reference bound on goal read projections. |

Sources: [modules/goals/public.py:424-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L424-L450), [modules/goals/schemas.py:130-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L130-L138)

`lock_owned_goal_links` is the main cross-module entry point for task mutations. It rejects more than two goal IDs or any duplicate IDs, then selects matching `Goal` rows filtered by `scope.workspace_id`, ordered by `Goal.id`, and locked with `with_for_update()`. It raises an error if any requested goal is missing or belongs to another workspace.

Sources: [modules/goals/public.py:424-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L424-L450)

`GoalRead.references_fit_goal_bound` runs after validation on the public read model. It counts milestones, distinct linked task IDs, and `entity_ids`, and rejects the goal if the total exceeds 100.

Sources: [modules/goals/schemas.py:130-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L130-L138)

## Interfaces and Dependencies

The goals module exposes its REST interface under `/api/v1/goals`. The collection route `GET /api/v1/goals` is handled by `list_goals`, and `POST /api/v1/goals` is handled by `create_goal`.

Sources: [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63) [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87)

Single-goal routes use the `{goal_id}` path parameter. `GET /api/v1/goals/{goal_id}` is handled by `get_goal`, `PATCH /api/v1/goals/{goal_id}` by `update_goal`, and `DELETE /api/v1/goals/{goal_id}` by `delete_goal`.

Sources: [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107) [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123) [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145)

The plan-acceptance route `POST /api/v1/goals/{goal_id}/accept-plan` is handled by `accept_plan`. This is the endpoint through which an AI goal plan is accepted.

Sources: [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167)

The module depends on the core workspace admission layer. The private helper `_admit` in `modules/goals/public.py` is a thin wrapper over `core.workspaces.admission.admit_scope`. It passes the scope, the multi-workspace flag, the lock flag, and an optional expected access fence, and it limits scopes to the goal workspace label. Admin viewers are read-only when a lock is requested. `_admit` does not commit, so the caller owns the transaction and the lock ordering.

Sources: [modules/goals/public.py:88-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L88-L111)


Sources: [modules/goals/public.py:88-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L88-L111)

## Data and State

The component persists owner goals in one table, `goals`, which the private SQLAlchemy model `Goal` maps. Each row is scoped to a workspace through `workspace_id` and records its `owner_id`, `title`, optional `description` and `desired_outcome`, and an optional `deadline`. Tracking fields include `progress` (default 0.0), `manual_progress` (default false), and `status` (default `active`). Structured data lives in the list columns `milestones`, `entity_ids`, and `accepted_proposals`, each defaulting to an empty list. A `revision` counter starts at 1, and `created_at` and `updated_at` default to the database time. The model declares no relations, and it includes JSONB fields plus database check and unique constraints.

Sources: [modules/goals/models.py:30-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L30-L112)

Sources: [modules/goals/models.py:1-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L1-L112)

The `GoalService` facade in `modules/goals/public.py` makes all changes through an async SQLAlchemy session. Creation adds a new `Goal` row, updates go through `commit_with_replay`, and reconciliation assigns `milestones` and `progress` directly on the goal. Deletion removes the row from the session. Reads use `session.scalar` for single goals and `session.scalars` for lists, and a bounded query returns goals with near deadlines.

| Operation | Symbol | Mechanism | Location |
|---|---|---|---|
| Create | `create_goal` | `session.add` | `modules/goals/public.py:564-581` |
| Update | `update_goal` | `commit_with_replay` | `modules/goals/public.py:716-722` |
| Reconcile milestones and progress | goal update | `goal.milestones` and `goal.progress` assignment | `modules/goals/public.py:535-537` |
| Read one | `get_goal` | `session.scalar` | `modules/goals/public.py:734-736` |
| Read many | `list_goals` | `session.scalars` | `modules/goals/public.py:770-770` |
| Locked read | goal lock read | `session.scalars` | `modules/goals/public.py:436-447` |
| Deadline query | `list_deadlines_within` | bounded read | `modules/goals/public.py:1240-1251` |
| Delete | `delete_goal` | `session.delete` | `modules/goals/public.py:829-829` |

Sources: [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262)

Sources: [modules/goals/public.py:436-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L436-L447)

Sources: [modules/goals/public.py:535-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L581)

Sources: [modules/goals/public.py:716-770](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L716-L770)

Sources: [modules/goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829)

Sources: [modules/goals/public.py:1240-1251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1240-L1251)

Agent tools in `modules/goals/tools.py` do not write to the session directly. The goal create, update, and delete tools call `create_goal`, `update_goal`, and `delete_goal`, and the read tools call `get_goal` and `list_goals`, so every tool-driven change follows the same service path.

Sources: [modules/goals/tools.py:63-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L63-L146)

Before any write, the Pydantic DTOs in `modules/goals/schemas.py` check the data without performing I/O. They cap milestones plus entity references at 100 per goal and reject duplicate `entity_ids`, and proposals are bounded in the same way.

Sources: [modules/goals/schemas.py:52-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L52-L59)

Sources: [modules/goals/schemas.py:200-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L200-L208)

The demo seeder `ensure_demo_goals` in `modules/goals/seed.py` adds only missing goals to the owner workspace. It reads existing rows scoped to that workspace and leaves them unchanged, including their revisions. It calls `flush` but never `commit`, so the seeded goals, their linked tasks, and the completion receipt stay in one transaction. A durable coordinator receipt stops the function from running again after hard deletion.

Sources: [modules/goals/seed.py:104-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L104-L158)

## Error Handling

Bad input and invalid state are rejected in two layers. Request models in `GoalCreate`, `GoalUpdate`, and the plan and export schemas check payload shape and limits before any service call. Service functions in `modules/goals/public.py` then check state, such as revision numbers, row existence, goal status, and reference counts.

Sources: [modules/goals/schemas.py:78-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L78-L98)

The table below lists the field-level validation rules on the request and export schemas.

| Target | Constraint | Limit |
|---|---|---|
| `GoalCreate.title` | min and max length | 1 to 500 |
| `GoalCreate.progress` | range | 0.0 to 100.0 |
| `GoalCreate.milestones` | max length | 100 |
| `GoalUpdate.expected_revision` | min | 1 |
| `ProposalMilestone.task_index` | range | 0 to 99 |
| `GoalExportFence.revision` | min and max | 1 to 9007199254740991 |
| `GoalExportFence.content_digest` | pattern | 64 lowercase hex characters |
| `GoalExportPage.items` and `fences` | max length | 100 each |

Sources: [modules/goals/schemas.py:33-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L33-L37) [modules/goals/schemas.py:40-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L40-L40) [modules/goals/schemas.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L76-L76) [modules/goals/schemas.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L163-L163) [modules/goals/schemas.py:249-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L249-L250) [modules/goals/schemas.py:262-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L262-L263) [modules/goals/models.py:66-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L66-L66)

Model validators in `GoalUpdate.patch_has_mutation` reject a patch that changes only `expected_revision`. They also reject clearing `title`, `status`, or `manual_progress`, duplicate `entity_ids`, and more than 100 combined milestone and entity references. Failures raise `ValueError`.

Sources: [modules/goals/schemas.py:82-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L82-L98)

`create_goal` rejects two inputs before it writes anything. A new goal cannot link tasks, because the goal does not exist yet. A goal also cannot carry more than 100 combined milestone and entity references.

Sources: [modules/goals/public.py:548-551](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L548-L551)

`require_active_goal_link` rejects a task link when the goal is missing, belongs to another workspace, or is not `active`. The check raises `ValueError`.

Sources: [modules/goals/public.py:405-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L405-L421)

Revision checks guard optimistic concurrency. The `*_revision_exhausted` guards reject any write when `goal.revision >= MAX_REVISION`. `stale_revision` covers accepting a plan proposal against an outdated goal revision.

Sources: [modules/goals/public.py:656-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L656-L667) [modules/goals/public.py:809-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L820) [modules/goals/public.py:1020-1031](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1020-L1031)

Missing or inactive goals are rejected before work continues. `get_goal` raises when the goal is `None`, `goal_inactive` rejects any goal whose status is not `active`, and the row-level guard rejects a missing row.

Sources: [modules/goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401) [modules/goals/public.py:737-738](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L737-L738) [modules/goals/public.py:1016-1019](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1016-L1019)

Plan acceptance has its own bounds and integrity checks. `PlanProposal` requires timezone-aware `task.due_at` values and rejects a task that sets both `due_at` and `due_date`. `_check_plan_bounds` caps the manifest at 1000 entries and total references at 100, checks that each `task_index` is within the task list, and rejects duplicate milestone IDs. `_replay_accepted_plan` rejects a replayed plan whose content hash differs from the stored one.

Sources: [modules/goals/schemas.py:190-197](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L190-L197) [modules/goals/public.py:867-872](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L867-L872) [modules/goals/public.py:905-938](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L905-L938)

Link and reconciliation calls are capped. `goal_ids` may contain at most two unique IDs, and every ID must match a stored row. Entity lock sets and goal reference counts are capped at 100.

Sources: [modules/goals/public.py:432-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L432-L450) [modules/goals/public.py:497-498](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L497-L498) [modules/goals/public.py:690-691](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L690-L691) [modules/goals/public.py:1073-1074](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1073-L1074)

Export paging rejects requests for the wrong owner, record kind, or page size. `validate_export_fences` rejects oversized or foreign fence inputs by throwing. A changed snapshot count instead returns an error value, so the caller can detect the change without an exception. The tasks module applies the same checks to its own export paging.

Sources: [modules/goals/public.py:173-174](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L173-L174) [modules/goals/public.py:239-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L239-L250) [modules/tasks/public.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L154-L155) [modules/tasks/public.py:240-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L240-L243)

Seed admission in `_admit_seed` rejects a scope that is neither a `WorkspaceContext` nor an `InternalJobScope`, a `WorkspaceContext` whose role is not `owner`, and a multi-workspace flag that is not a boolean. The first two checks raise `TypeError` and `ForbiddenError`. The flag check raises `TypeError`.

Sources: [modules/goals/seed.py:18-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L18-L32)
