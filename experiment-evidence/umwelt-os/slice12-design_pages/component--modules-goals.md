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

The goals module (`modules/goals`) is the backend module that manages strategic goals for a single owner. It covers owner-scoped goal management, owner data export, acceptance of AI-proposed plans that create tasks and milestones, REST and agent-tool access, and erasure of goal data during account deletion. The module sits in the backend alongside `core/auth` and `modules/tasks`, and the web frontend in `apps/web` calls it through its REST routes.

Sources: [modules/goals/models.py:1-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L1-L112)

The module's public entry point is `modules/goals/public.py`, which holds the `GoalService` service layer, the REST route handlers, the agent-tool registration, and the erasure and seed metadata. Its private SQLAlchemy model `Goal`, which maps to the `goals` table, is defined in `modules/goals/models.py` and is not meant to be used directly by other modules. Routes are registered in `modules/goals/routes.py`.

Sources: [modules/goals/models.py:1-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L1-L112)

## Responsibilities

- Exposes protected REST routes under `/api/v1/goals` to list, create, read, update, and delete owner goals, and to accept plan proposals (`list_goals`, `create_goal`, `get_goal`, `update_goal`, `delete_goal`, `accept_plan`).
- Maps domain exceptions to HTTP error responses through the shared `_call` helper.
- Manages goal lifecycle in the public service, using revision fencing for updates and deletes and owner-scoped reads and listing.
- Accepts content-bound AI plan proposals once, creating tasks and milestones, and replays the stored manifest for repeat acceptances (`accept_plan`, `_create_plan_tasks_and_milestones`).
- Reconciles linked task completion into goal milestones and progress (`reconcile_task_milestone`).
- Provides goal agent tools: read tools `goals.list` and `goals.get`, and approval-gated write tools `goals.create`, `goals.update`, and `goals.delete`.
- Produces bounded owner export pages with per-record digests and validates them before publication (`export_page`, `validate_export_fences`).
- Reports active goals with deadlines inside a lead window for the due sweep (`list_deadlines_within`).
- Declares the goals table ownership used by the account-erasure coordinator (`AccountErasureOwner`).

Sources: [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185), [modules/goals/routes.py:38-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L38-L59), [modules/goals/public.py:637-836](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L836), [modules/goals/public.py:1036-1123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1036-L1123), [modules/goals/public.py:486-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L486-L537), [modules/goals/tools.py:1-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L1-L253), [modules/goals/public.py:161-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L161-L279), [modules/goals/public.py:1221-1256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1221-L1256), [modules/goals/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L1-L14)

## Key Files and Symbols

The goals module is implemented mainly in `modules/goals/public.py`, which holds the service layer, the REST routes, the agent-tool registration, and the erasure and seed-data metadata. The module's public surface is centred on `GoalService`, with the `create_goal`, `update_goal`, `get_goal`, and `list_goals` operations, and the `/api/v1/goals` routes for list, create, get, update, delete, and `accept_plan`.

Sources: [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262); [modules/goals/public.py:161-223](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L161-L223); [modules/goals/public.py:226-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L226-L279)

The file also contains the supporting symbols that the rest of the system depends on:

- `export_page` and `validate_export_fences`, which produce and check export snapshots.
- `GoalConflict`, the conflict type raised for goal state clashes.
- `register_goal_tools`, which exposes goal access to the agent tools.
- `ensure_demo_goals`, which provides seed data.
- `GoalCreate`, `GoalUpdate`, `GoalRead`, and `PlanProposal`, the request, response, and plan data shapes.
- `AccountErasureOwner`, the erasure participant for the goals module.

Sources: [modules/goals/public.py:161-223](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L161-L223); [modules/goals/public.py:226-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L226-L279); [modules/goals/public.py:65-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L65-L75); [modules/goals/public.py:540-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L540-L581)

The module descriptor lives in `modules/goals/descriptor.py`. It declares the module's id, version, dependencies, routes, events, tools, and erasure settings for core registration, and it creates a module-level descriptor instance. `modules/goals/__init__.py` is a one-line package file with no symbols of its own.

Sources: [modules/goals/descriptor.py:1-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L1-L42); [modules/goals/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/__init__.py#L1-L1)

`lock_owned_goal_links` in `modules/goals/public.py` is the guard that task mutations rely on. It locks at most two distinct existing goals owned by the caller's workspace, in stable ID order, before any task locks are taken. It raises `ValueError` when more than two goals or duplicate IDs are supplied, and when a requested goal is missing or belongs to another workspace.

Sources: [modules/goals/public.py:424-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L424-L450)

`GoalRead` in `modules/goals/schemas.py` carries a model validator, `references_fit_goal_bound`, that enforces the persisted aggregate limit on public goal read projections. The combined count of milestones, distinct linked task IDs, and entity IDs must not exceed 100.

Sources: [modules/goals/schemas.py:130-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L130-L138)

## Interfaces and Dependencies

The goals module exposes six HTTP endpoints under `/api/v1/goals`. Each is registered in `modules/goals/routes.py` with a handler of the same name.

| Handler | Method | Path |
|---|---|---|
| `list_goals` | GET | `/api/v1/goals` |
| `create_goal` | POST | `/api/v1/goals` |
| `get_goal` | GET | `/api/v1/goals/{goal_id}` |
| `update_goal` | PATCH | `/api/v1/goals/{goal_id}` |
| `delete_goal` | DELETE | `/api/v1/goals/{goal_id}` |
| `accept_plan` | POST | `/api/v1/goals/{goal_id}/accept-plan` |

Sources: [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63), [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87), [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107), [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123), [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145), [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167)

The module's internal scope check, `_admit` in `modules/goals/public.py`, delegates to `core.workspaces.admission.admit_scope`. It passes `ALL_SCOPE_TYPES` as the allowed scopes, uses the label "goal workspace", and sets `admin_read_only_on_lock=True`, so admin viewers are read-only when a lock is taken. The function does not commit. The caller owns the transaction and the lock ordering, and `_admit` keeps its private name so existing call sites and tests are unchanged.

Sources: [modules/goals/public.py:88-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L88-L111)

## Data and State

The goal data lives in the private SQLAlchemy model `Goal`, which maps to the `goals` table. Its columns include `workspace_id`, `id` (a `uuid7` default), `owner_id`, `title`, `description`, `desired_outcome`, `deadline`, `progress` (default `0.0`), `manual_progress`, `status` (default `active`), and the JSON-backed `milestones`, `entity_ids`, and `accepted_proposals` lists. A `revision` column (default `1`) and `created_at`/`updated_at` timestamps complete the record. The model declares no relations.
Sources: [modules/goals/models.py:1-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L1-L112), [modules/goals/models.py:30-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L30-L112)

Every read and write is scoped to an owner workspace. The `Goal` fields are the persisted form of the goal, so callers reach them only through the `GoalService` facade in `modules/goals/public.py`, which runs over an async SQLAlchemy session.
Sources: [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262), [modules/goals/public.py:161-223](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L161-L223)

Goal creation is a new row added with `session.add` in `create_goal`. Updates go through `update_goal`, which commits with `commit_with_replay`. `delete_goal` removes the row with `session.delete`. These are the only direct write paths for the goal record itself.
Sources: [modules/goals/public.py:564-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L564-L581), [modules/goals/public.py:716-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L716-L722), [modules/goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829)

Reads use `session.scalar` in `get_goal` and `session.scalars` in `list_goals` and `lock_owned_goal_links`. `list_deadlines_within` is a bounded query that returns goals with near deadlines.
Sources: [modules/goals/public.py:734-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L734-L736), [modules/goals/public.py:770-770](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L770-L770), [modules/goals/public.py:436-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L436-L447), [modules/goals/public.py:1240-1251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1240-L1251)

Plan acceptance changes the goal in place. `accept_plan` assigns the new `goal.milestones = milestone_values`. Milestone-to-task reconciliation, which the `reconcile_task_milestone` path handles, updates `goal.milestones` and `goal.progress` together. Acceptance is idempotent, so a repeated acceptance does not duplicate the goal's milestones or tasks.
Sources: [modules/goals/public.py:1089-1089](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1089-L1089), [modules/goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537), [modules/goals/public.py:226-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L226-L279)

The agent tools in `modules/goals/tools.py` do not touch the table directly. `_list`, `_get`, `_create`, `_update`, and `_delete` each delegate to the matching `public` function (`list_goals`, `get_goal`, `create_goal`, `update_goal`, `delete_goal`), so they share the same data effects.
Sources: [modules/goals/tools.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L63-L63), [modules/goals/tools.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L76-L76), [modules/goals/tools.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L115-L115), [modules/goals/tools.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L127-L127), [modules/goals/tools.py:146-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L146-L146)

Demo data is added by `ensure_demo_goals` in `modules/goals/seed.py`. For each fixture it reads by `id` and `workspace_id`, skips existing rows without changing them (including their revisions), and adds missing goals with `session.add`. It calls `session.flush` but never `commit`, so the linked tasks and the completion receipt stay in one transaction. The function returns created and existing counts.
Sources: [modules/goals/seed.py:104-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L104-L158), [modules/goals/seed.py:122-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L122-L127), [modules/goals/seed.py:131-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L131-L155)

Input bounds are enforced before any write. The `GoalCreate.references_fit_goal_bound` validator caps milestones plus entity references at 100 and requires unique `entity_ids`. The `PlanProposal` validators apply similar limits to proposal milestones, tasks, and distinct entities. These checks are pure data validation with no I/O.
Sources: [modules/goals/schemas.py:52-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L52-L59), [modules/goals/schemas.py:200-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L200-L208)

## Error Handling

Goal input and state checks reject bad requests in two ways. Pydantic validators in `modules/goals/schemas.py` raise `ValueError` during model construction, and service functions in `modules/goals/public.py` raise `ValueError` when a stored state does not allow the operation. Seed admission in `modules/goals/seed.py` uses `TypeError` and `ForbiddenError` for scope and flag problems.

Sources: [modules/goals/schemas.py:78-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L78-L98)

Field constraints on incoming payloads are declared directly on the schema fields. `GoalCreate.title` must have length 1 to 500, `GoalCreate.progress` must be in the range 0.0 to 100.0, and `GoalCreate.milestones` is capped at 100 items. The export models add their own bounds. `GoalExportFence.revision` must be between 1 and 9007199254740991, and `GoalExportFence.content_digest` must match `^[0-9a-f]{64}$`. `GoalExportPage` limits `owner_id` to a minimum of 1, caps `items` and `fences` at 100 entries each, and caps `payload_bytes` at 16777216.

Sources: [modules/goals/schemas.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L33-L33) [modules/goals/schemas.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L37-L37) [modules/goals/schemas.py:40-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L40-L40) [modules/goals/schemas.py:249-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L249-L250) [modules/goals/schemas.py:258-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L258-L264)

The schema validators reject duplicate IDs, incomplete patches, and oversized reference sets. The table below lists the main ones.

| Guard | Rejects when |
|---|---|
| `GoalCreate.unique_milestones` | Milestone IDs are duplicated |
| `GoalCreate.references_fit_goal_bound` | Milestones plus entity IDs exceed 100, or entity IDs repeat |
| `GoalUpdate.patch_has_mutation` | The patch only sets `expected_revision`, clears `title`, `status`, or `manual_progress`, repeats entity IDs, or exceeds 100 combined references |
| `GoalUpdate.unique_milestones` | Milestone IDs are duplicated |
| `GoalRead.references_fit_goal_bound` | Milestones, linked tasks, and entities together exceed 100 |
| `PlanProposal.unique_proposal_milestones` | Proposal milestone IDs are duplicated |
| `PlanProposal.task_instants_are_aware` | A task `due_at` is naive, or both `due_at` and `due_date` are set, or a task has duplicate or more than 100 entity IDs |
| `PlanProposal.references_fit_proposal_bound` | Milestones plus tasks exceed 100, or the combined entity union exceeds 100 |

Sources: [modules/goals/schemas.py:48-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L48-L58) [modules/goals/schemas.py:78-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L78-L98) [modules/goals/schemas.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L105-L106) [modules/goals/schemas.py:134-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L134-L136) [modules/goals/schemas.py:181-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L181-L207)

Service functions in `modules/goals/public.py` check ownership and existence before they write. `create_goal` rejects tasks linked before the goal exists and more than 100 combined references. `get_goal` and `require_active_goal_link` raise when the goal is missing, belongs to another workspace, or, for task links, is not `active`. `_lock_goal` raises when the locked row is missing. `lock_owned_goal_links` rejects more than two goal IDs, duplicate IDs, and any ID set that does not match the rows found. `reconcile_task_milestone` rejects more than two locked goals and a goal that has reached `MAX_REVISION`.

Sources: [modules/goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401) [modules/goals/public.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L420-L421) [modules/goals/public.py:432-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L432-L433) [modules/goals/public.py:449-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L449-L450) [modules/goals/public.py:497-498](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L497-L498) [modules/goals/public.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L529-L534) [modules/goals/public.py:548-551](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L548-L551) [modules/goals/public.py:737-738](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L737-L738)

Revision and plan-acceptance checks protect against stale or conflicting writes. `update_goal` and `delete_goal` raise when `expected_revision` does not match the stored revision, or when the revision has reached `MAX_REVISION`. `update_goal` also rejects a patch that would exceed the 100-reference bound. `accept_plan` rejects more than 100 entity lock IDs. `_require_plan_acceptable` raises when the goal is not `active`, when `expected_revision` is stale (`stale_revision`), when the revision is exhausted (`revision_exhausted`), or when the manifest has 1000 or more entries. `_replay_accepted_plan` raises when the stored `content_hash` differs from the fingerprint of the replayed plan. `_check_plan_bounds` rejects manifests of 1000 or more entries, more than 100 total references, a `task_index` outside the proposal's tasks, and duplicate or unresolved milestone IDs.

Sources: [modules/goals/public.py:656-672](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L656-L672) [modules/goals/public.py:690-691](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L690-L691) [modules/goals/public.py:809-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L820) [modules/goals/public.py:867-872](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L867-L872) [modules/goals/public.py:905-938](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L905-L938) [modules/goals/public.py:1016-1033](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1016-L1033) [modules/goals/public.py:1073-1074](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1073-L1074)

Export guards separate invalid requests from failed fence checks. `export_page` in `modules/goals/public.py` and `modules/tasks/public.py` raises when the owner does not match the actor, the record kind is wrong, or `limit` is outside 1 to 100. `validate_export_fences` raises on an owner mismatch, a wrong record kind, or more than 100 fences. When a snapshot count does not match `expected_snapshot_count`, `validate_export_fences` in both modules returns an error result instead of raising. Callers must check that result.

Sources: [modules/goals/public.py:173-174](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L173-L174) [modules/tasks/public.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L154-L155) [modules/goals/public.py:239-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L239-L250) [modules/tasks/public.py:240-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L240-L243)

Seed admission runs before demo rows are read or written. `_admit_seed` raises `TypeError` when the scope is neither `WorkspaceContext` nor `InternalJobScope`, and `ForbiddenError` when a `WorkspaceContext` role is not `owner`. It also raises `TypeError` when `multi_workspace_enabled` is not a boolean.

Sources: [modules/goals/seed.py:18-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L18-L32)
