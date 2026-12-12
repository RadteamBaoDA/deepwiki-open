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

The goals module is the backend domain for owner-scoped strategic goals. It provides goal create, read, update, and delete operations, with revision checks that reject stale writes. It also covers milestone-to-task reconciliation, idempotent plan acceptance, paginated export snapshots, REST routes, agent tools, and module registration.
Sources: [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726); [modules/goals/public.py:729-791](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L729-L791); [modules/goals/public.py:794-836](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L794-L836); [modules/goals/routes.py:63-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L63-L145)

In the repository, the module lives under `modules/goals`, next to the tasks module at `modules/tasks`. Its `descriptor.py` declares its identity, dependencies, routes, events, tools, and erasure settings so that the core package can register it. The web app (`apps/web`) hosts matching feature modules for the UI and client API layers, but this page covers only the backend goals module.
Sources: [modules/goals/descriptor.py:1-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L1-L42)

## Responsibilities

- Manages owner-scoped goal CRUD through `list_goals`, `get_goal`, `create_goal`, `update_goal`, and `delete_goal`, with revision checks that reject stale writes.
  Sources: [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726); [modules/goals/public.py:729-791](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L729-L791); [modules/goals/public.py:794-836](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L794-L836); [modules/goals/routes.py:63-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L63-L145)

- Reconciles milestone completion and progress with linked tasks through `reconcile_task_milestone`, and fetches owner-scoped goal rows with `_lock_goal`.
  Sources: [modules/goals/public.py:383-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L383-L402); [modules/goals/public.py:486-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L486-L537)

- Accepts AI-proposed plans through `accept_plan`, which is content-bound and idempotent. A repeated `proposal_id` replays the stored manifest via `_replay_accepted_plan`.
  Sources: [modules/goals/public.py:851-892](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L851-L892); [modules/goals/public.py:1036-1123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1036-L1123); [modules/goals/routes.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L167-L167)

- Produces bounded, paginated export snapshots with `export_page`, and rechecks their digests and counts with `validate_export_fences` before publication.
  Sources: [modules/goals/public.py:161-223](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L161-L223); [modules/goals/public.py:226-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L226-L279)

- Exposes protected REST routes under `/api/v1/goals` for listing, creating, reading, updating, deleting, and accepting plans.
  Sources: [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185)

- Registers goal agent tools through `register_goal_tools`: read tools `goals.list` and `goals.get`, and approval-gated write tools `goals.create`, `goals.update`, and `goals.delete`.
  Sources: [modules/goals/tools.py:1-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L1-L253)

- Declares the goals table ownership for account erasure through `AccountErasureOwner`. Callers must validate the persisted deletion operation before acting on it.
  Sources: [modules/goals/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L1-L14)

## Key Files and Symbols

`modules/goals/descriptor.py` declares the module's descriptor metadata (id, version, dependencies, routes, events, tools, and erasure settings) for core registration. It also creates a module-level descriptor instance.
Sources: [modules/goals/descriptor.py:1-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L1-L42)

`modules/goals/__init__.py` is a one-line file.
Sources: [modules/goals/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/__init__.py#L1-L1)

`lock_owned_goal_links` in `modules/goals/public.py` locks at most two existing owner goals in stable ID order before task locks. It raises `ValueError` if more than two goal IDs are given, if any ID is duplicated, or if a requested goal is missing or belongs to another workspace.
Sources: [modules/goals/public.py:424-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L424-L450)

`GoalRead.references_fit_goal_bound` in `modules/goals/schemas.py` is an after-mode model validator. It enforces the persisted limit of 100 combined milestone, task, and entity references on public goal read projections.
Sources: [modules/goals/schemas.py:130-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L130-L138)

## Interfaces and Dependencies

The goals module exposes six HTTP endpoints under `/api/v1/goals`. Each one is implemented by a handler in `modules/goals/routes.py`.

| Method | Path | Handler |
|---|---|---|
| GET | `/api/v1/goals` | `list_goals` |
| POST | `/api/v1/goals` | `create_goal` |
| GET | `/api/v1/goals/{goal_id}` | `get_goal` |
| PATCH | `/api/v1/goals/{goal_id}` | `update_goal` |
| DELETE | `/api/v1/goals/{goal_id}` | `delete_goal` |
| POST | `/api/v1/goals/{goal_id}/accept-plan` | `accept_plan` |

Sources: [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63) [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87) [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107) [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123) [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145) [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167)

The module's private `_admit` function in `modules/goals/public.py` enforces owner scope before goal and task locks are taken. It delegates to `admit_scope` in `core.workspaces.admission`. It passes `ALL_SCOPE_TYPES` as the allowed scopes, uses the label "goal workspace", and sets `admin_read_only_on_lock` to true, so admin viewers are read-only when a lock is requested. `_admit` does not commit. The caller owns the transaction and the lock ordering.

Sources: [modules/goals/public.py:88-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L88-L111)

## Data and State

The component stores goals in one table, `goals`, mapped by the private SQLAlchemy model `Goal`. Each row is scoped by `workspace_id` and `owner_id`, and its primary key `id` defaults to a `uuid7`. The model declares no relations.

Sources: [modules/goals/models.py:30-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L30-L112)

| Field group | Columns | Defaults and notes |
|---|---|---|
| Scope and identity | `workspace_id`, `id`, `owner_id` | `id` defaults to `uuid7` |
| Content | `title`, `description`, `desired_outcome`, `deadline` | Optional fields are typed `str \| None` and `date \| None` |
| Tracking | `progress`, `manual_progress`, `status` | `0.0`, `false`, `active` |
| JSON lists | `milestones`, `entity_ids`, `accepted_proposals` | Each defaults to `[]` |
| Versioning | `revision`, `created_at`, `updated_at` | `revision` defaults to `1`; timestamps use `func.now()` |

Sources: [modules/goals/models.py:30-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L30-L112)

The model also declares database check and unique constraints.

Sources: [modules/goals/models.py:1-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L1-L112)

Goal rows change through the `GoalService` facade over an async SQLAlchemy session. `create_goal` inserts a new `Goal` with `session.add`. `update_goal` persists its change through `commit_with_replay`. `delete_goal` removes the row with `session.delete`. Reads use `session.scalar` in `get_goal` and `session.scalars` in `list_goals`.

Sources: [modules/goals/public.py:564-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L564-L581), [modules/goals/public.py:716-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L716-L722), [modules/goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537), [modules/goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829), [modules/goals/public.py:734-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L734-L736), [modules/goals/public.py:770-770](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L770-L770), [modules/goals/public.py:436-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L436-L447), [modules/goals/public.py:1240-1251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1240-L1251)

| Operation | Function | Data access | Source |
|---|---|---|---|
| Create | `create_goal` | `session.add` | [modules/goals/public.py:564-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L564-L581) |
| Update | `update_goal` | `commit_with_replay` | [modules/goals/public.py:716-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L716-L722) |
| Read one | `get_goal` | `session.scalar` | [modules/goals/public.py:734-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L734-L736) |
| Read list | `list_goals` | `session.scalars` | [modules/goals/public.py:770-770](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L770-L770) |
| Delete | `delete_goal` | `session.delete` | [modules/goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829) |
| Deadline read | `list_deadlines_within` | Bounded query | [modules/goals/public.py:1240-1251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1240-L1251) |

Sources: [modules/goals/public.py:564-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L564-L581), [modules/goals/public.py:716-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L716-L722), [modules/goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537), [modules/goals/public.py:734-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L734-L736), [modules/goals/public.py:770-770](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L770-L770), [modules/goals/public.py:436-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L436-L447), [modules/goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829), [modules/goals/public.py:1240-1251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1240-L1251)

The agent tool wrappers do not touch the session directly. They call the public functions `list_goals`, `get_goal`, `create_goal`, `update_goal`, and `delete_goal`.

Sources: [modules/goals/tools.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L63-L63), [modules/goals/tools.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L76-L76), [modules/goals/tools.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L115-L115), [modules/goals/tools.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L127-L127), [modules/goals/tools.py:146-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L146-L146)

`ensure_demo_goals` adds missing demo goals for the owner workspace. It checks each goal by `id` and `workspace_id`, and it leaves existing rows untouched, including their revisions. New goals start with `revision=1`, and their milestone and task IDs are derived from the workspace scope. The function calls `flush` but never `commit`, so the linked tasks and the coordinator receipt stay in one transaction. A durable receipt stops it from running again after hard deletion.

Sources: [modules/goals/seed.py:104-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L104-L158), [modules/goals/seed.py:122-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L122-L127), [modules/goals/seed.py:131-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L131-L155)

Paginated export snapshots are built in `public.py`. Each snapshot carries content digests, and `validate_export_fences` re-validates them before publication. The export models in `schemas.py` hold the revision fences, bounded goal pages, and validation results.

Sources: [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262), [modules/goals/schemas.py:130-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L130-L138)

The DTO validators in `schemas.py` change no state. They cap a goal at 100 combined milestone and entity references, and a plan proposal at 100 combined milestone and task references plus 100 unique entities.

Sources: [modules/goals/schemas.py:52-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L52-L59), [modules/goals/schemas.py:200-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L200-L208)

## Error Handling

`GoalCreate` rejects a title outside 1 to 500 characters, a progress value outside 0.0 to 100.0, and more than 100 milestones. Sources: [modules/goals/schemas.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L33-L33), [modules/goals/schemas.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L37-L37), [modules/goals/schemas.py:40-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L40-L40)

`GoalCreate` also rejects duplicate milestone IDs and a combined count of milestones and entity references above 100. `create_goal` rejects milestones that link tasks before the goal exists, and it applies the same 100-reference limit. Sources: [modules/goals/schemas.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L48-L49), [modules/goals/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L55-L56), [modules/goals/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L57-L58), [modules/goals/public.py:548-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L548-L549), [modules/goals/public.py:550-551](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L550-L551)

`GoalUpdate.patch_has_mutation` raises on a revision-only patch, on a `None` value for `title`, `status`, or `manual_progress`, on duplicate `entity_ids`, and on a combined milestone and entity count above 100. Sources: [modules/goals/schemas.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L82-L83), [modules/goals/schemas.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L84-L85), [modules/goals/schemas.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L86-L87), [modules/goals/schemas.py:88-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L88-L89), [modules/goals/schemas.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L90-L91), [modules/goals/schemas.py:92-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L92-L97)

Revision checks protect against stale writes and counter overflow. Goal updates throw when `payload.expected_revision` differs from `goal.revision`, and when `goal.revision` has reached `MAX_REVISION`. Goal deletion applies the same two checks. Plan acceptance throws when `expected_revision` is stale, and the update and accept paths both check `MAX_REVISION`. Sources: [modules/goals/public.py:656-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L656-L661), [modules/goals/public.py:662-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L662-L667), [modules/goals/public.py:809-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L814), [modules/goals/public.py:815-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L815-L820), [modules/goals/public.py:1020-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1020-L1025), [modules/goals/public.py:1026-1031](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1026-L1031)

Plan bounds are enforced by `_check_plan_bounds`. It rejects a manifest with 1000 or more entries, more than 100 total references, a `task_index` at or beyond the number of proposed tasks, and duplicate proposal milestone IDs. `PlanProposal` also requires each task's `due_at` to be timezone-aware, and it rejects a task that sets both `due_at` and `due_date`. Sources: [modules/goals/public.py:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L905-L906), [modules/goals/public.py:919-920](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L919-L920), [modules/goals/public.py:921-925](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L921-L925), [modules/goals/public.py:930-938](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L930-L938), [modules/goals/schemas.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L163-L163), [modules/goals/schemas.py:190-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L190-L193), [modules/goals/schemas.py:194-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L194-L195)

Replaying an accepted plan throws when the stored `content_hash` differs from the current fingerprint. This makes acceptance idempotent only for an identical payload. Sources: [modules/goals/public.py:867-872](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L867-L872)

Missing, foreign, or inactive goals are rejected. `require_active_goal_link` raises `ValueError` when a task link targets a goal that is absent, not owned by the account, or not `active`. Other guards reject a missing row, a missing goal, a non-active goal, a link set that does not match the requested IDs, or more than two goal IDs or duplicate goal IDs in a link request. Sources: [modules/goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401), [modules/goals/public.py:405-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L405-L421), [modules/goals/public.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L420-L421), [modules/goals/public.py:432-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L432-L433), [modules/goals/public.py:449-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L449-L450), [modules/goals/public.py:737-738](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L737-L738), [modules/goals/public.py:1016-1019](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1016-L1019)

Reconciliation and entity writes have count limits. Reconciliation throws when more than two goals are locked, and an entity lock set above 100 IDs throws. Goal references in reads are capped at 100 as well. Sources: [modules/goals/public.py:497-498](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L497-L498), [modules/goals/public.py:690-691](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L690-L691), [modules/goals/public.py:1073-1074](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1073-L1074)

Export paging validates its inputs. `export_page` throws when the owner does not match the actor, when the record kind is wrong, or when `limit` is outside 1 to 100. `validate_export_fences` throws on a wrong owner, a wrong kind, or more than 100 fences. A changed snapshot count does not throw. It returns an error. The tasks module applies the same checks. Sources: [modules/goals/public.py:173-174](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L173-L174), [modules/goals/public.py:239-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L239-L240), [modules/goals/public.py:247-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L247-L250), [modules/tasks/public.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L154-L155), [modules/tasks/public.py:240-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L240-L243), [modules/goals/schemas.py:249-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L249-L249), [modules/goals/schemas.py:250-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L250-L250), [modules/goals/schemas.py:261-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L261-L261), [modules/goals/schemas.py:262-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L262-L262), [modules/goals/schemas.py:263-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L263-L263)

Seeding is restricted to an explicit owner scope. `_admit_seed` raises `TypeError` if the scope is not a `WorkspaceContext` or `InternalJobScope`, and it raises `ForbiddenError` if a workspace scope's role is not `owner`. It also raises `TypeError` if `multi_workspace_enabled` is not a boolean. Sources: [modules/goals/seed.py:18-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L18-L32), [modules/goals/seed.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L22-L23), [modules/goals/seed.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L24-L25), [modules/goals/seed.py:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L26-L27)
