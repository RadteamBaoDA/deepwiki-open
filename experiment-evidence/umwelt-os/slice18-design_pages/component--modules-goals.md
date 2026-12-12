# Backend goals module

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

The backend goals module owns owner-scoped goal storage and operations. It exposes the protected REST routes under `/api/v1/goals` that list, create, read, update, and delete owner goals, and it accepts plan proposals through `accept_plan`.
Sources: [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185)

In the repository, this module lives in `modules/goals/`, the backend counterpart to the goals web UI module. Its `modules/goals/descriptor.py` file declares the module's id, version, dependencies, routes, events, tools, and erasure settings for core registration, and it creates the module-level descriptor instance.
Sources: [modules/goals/descriptor.py:1-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L1-L42)

## Responsibilities

- Exposes protected REST routes under `/api/v1/goals` to list, create, read, update, and delete owner goals, and to accept plan proposals through `list_goals`, `create_goal`, `get_goal`, `update_goal`, `delete_goal`, and `accept_plan`.
Sources: [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185)

- Reads and writes goals only inside the authenticated owner's workspace scope. `_lock_goal` takes a row lock on the goal before mutation.
Sources: [modules/goals/public.py:383-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L383-L402)

- Rejects stale or exhausted revisions with `GoalConflict` on update and delete, and bounds the goal's milestone, task, and entity references.
Sources: [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726)

- Accepts a content-bound plan proposal once through `accept_plan`. A repeat acceptance replays the stored manifest through `_replay_accepted_plan`, and a reused `proposal_id` with different content raises `idempotency_key_reused`.
Sources: [modules/goals/public.py:1036-1123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1036-L1123)

- Creates the tasks and milestones for an accepted plan through `_create_plan_tasks_and_milestones`, and checks plan bounds and milestone ID uniqueness in `_check_plan_bounds`.
Sources: [modules/goals/public.py:942-942](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L942-L942), [modules/goals/public.py:894-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L894-L939)

- Keeps goal milestones and progress in step with linked task completion through `reconcile_task_milestone`.
Sources: [modules/goals/public.py:486-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L486-L537)

- Produces bounded owner export pages of goal fields with content digests (`export_page`), and rechecks those digests and the owner inventory before publication (`validate_export_fences`).
Sources: [modules/goals/public.py:161-223](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L161-L223), [modules/goals/public.py:226-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L226-L279)

- Registers goal agent tools on the `ToolRegistry` through `register_goal_tools`. Read tools are `goals.list` and `goals.get`. Write tools are `goals.create`, `goals.update`, and `goals.delete`, and they run through the approved-write lifecycle.
Sources: [modules/goals/tools.py:1-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L1-L253)

- Declares the goals table as owned by the account-erasure coordinator through the `AccountErasureOwner` object. Callers must validate the persisted deletion operation before acting on it.
Sources: [modules/goals/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L1-L14)

## Key Files and Symbols

`modules/goals/descriptor.py` declares the goals module's descriptor metadata for core registration. It covers the module id, version, dependencies, routes, events, tools, and erasure settings. The file also creates a module-level descriptor instance.
Sources: [modules/goals/descriptor.py:1-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L1-L42)

`modules/goals/__init__.py` is the package initializer. The excerpt available for this run is a single line, so it declares no symbols that can be documented here.
Sources: [modules/goals/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/__init__.py#L1-L1)

`lock_owned_goal_links` in `modules/goals/public.py` locks existing owner goals before task mutations proceed. It accepts a session, a sequence of goal IDs, a `scope`, and a `multi_workspace_enabled` flag. The function:

- Raises `ValueError` if more than two goal IDs are given or if any ID is duplicated.
- Returns without error when no goal IDs are given.
- Selects matching `Goal` rows filtered by `scope.workspace_id`, ordered by `Goal.id`, and locked with `FOR UPDATE`.
- Raises `ValueError` if the locked rows do not match the requested IDs, meaning a goal is missing or belongs to another workspace.

The `multi_workspace_enabled` parameter appears in the signature, but the excerpt does not use it.
Sources: [modules/goals/public.py:424-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L424-L450)

`GoalRead` in `modules/goals/schemas.py` is the public read projection for goals. Its after-mode model validator `references_fit_goal_bound` enforces a persisted aggregate bound. It counts the milestones, the distinct non-null task IDs linked from milestones, and `entity_ids`. If the total exceeds 100, it raises `ValueError`.
Sources: [modules/goals/schemas.py:130-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L130-L138)

## Interfaces and Dependencies

The goals module exposes six HTTP routes under `/api/v1/goals`. Each route is registered in `modules/goals/routes.py` with its method, path, and handler.

| Method | Path | Handler |
|---|---|---|
| GET | `/api/v1/goals` | `list_goals` |
| POST | `/api/v1/goals` | `create_goal` |
| GET | `/api/v1/goals/{goal_id}` | `get_goal` |
| PATCH | `/api/v1/goals/{goal_id}` | `update_goal` |
| DELETE | `/api/v1/goals/{goal_id}` | `delete_goal` |
| POST | `/api/v1/goals/{goal_id}/accept-plan` | `accept_plan` |

Sources: [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63), [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87), [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107), [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123), [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145), [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167)

The module's internal admission helper, `_admit`, in `modules/goals/public.py` is a thin wrapper over `admit_scope` from `core.workspaces.admission`. It requires owner scope and can capture or lock authorization before goal and task locks are taken. It takes `scope`, `multi_workspace_enabled`, `lock`, and an optional `expected` access fence. The wrapper passes the `goal workspace` scope label and makes admin viewers read-only when locking. It does not commit, so the calling code owns the transaction and the lock ordering.

Sources: [modules/goals/public.py:88-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L88-L111)

## Data and State

The `Goal` row is the only persisted entity in this module. The private SQLAlchemy model maps to the `goals` table and carries the tracking fields: `workspace_id`, `id` (a `uuid7` default), `owner_id`, `title`, `description`, `desired_outcome`, `deadline`, `progress` (default `0.0`), `manual_progress`, `status` (default `active`), and the JSON lists `milestones`, `entity_ids`, and `accepted_proposals`. A `revision` column starts at `1`, and `created_at` and `updated_at` default to `func.now()`. The model declares no relations.

Sources: [modules/goals/models.py:30-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L30-L112) [modules/goals/models.py:1-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L1-L112)

Every operation is scoped to the owner's workspace. Reads filter on `workspace_id` and the owner, and writes set both fields explicitly. The table below lists how each path touches `Goal`.

| Operation | Access | Mechanism |
|---|---|---|
| `create_goal` | create | `session.add` |
| `get_goal` | read | `session.scalar` |
| `list_goals` | read | `session.scalars` |
| `list_deadlines_within` | bounded read | goals with near deadlines |
| `update_goal` | update | `commit_with_replay` |
| `delete_goal` | delete | `session.delete` |
| `accept_plan` | update | assigns `goal.milestones = milestone_values` |
| `reconcile_task_milestone` | update | assigns `goal.milestones` and `goal.progress` |
| `lock_owned_goal_links` | read | `session.scalars` |

Sources: [modules/goals/public.py:564-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L564-L581) [modules/goals/public.py:734-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L734-L736) [modules/goals/public.py:770-770](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L770-L770) [modules/goals/public.py:1240-1251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1240-L1251) [modules/goals/public.py:716-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L716-L722) [modules/goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829) [modules/goals/public.py:1089-1089](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1089-L1089) [modules/goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537) [modules/goals/public.py:436-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L436-L447)

The agent tools do not write to the table themselves. `_list`, `_get`, `_create`, `_update`, and `_delete` in the goal tools module delegate to the matching `public` functions, so all goal state changes go through the same owner-scoped paths.

Sources: [modules/goals/tools.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L63-L63) [modules/goals/tools.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L76-L76) [modules/goals/tools.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L115-L115) [modules/goals/tools.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L127-L127) [modules/goals/tools.py:146-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L146-L146)

The demo seeding path is idempotent. `ensure_demo_goals` looks up each seeded goal by its workspace-scoped ID and counts existing rows without changing them, including their revisions. It inserts only missing goals, with `revision=1`, `manual_progress=False`, and `status="active"`. It calls `flush` but never `commit`, so the caller controls the transaction. The docstring states that a durable coordinator receipt stops the function from running again after hard deletion.

Sources: [modules/goals/seed.py:104-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L104-L158) [modules/goals/seed.py:122-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L122-L127) [modules/goals/seed.py:131-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L131-L155)

Input validators bound how much data one record can hold. `GoalCreate` allows at most 100 combined milestone and entity references and requires unique `entity_ids`. `PlanProposal` applies similar bounds to proposal milestones and tasks, and caps its distinct entity union at 100. These checks run on the DTOs before any write reaches the session.

Sources: [modules/goals/schemas.py:52-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L52-L59) [modules/goals/schemas.py:200-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L200-L208)

## Error Handling

Input validation runs in two layers. Pydantic DTOs reject malformed payloads before any service code runs, and the service functions in `public.py` reject requests that conflict with the stored goal, plan, or scope state.

Field-level constraints on `GoalCreate` require `title` to be 1 to 500 characters, `progress` to fall in the range 0.0 to 100.0, and `milestones` to hold at most 100 items.
Sources: [modules/goals/schemas.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L33-L33) [modules/goals/schemas.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L37-L37) [modules/goals/schemas.py:40-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L40-L40)

Model validators on `GoalCreate` raise when milestone IDs repeat (`unique_milestones`), when milestones plus entity references exceed 100 (`references_fit_goal_bound`), or when `entity_ids` repeat.
Sources: [modules/goals/schemas.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L48-L49) [modules/goals/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L55-L56) [modules/goals/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L57-L58)

`GoalUpdate.patch_has_mutation` rejects a patch that changes only `expected_revision`. It also rejects clearing `title`, `status`, or `manual_progress`, repeated `entity_ids`, and combined milestone and entity references above 100. `GoalUpdate.unique_milestones` rejects repeated milestone IDs.
Sources: [modules/goals/schemas.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L82-L83) [modules/goals/schemas.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L84-L85) [modules/goals/schemas.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L86-L87) [modules/goals/schemas.py:88-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L88-L89) [modules/goals/schemas.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L90-L91) [modules/goals/schemas.py:92-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L92-L97) [modules/goals/schemas.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L105-L106)

`GoalRead.references_fit_goal_bound` enforces the same 100-reference bound on read models.
Sources: [modules/goals/schemas.py:134-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L134-L136)

`PlanProposal` validators reject task instants without timezone information (`task.due_at.tzinfo is None` or no UTC offset), tasks that set both `due_at` and `due_date`, and duplicate or more than 100 `entity_ids` per task. They also reject repeated proposal milestone IDs and proposals whose milestones plus tasks, or combined entity references, exceed 100.
Sources: [modules/goals/schemas.py:181-182](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L181-L182) [modules/goals/schemas.py:190-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L190-L193) [modules/goals/schemas.py:194-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L194-L195) [modules/goals/schemas.py:196-197](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L196-L197) [modules/goals/schemas.py:203-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L203-L204) [modules/goals/schemas.py:206-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L206-L207)

Export DTOs bound the export contract. `GoalExportPage.owner_id` must be at least 1, `snapshot_count` at least 0, and `items` and `fences` at most 100 entries each. `payload_bytes` must fall between 0 and 16777216. `GoalExportFence.revision` must fall between 1 and 9007199254740991, and `content_digest` must match the 64-character lowercase hex pattern.
Sources: [modules/goals/schemas.py:249-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L249-L249) [modules/goals/schemas.py:250-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L250-L250) [modules/goals/schemas.py:258-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L258-L258) [modules/goals/schemas.py:261-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L261-L261) [modules/goals/schemas.py:262-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L262-L262) [modules/goals/schemas.py:263-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L263-L263) [modules/goals/schemas.py:264-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L264-L264)

`create_goal` raises `ValueError` when a new goal tries to link tasks before it exists, and when milestones plus entity references exceed 100.
Sources: [modules/goals/public.py:548-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L548-L549) [modules/goals/public.py:550-551](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L550-L551)

`update_goal` rejects a stale `expected_revision`, a goal whose revision has reached `MAX_REVISION`, cleared `title` or `status` values, and more than 100 combined milestones, linked tasks, and entities. `delete_goal` applies the same stale-revision and `MAX_REVISION` checks before deleting.
Sources: [modules/goals/public.py:656-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L656-L661) [modules/goals/public.py:662-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L662-L667) [modules/goals/public.py:669-670](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L669-L670) [modules/goals/public.py:671-672](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L671-L672) [modules/goals/public.py:690-691](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L690-L691) [modules/goals/public.py:809-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L814) [modules/goals/public.py:815-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L815-L820)

Task-link guards protect goal ownership and locking. `require_active_goal_link` rejects links to goals that are missing, belong to another workspace, or are not active. `_lock_goal` rejects a missing locked row. `lock_owned_goal_links` allows at most two distinct goal IDs and raises when a locked row is missing from the result. `reconcile_task_milestone` rejects more than two locked goals and goals at `MAX_REVISION`.
Sources: [modules/goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401) [modules/goals/public.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L420-L421) [modules/goals/public.py:432-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L432-L433) [modules/goals/public.py:449-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L449-L450) [modules/goals/public.py:497-498](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L497-L498) [modules/goals/public.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L529-L534)

Plan acceptance has the most guards. `accept_plan` rejects more than 100 entity locks. `_require_plan_acceptable` rejects goals at `MAX_REVISION`, goals that are not `active`, a stale `expected_revision`, and manifests of 1000 or more entries. `_check_plan_bounds` applies the same manifest limit, rejects more than 100 total references, rejects a `task_index` outside the proposal's task list, and rejects duplicate proposal milestone IDs. `_replay_accepted_plan` rejects a replay whose stored `content_hash` differs from the current fingerprint.
