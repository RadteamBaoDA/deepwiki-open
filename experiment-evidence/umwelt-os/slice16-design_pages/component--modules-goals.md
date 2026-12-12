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

The goals module lets owners create, view, update, and delete strategic goals in the web app, and accept AI-proposed goal plans. It also depends on the account features that support this work: password and Google sign-in, session management, and resumable account deletion. The bootstrap owner identity comes from the core auth component during first-run setup.

The module lives in the backend under `modules/goals/`. The backend separates core/auth from domain modules such as goals and tasks, and each domain module exposes a public interface, REST routes, Pydantic DTOs, and domain services. Goal records are owner-scoped, so the module enforces workspace scope on every read and write. Its input validation is implemented in `modules/goals/schemas.py`, which rejects malformed input before any service code runs.

Sources: [modules/goals/schemas.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L33-L33), [modules/goals/schemas.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L37-L37), [modules/goals/schemas.py:40-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L40-L40)

## Responsibilities

- Store owner goals and enforce workspace scope on every read and write (`get_goal`, `list_goals`, `update_goal`, `delete_goal`).
- Expose protected REST routes under `/api/v1/goals` for listing, creating, reading, updating, deleting goals, and accepting plans.
- Expose goal agent tools: read tools `goals.list` and `goals.get`, and approval-gated write tools `goals.create`, `goals.update`, and `goals.delete`.
- Accept content-bound AI plan proposals once, creating tasks and milestones, and replay the stored manifest on repeat accepts (`accept_plan`).
- Keep linked task progress and milestone completion in sync with the goal (`reconcile_task_milestone`).
- Produce bounded, digest-fenced goal export pages and validate them before publication (`export_page`, `validate_export_fences`).
- Declare which goal tables the account-erasure coordinator owns (`modules/goals/erasure.py`).
- Provide demo seed data through its seed helpers (`_ws_id` in `modules/goals/seed.py`).

Sources: [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185); [modules/goals/public.py:729-791](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L729-L791); [modules/goals/tools.py:1-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L1-L253); [modules/goals/public.py:1036-1123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1036-L1123); [modules/goals/public.py:486-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L486-L537); [modules/goals/public.py:161-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L161-L279); [modules/goals/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L1-L14); [modules/goals/seed.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L35-L35)

## Key Files and Symbols

The goals module's descriptor file declares the metadata that core uses to register the module. It lists the module's id, version, dependencies, routes, events, tools, and erasure settings. The file also creates a module-level descriptor instance for registration.

Sources: [modules/goals/descriptor.py:1-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L1-L42)

The package initializer, `modules/goals/__init__.py`, is a single-line file with no key symbols. It does not define any behavior of its own.

Sources: [modules/goals/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/__init__.py#L1-L1)

The table below lists the symbols in this component that enforce input or state rules.

| Symbol | File | Role |
|---|---|---|
| `lock_owned_goal_links` | `modules/goals/public.py` | Locks up to two owner goals in stable ID order before task locks are taken. It rejects more than two goals, duplicate IDs, and goals that are missing or belong to another workspace. |
| `GoalRead.references_fit_goal_bound` | `modules/goals/schemas.py` | A Pydantic model validator on the public goal read projection. It caps the combined count of milestones, linked task IDs, and entity IDs at 100. |

Sources: [modules/goals/public.py:424-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L424-L450), [modules/goals/schemas.py:130-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L130-L138)

`lock_owned_goal_links` takes a SQLAlchemy `AsyncSession`, a sequence of goal IDs, a `Scope`, and a `multi_workspace_enabled` flag. It queries `Goal` rows filtered by `scope.workspace_id`, orders them by `Goal.id`, and applies `with_for_update()` to lock them. Because the locks are taken in a fixed order, concurrent task mutations that touch the same goals do not deadlock. The `multi_workspace_enabled` parameter is accepted by the function, but the code shown here does not use it.

Sources: [modules/goals/public.py:424-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L424-L450)

`GoalRead.references_fit_goal_bound` runs after validation. It builds the set of linked task IDs from the milestones and adds the milestone count, the linked-task count, and the count of `entity_ids`. If the total exceeds 100, it raises `ValueError` with a message stating that a goal may contain at most 100 milestone, task, and entity references. The check applies to the public read projection, which is the same bound the persisted aggregate enforces.

Sources: [modules/goals/schemas.py:130-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L130-L138)

## Interfaces and Dependencies

The goals module exposes six REST endpoints under `/api/v1/goals`. Each one is implemented by a handler in `modules/goals/routes.py`.

| Method | Path | Handler |
|---|---|---|
| POST | `/api/v1/goals` | `create_goal` |
| GET | `/api/v1/goals` | `list_goals` |
| GET | `/api/v1/goals/{goal_id}` | `get_goal` |
| PATCH | `/api/v1/goals/{goal_id}` | `update_goal` |
| DELETE | `/api/v1/goals/{goal_id}` | `delete_goal` |
| POST | `/api/v1/goals/{goal_id}/accept-plan` | `accept_plan` |

Sources: [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63) [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87) [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107) [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123) [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145) [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167)

The module's private `_admit` helper in `modules/goals/public.py` is a thin wrapper over `core.workspaces.admission.admit_scope`. It requires owner scope for goal workspace access and can capture or lock authorization before goal and task locks are taken. Admin viewers are read-only when a lock is requested. The helper does not commit; the caller owns the transaction and the lock ordering. This keeps the goals module dependent on the core workspace admission logic rather than on its own access rules.

Sources: [modules/goals/public.py:88-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L88-L111)

## Data and State

The goals module persists owner goals in the `goals` table through the private SQLAlchemy model `Goal`. Each row is scoped by `workspace_id` and `owner_id`. It holds identity (`id`, a `uuid7` default), content (`title`, `description`, `desired_outcome`, `deadline`), and tracking state (`progress` defaulting to 0.0, `manual_progress` defaulting to false, `status` defaulting to `active`). `milestones`, `entity_ids`, and `accepted_proposals` are JSON lists that default to empty. A `revision` counter starts at 1, and `created_at` and `updated_at` default to `func.now()`. The model declares no relations.

Sources: [modules/goals/models.py:30-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L30-L112) [modules/goals/models.py:1-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L1-L112)

Reads and writes go through public functions in `modules/goals/public.py`. `create_goal` adds a new `Goal` to the session. `update_goal` commits its changes through `commit_with_replay`. `delete_goal` removes the row with `session.delete`. `get_goal` loads one row with `session.scalar`, `list_goals` loads rows with `session.scalars`, and `list_deadlines_within` runs a bounded read of goals with near deadlines.

Sources: [modules/goals/public.py:564-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L564-L581) [modules/goals/public.py:716-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L716-L722) [modules/goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829) [modules/goals/public.py:734-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L734-L736) [modules/goals/public.py:770-770](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L770-L770) [modules/goals/public.py:1240-1251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1240-L1251)

The following operations change a stored goal in place:

| Operation | Symbol | Change to `Goal` |
|---|---|---|
| create | `create_goal` | Adds a new row to the session |
| update | `update_goal` | Commits through `commit_with_replay` |
| update | `reconcile_task_milestone` | Sets `goal.milestones` and `goal.progress` |
| update | `accept_plan` | Sets `goal.milestones` to `milestone_values` |
| delete | `delete_goal` | Deletes the row through `session.delete` |

Sources: [modules/goals/public.py:564-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L564-L581) [modules/goals/public.py:716-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L716-L722) [modules/goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537) [modules/goals/public.py:1089-1089](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1089-L1089) [modules/goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829)

Agent tools in `modules/goals/tools.py` do not hold their own storage. `_list`, `_get`, `_create`, `_update`, and `_delete` delegate to `list_goals`, `get_goal`, `create_goal`, `update_goal`, and `delete_goal`, so they follow the same persistence paths as the REST layer.

Sources: [modules/goals/tools.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L63-L63) [modules/goals/tools.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L76-L76) [modules/goals/tools.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L115-L115) [modules/goals/tools.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L127-L127) [modules/goals/tools.py:146-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L146-L146)

Existing rows are left untouched, including their revisions. The function calls `session.flush()` but never commits, so the linked tasks and the completion receipt share one transaction.

Sources: [modules/goals/seed.py:104-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L104-L158) [modules/goals/seed.py:122-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L122-L127) [modules/goals/seed.py:131-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L131-L155)

Export snapshots are built with `export_page`, which pages through goals and attaches content digests. `validate_export_fences` re-checks those digests before publication. The export models carry the revision fences used for this check. The Pydantic DTOs in `modules/goals/schemas.py` perform pure validation with no I/O. They cap each goal at 100 combined milestone and entity references and each plan proposal at 100 combined milestone and task references.

Sources: [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262) [modules/goals/schemas.py:1-278](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L1-L278) [modules/goals/schemas.py:52-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L52-L59) [modules/goals/schemas.py:200-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L200-L208)

## Error Handling

Pydantic DTOs in `modules/goals/schemas.py` reject malformed input before any service code runs. `GoalCreate` requires a `title` of 1 to 500 characters, keeps `progress` within 0.0 to 100.0, and caps `milestones` at 100 entries.
Sources: [modules/goals/schemas.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L33-L33), [modules/goals/schemas.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L37-L37), [modules/goals/schemas.py:40-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L40-L40)

`GoalCreate.unique_milestones` rejects duplicate milestone IDs. `GoalCreate.references_fit_goal_bound` limits the combined count of milestones and `entity_ids` to 100, and the same validator rejects duplicate `entity_ids`.
Sources: [modules/goals/schemas.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L48-L49), [modules/goals/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L55-L56), [modules/goals/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L57-L58)

`GoalUpdate.patch_has_mutation` rejects a patch that only sets `expected_revision`, and it rejects null values for `title`, `status`, and `manual_progress`, which cannot be cleared. It also rejects duplicate `entity_ids` and any combined milestone and entity count above 100. `GoalUpdate.unique_milestones` rejects duplicate milestone IDs.
Sources: [modules/goals/schemas.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L82-L83), [modules/goals/schemas.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L84-L85), [modules/goals/schemas.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L86-L87), [modules/goals/schemas.py:88-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L88-L89), [modules/goals/schemas.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L90-L91), [modules/goals/schemas.py:92-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L92-L97), [modules/goals/schemas.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L105-L106)

`GoalRead.references_fit_goal_bound` applies the same 100-reference limit to milestones, linked task IDs, and entity IDs.
Sources: [modules/goals/schemas.py:134-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L134-L136)

`PlanProposal` validators reject duplicate proposal milestone IDs and naive datetimes on `task.due_at`, meaning values without a timezone or UTC offset. They also reject a task that sets both `due_at` and `due_date`, and they reject duplicate or more than 100 `entity_ids` per task. Across the proposal, milestones plus tasks may not exceed 100, and the combined entity union may not exceed 100.
Sources: [modules/goals/schemas.py:181-182](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L181-L182), [modules/goals/schemas.py:190-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L190-L193), [modules/goals/schemas.py:194-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L194-L195), [modules/goals/schemas.py:196-197](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L196-L197), [modules/goals/schemas.py:203-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L203-L204), [modules/goals/schemas.py:206-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L206-L207)

The export DTOs constrain paging and fencing. `GoalExportFence.revision` must fall between 1 and 9007199254740991. `content_digest` must match a 64-character lowercase hex pattern. `GoalExportPage` requires `owner_id` of at least 1 and `snapshot_count` of at least 0. Its `items` and `fences` lists are each capped at 100, and `payload_bytes` must fall between 0 and 16777216.
Sources: [modules/goals/schemas.py:249-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L249-L249), [modules/goals/schemas.py:250-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L250-L250), [modules/goals/schemas.py:258-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L258-L258), [modules/goals/schemas.py:261-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L261-L261), [modules/goals/schemas.py:262-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L262-L262), [modules/goals/schemas.py:263-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L263-L263), [modules/goals/schemas.py:264-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L264-L264)

`create_goal` raises `ValueError` if a new goal's milestones link tasks, since the goal does not exist yet. It also raises `ValueError` when milestones plus entity IDs exceed 100.
Sources: [modules/goals/public.py:548-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L548-L549), [modules/goals/public.py:550-551](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L550-L551)

`update_goal` checks state in a fixed order. It raises when `expected_revision` differs from `goal.revision`, and when `goal.revision` has reached `MAX_REVISION`. It raises when `title` or `status` is set to null, and when the combined milestone, linked task, and entity count exceeds 100.
Sources: [modules/goals/public.py:656-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L656-L661), [modules/goals/public.py:662-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L662-L667), [modules/goals/public.py:669-670](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L669-L670), [modules/goals/public.py:671-672](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L671-L672), [modules/goals/public.py:690-691](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L690-L691)

`delete_goal` raises when `goal.revision` differs from `expected_revision`, and when `goal.revision` has reached `MAX_REVISION`.
Sources: [modules/goals/public.py:809-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L814), [modules/goals/public.py:815-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L815-L820)

Lookup and locking helpers reject missing or invalid rows. `_lock_goal` raises when the row is missing, and `get_goal` raises when the goal is `None`. `require_active_goal_link` raises `ValueError` unless `goal_id` identifies an active goal owned by the current workspace. `lock_owned_goal_links` raises when more than two goal IDs are passed, when they contain duplicates, or when the locked rows do not match the requested IDs. `reconcile_task_milestone` raises when more than two locked goal IDs are involved, or when `goal.revision` has reached `MAX_REVISION`.
Sources: [modules/goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401), [modules/goals/public.py:405-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L405-L421), [modules/goals/public.py:432-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L432-L433), [modules/goals/public.py:449-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L449-L450), [modules/goals/public.py:497-498](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L497-L498), [modules/goals/public.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L529-L534), [modules/goals/public.py:737-738](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L737-L738)

Plan acceptance has the most guards. `accept_plan` raises when more than 100 entity lock IDs are requested. `_require_plan_acceptable` raises when the goal is not `active`, when `proposal.expected_revision` differs from `goal.revision`, when the revision is exhausted, or when the manifest has 1000 or more entries. `_replay_accepted_plan` raises when the stored `content_hash` differs from the current fingerprint.
