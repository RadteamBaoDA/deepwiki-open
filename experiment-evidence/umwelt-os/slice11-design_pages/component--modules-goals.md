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

The goals module (`modules/goals`) is an owner-scoped feature module for managing strategic goals. It handles goal create, read, update, and delete, export snapshots, and acceptance of AI-proposed plans, which creates tasks and milestones. It also provides agent tools and REST routes under `/api/v1/goals`.
Sources: [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262) [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185)

Within the repository, the goals module sits in the feature layer beside `modules/tasks` and above the core platform layer (`core/auth`). Like the other feature modules, it exposes a facade, REST routes, agent tools, and registration metadata. The main implementation is in `modules/goals/public.py`, which holds the `GoalService` class and the route, export, and agent tool registration code.
Sources: [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262) [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185)

## Responsibilities

- Exposes protected REST routes under `/api/v1/goals` to list, create, read, update, and delete owner goals, and to accept plan proposals (`list_goals`, `create_goal`, `get_goal`, `update_goal`, `delete_goal`, `accept_plan`).
Sources: [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185)

- Maps domain exceptions to HTTP error responses through the shared `_call` helper.
Sources: [modules/goals/routes.py:38-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L38-L59)

- Applies revision-fenced goal updates and deletes, and detaches linked tasks before a goal is deleted (`update_goal`, `delete_goal`).
Sources: [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726), [modules/goals/public.py:794-836](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L794-L836)

- Accepts AI-proposed plans once, stores an acceptance manifest for idempotent replay, and creates the plan's tasks and milestones (`accept_plan`, `_create_plan_tasks_and_milestones`).
Sources: [modules/goals/public.py:1036-1123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1036-L1123), [modules/goals/public.py:942-942](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L942-L942)

- Registers goal agent tools: read tools `goals.list` and `goals.get`, and approval-gated write tools `goals.create`, `goals.update`, and `goals.delete` (`register_goal_tools`).
Sources: [modules/goals/tools.py:1-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L1-L253)

- Produces bounded, owner-scoped export pages with per-record digests, and validates those digests before publication (`export_page`, `validate_export_fences`).
Sources: [modules/goals/public.py:161-223](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L161-L223), [modules/goals/public.py:226-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L226-L279)

## Key Files and Symbols

`modules/goals/public.py` is the main file of the goals module. It holds the `GoalService` class, which covers goal CRUD through `create_goal`, `update_goal`, `get_goal`, and `list_goals`. It also contains the export path (`export_page`, `validate_export_fences`), the `GoalConflict` error type, the `/api/v1/goals` REST routes, `register_goal_tools` for agent tools, and `ensure_demo_goals`. The `Goal` and `AccountErasureOwner` symbols are also listed for this module.
Sources: [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262)

Two smaller helpers in the same file matter for correctness. `lock_owned_goal_links` locks at most two distinct owner goals in stable ID order before any task locks are taken. It raises `ValueError` when a task mutation links more than two goals, repeats a goal, or references a goal that is missing or belongs to another workspace.
Sources: [modules/goals/public.py:424-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L424-L450)

Other lookups and metadata for goal management are grouped in `public.py`, around the export and tool definitions summarized in the module overview.
Sources: [modules/goals/public.py:161-223](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L161-L223); [modules/goals/public.py:226-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L226-L279); [modules/goals/public.py:65-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L65-L75); [modules/goals/public.py:540-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L540-L581)

`modules/goals/schemas.py` defines the request and response models: `GoalCreate`, `GoalUpdate`, `GoalRead`, and `PlanProposal`. `GoalRead` has the `references_fit_goal_bound` model validator, which rejects any goal whose milestones, linked tasks, and entity IDs together exceed 100 references.
Sources: [modules/goals/schemas.py:130-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L130-L138)

`modules/goals/descriptor.py` declares the module's descriptor metadata for core registration: its ID, version, dependencies, routes, events, tools, and erasure settings. It also creates the module-level descriptor instance that core loads.
Sources: [modules/goals/descriptor.py:1-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L1-L42)

`modules/goals/__init__.py` is a one-line file with no symbols, so it contributes nothing beyond package marking.
Sources: [modules/goals/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/__init__.py#L1-L1)

## Interfaces and Dependencies

The goals module exposes six REST routes under `/api/v1/goals`. Each route is bound to a handler in `modules/goals/routes.py`.

| Method | Path | Handler |
|---|---|---|
| GET | `/api/v1/goals` | `list_goals` |
| POST | `/api/v1/goals` | `create_goal` |
| GET | `/api/v1/goals/{goal_id}` | `get_goal` |
| PATCH | `/api/v1/goals/{goal_id}` | `update_goal` |
| DELETE | `/api/v1/goals/{goal_id}` | `delete_goal` |
| POST | `/api/v1/goals/{goal_id}/accept-plan` | `accept_plan` |

Sources: [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63) [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87) [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107) [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123) [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145) [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167)

The module's internal scope check, `_admit` in `modules/goals/public.py`, is a thin wrapper over `core.workspaces.admission.admit_scope`. It requires owner scope and captures or locks authorization before goal and task locks are taken. It labels typed scopes as "goal workspace" and treats admin viewers as read-only on lock. It does not commit, so the caller owns the transaction and the lock ordering. The wrapper keeps the private `_admit` name so existing call sites and tests are unchanged.

Sources: [modules/goals/public.py:88-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L88-L111)

## Data and State

The goals module keeps its data in one persistence model, the private SQLAlchemy class `Goal`, which maps to the `goals` table. The model has no relations to other tables. Its columns include the owner and workspace keys, `title`, `description`, `desired_outcome`, `deadline`, `progress` (default `0.0`), `manual_progress`, `status` (default `active`), and the JSON-backed lists `milestones`, `entity_ids`, and `accepted_proposals`. A `revision` counter starts at `1`, and `created_at` and `updated_at` are set from the database clock. Each goal is scoped to a workspace and an owner, and the `id` defaults to a uuid7 value. The model also declares database check and unique constraints. [modules/goals/models.py:1-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L1-L112)

Sources: [modules/goals/models.py:30-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L30-L112), [modules/goals/models.py:1-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L1-L112)

Goal rows change through the `GoalService` facade in `modules/goals/public.py`, which runs over an async SQLAlchemy session. Creation adds a new `Goal` to the session in `create_goal`. `update_goal` persists changes through `commit_with_replay`. `delete_goal` calls `session.delete`. Reads use `session.scalar` in `get_goal` and `session.scalars` in `list_goals` and `lock_owned_goal_links`. `list_deadlines_within` is a bounded read of goals with near deadlines. Plan acceptance writes the milestones of a goal with `goal.milestones = milestone_values` in `accept_plan`. `reconcile_task_milestone` updates both `goal.milestones` and `goal.progress` when linked tasks change. [modules/goals/public.py:161-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L161-L279)

Sources: [modules/goals/public.py:436-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L436-L447), [modules/goals/public.py:535-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L581), [modules/goals/public.py:716-770](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L716-L770), [modules/goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829), [modules/goals/public.py:1089-1089](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1089-L1089), [modules/goals/public.py:1240-1251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1240-L1251)

The agent tools in `modules/goals/tools.py` do not touch the table directly. `_list`, `_get`, `_create`, `_update`, and `_delete` each call the matching function in `public.py`, so they follow the same write paths as the REST routes. [modules/goals/tools.py:63-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L63-L146)

Sources: [modules/goals/tools.py:63-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L63-L146)

The following diagram summarizes how the main operations reach the `goals` table.

```mermaid
graph TD
    A[REST routes and agent tools] --> B[GoalService facade in public.py]
    B --> C[create_goal: session.add]
    B --> D[update_goal: commit_with_replay]
    B --> E[delete_goal: session.delete]
    B --> F[accept_plan and reconcile_task_milestone]
    B --> G[get_goal, list_goals, list_deadlines_within: reads]
    C --> H[(goals table: Goal)]
    D --> H
    E --> H
    F --> H
    G --> H
```

Sources: [modules/goals/models.py:30-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L30-L112)

Demo fixtures are written by `ensure_demo_goals` in `modules/goals/seed.py`. For each fixture it reads the existing row, scoped to the workspace, and inserts a `Goal` only when the row is missing. Existing rows are left untouched, including their revisions. The function calls `flush` but never `commit`, so the linked tasks and the completion receipt stay in one transaction. A durable coordinator receipt stops the function from running again after a hard deletion. [modules/goals/seed.py:104-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L104-L158)

Sources: [modules/goals/seed.py:104-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L104-L158), [modules/goals/seed.py:122-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L122-L155)

Export snapshots are built from paginated reads of owner goals and are checked against content digests before publication (see `export_page` and `validate_export_fences` in the module summary). [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262)

Sources: [modules/goals/public.py:161-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L161-L279), [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262)

Input shapes for these writes are checked by Pydantic models in `modules/goals/schemas.py`, which are pure validation with no I/O. For example, `GoalCreate.references_fit_goal_bound` caps milestones plus entity references at 100 and requires unique `entity_ids`, and `PlanProposal.references_fit_proposal_bound` applies the same kind of bound to proposals. [modules/goals/schemas.py:52-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L52-L59)

Sources: [modules/goals/schemas.py:52-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L52-L59), [modules/goals/schemas.py:200-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L200-L208)

## Error Handling

Input validation for goal payloads is declared on Pydantic models in `modules/goals/schemas.py`. `GoalCreate` requires `title` to be between 1 and 500 characters, constrains `progress` to 0.0 through 100.0, and caps `milestones` at 100 items. Sources: [modules/goals/schemas.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L33-L33) [modules/goals/schemas.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L37-L37) [modules/goals/schemas.py:40-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L40-L40)

`GoalCreate` also rejects duplicate milestone IDs, duplicate `entity_ids`, and combined milestone and entity references above 100. Sources: [modules/goals/schemas.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L48-L49) [modules/goals/schemas.py:55-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L55-L58)

`GoalUpdate.patch_has_mutation` runs after validation and rejects several inputs:
- A patch whose only field is `expected_revision`, since it contains no mutation.
- Explicit null values for `title`, `status`, or `manual_progress`, which cannot be cleared.
- Duplicate `entity_ids`.
- Combined `milestones` and `entity_ids` above 100 references.

Duplicate milestone IDs are also rejected by `GoalUpdate.unique_milestones`. Sources: [modules/goals/schemas.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L82-L83) [modules/goals/schemas.py:84-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L84-L89) [modules/goals/schemas.py:90-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L90-L97) [modules/goals/schemas.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L105-L106)

`GoalRead.references_fit_goal_bound` applies the same 100-reference limit to read models. Sources: [modules/goals/schemas.py:134-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L134-L136)

`PlanProposal` has the strictest input checks, since it carries AI-proposed plans. It rejects:
- Duplicate proposal milestone IDs.
- Task `due_at` values without timezone information, meaning `tzinfo` or `utcoffset()` is missing.
- A task that sets both `due_at` and `due_date`.
- Duplicate or more than 100 task `entity_ids`.
- More than 100 combined milestones and tasks, or more than 100 combined entity references.

Sources: [modules/goals/schemas.py:181-182](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L181-L182) [modules/goals/schemas.py:190-197](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L190-L197) [modules/goals/schemas.py:203-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L203-L207)

Export pages are bounded as well. `GoalExportPage` caps `items` and `fences` at 100 each, caps `payload_bytes` at 16,777,216, and requires `owner_id` to be at least 1. `GoalExportFence` requires `revision` to be between 1 and 9007199254740991 and `content_digest` to match `^[0-9a-f]{64}$`. Sources: [modules/goals/schemas.py:249-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L249-L250) [modules/goals/schemas.py:258-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L258-L264)

Service-layer guards in `modules/goals/public.py` check state that schemas cannot see. `create_goal` rejects task links on a new goal, because the goal does not exist yet, and rejects more than 100 combined milestone and entity references. Both raise `ValueError`. Sources: [modules/goals/public.py:540-592](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L540-L592) [modules/goals/public.py:548-551](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L548-L551)

`update_goal` rejects a stale `expected_revision`, a goal whose revision has reached `MAX_REVISION`, cleared `title` or `status` values, and more than 100 combined references across milestones, linked tasks, and entities. Sources: [modules/goals/public.py:656-672](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L656-L672) [modules/goals/public.py:690-691](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L690-L691)

`delete_goal` applies the same optimistic-revision check: it raises when `goal.revision` differs from `expected_revision`, and when the revision has reached `MAX_REVISION`. Sources: [modules/goals/public.py:809-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L820)

Lookups raise when the target is missing. `get_goal` raises when no goal is found. `require_active_goal_link` raises when the goal is missing, belongs to another workspace, or is not `active`, which keeps task links limited to the owner's active goals. Sources: [modules/goals/public.py:737-738](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L737-L738) [modules/goals/public.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L420-L421)

Row locking also raises. `_lock_goal` raises when the row is absent. `lock_owned_goal_links` rejects more than two goal IDs, duplicate IDs, and any ID set that does not match the rows it locked. `reconcile_task_milestone` rejects more than two locked goals and exhausted revisions. Sources: [modules/goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401) [modules/goals/public.py:432-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L432-L433) [modules/goals/public.py:449-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L449-L450) [modules/goals/public.py:497-498](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L497-L498) [modules/goals/public.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L529-L534)

Plan acceptance has the most guards. `_require_plan_acceptable` raises when the goal is not `active`, when `proposal.expected_revision` differs from `goal.revision`, when the revision is exhausted, and when the manifest holds 1000 or more entries. `accept_plan` rejects more than 100 entity lock IDs. `_replay_accepted_plan` raises when the stored `content_hash` differs from the fingerprint of the replayed plan. Sources: [modules/goals/public.py:867-872](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L867-L872) [modules/goals/public.py:1016-1033](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1016-L1033) [modules/goals/public.py:1073-1074](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1073-L1074)

`_check_plan_bounds` enforces plan size limits before any write. It rejects a manifest of 1000 or more entries, more than 100 total references, a task index outside the proposal's task list, and duplicate or unmatched proposal milestone IDs. Sources: [modules/goals/public.py:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L905-L906) [modules/goals/public.py:919-925](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L919-L925) [modules/goals/public.py:930-938](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L930-L938)

Export paging validates its arguments before reading. `export_page` raises when the owner does not match the actor, when `record_kind` is not `goals`, or when `limit` is outside 1 through 100. The Tasks module applies the same check with `record_kind` set to `tasks`. `input` in `validate_export_fences` raises for a non-matching owner, a wrong `record_kind`, or more than 100 fences.
