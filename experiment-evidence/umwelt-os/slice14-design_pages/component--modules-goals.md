# Goals Backend Module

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

The goals backend module provides owner-scoped goal management for the platform. It covers goal CRUD, milestone-to-task reconciliation, idempotent acceptance of AI-proposed plans, paginated export snapshots, protected REST routes under `/api/v1/goals`, goal agent tools, and demo seed data.

Sources: [modules/goals/descriptor.py:1-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L1-L42)

In the repository, the module sits under `modules/goals/` as one of the backend feature modules, alongside `modules/tasks`. It builds on the core platform layer in `core/auth`. Its `descriptor.py` declares its id, version, dependencies, routes, events, tools, and erasure settings, and core registration reads that metadata when it loads the module.

Sources: [modules/goals/descriptor.py:1-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L1-L42)

The module also takes part in account erasure. Its `AccountErasureOwner` declares ownership of the goals table, and callers must validate the persisted deletion operation before acting on it. The web UI for goals lives separately in the per-feature UI modules under `apps/web/modules/*` and is outside the scope of this backend page.

Sources: [modules/goals/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L1-L14)

## Responsibilities

- Provides owner-scoped goal CRUD through `list_goals`, `get_goal`, `update_goal`, and `delete_goal`, with revision-fenced writes that reject stale revisions. Sources: [modules/goals/public.py:637-791](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L791) [modules/goals/public.py:794-836](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L794-L836)
- Exposes protected REST routes under `/api/v1/goals` for listing, creating, reading, updating, and deleting goals, and for accepting plan proposals. Sources: [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185) [modules/goals/routes.py:63-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L63-L119)
- Accepts AI-proposed plans idempotently through `accept_plan`, which binds each `proposal_id` to a content hash and replays the stored task manifest on repeat calls. Sources: [modules/goals/public.py:1036-1123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1036-L1123) [modules/goals/public.py:851-892](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L851-L892)
- Reconciles milestones with linked tasks through `reconcile_task_milestone`, which updates completion state and progress on already-locked goals. Sources: [modules/goals/public.py:486-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L486-L537)
- Produces bounded, cursor-paged export snapshots through `export_page`, and rechecks their digests and counts before publication through `validate_export_fences`. Sources: [modules/goals/public.py:161-223](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L161-L223) [modules/goals/public.py:226-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L226-L279)
- Registers goal agent tools on the ToolRegistry through `register_goal_tools`: read tools `goals.list` and `goals.get`, and approval-gated write tools `goals.create`, `goals.update`, and `goals.delete`. Sources: [modules/goals/tools.py:1-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L1-L253)
- Declares the goals table ownership for account erasure through `AccountErasureOwner`. Callers must validate the persisted deletion operation before acting on it. Sources: [modules/goals/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L1-L14)
- Supplies demo seed data for goals, using the deterministic workspace ID helper `_ws_id`. Sources: [modules/goals/seed.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L35-L35)

## Key Files and Symbols

`modules/goals/descriptor.py` declares the goals module's descriptor metadata: its id, version, dependencies, routes, events, tools, and erasure settings. Core registration reads this metadata. The file also creates a module-level descriptor instance.
Sources: [modules/goals/descriptor.py:1-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L1-L42)

`modules/goals/__init__.py` is a one-line package initializer. It does not declare any symbols of its own.
Sources: [modules/goals/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/__init__.py#L1-L1)

`lock_owned_goal_links` in `modules/goals/public.py` locks up to two existing goals owned by the caller's workspace before any task rows are locked. It takes the `scope` and `multi_workspace_enabled` arguments, locks goals in stable ID order, and uses `with_for_update()`. It raises `ValueError` if more than two goal IDs are given or if any ID is repeated. It returns early when the list is empty. After locking, it raises `ValueError` if any requested goal is missing or belongs to another workspace.
Sources: [modules/goals/public.py:424-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L424-L450)

`GoalRead` in `modules/goals/schemas.py` is the public read projection for a goal. Its `references_fit_goal_bound` model validator counts the milestones, the distinct non-null `task_id` values across milestones, and the `entity_ids`. If the total exceeds 100, it raises `ValueError`. This keeps each persisted goal within its aggregate reference bound.
Sources: [modules/goals/schemas.py:130-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L130-L138)

## Interfaces and Dependencies

The goals module exposes six REST routes under `/api/v1/goals`. Each route is registered in `modules/goals/routes.py` and calls a handler of the same name.

| Method | Path | Handler |
|---|---|---|
| GET | `/api/v1/goals` | `list_goals` |
| POST | `/api/v1/goals` | `create_goal` |
| GET | `/api/v1/goals/{goal_id}` | `get_goal` |
| PATCH | `/api/v1/goals/{goal_id}` | `update_goal` |
| DELETE | `/api/v1/goals/{goal_id}` | `delete_goal` |
| POST | `/api/v1/goals/{goal_id}/accept-plan` | `accept_plan` |

Sources: [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63) [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87) [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107) [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123) [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145) [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167)

The module's internal `_admit` helper is its main dependency on shared access control. It is a thin wrapper over `admit_scope` in `core.workspaces.admission`. It passes the scope label `goal workspace`, allows all scope types, and sets `admin_read_only_on_lock`, so admin viewers are read-only when a lock is taken. The helper requires owner scope and captures or locks authorization before any goal or task locks are taken. It does not commit, so the caller owns the transaction and the lock ordering.

Sources: [modules/goals/public.py:88-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L88-L111)

## Data and State

The component persists goal data in a single table, `goals`, mapped by the private SQLAlchemy model `Goal`. The model has no relations to other tables. Its key columns are `workspace_id`, `id` (a `uuid7` default), `owner_id`, `title`, `description`, `desired_outcome`, `deadline`, `progress` (default `0.0`), `manual_progress` (default false), `status` (default `active`), `milestones`, `entity_ids`, `accepted_proposals`, and `revision` (default `1`). The `milestones`, `entity_ids`, and `accepted_proposals` columns are JSON lists, and `created_at` and `updated_at` default to `func.now()`.

Sources: [modules/goals/models.py:30-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L30-L112)

Every goal operation is scoped to the owner's workspace. `Goal.workspace_id` and `Goal.owner_id` are used to filter reads and to tie writes to the caller. The public `GoalService` facade runs these operations over an async SQLAlchemy session. Its methods, such as `create_goal`, `update_goal`, `get_goal`, and `list_goals`, are the only entry points used by the agent tools in `modules/goals/tools.py`.

Sources: [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262)

Writes go through a small set of operations, summarized below.

| Operation | Effect on `Goal` | Mechanism |
|---|---|---|
| `create_goal` | Insert | `session.add` |
| `update_goal` | Update | `commit_with_replay` |
| `reconcile_task_milestone` | Update `milestones` and `progress` | Attribute assignment |
| `accept_plan` | Update `milestones` | `goal.milestones = milestone_values` |
| `delete_goal` | Delete | `session.delete` |

Sources: [modules/goals/public.py:564-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L564-L581), [modules/goals/public.py:716-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L716-L722), [modules/goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537), [modules/goals/public.py:1089-1089](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1089-L1089), [modules/goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829)

Reads use direct session queries. `get_goal` uses `session.scalar` and `list_goals` uses `session.scalars`. `lock_owned_goal_links` reads owned goals with `session.scalars` before linked changes are applied. `list_deadlines_within` is a bounded read of goals with near deadlines. The agent tools in `modules/goals/tools.py` (`_list`, `_get`, `_create`, `_update`, `_delete`) do not query the table themselves. They delegate to the matching public operations.

Sources: [modules/goals/public.py:734-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L734-L736), [modules/goals/public.py:770-770](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L770-L770), [modules/goals/public.py:436-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L436-L447), [modules/goals/public.py:1240-1251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1240-L1251), [modules/goals/tools.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L63-L63), [modules/goals/tools.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L76-L76), [modules/goals/tools.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L115-L115), [modules/goals/tools.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L127-L127), [modules/goals/tools.py:146-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L146-L146)

Demo data is written by `ensure_demo_goals`. For each fixture it checks whether a goal with the workspace-scoped ID already exists, leaves existing rows unchanged (including their revisions), and inserts missing goals with `session.add`. It calls `session.flush()` but never `session.commit()`, so the caller's transaction controls the commit. The `_admit_seed` check runs first.

Sources: [modules/goals/seed.py:104-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L104-L158), [modules/goals/seed.py:122-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L122-L127), [modules/goals/seed.py:131-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L131-L155)

Input bounds are enforced before data reaches the database. `GoalCreate.references_fit_goal_bound` caps the combined count of milestones and `entity_ids` at 100 and requires unique `entity_ids`. `PlanProposal.references_fit_proposal_bound` caps milestones plus tasks at 100 and distinct task entity references at 100. Export models hold revision fences that the export path uses to detect concurrent changes.

Sources: [modules/goals/schemas.py:52-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L52-L59), [modules/goals/schemas.py:200-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L200-L208), [modules/goals/schemas.py:130-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L130-L138)

## Error Handling

Input validation runs in two places. Pydantic schemas in `modules/goals/schemas.py` reject malformed payloads before any service code runs, and service functions in `modules/goals/public.py` reject requests that conflict with stored state. Most failures raise `ValueError`, `TypeError`, or `ForbiddenError`.

Sources: [modules/goals/schemas.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L33-L33) [modules/goals/schemas.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L37-L37) [modules/goals/schemas.py:40-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L40-L40)

**Goal creation.** `GoalCreate.unique_milestones` rejects duplicate milestone IDs. `GoalCreate.references_fit_goal_bound` rejects payloads where milestones plus entity IDs exceed 100, or where entity IDs repeat. `GoalCreate` also limits `title` to 1 to 500 characters and `progress` to the range 0.0 to 100.0.

Sources: [modules/goals/schemas.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L48-L49) [modules/goals/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L55-L56) [modules/goals/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L57-L58)

**Goal patches.** `GoalUpdate.patch_has_mutation` rejects a patch whose only field is `expected_revision`. It also rejects null values for `title`, `status`, and `manual_progress`, duplicate `entity_ids`, and combined milestone and entity counts above 100. `GoalUpdate.unique_milestones` rejects duplicate milestone IDs, and `GoalRead.references_fit_goal_bound` applies the same 100-reference bound when reading a goal.

Sources: [modules/goals/schemas.py:78-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L78-L98) [modules/goals/schemas.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L105-L106) [modules/goals/schemas.py:134-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L134-L136)

**Plan proposals.** `PlanProposal.task_instants_are_aware` rejects naive `due_at` values, rejects a task that sets both `due_at` and `due_date`, and rejects duplicate or more than 100 task entity IDs. `PlanProposal.unique_proposal_milestones` rejects duplicate milestone IDs. `PlanProposal.references_fit_proposal_bound` caps milestones plus tasks, and the combined entity union, at 100.

Sources: [modules/goals/schemas.py:181-182](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L181-L182) [modules/goals/schemas.py:190-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L190-L193) [modules/goals/schemas.py:194-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L194-L195) [modules/goals/schemas.py:196-197](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L196-L197) [modules/goals/schemas.py:203-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L203-L204) [modules/goals/schemas.py:206-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L206-L207)

**Export schemas.** `GoalExportFence` requires `revision` between 1 and 9007199254740991 and requires `content_digest` to match a 64-character lowercase hex pattern. `GoalExportPage` enforces bounds on `snapshot_count`, `owner_id`, `items` and `fences` (maximum 100 each), and `payload_bytes` (0 to 16777216).

Sources: [modules/goals/schemas.py:249-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L249-L249) [modules/goals/schemas.py:250-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L250-L250) [modules/goals/schemas.py:258-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L258-L258) [modules/goals/schemas.py:261-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L261-L261) [modules/goals/schemas.py:262-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L262-L262) [modules/goals/schemas.py:263-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L263-L263) [modules/goals/schemas.py:264-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L264-L264)

**Goal creation service.** `create_goal` rejects a new goal that links tasks, because tasks cannot reference a goal that does not exist yet. It also rejects more than 100 combined milestone and entity references before it admits the write.

Sources: [modules/goals/public.py:548-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L548-L549) [modules/goals/public.py:550-551](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L550-L551)

**Goal reads and task links.** `get_goal` raises when the goal is missing. `require_active_goal_link` raises when the target goal is missing, belongs to another workspace, or is not active. `_lock_goal` raises when the locked row is missing.

Sources: [modules/goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401) [modules/goals/public.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L420-L421) [modules/goals/public.py:737-738](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L737-L738)

**Revision and bound checks on writes.** `update_goal` rejects a stale `expected_revision` and a revision at or above `MAX_REVISION`. It also rejects clearing `title` or `status` and any update whose milestones, linked tasks, and entities together exceed 100. `delete_goal` applies the same stale-revision and `MAX_REVISION` checks before deleting.

Sources: [modules/goals/public.py:656-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L656-L661) [modules/goals/public.py:662-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L662-L667) [modules/goals/public.py:669-672](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L669-L672) [modules/goals/public.py:690-691](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L690-L691) [modules/goals/public.py:809-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L814) [modules/goals/public.py:815-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L815-L820)

**Locking and milestone reconciliation.** `lock_owned_goal_links` rejects more than two goal IDs, duplicate IDs, and any ID set that does not match the rows it finds. `reconcile_task_milestone` rejects more than two locked goals and rejects goals at `MAX_REVISION`.

Sources: [modules/goals/public.py:432-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L432-L433) [modules/goals/public.py:449-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L449-L450) [modules/goals/public.py:497-498](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L497-L498) [modules/goals/public.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L529-L534)

**Plan acceptance.** `_require_plan_acceptable` checks four conditions in order: the goal must be `active`, the proposal's `expected_revision` must match the goal's revision, the goal revision must be below `MAX_REVISION`, and the manifest must have fewer than 1000 entries. `accept_plan` rejects more than 100 entity locks. `_check_plan_bounds` rejects manifests of 1000 or more entries, more than 100 total references, task indexes outside `proposal.tasks`, and duplicate milestone IDs. `_replay_accepted_plan` raises when a previously accepted plan's `content_hash` differs from the new fingerprint, which blocks reuse of an idempotency key for different content.

Sources: [modules/goals/public.py:867-872](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L867-L872) [modules/goals/public.py:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L905-L906) [modules/goals/public.py:919-920](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L919-L920) [modules/goals/public.py:921-925](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L921-L925) [modules/goals/public.py:930-938](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L930-L938) [modules/goals/public.py:1016-1019](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1016-L1019) [modules/goals/public.py:1020-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1020-L1025) [modules/goals/public.py:1026-1031](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1026-L1031) [modules/goals/public.py:1032-1033](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1032-L1033) [modules/goals/public.py:1073-1074](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1073-L1074)

**Export guards.** `export_page` raises when the owner does not match the actor, when `record_kind` is not `"goals"`, or when `limit` is outside 1 to 100. `validate_export_fences` raises on the same owner and record-kind mismatch, and also when more than 100 fences are supplied. When the observed snapshot count differs from `expected_snapshot_count`, `validate_export_fences` returns early with an error result instead of raising. Callers must check that return value.

Sources: [modules/goals/public.py:173-174](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L173-L174) [modules/goals/public.py:239-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L239-L240) [modules/goals/public.py:247-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L247-L250)
