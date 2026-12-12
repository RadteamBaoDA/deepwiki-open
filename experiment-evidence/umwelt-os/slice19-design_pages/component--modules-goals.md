# Goals Server Module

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

The goals server module implements owner-scoped goal management. It covers goal CRUD, milestone-to-task reconciliation, plan acceptance, paginated export snapshots, REST routes, agent tools, demo seed data, and account-erasure support. Each goal operation (`create_goal`, `get_goal`, `list_goals`, `update_goal`, `delete_goal`) is limited to the caller's workspace, and updates and deletes check `expected_revision` before changing data.
Sources: [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726); [modules/goals/public.py:729-748](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L729-L748); [modules/goals/public.py:751-791](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L751-L791); [modules/goals/public.py:794-836](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L794-L836); [modules/goals/public.py:383-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L383-L402)

In the repository, the module lives under `modules/goals/`, which is one of the server feature modules in `modules/`. This run includes the goals and tasks folders from `modules/`. Core loads the module through its descriptor metadata, which `modules/goals/descriptor.py` declares. The file sets the module id, version, dependencies, routes, events, tools, and erasure settings, and it creates a module-level descriptor instance. The web UI for goals sits separately under `apps/web/src/modules/`, and session persistence is kept private to `core/auth`.
Sources: [modules/goals/descriptor.py:1-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L1-L42)

## Responsibilities

- Manages owner-scoped goals through `create_goal`, `get_goal`, `list_goals`, `update_goal`, and `delete_goal`. Each operation is limited to the caller's workspace, and updates and deletes check `expected_revision` before changing data.
  Sources: [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726); [modules/goals/public.py:729-748](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L729-L748); [modules/goals/public.py:751-791](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L751-L791); [modules/goals/public.py:794-836](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L794-L836); [modules/goals/public.py:383-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L383-L402)

- Reconciles milestone state with linked tasks through `reconcile_task_milestone`, which updates each affected goal once and increments its revision when the stored state changes.
  Sources: [modules/goals/public.py:486-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L486-L537)

- Accepts plan proposals atomically through `accept_plan`. A repeated `proposal_id` with the same content returns the stored manifest, and a repeated `proposal_id` with different content is rejected.
  Sources: [modules/goals/public.py:1036-1123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1036-L1123); [modules/goals/public.py:851-892](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L851-L892); [modules/goals/public.py:894-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L894-L939); [modules/goals/public.py:1008-1033](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1008-L1033)

- Produces paginated goal export snapshots with `export_page`, and rechecks their digests and counts before publication with `validate_export_fences`.
  Sources: [modules/goals/public.py:161-223](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L161-L223); [modules/goals/public.py:226-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L226-L279)

- Exposes protected REST routes under `/api/v1/goals` for listing, creating, reading, updating, and deleting goals, and for accepting plans. A shared helper maps domain exceptions to HTTP error responses.
  Sources: [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185)

- Registers goal agent tools through `register_goal_tools`. Read tools are `goals.list` and `goals.get`. Write tools are `goals.create`, `goals.update`, and `goals.delete`, and they run through the approved-write lifecycle.
  Sources: [modules/goals/tools.py:1-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L1-L253)

- Provides demo seed data through `ensure_demo_goals` and declares account-erasure table ownership for the `goals` table through `AccountErasureOwner`.
  Sources: [modules/goals/seed.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L35-L35); [modules/goals/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L1-L14)

## Key Files and Symbols

`descriptor.py` declares the goals module's descriptor metadata: id, version, dependencies, routes, events, tools, and erasure settings. Core uses this metadata to register the module. The file also creates a module-level descriptor instance.
Sources: [modules/goals/descriptor.py:1-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L1-L42)

`__init__.py` is a one-line package file.
Sources: [modules/goals/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/__init__.py#L1-L1)

`lock_owned_goal_links` in `public.py` locks at most two distinct existing goals in the caller's workspace, ordered by ID, before any task locks are taken. It raises `ValueError` if more than two goals or duplicate IDs are passed, or if a goal is missing or belongs to another workspace. Its `multi_workspace_enabled` parameter appears in the signature, but the shown body does not use it.
Sources: [modules/goals/public.py:424-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L424-L450)

`GoalRead.references_fit_goal_bound` in `schemas.py` is an after-validator on the public goal read projection. It counts milestones, the distinct task IDs linked from milestones, and entity IDs together. It rejects a goal whose combined total exceeds 100 references.
Sources: [modules/goals/schemas.py:130-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L130-L138)

## Interfaces and Dependencies

The goals server module exposes six HTTP routes under `/api/v1/goals`. Each route is registered in `modules/goals/routes.py`.

| Handler | Method | Path |
|---|---|---|
| `list_goals` | GET | `/api/v1/goals` |
| `create_goal` | POST | `/api/v1/goals` |
| `get_goal` | GET | `/api/v1/goals/{goal_id}` |
| `update_goal` | PATCH | `/api/v1/goals/{goal_id}` |
| `delete_goal` | DELETE | `/api/v1/goals/{goal_id}` |
| `accept_plan` | POST | `/api/v1/goals/{goal_id}/accept-plan` |

Sources: [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63), [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87), [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107), [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123), [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145), [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167)

The private helper `_admit` in `modules/goals/public.py` is the module's scope-authorization dependency. It is a thin wrapper over `admit_scope` in `core.workspaces.admission`. It requires owner scope, uses the label "goal workspace", and sets `admin_read_only_on_lock=True`, so admin viewers are read-only when a lock is taken. It does not commit. The caller owns the transaction and the lock ordering across goal and task locks.

Sources: [modules/goals/public.py:88-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L88-L111)

## Data and State

The goals module stores goal data in one table, `goals`, through the private SQLAlchemy model `Goal`. The model defines the columns, JSONB fields, and database check and unique constraints. It has no relations to other tables. Each row is scoped by `workspace_id` and `owner_id`. Its identifier `id` is a `uuid7` by default. Progress, status, milestones, entity references, and accepted proposals are stored on the row itself. A `revision` counter starts at 1 and is available for concurrency fences.

Sources: [modules/goals/models.py:1-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L1-L112) [modules/goals/models.py:30-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L30-L112)

The `Goal` row carries the following fields:

| Field | Type and default |
|---|---|
| `workspace_id` | `UUID`, required |
| `id` | `UUID`, default `uuid7` |
| `owner_id` | `int`, required |
| `title` | `str`, required |
| `description`, `desired_outcome` | `str \| None` |
| `deadline` | `date \| None` |
| `progress` | `float`, default `0.0` |
| `manual_progress` | `bool`, default `false` |
| `status` | `str`, default `active` |
| `milestones`, `entity_ids`, `accepted_proposals` | JSON lists, default `[]` |
| `revision` | `int`, default `1` |
| `created_at`, `updated_at` | `datetime`, default `func.now()` |

Sources: [modules/goals/models.py:30-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L30-L112)

Writes happen in a few distinct places. `create_goal` adds a new `Goal` to the session. `update_goal` applies changes through `commit_with_replay`. `delete_goal` removes the row through `session.delete`. `reconcile_task_milestone` changes `goal.milestones` and `goal.progress` so that milestones stay in step with linked tasks. `accept_plan` replaces `goal.milestones` with the accepted milestone values. Acceptance is idempotent, so repeating the same plan does not change the goal a second time.

Sources: [modules/goals/public.py:564-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L564-L581) [modules/goals/public.py:716-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L716-L722) [modules/goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829) [modules/goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537) [modules/goals/public.py:1089-1089](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1089-L1089)

Reads are workspace-scoped queries. `get_goal` loads one goal with `session.scalar`. `list_goals` loads a collection with `session.scalars`. `lock_owned_goal_links` reads owned goal links with `session.scalars`. `list_deadlines_within` runs a bounded query for goals whose deadlines fall within a given window.

Sources: [modules/goals/public.py:734-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L734-L736) [modules/goals/public.py:770-770](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L770-L770) [modules/goals/public.py:436-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L436-L447) [modules/goals/public.py:1240-1251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1240-L1251)

The agent tools do not touch the table directly. `_list`, `_get`, `_create`, `_update`, and `_delete` delegate to `public.list_goals`, `public.get_goal`, `public.create_goal`, `public.update_goal`, and `public.delete_goal`. Writes made through agent tools therefore follow the same rules as writes made through the public facade.

Sources: [modules/goals/tools.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L63-L63) [modules/goals/tools.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L76-L76) [modules/goals/tools.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L115-L115) [modules/goals/tools.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L127-L127) [modules/goals/tools.py:146-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L146-L146)

Demo data is added by `ensure_demo_goals`. It reads existing goals with `session.scalar` and adds only the missing ones. Existing rows are left unchanged, including their revisions and edits. The function flushes but never commits, so the linked tasks and the completion receipt stay in the caller's transaction. A durable coordinator receipt stops the function from running again after a hard delete.

Sources: [modules/goals/seed.py:122-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L122-L127) [modules/goals/seed.py:131-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L131-L155) [modules/goals/seed.py:104-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L104-L158)

Export snapshots are paginated. Each page carries a content digest, and the digest is checked again before the page is published. The `validate_export_fences` check compares revision fences against the stored goals.

Sources: [modules/goals/public.py:161-223](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L161-L223) [modules/goals/public.py:226-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L226-L279)

## Error Handling

Input validation starts in the Pydantic schemas. `GoalCreate` requires a `title` of 1 to 500 characters, a `progress` between 0.0 and 100.0, and at most 100 `milestones`. `GoalCreate.unique_milestones` and `GoalCreate.references_fit_goal_bound` reject duplicate milestone IDs, duplicate `entity_ids`, and combined references above 100.

Sources: [modules/goals/schemas.py:33-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L33-L40) [modules/goals/schemas.py:48-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L48-L58)

`GoalUpdate.patch_has_mutation` rejects a patch that contains only `expected_revision`. It also rejects clearing `title`, `status`, or `manual_progress`, duplicate `entity_ids`, and combined milestone and entity references above 100. `PlanProposal` applies similar checks: unique proposal milestone IDs, timezone-aware `task.due_at` values, no mixing of `due_at` and `due_date`, and bounds on the proposal's references.

Sources: [modules/goals/schemas.py:78-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L78-L98) [modules/goals/schemas.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L105-L106) [modules/goals/schemas.py:181-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L181-L207)

The main guards in `modules/goals/public.py` are summarized below.

| Guard | Location | Rejects |
|---|---|---|
| `create_goal` | `public.py:548-551` | Task links on a new goal, or more than 100 milestone and entity references |
| `get_goal` | `public.py:737-738` | A goal that does not exist for the scope |
| `require_active_goal_link` | `public.py:420-421` | Task links to missing, foreign, or non-active goals |
| `_lock_goal` | `public.py:400-401` | A missing row when locking a goal |
| `lock_owned_goal_links` | `public.py:432-433`, `449-450` | More than two goal IDs, duplicate IDs, or IDs that do not match the locked rows |
| `update_goal` | `public.py:656-672` | A stale `expected_revision`, a revision at `MAX_REVISION`, or a cleared `title` or `status` |
| `update_goal` | `public.py:690-691` | Reference totals above 100 |
| `delete_goal` | `public.py:809-820` | A stale `expected_revision`, or a revision at `MAX_REVISION` |
| `reconcile_task_milestone` | `public.py:497-498`, `529-534` | More than two locked goal IDs, or a revision at `MAX_REVISION` |
| `accept_plan` | `public.py:1073-1074` | More than 100 entity lock IDs |
| `_check_plan_bounds` | `public.py:905-938` | A manifest of 1000 or more entries, more than 100 total references, an out-of-range `task_index`, or duplicate proposal milestone IDs |
| `_replay_accepted_plan` | `public.py:867-872` | A replayed plan whose `content_hash` does not match the fingerprint |
| `_require_plan_acceptable` | `public.py:1016-1033` | An inactive goal, a stale proposal revision, a revision at `MAX_REVISION`, or a manifest of 1000 or more entries |
| `export_page` | `public.py:173-174` | An owner or record kind mismatch, or a `limit` outside 1 to 100 |
| `validate_export_fences` | `public.py:239-240` | An owner or record kind mismatch, or more than 100 fences |

Sources: [modules/goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401) [modules/goals/public.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L420-L421) [modules/goals/public.py:432-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L432-L433) [modules/goals/public.py:449-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L449-L450) [modules/goals/public.py:497-498](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L497-L498) [modules/goals/public.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L529-L534) [modules/goals/public.py:548-551](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L548-L551) [modules/goals/public.py:656-672](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L656-L672) [modules/goals/public.py:690-691](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L690-L691) [modules/goals/public.py:737-738](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L737-L738) [modules/goals/public.py:809-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L820) [modules/goals/public.py:867-872](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L867-L872) [modules/goals/public.py:905-938](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L905-L938) [modules/goals/public.py:1016-1033](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1016-L1033) [modules/goals/public.py:1073-1074](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1073-L1074) [modules/goals/public.py:173-174](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L173-L174) [modules/goals/public.py:239-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L239-L240)

Export fences also have a check that returns at the point of mismatch rather than raising. In `validate_export_fences`, when the observed count differs from `expected_snapshot_count`, the function returns at that point. Callers should treat this as a stale snapshot signal, not as an exception path.

Sources: [modules/goals/public.py:247-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L247-L250)

Demo seeding is admitted by `_admit_seed` before any rows are read or created. It raises `TypeError` when the scope is not an explicit `WorkspaceContext` or `InternalJobScope`, and raises `ForbiddenError` when a `WorkspaceContext` role is not `owner`. It also raises `TypeError` when `multi_workspace_enabled` is not a boolean.

Sources: [modules/goals/seed.py:18-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L18-L32)
