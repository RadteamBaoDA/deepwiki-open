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

The module handles persistence, validation, service operations, REST routes, agent tools, export snapshots, demo seeding, and module registration metadata. It lets owners list, create, edit, and delete strategic goals, and it accepts AI-generated plan proposals for those goals.

The module sits in the backend layer of the repository, under `modules/goals`, and follows the modular architecture used across feature modules. Its code is organized into REST routes, service operations, ORM persistence, and Pydantic DTOs. Its registration metadata is declared in `modules/goals/descriptor.py`, which the core registry reads. The sibling [Tasks Backend Module](component--modules-tasks) covers the task side of the same owner-scoped model, and [Architecture](architecture) describes the overall layering.

Sources: [modules/goals/descriptor.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py)

## Responsibilities

- Persists owner goals and validates goal payloads, including unique milestone IDs and bounded reference counts.
- Runs goal service operations (`list_goals`, `get_goal`, `create_goal`, `update_goal`, `delete_goal`) within the owner's workspace scope, with revision-fenced updates and deletes.
- Accepts AI-generated plan proposals once through `accept_plan`, binding each proposal to a content hash and replaying the stored manifest on repeat calls.
- Keeps goal progress in step with linked tasks through `reconcile_task_milestone`.
- Exposes protected REST routes under `/api/v1/goals` for listing, creating, reading, updating, deleting, and accepting plans.
- Registers goal agent tools through `register_goal_tools`: read tools for listing and fetching goals, and approval-gated write tools for creating, updating, and deleting goals.
- Produces bounded, digest-checked export pages (`export_page`) and revalidates them before publication (`validate_export_fences`).
- Seeds demo goals (`ensure_demo_goals`) and declares which tables the account-erasure coordinator owns for goals.

Sources: [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262); [modules/goals/public.py:161-223](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L161-L223); [modules/goals/public.py:226-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L226-L279); [modules/goals/public.py:486-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L486-L537); [modules/goals/public.py:1036-1123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1036-L1123); [modules/goals/schemas.py:43-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L43-L50); [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185); [modules/goals/tools.py:1-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L1-L253); [modules/goals/seed.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L35-L35); [modules/goals/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L1-L14)

## Key Files and Symbols

`modules/goals/descriptor.py` declares the goals module's descriptor metadata for core registration. It covers the module id, version, dependencies, routes, events, tools, and erasure settings. The file also creates a module-level descriptor instance that the registry reads.

Sources: [modules/goals/descriptor.py:1-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L1-L42)

`modules/goals/__init__.py` is the package marker for the goals module. It contains no symbols of its own.

Sources: [modules/goals/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/__init__.py#L1-L1)

`lock_owned_goal_links` in `modules/goals/public.py` is the locking entry point that task mutations call before they touch goal links. It accepts at most two distinct goal IDs and rejects duplicates with a `ValueError`. It then locks the matching goal rows for the caller's workspace, ordered by ID and using `with_for_update()`, so that goal locks are always taken before task locks. If any requested goal is missing or belongs to another workspace, it raises a `ValueError`.

Sources: [modules/goals/public.py:424-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L424-L450)

`GoalRead` in `modules/goals/schemas.py` is the Pydantic read projection for goals. Its `references_fit_goal_bound` validator runs after model construction. It counts milestones, distinct linked task IDs, and entity IDs, and rejects any goal whose combined total exceeds 100 references with a `ValueError`.

Sources: [modules/goals/schemas.py:130-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L130-L138)

## Interfaces and Dependencies

The component exposes the following HTTP endpoints:

| Handler | Method | Path |
|---|---|---|
| `list_goals` | GET | `/api/v1/goals` |
| `create_goal` | POST | `/api/v1/goals` |
| `get_goal` | GET | `/api/v1/goals/{goal_id}` |
| `update_goal` | PATCH | `/api/v1/goals/{goal_id}` |
| `delete_goal` | DELETE | `/api/v1/goals/{goal_id}` |
| `accept_plan` | POST | `/api/v1/goals/{goal_id}/accept-plan` |

Sources: [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63)[modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87)[modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107)[modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123)[modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145)[modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167)

The `_admit` wrapper depends on `core.workspaces.admission.admit_scope`. It passes `ALL_SCOPE_TYPES`, the scope label `goal workspace`, and `admin_read_only_on_lock=True`.

```mermaid
graph TD
    Client[External client] --> Routes[modules/goals/routes.py goal handlers]
    Routes --> Admit[modules/goals/public.py _admit]
    Admit --> AdmitScope[core.workspaces.admission.admit_scope]
```

Sources: [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63)[modules/goals/public.py:88-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L88-L111)

## Data and State

The module persists goals through the private SQLAlchemy model `Goal`, which maps to the `goals` table. Its columns hold ownership and scope (`workspace_id`, `owner_id`), identity (`id`, defaulting to `uuid7`), descriptive fields (`title`, `description`, `desired_outcome`, `deadline`), progress and status (`progress`, `manual_progress`, `status`), JSON-backed lists (`milestones`, `entity_ids`, `accepted_proposals`), a `revision` counter that starts at 1, and `created_at` and `updated_at` timestamps. The model declares no relations to other tables.
Sources: [modules/goals/models.py:1-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L1-L112)

Writes go through the `GoalService` facade and the owner-scoped functions in `public.py`, which run over an async SQLAlchemy session. `create_goal` adds a new `Goal` with `session.add`. `update_goal` applies changes through `commit_with_replay`, and `delete_goal` removes the row with `session.delete`. `accept_plan` replaces `goal.milestones` with the accepted milestone values, and `reconcile_task_milestone` updates `goal.milestones` and `goal.progress` when a linked task changes.
Sources: [modules/goals/public.py:564-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L564-L581) [modules/goals/public.py:716-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L716-L722) [modules/goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829) [modules/goals/public.py:1089-1089](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1089-L1089) [modules/goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537) [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262)

Reads are also owner-scoped. `get_goal` uses `session.scalar`, `list_goals` uses `session.scalars`, and `lock_owned_goal_links` loads linked goals with `session.scalars`. `list_deadlines_within` returns a bounded set of goals with near deadlines. The agent tools in `tools.py` do not touch the session directly. `_list`, `_get`, `_create`, `_update`, and `_delete` delegate to `public.list_goals`, `public.get_goal`, `public.create_goal`, `public.update_goal`, and `public.delete_goal`.
Sources: [modules/goals/public.py:770-770](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L770-L770) [modules/goals/public.py:734-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L734-L736) [modules/goals/public.py:436-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L436-L447) [modules/goals/public.py:1240-1251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1240-L1251) [modules/goals/tools.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L63-L63) [modules/goals/tools.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L76-L76) [modules/goals/tools.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L115-L115) [modules/goals/tools.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L127-L127) [modules/goals/tools.py:146-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L146-L146)

The diagram below summarizes how a write reaches the `goals` table.

```mermaid
graph TD
    A["Agent tools and REST routes"] --> B["GoalService facade"]
    B --> C["public.py goal functions"]
    C --> D["AsyncSession"]
    D --> E["goals table via Goal model"]
```
Sources: [modules/goals/tools.py:63-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L63-L146) [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262) [modules/goals/models.py:30-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L30-L112)

Demo seeding is an idempotent write path. `ensure_demo_goals` looks up each seeded goal by its workspace-scoped ID and leaves existing rows untouched, including their revisions. For each missing goal, it adds a `Goal` with `revision` set to 1 and milestone IDs rebased into the owner workspace. The function flushes the session but never commits, so the linked tasks and the coordinator receipt stay in one transaction.
Sources: [modules/goals/seed.py:104-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L104-L158) [modules/goals/seed.py:122-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L122-L127) [modules/goals/seed.py:131-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L131-L155)

Export snapshots are read-only. The module pages through owned goals and attaches content digests and revision fences. It re-validates those digests before publishing a page, using `export_page` and `validate_export_fences`. The Pydantic export models carry the fences, the bounded pages, and the validation results.
Sources: [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262) [modules/goals/schemas.py:130-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L130-L138)

Input shape is checked before any write reaches the session. The DTOs in `schemas.py` are pure validation with no I/O. `GoalCreate.references_fit_goal_bound` caps milestones plus entity references at 100, and `PlanProposal.references_fit_proposal_bound` applies the same limit to proposal milestones and tasks, and to their distinct entity union.

## Error Handling

Input validation happens in two layers. Pydantic DTO fields in `GoalCreate`, `GoalUpdate`, `GoalExportFence`, and `GoalExportPage` declare declarative bounds, such as title length, progress range, milestone count, export page size, and digest format. Model validators and service functions then add cross-field and state checks that raise `ValueError`, `TypeError`, or `ForbiddenError`.

The declarative field bounds are summarized below.

| Target | Constraint | Limit |
|---|---|---|
| `GoalCreate.title` | min_length / max_length | 1 / 500 |
| `GoalCreate.progress` | range | 0.0 to 100.0 |
| `GoalCreate.milestones` | max_length | 100 |
| `GoalExportFence.revision` | min / max | 1 / 9007199254740991 |
| `GoalExportFence.content_digest` | pattern | `^[0-9a-f]{64}$` |
| `GoalExportPage.owner_id` | min | 1 |
| `GoalExportPage.items` / `fences` | max_length | 100 each |
| `GoalExportPage.payload_bytes` | max | 16777216 |

Sources: [modules/goals/schemas.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L33-L33) [modules/goals/schemas.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L37-L37) [modules/goals/schemas.py:40-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L40-L40) [modules/goals/schemas.py:249-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L249-L250) [modules/goals/schemas.py:258-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L258-L258) [modules/goals/schemas.py:262-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L262-L264)

**Schema model validators.** `GoalCreate` rejects duplicate milestone IDs and more than 100 combined milestone and entity references, and it rejects duplicate `entity_ids`. `GoalUpdate.patch_has_mutation` rejects a patch that only sets `expected_revision`, rejects clearing `title`, `status`, or `manual_progress`, and rejects duplicate `entity_ids` or more than 100 combined references. `GoalUpdate.unique_milestones` rejects duplicate milestone IDs. `GoalRead.references_fit_goal_bound` enforces the same 100-reference bound on read models.

Sources: [modules/goals/schemas.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L48-L49) [modules/goals/schemas.py:55-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L55-L58) [modules/goals/schemas.py:82-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L82-L97) [modules/goals/schemas.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L105-L106) [modules/goals/schemas.py:134-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L134-L136)

**Plan proposal validators.** `PlanProposal` rejects duplicate proposal milestone IDs and naive datetimes on `task.due_at`, where a timezone-aware value is required. It also rejects a task that sets both `due_at` and `due_date`, rejects duplicate or more than 100 task `entity_ids`, and rejects proposals with more than 100 combined milestones and tasks or more than 100 entity references in total.

Sources: [modules/goals/schemas.py:181-182](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L181-L182) [modules/goals/schemas.py:190-197](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L190-L197) [modules/goals/schemas.py:203-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L203-L207)

**Service guards on goal writes.** `create_goal` rejects task links on a goal that does not exist yet, and it rejects more than 100 combined references. `update_goal` checks the optimistic-concurrency token: it rejects a stale `expected_revision`, rejects a revision that has reached `MAX_REVISION`, and rejects clearing `title` or `status`. It also enforces the 100-reference bound on the merged state. `delete_goal` applies the same revision checks before deleting.

Sources: [modules/goals/public.py:548-551](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L548-L551) [modules/goals/public.py:656-691](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L656-L691) [modules/goals/public.py:809-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L820)

**Lookup and link guards.** `get_goal` raises when the goal is missing. `_lock_goal` raises when the locked row is missing. `require_active_goal_link` rejects task links to goals that are missing, owned by another workspace, or not `active`. `lock_owned_goal_links` allows at most two goal IDs, rejects duplicates, and rejects any mismatch between the requested IDs and the rows found. `reconcile_task_milestone` rejects more than two locked goals and rejects goals at `MAX_REVISION`.

Sources: [modules/goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401) [modules/goals/public.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L420-L421) [modules/goals/public.py:432-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L432-L433) [modules/goals/public.py:449-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L449-L450) [modules/goals/public.py:497-498](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L497-L498) [modules/goals/public.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L529-L534) [modules/goals/public.py:737-738](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L737-L738)

**Plan acceptance guards.** `accept_plan` rejects more than 100 entity lock IDs. `_require_plan_acceptable` rejects goals that are not `active`, stale proposal revisions, goals whose revision is exhausted, and manifests with 1000 or more entries. `_replay_accepted_plan` rejects a replay whose content hash does not match the previously accepted plan. `_check_plan_bounds` rejects manifests of 1000 or more entries, more than 100 total references, task indexes that point past the end of `proposal.tasks`, and duplicate milestone IDs.

Sources: [modules/goals/public.py:867-872](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L867-L872) [modules/goals/public.py:905-938](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L905-L938) [modules/goals/public.py:1016-1033](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1016-L1033) [modules/goals/public.py:1073-1074](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1073-L1074)

**Export guards.** `export_page` rejects a request whose owner does not match the actor, whose `record_kind` is not `goals`, or whose `limit` is outside 1 to 100. The same check in `modules/tasks/public.py` applies to `tasks`. `validate_export_fences` rejects an owner or `record_kind` mismatch, and rejects more than 100 fences, by raising. When the observed count differs from `expected_snapshot_count`, it does not raise. It returns early through its `return` exit, so the caller receives the mismatch as a normal result and it is not treated as an exception.

Sources: [modules/goals/public.py:173-174](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L173-L174) [modules/tasks/public.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L154-L155) [modules/goals/public.py:239-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L239-L240) [modules/goals/public.py:247-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L247-L250) [modules/tasks/public.py:240-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L240-L243)

**Seed guards.** `_admit_seed` runs before any demo rows are read or created. It raises `TypeError` when the scope is not a `WorkspaceContext` or `InternalJobScope`, and it raises `ForbiddenError` when a workspace-context scope has a role other than `owner`. It also raises `TypeError` when the multi-workspace feature flag is not a boolean.

Sources: [modules/goals/seed.py:18-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L18-L32)
