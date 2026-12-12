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

The Goals Module owns the goals domain of the repository. It handles goal persistence, owner-scoped goal operations, export snapshots, and plan acceptance that creates tasks and milestones. It also provides the REST, agent-tool, and demo-seed paths for goals. Its main entry point is `modules/goals/public.py`, which contains the goal operations such as `create_goal`, `update_goal`, `accept_plan`, and `export_page`, and it also provides the demo-seed entry point `ensure_demo_goals`.
Sources: [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262)

The module sits under `modules/goals/` in the repository, one of the feature modules in the `modules/` directory. The module exposes its REST routes under `/api/v1/goals`, registers its agent tools on the `ToolRegistry`, and declares goals-table ownership to the account-erasure coordinator.
Sources: [modules/goals/descriptor.py:1-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L1-L42)

## Responsibilities

- Persists goals and runs owner-scoped goal operations: `create_goal`, `update_goal`, `get_goal`, `list_goals`, and revision-fenced `delete_goal`, with progress recalculated from milestones unless manual progress is set. Sources: [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726); [modules/goals/public.py:729-836](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L729-L836)
- Accepts AI goal plan proposals once per `proposal_id` through `accept_plan`, which creates tasks and milestones and replays the stored manifest on repeat calls. Sources: [modules/goals/public.py:851-892](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L851-L892); [modules/goals/public.py:1036-1123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1036-L1123)
- Produces bounded owner export pages with per-record content digests through `export_page`, and rechecks them before publication through `validate_export_fences`. Sources: [modules/goals/public.py:161-223](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L161-L223); [modules/goals/public.py:226-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L226-L279)
- Lists active goals with deadlines in a lead window for the due sweep through `list_deadlines_within`. Sources: [modules/goals/public.py:1221-1256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1221-L1256)
- Exposes the protected REST routes under `/api/v1/goals` for list, create, read, update, delete, and plan acceptance. Sources: [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185)
- Registers goal agent tools on the `ToolRegistry`: read tools `goals.list` and `goals.get`, and approval-gated write tools `goals.create`, `goals.update`, and `goals.delete`. Sources: [modules/goals/tools.py:1-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L1-L253)
- Declares the goals table ownership used by the account-erasure coordinator through `AccountErasureOwner`. Sources: [modules/goals/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L1-L14)
- Provides the demo-seed entry point `ensure_demo_goals`. Sources: [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262)

## Key Files and Symbols

The descriptor module, `modules/goals/descriptor.py`, declares the goals module's metadata for core registration: its id, version, dependencies, routes, events, tools, and erasure settings. It also creates a module-level descriptor instance that core uses at registration time.
Sources: [modules/goals/descriptor.py:1-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L1-L42)

The package entry point, `modules/goals/__init__.py`, is a single line and records no key symbols.
Sources: [modules/goals/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/__init__.py#L1-L1)

The function `lock_owned_goal_links` in `modules/goals/public.py` takes row locks on goals before any task locks are taken. It accepts a sequence of goal IDs and a `Scope`. It rejects more than two goal IDs or any duplicate IDs with a `ValueError`. It then selects the owner's goals in the scope's workspace, ordered by `Goal.id`, with `with_for_update()`. If the returned rows do not match the requested IDs, it raises a `ValueError` stating that the goal link is missing or foreign. The `multi_workspace_enabled` parameter is part of the signature, but the shown body does not use it.
Sources: [modules/goals/public.py:424-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L424-L450)

The validator `references_fit_goal_bound` on `GoalRead` in `modules/goals/schemas.py` enforces the persisted aggregate bound on public goal read projections. It counts milestones, the distinct task IDs linked from milestones, and `entity_ids` together. If the total exceeds 100, it raises a `ValueError`.
Sources: [modules/goals/schemas.py:130-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L130-L138)

## Interfaces and Dependencies

The goals module exposes six REST endpoints under `/api/v1/goals`. Each one is bound to a handler in `modules/goals/routes.py`.

| Method | Path | Handler |
|---|---|---|
| POST | /api/v1/goals | `create_goal` |
| GET | /api/v1/goals | `list_goals` |
| GET | /api/v1/goals/{goal_id} | `get_goal` |
| PATCH | /api/v1/goals/{goal_id} | `update_goal` |
| DELETE | /api/v1/goals/{goal_id} | `delete_goal` |
| POST | /api/v1/goals/{goal_id}/accept-plan | `accept_plan` |

Sources: [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63), [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87), [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107), [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123), [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145), [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167)

The owner-scope check is delegated to the private `_admit` helper in `modules/goals/public.py`. This helper is a thin wrapper over `core.workspaces.admission.admit_scope`. It labels scopes as "goal workspace", allows `ALL_SCOPE_TYPES`, and sets `admin_read_only_on_lock=True`, so admin viewers are read-only when a lock is requested. The caller supplies `multi_workspace_enabled`, and may pass `lock` and an `expected` `AccessFence`. The helper does not commit, so the caller owns the transaction and the lock ordering.

Sources: [modules/goals/public.py:88-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L88-L111)

## Data and State

The `Goal` SQLAlchemy model maps to the `goals` table. It stores each goal's workspace and owner identifiers, a UUID7 `id`, `title`, `description`, `desired_outcome`, `deadline`, `progress`, `manual_progress`, and `status` (default `active`). It also holds JSON-backed lists for `milestones`, `entity_ids`, and `accepted_proposals`, plus a `revision` counter (default 1) and `created_at` and `updated_at` timestamps. The model declares no relations.

Sources: [modules/goals/models.py:30-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L30-L112)

Goal rows are written in a few ways. `create_goal` adds a new `Goal` to the session. `update_goal` applies changes through `commit_with_replay`. `delete_goal` removes the row with `session.delete`. `accept_plan` replaces `goal.milestones` with the accepted milestone values. `reconcile_task_milestone` updates both `goal.milestones` and `goal.progress` when a linked task changes.

Sources: [modules/goals/public.py:564-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L564-L581), [modules/goals/public.py:716-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L716-L722), [modules/goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829), [modules/goals/public.py:1089-1089](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1089-L1089), [modules/goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537)

Reads go through the session's `scalar` and `scalars` calls. `get_goal` loads one goal, and `list_goals` loads owner goals. `lock_owned_goal_links` reads owned goal links, and `list_deadlines_within` runs a bounded query for goals with near deadlines.

Sources: [modules/goals/public.py:734-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L734-L736), [modules/goals/public.py:770-770](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L770-L770), [modules/goals/public.py:436-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L436-L447), [modules/goals/public.py:1240-1251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1240-L1251)

The agent tool handlers in `tools.py` do not touch the session directly. `_list`, `_get`, `_create`, `_update`, and `_delete` call the corresponding `public` functions, so agent writes follow the same state changes as the REST path.

Sources: [modules/goals/tools.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L63-L63), [modules/goals/tools.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L76-L76), [modules/goals/tools.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L115-L115), [modules/goals/tools.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L127-L127), [modules/goals/tools.py:146-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L146-L146)

`ensure_demo_goals` in `seed.py` inserts only missing demo goals into the owner workspace. It checks each goal by workspace-scoped ID first. Existing rows are left unchanged, including their revisions. The function calls `flush` but never `commit`, so the caller controls the transaction that also covers linked tasks and the completion receipt.

Sources: [modules/goals/seed.py:104-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L104-L158), [modules/goals/seed.py:122-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L122-L127), [modules/goals/seed.py:131-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L131-L155)

The Pydantic DTOs in `schemas.py` validate data without performing I/O. They cap milestone and entity references at 100 per goal or proposal, require unique entity IDs, and require unique proposal milestones. They do not persist anything themselves.

Sources: [modules/goals/schemas.py:52-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L52-L59), [modules/goals/schemas.py:200-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L200-L208)

## Error Handling

Guards in the goals module reject bad input or state in three layers: Pydantic schema validators, field constraints, and service-level checks in `modules/goals/public.py`. Schema validators and service checks raise `ValueError`, `TypeError`, or `ForbiddenError` before any write is committed.

**Schema field constraints**

- `GoalCreate.title` requires 1 to 500 characters. `GoalCreate.progress` must be within 0.0 to 100.0, and `GoalCreate.milestones` accepts at most 100 items.
- `GoalExportFence.revision` must be between 1 and 9007199254740991. `GoalExportFence.content_digest` must match `^[0-9a-f]{64}$`.
- `GoalExportPage` limits `owner_id` to a minimum of 1, `snapshot_count` to a minimum of 0, `fences` and `items` to at most 100 entries each, and `payload_bytes` to 0 through 16777216.

Sources: [modules/goals/schemas.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L33-L33) [modules/goals/schemas.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L37-L37) [modules/goals/schemas.py:40-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L40-L40) [modules/goals/schemas.py:249-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L249-L249) [modules/goals/schemas.py:250-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L250-L250) [modules/goals/schemas.py:258-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L258-L258) [modules/goals/schemas.py:261-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L261-L261) [modules/goals/schemas.py:262-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L262-L262) [modules/goals/schemas.py:263-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L263-L263) [modules/goals/schemas.py:264-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L264-L264)

**Schema model validators**

- `GoalCreate` rejects duplicate `entity_ids`, more than 100 combined milestone and entity references, and duplicate milestone IDs.
- `GoalUpdate.patch_has_mutation` rejects a patch whose only field is `expected_revision`. It also rejects clearing `title`, `status`, or `manual_progress`, duplicate `entity_ids`, and more than 100 combined references.
- `GoalRead.references_fit_goal_bound` enforces the same 100-reference bound on read models, counting linked task IDs.
- `PlanProposal` rejects duplicate proposal milestone IDs, task due instants that lack timezone information, tasks that set both `due_at` and `due_date`, duplicate or more than 100 task `entity_ids`, and proposals with more than 100 milestones plus tasks or more than 100 entity references in total.

Sources: [modules/goals/schemas.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L48-L49) [modules/goals/schemas.py:55-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L55-L58) [modules/goals/schemas.py:82-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L82-L97) [modules/goals/schemas.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L105-L106) [modules/goals/schemas.py:134-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L134-L136) [modules/goals/schemas.py:181-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L181-L207)

**Goal service guards**

- `create_goal` rejects milestones that link tasks, since a new goal cannot link tasks before it exists. It also rejects more than 100 combined milestone and entity references.
- `require_active_goal_link` rejects task links to goals that are missing, foreign to the workspace, or not active. `get_goal` and `_lock_goal` raise when the row is missing.
- `update_goal` checks, in order: a stale `expected_revision`, an exhausted revision (`MAX_REVISION`), clearing `title` or `status`, and a combined reference count above 100.
- `delete_goal` rejects a stale `expected_revision` and an exhausted revision before deletion.
- `lock_owned_goal_links` rejects more than two goal IDs, duplicate IDs, and any mismatch between locked rows and requested IDs. `reconcile_task_milestone` rejects more than two locked goals and an exhausted revision.

Sources: [modules/goals/public.py:400-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L421) [modules/goals/public.py:432-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L432-L450) [modules/goals/public.py:497-498](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L497-L498) [modules/goals/public.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L529-L534) [modules/goals/public.py:548-551](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L548-L551) [modules/goals/public.py:656-691](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L656-L691) [modules/goals/public.py:737-738](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L737-L738) [modules/goals/public.py:809-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L820)

**Plan acceptance guards**

- `_check_plan_bounds` rejects manifests of 1000 or more entries, more than 100 total references, a `task_index` outside the proposal's task list, and duplicate milestone IDs.
- `_replay_accepted_plan` rejects a replayed acceptance whose `content_hash` differs from the stored fingerprint. This keeps idempotent acceptance from applying a different plan under an existing key.
- `accept_plan` rejects more than 100 entity lock IDs.
- `_require_plan_acceptable` rejects manifests of 1000 or more entries, an exhausted revision, a goal whose status is not `"active"`, and a proposal whose `expected_revision` no longer matches the goal's revision.

Sources: [modules/goals/public.py:867-872](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L867-L872) [modules/goals/public.py:905-938](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L905-L938) [modules/goals/public.py:1016-1033](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1016-L1033) [modules/goals/public.py:1073-1074](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1073-L1074)

**Export guards**

- `validate_export_fences` raises when the owner does not match the actor, `record_kind` is not `"goals"`, or there are more than 100 fences.
- `export_page` raises when the owner does not match the actor, `record_kind` is not `"goals"`, or `limit` is outside 1 to 100.
- When the observed snapshot count differs from `expected_snapshot_count`, `validate_export_fences` returns early through its `return` exit. It does not raise.

Sources: [modules/goals/public.py:173-174](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L173-L174) [modules/goals/public.py:239-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L239-L240) [modules/goals/public.py:247-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L247-L250)

**Demo seed guards**

`_admit_seed` checks the scope before it touches demo rows. It raises `TypeError` when the scope is neither a `WorkspaceContext` nor an `InternalJobScope`. It raises `ForbiddenError` when a `WorkspaceContext` role is not `"owner"`. It raises `TypeError` when `multi_workspace_enabled` is not a boolean. Only after these checks does it call `workspaces.read_access_fence`.

Sources: [modules/goals/seed.py:18-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L18-L32)
