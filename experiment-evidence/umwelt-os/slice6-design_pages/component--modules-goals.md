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

The goals module (`modules/goals`) is the server-side part of owner-scoped goal management. It handles goal persistence, REST routes, agent tools, export snapshots, plan acceptance, and demo seed data. It depends on the tasks module.
Sources: [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726) [modules/goals/models.py:30-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L30-L112)

Within the repository, the module sits among the feature modules. Each feature module registers a descriptor with core, and the module-level descriptor in `modules/goals/descriptor.py` declares its id, version, dependencies, routes, events, tools, and erasure settings. The client-side web app (`apps/web`) is separate and calls this module over its HTTP routes.
Sources: [modules/goals/descriptor.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py)

Sources: [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726)

## Responsibilities

- Persists owner goals and applies revision-fenced reads, lists, updates, and deletes through `get_goal`, `list_goals`, `update_goal`, and `delete_goal`.
  Sources: [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726) [modules/goals/public.py:729-748](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L729-L748) [modules/goals/public.py:751-791](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L751-L791) [modules/goals/public.py:794-836](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L794-L836)

- Exposes the protected REST routes under `/api/v1/goals`, including `list_goals`, `create_goal`, `get_goal`, `update_goal`, `delete_goal`, and `accept_plan`.
  Sources: [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185)

- Accepts AI plan proposals once per `proposal_id` through `accept_plan`, and replays the stored manifest for repeated accepts via `_replay_accepted_plan`.
  Sources: [modules/goals/public.py:1036-1123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1036-L1123) [modules/goals/public.py:851-892](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L851-L892)

- Checks whether a goal can accept a proposal (`_require_plan_acceptable`) and validates reference bounds and milestone identities (`_check_plan_bounds`).
  Sources: [modules/goals/public.py:1008-1033](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1008-L1033) [modules/goals/public.py:894-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L894-L939)

- Reconciles milestone completion and progress with linked tasks through `reconcile_task_milestone`.
  Sources: [modules/goals/public.py:486-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L486-L537)

- Registers goal agent tools on the ToolRegistry: read tools `goals.list` and `goals.get`, and approval-gated write tools `goals.create`, `goals.update`, and `goals.delete`.
  Sources: [modules/goals/tools.py:1-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L1-L253)

- Produces bounded owner export pages with per-record content digests through `export_page`, and rechecks those digests and the owner inventory through `validate_export_fences`.
  Sources: [modules/goals/public.py:161-223](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L161-L223) [modules/goals/public.py:226-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L226-L279)

- Lists active goals with approaching deadlines for the due sweep through `list_deadlines_within`.
  Sources: [modules/goals/public.py:1221-1256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1221-L1256)

- Declares the goals table ownership for account erasure through `AccountErasureOwner`. Callers must validate the persisted deletion operation before using it.
  Sources: [modules/goals/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L1-L14)

- Supplies demo seed helpers, such as `_ws_id`, which maps seed identifiers to workspace-scoped UUIDs.
  Sources: [modules/goals/seed.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L35-L35)

## Key Files and Symbols

`modules/goals/descriptor.py` declares the goals module's descriptor metadata for core registration. This covers its id, version, dependencies, routes, events, tools, and erasure settings. The file also creates a module-level descriptor instance.

Sources: [modules/goals/descriptor.py:1-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L1-L42)

`modules/goals/__init__.py` is a one-line file, and no key symbols are recorded for it.

Sources: [modules/goals/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/__init__.py#L1-L1)

`lock_owned_goal_links` in `modules/goals/public.py` locks at most two existing owner goals in stable ID order, before any task locks are taken. It raises `ValueError` if more than two goal IDs are given, if the IDs contain duplicates, or if any goal is missing or belongs to another workspace. Goal rows are selected with `with_for_update()`, filtered by the scope's `workspace_id`.

Sources: [modules/goals/public.py:424-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L424-L450)

`references_fit_goal_bound` is a validator on `GoalRead` in `modules/goals/schemas.py`. It runs after model construction and counts milestones, distinct linked task IDs, and entity IDs. It raises `ValueError` when the total exceeds 100, which enforces the persisted aggregate bound on public goal read projections.

Sources: [modules/goals/schemas.py:130-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L130-L138)

## Interfaces and Dependencies

The goals module exposes six HTTP endpoints under `/api/v1/goals`. Each route is registered in `modules/goals/routes.py`, and each handler is a named function.

| Method | Path | Handler |
|---|---|---|
| GET | `/api/v1/goals` | `list_goals` |
| POST | `/api/v1/goals` | `create_goal` |
| GET | `/api/v1/goals/{goal_id}` | `get_goal` |
| PATCH | `/api/v1/goals/{goal_id}` | `update_goal` |
| DELETE | `/api/v1/goals/{goal_id}` | `delete_goal` |
| POST | `/api/v1/goals/{goal_id}/accept-plan` | `accept_plan` |

Sources: [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63), [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87), [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107), [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123), [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145), [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167)


For access control, the module calls the private helper `_admit` in `modules/goals/public.py`. This helper is a thin wrapper over `core.workspaces.admission.admit_scope`. It requires owner scope before goal and task locks are taken. It passes the label `goal workspace` and allows all scope types. When a lock is requested, admin viewers are read-only. The helper does not commit. The caller owns the transaction and the lock ordering.

Sources: [modules/goals/public.py:88-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L88-L111)

## Data and State

The goals module stores its data in the `goals` table through the private SQLAlchemy model `Goal`. Each row carries a workspace-scoped `workspace_id`, a `uuid7` `id`, the `owner_id`, and the goal content (`title`, `description`, `desired_outcome`, `deadline`). It also holds tracking state: `progress` (default 0.0), `manual_progress`, `status` (default `active`), and `revision` (default 1). `milestones`, `entity_ids`, and `accepted_proposals` are JSON lists that default to empty. The model declares no relations, so milestones and linked tasks are kept inside the goal row rather than in separate tables.
Sources: [modules/goals/models.py:30-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L30-L112)

Goal writes go through the `GoalService` facade over an async SQLAlchemy session. `delete_goal` removes the row with `session.delete`. `update_goal` persists changes through `commit_with_replay`. Milestone-to-task reconciliation therefore changes the stored milestone list and progress value in place.
Sources: [modules/goals/public.py:564-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L564-L581)
Sources: [modules/goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829)
Sources: [modules/goals/public.py:716-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L716-L722)
Sources: [modules/goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537)
Sources: [modules/goals/public.py:1089-1089](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1089-L1089)

Reads use targeted session queries. `list_deadlines_within` runs a bounded query that returns goals with near deadlines. Each query filters by owner or workspace scope.
Sources: [modules/goals/public.py:734-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L734-L736)
Sources: [modules/goals/public.py:770-770](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L770-L770)
Sources: [modules/goals/public.py:436-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L436-L447)
Sources: [modules/goals/public.py:1240-1251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1240-L1251)

The agent tools in `modules/goals/tools.py` do not touch the table directly. They call the public functions `list_goals`, `get_goal`, `create_goal`, `update_goal`, and `delete_goal`, so every agent-driven change follows the same persistence path as the REST routes.
Sources: [modules/goals/tools.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L63-L63)
Sources: [modules/goals/tools.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L76-L76)
Sources: [modules/goals/tools.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L115-L115)
Sources: [modules/goals/tools.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L127-L127)
Sources: [modules/goals/tools.py:146-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L146-L146)

The demo seed in `ensure_demo_goals` is idempotent. For each fixture it checks whether a goal with a workspace-scoped ID already exists. Existing rows stay untouched, including their revisions. Missing goals are added with stable milestone and task IDs derived from the owner workspace scope. The function calls `flush` but never `commit`, so the seeded goals and their linked tasks commit together in one transaction.
Sources: [modules/goals/seed.py:104-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L104-L158)

Export snapshots and plan proposals rely on the revision counter as a fence. Export models hold revision fences and bounded goal pages, and `export_page` and `validate_export_fences` check content digests and fences again before publication. Proposal validation enforces bounds on milestones, tasks, and unique entities before any data is accepted.
Sources: [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262)
Sources: [modules/goals/schemas.py:130-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L130-L138)
Sources: [modules/goals/schemas.py:200-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L200-L208)

## Error Handling

Schema validation in `GoalCreate` rejects a `title` outside 1 to 500 characters and a `progress` value outside 0.0 to 100.0. It also caps `milestones` at 100 entries.
Sources: [modules/goals/schemas.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L33-L33) [modules/goals/schemas.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L37-L37) [modules/goals/schemas.py:40-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L40-L40)

`GoalCreate.unique_milestones` throws when milestone IDs repeat.
Sources: [modules/goals/schemas.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L48-L49)

`GoalUpdate.patch_has_mutation` rejects a patch that changes only `expected_revision`. It also rejects clearing `title`, `status`, or `manual_progress`, duplicate `entity_ids`, and more than 100 combined milestone and entity references.
Sources: [modules/goals/schemas.py:82-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L82-L97)

Plan proposal schemas reject naive timestamps on `task.due_at`. They also reject a task that sets both `due_at` and `due_date`, duplicate or more than 100 `entity_ids`, and a `task_index` outside 0 to 99.
Sources: [modules/goals/schemas.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L163-L163) [modules/goals/schemas.py:190-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L190-L193) [modules/goals/schemas.py:194-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L194-L195) [modules/goals/schemas.py:196-197](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L196-L197)

`create_goal` rejects any milestone that links a task, because the goal does not exist yet. It also rejects more than 100 combined milestone and entity references.
Sources: [modules/goals/public.py:548-551](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L548-L551)

Revision guards protect against concurrent edits. `stale_revision` throws when a plan proposal's `expected_revision` no longer matches the goal.
Sources: [modules/goals/public.py:656-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L656-L667) [modules/goals/public.py:809-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L820) [modules/goals/public.py:1020-1031](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1020-L1031)

Link and status guards keep task-to-goal references valid. `require_active_goal_link` throws when the goal is missing, belongs to another workspace, or is not `active`. `goal_inactive` rejects inactive goals.
Sources: [modules/goals/public.py:405-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L405-L421) [modules/goals/public.py:432-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L432-L433) [modules/goals/public.py:449-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L449-L450) [modules/goals/public.py:497-498](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L497-L498) [modules/goals/public.py:737-738](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L737-L738) [modules/goals/public.py:1016-1019](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1016-L1019)

Plan acceptance checks are in `_check_plan_bounds` and `_replay_accepted_plan`. The bounds check throws when the manifest has 1000 or more entries, when total references exceed 100, when a `task_index` points past the end of `proposal.tasks`, or when milestone IDs repeat. `_replay_accepted_plan` throws when the stored `content_hash` differs from the current fingerprint. The entity lock path also throws when more than 100 entity lock IDs are requested.
Sources: [modules/goals/public.py:867-872](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L867-L872) [modules/goals/public.py:905-938](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L905-L938) [modules/goals/public.py:1032-1033](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1032-L1033) [modules/goals/public.py:1073-1074](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1073-L1074)

Export guards limit pages and validate fences. `export_page` throws when the owner does not match the actor, the record kind is wrong, or `limit` is outside 1 to 100. `validate_export_fences` throws on a bad owner, a wrong record kind, or more than 100 fences. If the observed snapshot count differs from the expected count, it returns an error instead of throwing. The schema bounds `GoalExportFence.revision` to 1 through 9007199254740991, requires `content_digest` to be 64 lowercase hex characters, and limits `payload_bytes` to 16777216. The tasks module applies the same export checks.
Sources: [modules/goals/public.py:173-174](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L173-L174) [modules/goals/public.py:239-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L239-L250) [modules/goals/schemas.py:249-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L249-L250) [modules/goals/schemas.py:258-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L258-L264) [modules/tasks/public.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L154-L155) [modules/tasks/public.py:240-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L240-L243)

Demo seeding is restricted to an explicit workspace scope. `_admit_seed` throws a `TypeError` when the scope is neither a `WorkspaceContext` nor an `InternalJobScope`. It raises `ForbiddenError` when a `WorkspaceContext` role is not `owner`. It also throws a `TypeError` when the multi-workspace feature flag is not a boolean.
Sources: [modules/goals/seed.py:18-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L18-L32)
