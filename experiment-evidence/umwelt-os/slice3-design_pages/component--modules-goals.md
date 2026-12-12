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

The goals module (`modules/goals`) provides owner-scoped goal management for the web application. It stores strategic goals, serves them through REST routes under `/api/v1/goals`, and accepts AI-proposed goal plans atomically through `accept_plan`. It also keeps goal progress in sync with linked task completion through `reconcile_task_milestone` and `_reconcile_goal`, registers the goal agent tools, builds paginated export snapshots, and declares its account-erasure table ownership through `AccountErasureOwner`.

Sources: [modules/goals/descriptor.py:1-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L1-L42)

Within the repository, the module sits under `modules/` as one of several modular units, alongside the tasks module. Its descriptor, `modules/goals/descriptor.py`, declares its metadata (id, version, dependencies, routes, events, tools, and erasure settings) and creates a module-level instance that the core registration layer uses. The module is therefore wired into the application through that descriptor rather than through direct imports.

Sources: [modules/goals/descriptor.py:1-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L1-L42)

## Responsibilities

- Stores owner-scoped goals and serves them through `get_goal`, `list_goals`, `update_goal`, and `delete_goal`, with revision checks on writes.
- Accepts AI-proposed plans through `accept_plan`, which is atomic and idempotent, and replays the stored manifest for repeated accepts.
- Exposes protected REST routes under `/api/v1/goals`, with domain exceptions mapped to HTTP statuses by `_call`.
- Registers the goal agent tools (`goals.list`, `goals.get`, and the approval-gated `goals.create`, `goals.update`, `goals.delete`) via `register_goal_tools`.
- Builds paginated export snapshots with per-record digests through `export_page`, and rechecks them before publication through `validate_export_fences`.
- Keeps goal progress in sync with linked task completion through `reconcile_task_milestone` and `_reconcile_goal`.
- Declares its account-erasure table ownership through `AccountErasureOwner`.

Sources: [modules/goals/public.py:161-223](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L161-L223), [modules/goals/public.py:226-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L226-L279), [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726), [modules/goals/public.py:729-748](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L729-L748), [modules/goals/public.py:751-791](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L751-L791), [modules/goals/public.py:794-836](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L794-L836), [modules/goals/public.py:1036-1123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1036-L1123), [modules/goals/public.py:486-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L486-L537), [modules/goals/public.py:473-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L473-L483), [modules/goals/routes.py:38-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L38-L59), [modules/goals/routes.py:63-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L63-L83), [modules/goals/tools.py:60-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L60-L69), [modules/goals/tools.py:156-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L156-L253), [modules/goals/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L1-L14)

## Key Files and Symbols

The descriptor module, `modules/goals/descriptor.py`, declares the goals module's metadata for core registration: its id, version, dependencies, routes, events, tools, and erasure settings. It also creates a module-level descriptor instance that the registration layer uses.
Sources: [modules/goals/descriptor.py:1-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L1-L42)

The package entry point, `modules/goals/__init__.py`, is a single line in the provided text. It defines no exported symbols that can be identified from the context.
Sources: [modules/goals/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/__init__.py#L1-L1)

The function `lock_owned_goal_links` in `modules/goals/public.py` is the main concurrency guard for goal links. It locks at most two existing owner goals in stable ID order, before any task locks are taken. It raises `ValueError` if more than two goal IDs are given or if any ID is duplicated. It selects `Goal` rows filtered by the requested IDs and `scope.workspace_id`, orders them by `id`, and applies `with_for_update()`. If any requested goal is missing or belongs to another workspace, it raises `ValueError`. The `multi_workspace_enabled` parameter is accepted, but the excerpt does not use it.
Sources: [modules/goals/public.py:424-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L424-L450)

The validator `GoalRead.references_fit_goal_bound` in `modules/goals/schemas.py` is an after-mode `model_validator` on the `GoalRead` schema. It enforces the persisted aggregate bound on public goal read projections. It counts milestones, distinct linked task IDs, and `entity_ids` together, and rejects any goal with more than 100 such references.
Sources: [modules/goals/schemas.py:130-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L130-L138)

## Interfaces and Dependencies

The goals module exposes six REST endpoints under `/api/v1/goals`. Each one is handled by a function in `modules/goals/routes.py`.

| Method | Path | Handler |
|---|---|---|
| GET | /api/v1/goals | `list_goals` |
| POST | /api/v1/goals | `create_goal` |
| GET | /api/v1/goals/{goal_id} | `get_goal` |
| PATCH | /api/v1/goals/{goal_id} | `update_goal` |
| DELETE | /api/v1/goals/{goal_id} | `delete_goal` |
| POST | /api/v1/goals/{goal_id}/accept-plan | `accept_plan` |

Sources: [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63) [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87) [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107) [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123) [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145) [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167)

Authorization for these operations goes through the private `_admit` helper in `modules/goals/public.py`. `_admit` requires owner scope and captures or locks the authorization state before goal and task locks are taken. It is a thin wrapper over `core.workspaces.admission.admit_scope`, which it calls with the goal workspace label. Admin viewers are read-only when a lock is requested. `_admit` does not commit, so the calling code owns the transaction and the lock ordering.

Sources: [modules/goals/public.py:88-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L88-L111)

```mermaid
graph TD
    R[REST handlers in routes.py] --> A[_admit in public.py]
    A --> B[core.workspaces.admission.admit_scope]
```

Sources: [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63) [modules/goals/public.py:88-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L88-L111)

## Data and State

The `Goal` class in `modules/goals/models.py` is the private SQLAlchemy persistence model for the `goals` table. Each row has a `uuid7` primary key `id` and is scoped by `workspace_id` and `owner_id`. Tracking fields include `title`, `description`, `desired_outcome`, `deadline`, `progress` (default `0.0`), `manual_progress` (default `false`), and `status` (default `active`). Structured data lives in list columns `milestones`, `entity_ids`, and `accepted_proposals`, each defaulting to an empty list. A `revision` integer (default `1`) and the `created_at` and `updated_at` timestamps (default `func.now()`) complete the row. The model declares no relations.

Sources: [modules/goals/models.py:30-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L30-L112)

Writes to goal rows go through the `GoalService` facade in `modules/goals/public.py`, which runs on an async SQLAlchemy session. `create_goal` adds a new `Goal` with `session.add`. `update_goal` persists changes through `commit_with_replay`. `delete_goal` removes the row with `session.delete`. Milestone-to-task reconciliation changes state by assigning `goal.milestones` and `goal.progress` directly on the loaded entity. Reads use `session.scalar` for a single goal, `session.scalars` for lists, and a bounded query, `list_deadlines_within`, for goals with near deadlines.

| Operation | Entity | Mechanism | Source |
|---|---|---|---|
| create | Goal | `session.add` in `create_goal` | [modules/goals/public.py:564-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L564-L581) |
| update | Goal | `commit_with_replay` in `update_goal` | [modules/goals/public.py:716-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L716-L722) |
| reconcile | Goal | `goal.milestones` and `goal.progress` assignment | [modules/goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537) |
| delete | Goal | `session.delete` in `delete_goal` | [modules/goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829) |
| read one | Goal | `session.scalar` in `get_goal` | [modules/goals/public.py:734-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L734-L736) |
| read list | Goal | `session.scalars` in `list_goals` | [modules/goals/public.py:770-770](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L770-L770) |
| read lock | Goal | `session.scalars` for locked goals | [modules/goals/public.py:436-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L436-L447) |
| read deadlines | Goal | `list_deadlines_within` | [modules/goals/public.py:1240-1251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1240-L1251) |

Sources: [modules/goals/public.py:436-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L436-L447); [modules/goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537); [modules/goals/public.py:564-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L564-L581); [modules/goals/public.py:716-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L716-L722); [modules/goals/public.py:734-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L734-L736); [modules/goals/public.py:770-770](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L770-L770); [modules/goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829); [modules/goals/public.py:1240-1251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1240-L1251)

The agent tools in `modules/goals/tools.py` do not touch the session. They call the public operations `public.create_goal`, `public.get_goal`, `public.list_goals`, `public.update_goal`, and `public.delete_goal`, so every state change follows the same path as the web routes.

Sources: [modules/goals/tools.py:63-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L63-L146)

The demo seed in `modules/goals/seed.py` adds goals only when they are missing. `ensure_demo_goals` checks for an existing row scoped to the owner workspace, then calls `session.add` to insert each new goal with its milestones. Existing rows are left untouched, including their revisions. The function calls `session.flush` but never `session.commit`, so the linked tasks and the completion receipt stay in one transaction.

Sources: [modules/goals/seed.py:104-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L104-L158); [modules/goals/seed.py:122-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L122-L155)

The `revision` field acts as a concurrency fence. Export snapshots are built page by page with content digests, and `validate_export_fences` re-checks those digests before a snapshot is published. The Pydantic models in `modules/goals/schemas.py` only hold this data. They validate it without doing any I/O, and they cap each goal at 100 combined milestone and entity references.

Sources: [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262); [modules/goals/schemas.py:52-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L52-L59); [modules/goals/schemas.py:130-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L130-L138)

## Error Handling

Input validation for goals runs in Pydantic schemas before any service call. `GoalCreate` requires `title` to be between 1 and 500 characters, keeps `progress` in the range 0.0 to 100.0, and caps `milestones` at 100 items.
Sources: [modules/goals/schemas.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L33-L33) [modules/goals/schemas.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L37-L37) [modules/goals/schemas.py:40-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L40-L40)

`GoalUpdate.patch_has_mutation` is a model validator that rejects patches with no mutation fields, so a revision-only patch fails. It also rejects explicit nulls for `title`, `status`, and `manual_progress`, and it rejects duplicate `entity_ids` and more than 100 combined milestone and entity references.
Sources: [modules/goals/schemas.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L82-L83) [modules/goals/schemas.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L84-L85) [modules/goals/schemas.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L86-L87) [modules/goals/schemas.py:88-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L88-L89) [modules/goals/schemas.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L90-L91) [modules/goals/schemas.py:92-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L92-L97)

The table below lists the schema-level rules that raise on bad input, with their outcomes.

| Rule | Condition | Outcome | Source |
|---|---|---|---|
| `GoalCreate.unique_milestones` | duplicate milestone IDs | throw | [modules/goals/schemas.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L48-L49) |
| `GoalCreate` reference cap | milestones plus entity IDs over 100 | throw | [modules/goals/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L55-L56) |
| `GoalUpdate` title clear | `title` set to null | throw | [modules/goals/schemas.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L84-L85) |
| `PlanProposal` due time | `task.due_at` is naive (no tzinfo or utcoffset) | throw | [modules/goals/schemas.py:190-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L190-L193) |
| `PlanProposal` due fields | both `due_at` and `due_date` set | throw | [modules/goals/schemas.py:194-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L194-L195) |
| `PlanProposal` task index | `task_index` outside 0..99 | reject | [modules/goals/schemas.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L163-L163) |

Sources: [modules/goals/schemas.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L48-L49) [modules/goals/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L55-L56) [modules/goals/schemas.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L84-L85) [modules/goals/schemas.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L163-L163) [modules/goals/schemas.py:190-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L190-L195)

Service-level guards in `modules/goals/public.py` enforce ownership, optimistic concurrency, and limits. `require_active_goal_link` raises `ValueError` when a task links to a goal that is missing, foreign, or not active. `create_goal` rejects task links on a goal that does not exist yet, and it rejects more than 100 milestone and entity references.
Sources: [modules/goals/public.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L420-L421) [modules/goals/public.py:548-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L548-L549) [modules/goals/public.py:550-551](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L550-L551) [modules/goals/public.py:737-738](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L737-L738) [modules/goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401)

Updates and deletes use revision checks. `stale_revision` does the same for proposal acceptance. `goal_inactive` rejects operations on goals whose status is not `active`.
Sources: [modules/goals/public.py:656-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L656-L661) [modules/goals/public.py:662-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L662-L667) [modules/goals/public.py:809-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L814) [modules/goals/public.py:815-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L815-L820) [modules/goals/public.py:1020-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1020-L1025) [modules/goals/public.py:1026-1031](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1026-L1031) [modules/goals/public.py:1016-1019](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1016-L1019)

Goal-linking and reference limits also apply.
Sources: [modules/goals/public.py:432-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L432-L433) [modules/goals/public.py:449-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L449-L450) [modules/goals/public.py:497-498](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L497-L498) [modules/goals/public.py:690-691](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L690-L691) [modules/goals/public.py:1073-1074](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1073-L1074)

Plan proposals have bounds checks in `_check_plan_bounds`. It rejects a manifest with 1000 or more entries, more than 100 total references, a `task_index` that points past the end of `proposal.tasks`, and duplicate proposal milestone IDs. `_replay_accepted_plan` throws when a stored `content_hash` differs from the current fingerprint, which blocks replaying an accepted plan that has changed.
Sources: [modules/goals/public.py:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L905-L906) [modules/goals/public.py:919-920](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L919-L920) [modules/goals/public.py:921-925](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L921-L925) [modules/goals/public.py:930-938](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L930-L938) [modules/goals/public.py:867-872](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L867-L872) [modules/goals/public.py:1032-1033](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1032-L1033)

Export pagination is guarded in two places. `validate_export_fences` throws when the owner does not match the actor, when the record kind is not `goals`, or when there are more than 100 fences. `export_page` throws when the page limit is outside 1..100. The count check in `validate_export_fences` returns an error rather than raising when the observed snapshot count differs from the expected count. The Tasks module applies the same checks in `modules/tasks/public.py`. Schema limits on `GoalExportPage` cap `items` and `fences` at 100 each and `payload_bytes` at 16777216. `GoalExportFence.content_digest` must match `^[0-9a-f]{64}$`.
Sources: [modules/goals/public.py:239-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L239-L240) [modules/goals/public.py:247-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L247-L250) [modules/goals/public.py:173-174](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L173-L174) [modules/tasks/public.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L154-L155) [modules/tasks/public.py:240-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L240-L243) [modules/goals/schemas.py:250-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L250-L250) [modules/goals/schemas.py:262-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L262-L264)

Demo seeding is restricted by `_admit_seed`. It raises `TypeError` unless the scope is a `WorkspaceContext` or `InternalJobScope`, and it raises `ForbiddenError` unless a `WorkspaceContext` has the `owner` role. It also raises `TypeError` if `multi_workspace_enabled` is not a bool.
Sources: [modules/goals/seed.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L22-L23) [modules/goals/seed.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L24-L25) [modules/goals/seed.py:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L26-L27)
