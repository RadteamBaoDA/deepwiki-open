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

The Goals Module is the backend component that manages owner-scoped goals. It handles goal create, read, list, update, and delete with revision checks on writes. It also reconciles milestones with linked tasks, accepts AI-proposed plans idempotently, produces paginated export snapshots, exposes protected REST routes under `/api/v1/goals`, registers goal agent tools, and seeds demo goal data. The component is one of the modular feature packages in the repository, and its backend sits alongside a separate web feature package for the same domain.

Sources: [modules/goals/descriptor.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py)

Within the repository, `modules/goals/descriptor.py` declares the module's descriptor metadata for core registration, including the module id, version, dependencies, routes, events, tools, and erasure settings. The goals module also declares which of its tables the account-erasure coordinator owns. It depends on the core and auth layers for identity and session handling, and it works with the [Tasks Module](component--modules-tasks) for milestone-linked task state. For the wider system, see [Architecture](architecture) and [Overview](overview).

Sources: [modules/goals/descriptor.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py)

## Responsibilities

- Manages owner-scoped goals: creates, reads, lists, updates, and deletes them, with revision checks on writes (`get_goal`, `list_goals`, `update_goal`, `delete_goal`).
- Reconciles milestone completion and progress with linked tasks (`reconcile_task_milestone`).
- Accepts AI-proposed plans idempotently, storing a content hash and task manifest so repeated acceptance replays the earlier result (`accept_plan`, `_replay_accepted_plan`).
- Produces paginated export snapshots and rechecks their digests before publication (`export_page`, `validate_export_fences`).
- Exposes protected REST routes under `/api/v1/goals` for list, create, get, update, delete, and accept-plan (`list_goals`, `create_goal`, `get_goal`, `update_goal`, `delete_goal`, `accept_plan`).
- Registers goal agent tools: read tools `goals.list` and `goals.get`, plus approval-gated write tools `goals.create`, `goals.update`, and `goals.delete` (`register_goal_tools`).
- Seeds demo goal data (`ensure_demo_goals`).
- Declares which goal tables the account-erasure coordinator owns (`AccountErasureOwner`).

Sources: [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262); [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185); [modules/goals/tools.py:1-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L1-L253); [modules/goals/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L1-L14); [modules/goals/seed.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L35-L35)

## Key Files and Symbols

`modules/goals/descriptor.py` declares the goals module's descriptor metadata for core registration. The metadata covers the module id, version, dependencies, routes, events, tools, and erasure settings. The file also creates a module-level descriptor instance.

Sources: [modules/goals/descriptor.py:1-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L1-L42)

`modules/goals/__init__.py` is a one-line file.

Sources: [modules/goals/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/__init__.py#L1-L1)

`lock_owned_goal_links` in `modules/goals/public.py` locks at most two existing owner goals in stable ID order, before any task locks are taken. It raises `ValueError` if more than two goals are given or if the IDs are not distinct. It returns early when the list is empty. Otherwise it selects the goals scoped to the caller's workspace, using `with_for_update()` and ordering by `Goal.id`. If any requested goal is missing or belongs to another workspace, it raises `ValueError`.

Sources: [modules/goals/public.py:424-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L424-L450)

`GoalRead` in `modules/goals/schemas.py` has the model validator `references_fit_goal_bound`. It enforces the persisted aggregate bound on public goal read projections: the number of milestones, plus the number of distinct linked task IDs, plus the number of entity IDs, must not exceed 100.

Sources: [modules/goals/schemas.py:130-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L130-L138)

## Interfaces and Dependencies

The goals module exposes six HTTP endpoints under `/api/v1/goals`. Each one maps to a handler in the routes file.

| Method | Path | Handler |
|---|---|---|
| GET | /api/v1/goals | `list_goals` |
| POST | /api/v1/goals | `create_goal` |
| GET | /api/v1/goals/{goal_id} | `get_goal` |
| PATCH | /api/v1/goals/{goal_id} | `update_goal` |
| DELETE | /api/v1/goals/{goal_id} | `delete_goal` |
| POST | /api/v1/goals/{goal_id}/accept-plan | `accept_plan` |

Sources: [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63) [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87) [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107) [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123) [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145) [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167)

The module's private `_admit` helper depends on the shared workspace admission function `core.workspaces.admission.admit_scope`. It requires owner scope and captures or locks authorization before any goal or task locks are taken. It passes the label `goal workspace` and marks admin viewers as read-only when a lock is requested. The helper does not commit, so the caller owns the transaction and the lock ordering.

Sources: [modules/goals/public.py:88-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L88-L111)

## Data and State

Goals are stored in the `goals` table through the private SQLAlchemy model `Goal`. The columns cover ownership and scope (`workspace_id`, `owner_id`), identity (`id`, defaulting to `uuid7`), descriptive fields (`title`, `description`, `desired_outcome`, `deadline`), and tracking fields (`progress` defaulting to 0.0, `manual_progress`, `status` defaulting to `active`). Three JSON lists hold `milestones`, `entity_ids`, and `accepted_proposals`. A `revision` column starts at 1, and `created_at` and `updated_at` are set by the database. The model declares no relations.

Sources: [modules/goals/models.py:30-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L30-L112)

The `GoalService` facade in `modules/goals/public.py` performs all goal reads and writes through an async SQLAlchemy session. The table below lists the main mutations and reads, with the mechanism each one uses.

| Operation | Effect on `Goal` | Mechanism |
|---|---|---|
| `create_goal` | Inserts a new row | `session.add` |
| `update_goal` | Updates stored fields | `commit_with_replay` |
| `delete_goal` | Removes the row | `session.delete` |
| `accept_plan` | Replaces `milestones` with the accepted milestone values | `goal.milestones = milestone_values` |
| `reconcile_task_milestone` | Updates `milestones` and `progress` | Attribute assignment |
| `get_goal` | Reads one goal | `session.scalar` |
| `list_goals` | Reads goals for an owner | `session.scalars` |
| `lock_owned_goal_links` | Reads owned goal links | `session.scalars` |
| `list_deadlines_within` | Reads goals with near deadlines, bounded | Bounded read |

Sources: [modules/goals/public.py:564-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L564-L581), [modules/goals/public.py:716-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L716-L722), [modules/goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829), [modules/goals/public.py:1089-1089](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1089-L1089), [modules/goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537), [modules/goals/public.py:734-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L734-L736), [modules/goals/public.py:770-770](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L770-L770), [modules/goals/public.py:436-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L436-L447), [modules/goals/public.py:1240-1251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1240-L1251)

The agent tools in `modules/goals/tools.py` do not touch the table directly. `_list`, `_get`, `_create`, `_update`, and `_delete` each delegate to the matching public function. `_get` is used only by tests.

Sources: [modules/goals/tools.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L63-L63), [modules/goals/tools.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L76-L76), [modules/goals/tools.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L115-L115), [modules/goals/tools.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L127-L127), [modules/goals/tools.py:146-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L146-L146)

The demo seed in `modules/goals/seed.py` is an idempotent insert. `ensure_demo_goals` checks each fixed goal ID with a workspace-scoped read. It adds only the missing goals, with revision 1 and milestone IDs derived for the owner's workspace. Existing rows are left untouched, including their revisions and edits. The function flushes but never commits, so the linked tasks and the completion receipt are written in one transaction.

Sources: [modules/goals/seed.py:122-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L122-L127), [modules/goals/seed.py:131-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L131-L155), [modules/goals/seed.py:104-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L104-L158)

Size limits are enforced before data reaches the table. A goal may hold at most 100 combined milestone and entity references, and its `entity_ids` must be unique. A proposal is bounded the same way, and its distinct entity union is capped at 100. Export models carry revision fences and bounded goal pages. Export snapshots are paginated, each carries a content digest, and digests are re-validated before publication.

Sources: [modules/goals/schemas.py:52-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L52-L59), [modules/goals/schemas.py:200-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L200-L208), [modules/goals/schemas.py:130-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L130-L138), [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262)

## Error Handling

Input validation starts in the Pydantic schemas. `GoalCreate.title` must be between 1 and 500 characters, `GoalCreate.progress` must fall in 0.0 to 100.0, and `GoalCreate.milestones` accepts at most 100 items. `GoalCreate.unique_milestones` rejects duplicate milestone IDs, and `GoalCreate.references_fit_goal_bound` rejects duplicate `entity_ids` and any combined milestone and entity count above 100.
Sources: [modules/goals/schemas.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L33-L33) [modules/goals/schemas.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L37-L37) [modules/goals/schemas.py:40-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L40-L40) [modules/goals/schemas.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L48-L49) [modules/goals/schemas.py:55-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L55-L58)

`GoalUpdate` applies stricter checks. `expected_revision` must be at least 1. `GoalUpdate.patch_has_mutation` rejects a patch that only carries `expected_revision`, clears on `title`, `status`, or `manual_progress`, duplicate `entity_ids`, and combined references above 100. `GoalUpdate.unique_milestones` rejects duplicate milestone IDs. `GoalRead.references_fit_goal_bound` applies the same 100-reference bound to read models.
Sources: [modules/goals/schemas.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L76-L76) [modules/goals/schemas.py:82-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L82-L97) [modules/goals/schemas.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L105-L106) [modules/goals/schemas.py:134-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L134-L136)

`PlanProposal` validates AI-proposed plans before they reach the service layer. `ProposalMilestone.task_index` must be in the range 0 to 99. Proposal milestone IDs must be unique. `PlanProposal.task_instants_are_aware` rejects naive `due_at` values, rejects tasks that set both `due_at` and `due_date`, and enforces unique, bounded `entity_ids` per task. The proposal's milestone plus task count and entity union are also capped at 100.
Sources: [modules/goals/schemas.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L163-L163) [modules/goals/schemas.py:181-182](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L181-L182) [modules/goals/schemas.py:190-197](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L190-L197) [modules/goals/schemas.py:203-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L203-L207)

Export pagination and fences have their own bounds. `GoalExportFence.revision` must be between 1 and 9007199254740991, and `GoalExportFence.content_digest` must match a 64-character lowercase hex pattern. `GoalExportPage` caps `items` and `fences` at 100 entries and `payload_bytes` at 16,777,216. `GoalExportValidation.observed_snapshot_count` must be at least 0. At runtime, `export_page` in both the goals and tasks modules throws when the owner does not match the actor, the record kind is wrong, or `limit` is outside 1 to 100. `validate_export_fences` throws when the owner or kind is wrong or when more than 100 fences are supplied. When a snapshot count differs from `expected_snapshot_count`, it returns an error rather than throwing.
Sources: [modules/goals/schemas.py:249-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L249-L250) [modules/goals/schemas.py:258-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L258-L264) [modules/goals/schemas.py:278-278](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L278-L278) [modules/goals/public.py:173-174](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L173-L174) [modules/tasks/public.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L154-L155) [modules/goals/public.py:239-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L239-L240) [modules/goals/public.py:247-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L247-L250) [modules/tasks/public.py:240-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L240-L243)

Revision fencing protects writes against stale clients. `update_goal` throws when `expected_revision` differs from the stored revision, when the revision has reached `MAX_REVISION`, or when a title or status is cleared. It also rejects updates whose combined references exceed 100. `delete_goal` applies the same revision mismatch and `MAX_REVISION` checks. `get_goal` throws when the goal is not found.
Sources: [modules/goals/public.py:656-672](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L656-L672) [modules/goals/public.py:690-691](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L690-L691) [modules/goals/public.py:737-738](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L737-L738) [modules/goals/public.py:809-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L820)

`create_goal` rejects task links on a goal that does not exist yet and enforces the 100-reference limit. Task-to-goal links are guarded by `require_active_goal_link`, which throws when the goal is missing, belongs to another workspace, or is not active. `_lock_goal` throws when its row lookup returns nothing. `lock_owned_goal_links` throws when more than two goals are locked, when IDs are duplicated, or when the returned rows do not match the requested IDs. `reconcile_task_milestone` throws when more than two goals are locked or when the goal has reached `MAX_REVISION`.
Sources: [modules/goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401) [modules/goals/public.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L420-L421) [modules/goals/public.py:432-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L432-L433) [modules/goals/public.py:449-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L449-L450) [modules/goals/public.py:497-498](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L497-L498) [modules/goals/public.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L529-L534) [modules/goals/public.py:548-551](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L548-L551)

Plan acceptance has the most guards. `_require_plan_acceptable` rejects a stale `expected_revision`, a goal at `MAX_REVISION`, a goal that is not active, and a manifest of 1000 or more entries. `_check_plan_bounds` rejects manifests of 1000 or more entries, more than 100 total references, a `task_index` that points past the proposal's tasks, and duplicate proposal milestone IDs. `_replay_accepted_plan` throws when a previously accepted plan's `content_hash` differs from the current fingerprint, which keeps idempotent replay safe. `accept_plan` rejects more than 100 entity locks.
Sources: [modules/goals/public.py:867-872](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L867-L872) [modules/goals/public.py:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L905-L906) [modules/goals/public.py:919-938](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L919-L938) [modules/goals/public.py:1016-1033](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1016-L1033) [modules/goals/public.py:1073-1074](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1073-L1074)

Seed operations are restricted by `_admit_seed` before any demo rows are read or created. It throws `TypeError` when the scope is not a `WorkspaceContext` or `InternalJobScope`, and raises `ForbiddenError` when a workspace scope's role is not `owner`. It also throws `TypeError` when the multi-workspace flag is not a boolean.
Sources: [modules/goals/seed.py:18-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L18-L32)
