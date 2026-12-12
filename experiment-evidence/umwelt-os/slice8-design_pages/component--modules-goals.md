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

The goals module (`modules/goals`) is the owner-scoped goal-management component of the platform. It lets owners list, create, read, update, and delete goals. It also handles export snapshots, milestone-to-task reconciliation, acceptance of AI-proposed plans, REST routes, agent tools, and demo seed data.

In the repository, the module is one of the per-feature modules in a modular monorepo. Its public surface is exposed through `modules/goals/public.py`, and `modules/goals/descriptor.py` declares the module metadata used for core registration. Its six HTTP routes are served under `/api/v1/goals`, with handlers in `routes.py`.

Within the platform, the module covers the goal half of strategic goal and task management. Task-level behavior is handled by the separate Tasks Module (`modules/tasks`). Progress on goals is kept in step with task completion through `reconcile_task_milestone`. Updates and deletes are fenced by revision (`expected_revision`).

Sources: [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262), [modules/goals/tools.py:1-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L1-L253), [modules/goals/seed.py:1-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L1-L158), [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185)

Sources: [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262), [modules/goals/descriptor.py:1-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L1-L42), [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185)

Sources: [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262)

## Responsibilities

- Manages owner-scoped goals: `list_goals`, `get_goal`, `update_goal`, and `delete_goal` in the public surface, with `create_goal` also exposed there. Updates and deletes are fenced by revision (`expected_revision`).
- Produces bounded export pages of stored goal fields with per-record content digests through `export_page`, and rechecks those digests and the owner inventory through `validate_export_fences`.
- Keeps milestone-linked progress in step with task completion through `reconcile_task_milestone`, which persists the final linkage state for each affected goal once.
- Accepts AI-proposed plans through `accept_plan`. It checks goal status and revision, replays a stored manifest for an already accepted `proposal_id` (`_replay_accepted_plan`), and creates tasks and milestones in one commit.
- Exposes protected REST routes under `/api/v1/goals` for listing, creating, reading, updating, deleting, and accepting plans, and maps domain exceptions to HTTP errors.
- Registers goal agent tools on the `ToolRegistry`. Read tools (`goals.list`, `goals.get`) run directly, and write tools (`goals.create`, `goals.update`, `goals.delete`) go through the approved-write lifecycle.
- Declares which tables the account-erasure coordinator owns for goals, through `AccountErasureOwner`.
- Lists active goals with deadlines in a window for the due sweep through `list_deadlines_within`.
- Seeds demo goal data for the module.

Sources: [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262); [modules/goals/public.py:161-223](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L161-L223); [modules/goals/public.py:226-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L226-L279); [modules/goals/public.py:486-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L486-L537); [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726); [modules/goals/public.py:729-748](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L729-L748); [modules/goals/public.py:751-791](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L751-L791); [modules/goals/public.py:794-836](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L794-L836); [modules/goals/public.py:851-892](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L851-L892); [modules/goals/public.py:1008-1033](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1008-L1033); [modules/goals/public.py:1036-1123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1036-L1123); [modules/goals/public.py:1221-1256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1221-L1256); [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185); [modules/goals/tools.py:1-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L1-L253); [modules/goals/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L1-L14); [modules/goals/seed.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L35-L35)

## Key Files and Symbols

`modules/goals/descriptor.py` declares the goals module's descriptor metadata for core registration. The metadata covers the module id, version, dependencies, routes, events, tools, and erasure settings. The file also creates a module-level descriptor instance.

Sources: [modules/goals/descriptor.py:1-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L1-L42)

`modules/goals/__init__.py` is a one-line file, so it contributes no symbols of its own.

Sources: [modules/goals/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/__init__.py#L1-L1)

`lock_owned_goal_links` in `modules/goals/public.py` prepares a task mutation's goal links. It rejects more than two goal IDs or duplicate IDs with a `ValueError`. It returns without error when the list is empty. Otherwise it locks the matching goals in the scope's workspace, ordered by ID, before any task locks are taken. If any requested goal is missing or belongs to another workspace, it raises a `ValueError`.

Sources: [modules/goals/public.py:424-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L424-L450)

`GoalRead.references_fit_goal_bound` in `modules/goals/schemas.py` is an after-validator on the public goal read projection. It counts milestones, distinct linked task IDs, and entity IDs together and enforces a combined limit of 100 references. It raises a `ValueError` when the total exceeds that limit.

Sources: [modules/goals/schemas.py:130-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L130-L138)

## Interfaces and Dependencies

The goals module exposes six HTTP routes under `/api/v1/goals`. Each route is served by a handler in `routes.py`.

| Method | Path | Handler |
|---|---|---|
| GET | /api/v1/goals | `list_goals` |
| POST | /api/v1/goals | `create_goal` |
| GET | /api/v1/goals/{goal_id} | `get_goal` |
| PATCH | /api/v1/goals/{goal_id} | `update_goal` |
| DELETE | /api/v1/goals/{goal_id} | `delete_goal` |
| POST | /api/v1/goals/{goal_id}/accept-plan | `accept_plan` |

Sources: [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63) [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87) [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107) [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123) [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145) [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167)

The module depends on the shared workspace admission layer. Its private `_admit` helper is a thin wrapper over `core.workspaces.admission.admit_scope`. It passes `ALL_SCOPE_TYPES` and the scope label `goal workspace`, and it makes admin viewers read-only when a lock is taken. The helper accepts an optional `expected` `AccessFence` and a `lock` flag. It does not commit, so the caller owns the transaction and the lock ordering.

Sources: [modules/goals/public.py:88-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L88-L111)

## Data and State

The module keeps goal data in one persistence model, `Goal`, which maps to the `goals` table. The model is private to the module. It stores owner and workspace identifiers, descriptive fields, a `progress` value with a `manual_progress` flag, a `status` (default `active`), and JSON-backed lists for `milestones`, `entity_ids`, and `accepted_proposals`. Each row has an integer `revision` that starts at 1, plus `created_at` and `updated_at` timestamps.

Sources: [modules/goals/models.py:1-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L1-L112)

The `Goal` model is not the only data boundary. The Pydantic DTOs in `schemas.py` validate input before any write. They enforce milestone uniqueness, a combined bound of 100 milestone and entity references per goal, and a patch that must change at least one field. This validation is pure and performs no I/O.

Sources: [modules/goals/schemas.py:52-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L52-L59)

Sources: [modules/goals/schemas.py:200-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L200-L208)

The table below lists how each owner-facing operation reads or changes goal rows.

| Operation | Access | Mechanism |
|---|---|---|
| `create_goal` | Create | `session.add` |
| `update_goal` | Update | `commit_with_replay` |
| `get_goal` | Read | `session.scalar` |
| `list_goals` | Read | `session.scalars` |
| `list_deadlines_within` | Read (bounded) | Query for goals with near deadlines |
| `delete_goal` | Delete | `session.delete` |
| `accept_plan` | Update | Assigns `goal.milestones = milestone_values` |
| `reconcile_task_milestone` | Update | Assigns `goal.milestones` and `goal.progress` |
| `lock_owned_goal_links` | Read | `session.scalars` |

Sources: [modules/goals/public.py:564-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L564-L581)

Sources: [modules/goals/public.py:716-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L716-L722)

Sources: [modules/goals/public.py:770-770](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L770-L770)

Sources: [modules/goals/public.py:1240-1251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1240-L1251)

Sources: [modules/goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829)

Sources: [modules/goals/public.py:1089-1089](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1089-L1089)

Sources: [modules/goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537)

Sources: [modules/goals/public.py:436-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L436-L447)

The agent tools in `tools.py` do not touch the session directly. `_list`, `_create`, `_update`, and `_delete` call the corresponding `public` functions. `_get` also delegates to `public.get_goal`, but only tests use it.

Sources: [modules/goals/public.py:734-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L734-L736)

Sources: [modules/goals/tools.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L63-L63)

Sources: [modules/goals/tools.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L76-L76)

Sources: [modules/goals/tools.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L115-L115)

Sources: [modules/goals/tools.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L127-L127)

Sources: [modules/goals/tools.py:146-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L146-L146)

Sources: [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262)

Demo data is written by `ensure_demo_goals`, which runs in two steps. It first reads each seed goal by its workspace-scoped ID, then adds only the missing goals with `revision=1`. Existing rows are left unchanged, including their revisions and edits. The function calls `flush` but never `commit`, so the caller can commit the linked tasks and the completion receipt in one transaction.

Sources: [modules/goals/seed.py:122-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L122-L127)

Sources: [modules/goals/seed.py:131-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L131-L155)

Sources: [modules/goals/seed.py:104-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L104-L158)

Export snapshots are read in pages. Each page carries a content digest, and the digest is checked again before publication.

## Error Handling

Input validation happens in two layers. Pydantic field constraints run first, then model validators in `modules/goals/schemas.py` reject malformed payloads. Service functions in `modules/goals/public.py` enforce state checks such as revisions, ownership, and bounds before they write.

Field constraints reject out-of-range values. `GoalCreate.title` must be 1 to 500 characters, and `GoalCreate.progress` must be between 0.0 and 100.0. `GoalCreate.milestones` accepts at most 100 items. For export pages, `GoalExportFence.revision` must be between 1 and 9007199254740991, and `GoalExportFence.content_digest` must match `^[0-9a-f]{64}$`. `GoalExportPage.owner_id` has a minimum of 1, and both `GoalExportPage.items` and `GoalExportPage.fences` are capped at 100.

Sources: [modules/goals/schemas.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L33-L33) [modules/goals/schemas.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L37-L37) [modules/goals/schemas.py:40-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L40-L40) [modules/goals/schemas.py:249-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L249-L250) [modules/goals/schemas.py:258-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L258-L258) [modules/goals/schemas.py:262-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L262-L263)

Model validators reject duplicate or oversized references and invalid timestamps before any service call:

- `GoalCreate.unique_milestones` raises when milestone IDs repeat. `GoalCreate.references_fit_goal_bound` raises when the combined milestone and entity references exceed 100, or when `entity_ids` repeat.
- `GoalUpdate.patch_has_mutation` raises when the patch contains only `expected_revision`, when `title`, `status`, or `manual_progress` are set to null, when `entity_ids` repeat, or when milestones and entities together exceed 100. `GoalUpdate.unique_milestones` raises on repeated milestone IDs.
- `GoalRead.references_fit_goal_bound` raises when milestones, linked task IDs, and entity IDs together exceed 100.
- `PlanProposal.unique_proposal_milestones` raises on repeated milestone IDs. `PlanProposal.task_instants_are_aware` raises when a task's `due_at` has no timezone, when both `due_at` and `due_date` are set, or when a task has repeated or more than 100 entity IDs. `PlanProposal.references_fit_proposal_bound` raises when milestones plus tasks exceed 100, or when the combined entity union exceeds 100.

Sources: [modules/goals/schemas.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L48-L49) [modules/goals/schemas.py:55-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L55-L58) [modules/goals/schemas.py:82-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L82-L97) [modules/goals/schemas.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L105-L106) [modules/goals/schemas.py:134-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L134-L136) [modules/goals/schemas.py:181-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L181-L207)

Service-level guards in `modules/goals/public.py` reject writes against the current state:

- `create_goal` raises when a new goal links tasks before it exists, or when milestones plus entities exceed 100.
- `update_goal` raises when `expected_revision` differs from the stored revision, when the revision has reached `MAX_REVISION`, when `title` or `status` would be cleared, or when the combined references exceed 100.
- `delete_goal` raises on a stale `expected_revision` and when the revision has reached `MAX_REVISION`.
- `reconcile_task_milestone` raises when more than 2 goals are locked, or when the goal revision has reached `MAX_REVISION`.
- `require_active_goal_link` and `get_goal` raise when the goal is missing. `require_active_goal_link` also rejects goals that are not active or not owned by the workspace. `_lock_goal` raises when the row is missing.
- `lock_owned_goal_links` raises when more than 2 goal IDs are given, when IDs repeat, or when the locked rows do not match the requested IDs.

Sources: [modules/goals/public.py:548-551](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L548-L551) [modules/goals/public.py:656-691](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L656-L691) [modules/goals/public.py:809-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L820) [modules/goals/public.py:497-498](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L497-L498) [modules/goals/public.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L529-L534) [modules/goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401) [modules/goals/public.py:405-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L405-L421) [modules/goals/public.py:432-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L432-L450) [modules/goals/public.py:737-738](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L737-L738)

Plan acceptance has its own guards. `_require_plan_acceptable` raises when the goal is not active (`goal_inactive`), when the proposal's `expected_revision` is stale (`stale_revision`), when the revision is exhausted (`revision_exhausted`), or when the manifest has 1000 or more entries. `_check_plan_bounds` raises when the manifest has 1000 or more entries, when total references exceed 100, when a `task_index` points past the end of the proposal's tasks, or when proposal milestone IDs repeat. `_replay_accepted_plan` raises when a stored `content_hash` differs from the current fingerprint. `accept_plan` raises when more than 100 entity lock IDs are passed.

Sources: [modules/goals/public.py:1016-1033](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1016-L1033) [modules/goals/public.py:905-938](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L905-L938) [modules/goals/public.py:867-872](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L867-L872) [modules/goals/public.py:1073-1074](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1073-L1074)

Export guards reject bad scope or paging. `export_page` raises when the owner does not match the actor, when `record_kind` is not `goals`, or when `limit` is outside 1 to 100. The same check in `modules/tasks/public.py` applies to `tasks`. `validate_export_fences` raises on a scope mismatch, a wrong record kind, or more than 100 fences. When the observed count differs from `expected_snapshot_count`, the guard returns an error result rather than raising. Callers receive that error value and the function exits through `return`.

Sources: [modules/goals/public.py:173-174](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L173-L174) [modules/tasks/public.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L154-L155) [modules/goals/public.py:239-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L239-L240) [modules/goals/public.py:247-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L247-L250) [modules/tasks/public.py:240-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L240-L243)

The demo seed admission guard `_admit_seed` runs before any demo rows are read or created. It raises `TypeError` when the scope is neither a `WorkspaceContext` nor an `InternalJobScope`. It raises `ForbiddenError` when a workspace scope's role is not `owner`. It raises `TypeError` when the multi-workspace flag is not a boolean.

Sources: [modules/goals/seed.py:18-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L18-L32)
