# Goals Backend Module (modules/goals)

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

The goals backend module (`modules/goals`) owns owner-scoped goal management. It covers goal CRUD, reconciliation of milestone-linked task completion into goal progress, idempotent plan acceptance, owner export snapshots, and the REST, agent-tool, and registration surfaces that expose these behaviors.

Sources: [modules/goals/descriptor.py:1-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L1-L42)

In the repository, the module is one of the backend feature modules. It sits beside the tasks module (`modules/tasks`) and depends on the core auth and account-lifecycle code. Its `descriptor.py` declares the module id, version, dependencies, routes, events, tools, and erasure settings used for core registration, and it creates a module-level descriptor instance.

Sources: [modules/goals/descriptor.py:1-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L1-L42)

## Responsibilities

- Manages owner-scoped goal CRUD through `get_goal`, `list_goals`, `update_goal`, and `delete_goal`. Updates and deletes are fenced by revision, and `GoalConflict` is raised on a stale revision.
- Reconciles milestone-linked task completion into goal progress with `reconcile_task_milestone`, touching at most two already-locked goals.
- Accepts plan proposals atomically with `accept_plan`. A repeated `proposal_id` with the same content replays the stored manifest, and different content is rejected.
- Produces owner export pages with `export_page` and rechecks their digests and snapshot count with `validate_export_fences` before publication.
- Exposes REST routes under `/api/v1/goals` and registers the agent tools `goals.list`, `goals.get`, `goals.create`, `goals.update`, and `goals.delete` through `register_goal_tools`. The write tools go through the approval-gated write lifecycle.
- Declares the goals table ownership for account erasure through `AccountErasureOwner`.

Sources: [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726) [modules/goals/public.py:729-748](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L729-L748) [modules/goals/public.py:751-791](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L751-L791) [modules/goals/public.py:794-836](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L794-L836) [modules/goals/public.py:486-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L486-L537) [modules/goals/public.py:1036-1123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1036-L1123) [modules/goals/public.py:851-892](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L851-L892) [modules/goals/public.py:161-223](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L161-L223) [modules/goals/public.py:226-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L226-L279) [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185) [modules/goals/tools.py:1-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L1-L253) [modules/goals/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L1-L14)

## Key Files and Symbols

`modules/goals/descriptor.py` declares the goals module's descriptor metadata: module id, version, dependencies, routes, events, tools, and erasure settings used for core registration. It also creates a module-level descriptor instance.
Sources: [modules/goals/descriptor.py:1-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L1-L42)

`modules/goals/__init__.py` is the package initializer for the goals module.
Sources: [modules/goals/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/__init__.py#L1-L1)

`lock_owned_goal_links` in `modules/goals/public.py` locks at most two existing owner goals in stable ID order before task locks are taken. It raises `ValueError` when more than two goal IDs or duplicate IDs are passed. It returns early for an empty list. It also raises `ValueError` ("Goal link is missing or foreign") when a requested goal is not found in the caller's workspace.
Sources: [modules/goals/public.py:424-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L424-L450)

`references_fit_goal_bound` is an after-mode `model_validator` on the `GoalRead` read projection in `modules/goals/schemas.py`. It counts milestones, distinct linked task IDs, and entity IDs, and it rejects a goal whose combined references exceed 100.
Sources: [modules/goals/schemas.py:130-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L130-L138)

## Interfaces and Dependencies

The goals module exposes six HTTP endpoints under `/api/v1/goals`. Each is registered in `modules/goals/routes.py` with a handler of the same name.

| Method | Path | Handler |
|---|---|---|
| POST | /api/v1/goals | `create_goal` |
| GET | /api/v1/goals | `list_goals` |
| GET | /api/v1/goals/{goal_id} | `get_goal` |
| PATCH | /api/v1/goals/{goal_id} | `update_goal` |
| DELETE | /api/v1/goals/{goal_id} | `delete_goal` |
| POST | /api/v1/goals/{goal_id}/accept-plan | `accept_plan` |

Sources: [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87) [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63) [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107) [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123) [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145) [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167)

The module depends on the shared workspace admission code for authorization. The private helper `_admit` in `modules/goals/public.py` is a thin wrapper over `core.workspaces.admission.admit_scope`. It requires owner scope for goal and task operations. It accepts the typed scopes in `ALL_SCOPE_TYPES`, labels them "goal workspace", and makes admin viewers read-only when a lock is taken. `_admit` does not commit. The caller owns the transaction and the lock ordering, and it receives an `AccessFence` that it can pass back as `expected`.

Sources: [modules/goals/public.py:88-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L88-L111)

## Data and State

The `Goal` model in `modules/goals/models.py` is the component's only persisted entity. It maps the `goals` table and declares no relations. Each row is scoped by `workspace_id` and `owner_id`. Its `id` defaults to a uuid7 value. Progress fields (`progress`, `manual_progress`), `status` (default `active`), and JSON-backed lists (`milestones`, `entity_ids`, `accepted_proposals`) hold the goal's tracking state. A `revision` counter starts at 1, and `created_at` and `updated_at` are set by the database.

Sources: [modules/goals/models.py:30-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L30-L112)

The table below lists the write paths in the goals module. Each entry names the operation, the entity, and the mechanism that changes the data.

| Operation | Entity | Change | Mechanism |
|---|---|---|---|
| `create_goal` | Goal | create | `session.add` |
| `update_goal` | Goal | update | `commit_with_replay` |
| `delete_goal` | Goal | delete | `session.delete` |
| `accept_plan` | Goal | update | assigns `goal.milestones = milestone_values` |
| `reconcile_task_milestone` | Goal | update | assigns `goal.milestones` and `goal.progress` |
| `ensure_demo_goals` | Goal | create | `session.add`, then `session.flush` |

Reads go through the `GoalService` facade over an async SQLAlchemy session. `get_goal` uses `session.scalar`, and `list_goals` uses `session.scalars`. `list_deadlines_within` runs a bounded query for goals with near deadlines. `lock_owned_goal_links` reads owned goal links with a row lock before changes are made.

Sources: [modules/goals/public.py:734-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L734-L736); [modules/goals/public.py:770-770](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L770-L770); [modules/goals/public.py:1240-1251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1240-L1251); [modules/goals/public.py:436-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L436-L447)

The agent tool functions in `modules/goals/tools.py` do not touch the session directly. `_create`, `_update`, `_delete`, `_get`, and `_list` delegate to the matching `public` functions (`create_goal`, `update_goal`, `delete_goal`, `get_goal`, and `list_goals`). All state changes from agent tools therefore follow the same persistence path as the REST surface.

Sources: [modules/goals/public.py:564-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L564-L581); [modules/goals/public.py:716-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L716-L722); [modules/goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829); [modules/goals/public.py:1089-1089](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1089-L1089); [modules/goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537); [modules/goals/seed.py:131-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L131-L155)

Sources: [modules/goals/tools.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L63-L63); [modules/goals/tools.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L76-L76); [modules/goals/tools.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L115-L115); [modules/goals/tools.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L127-L127); [modules/goals/tools.py:146-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L146-L146)

`ensure_demo_goals` in `modules/goals/seed.py` seeds fictional owner goals. For each seed it checks whether the goal already exists in the owner workspace. Existing rows are left untouched, including their revisions. Missing goals are inserted with stable, workspace-derived IDs for their milestones and linked tasks. The function calls `flush` and never `commit`, so the seeded goals stay in the same transaction as the linked tasks and the completion receipt.

Sources: [modules/goals/seed.py:104-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L104-L158)

Export snapshots are read in pages by `export_page` in `modules/goals/public.py`. Each page carries a content digest. `validate_export_fences` re-validates those digests before a snapshot is published, which guards against changes made during the export. The export payload models in `modules/goals/schemas.py` hold the revision fences, the bounded goal pages, and the validation results.

Sources: [modules/goals/public.py:161-223](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L161-L223); [modules/goals/public.py:226-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L226-L279); [modules/goals/schemas.py:130-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L130-L138)

Size limits on stored data are enforced in the Pydantic DTOs before any write. `GoalCreate.references_fit_goal_bound` caps milestones plus `entity_ids` at 100 and requires unique `entity_ids`. `PlanProposal.references_fit_proposal_bound` applies the same cap to proposal milestones and tasks, and limits the distinct entity union to 100. These validators are pure checks and perform no I/O.

Sources: [modules/goals/schemas.py:52-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L52-L59); [modules/goals/schemas.py:200-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L200-L208)

## Error Handling

The goal schemas reject malformed payloads before any service code runs. `GoalCreate.unique_milestones` raises when milestone IDs repeat (`modules/goals/schemas.py:48-49`). `GoalUpdate.patch_has_mutation` raises when the patch contains only `expected_revision` (`modules/goals/schemas.py:82-83`), when `title`, `status`, or `manual_progress` is explicitly set to null (`modules/goals/schemas.py:84-89`), or when `entity_ids` repeats or the combined milestone and entity count exceeds 100 (`modules/goals/schemas.py:90-97`).

Sources: [modules/goals/schemas.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L48-L49) [modules/goals/schemas.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L82-L83) [modules/goals/schemas.py:84-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L84-L89) [modules/goals/schemas.py:90-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L90-L97)

Plan and reference bounds are checked on proposal models. `PlanProposal` rejects duplicate milestone IDs (`modules/goals/schemas.py:181-182`), timezone-naive `task.due_at` values (`modules/goals/schemas.py:190-193`), tasks that set both `due_at` and `due_date` (`modules/goals/schemas.py:194-195`), and duplicate or oversized task entity lists (`modules/goals/schemas.py:196-197`). It also caps milestones plus tasks at 100 (`modules/goals/schemas.py:203-204`) and the combined entity union at 100 (`modules/goals/schemas.py:206-207`). `GoalRead.references_fit_goal_bound` applies the same 100-reference cap to stored goals (`modules/goals/schemas.py:134-136`).

Sources: [modules/goals/schemas.py:181-182](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L181-L182) [modules/goals/schemas.py:190-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L190-L193) [modules/goals/schemas.py:194-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L194-L195) [modules/goals/schemas.py:196-197](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L196-L197) [modules/goals/schemas.py:203-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L203-L204) [modules/goals/schemas.py:206-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L206-L207) [modules/goals/schemas.py:134-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L134-L136)

Field-level constraints are declared on the schema fields. `GoalCreate.title` requires a length between 1 and 500 (`modules/goals/schemas.py:33`). `GoalCreate.progress` must fall within 0.0 to 100.0 (`modules/goals/schemas.py:37`), and `GoalCreate.milestones` is limited to 100 items (`modules/goals/schemas.py:40`). Export fences require `GoalExportFence.revision` between 1 and 9007199254740991 and `GoalExportFence.content_digest` to match `^[0-9a-f]{64}$` (`modules/goals/schemas.py:249-250`). `GoalExportPage` limits `owner_id` to a minimum of 1, `items` and `fences` to 100 each, and `payload_bytes` to 16777216 (`modules/goals/schemas.py:258`, `modules/goals/schemas.py:262-264`).

Sources: [modules/goals/schemas.py:33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L33) [modules/goals/schemas.py:37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L37) [modules/goals/schemas.py:40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L40) [modules/goals/schemas.py:249-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L249-L250) [modules/goals/schemas.py:258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L258) [modules/goals/schemas.py:262-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L262-L264)

Service-level guards in `modules/goals/public.py` check state that the schema cannot see. `create_goal` rejects milestones that already link tasks, because a new goal cannot link tasks before it exists (`modules/goals/public.py:548-549`). It also rejects more than 100 combined milestone and entity references (`modules/goals/public.py:550-551`). `update_goal` raises when the stored reference total would exceed 100 (`modules/goals/public.py:690-691`), when `payload.expected_revision` differs from `goal.revision` (`modules/goals/public.py:656-661`), when the goal revision has reached `MAX_REVISION` (`modules/goals/public.py:662-667`), or when a title or status is cleared (`modules/goals/public.py:669-672`). `delete_goal` applies the same revision checks (`modules/goals/public.py:809-814` and `modules/goals/public.py:815-820`).

Sources: [modules/goals/public.py:548-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L548-L549) [modules/goals/public.py:550-551](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L550-L551) [modules/goals/public.py:656-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L656-L661) [modules/goals/public.py:662-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L662-L667) [modules/goals/public.py:669-672](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L669-L672) [modules/goals/public.py:690-691](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L690-L691) [modules/goals/public.py:809-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L814) [modules/goals/public.py:815-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L815-L820)

Plan acceptance has the most guards. `accept_plan` raises when more than 100 entity locks are requested (`modules/goals/public.py:1073-1074`). `_require_plan_acceptable` runs several checks in order. It rejects a goal whose `status` is not `"active"` (`modules/goals/public.py:1016-1019`), a stale `proposal.expected_revision` (`modules/goals/public.py:1020-1025`), a revision at `MAX_REVISION` (`modules/goals/public.py:1026-1031`), and a manifest of 1000 or more entries (`modules/goals/public.py:1032-1033`). `_check_plan_bounds` rejects manifests of 1000 or more entries (`modules/goals/public.py:905-906`), more than 100 total references (`modules/goals/public.py:919-920`), a `task_index` outside the proposal's tasks (`modules/goals/public.py:921-925`), and repeated proposal milestone IDs (`modules/goals/public.py:930-938`). `_replay_accepted_plan` raises when a previously accepted plan has a different `content_hash` from the new fingerprint (`modules/goals/public.py:867-872`).

Sources: [modules/goals/public.py:1073-1074](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1073-L1074) [modules/goals/public.py:1016-1019](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1016-L1019) [modules/goals/public.py:1020-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1020-L1025) [modules/goals/public.py:1026-1031](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1026-L1031) [modules/goals/public.py:1032-1033](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1032-L1033) [modules/goals/public.py:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L905-L906) [modules/goals/public.py:919-920](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L919-L920) [modules/goals/public.py:921-925](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L921-L925) [modules/goals/public.py:930-938](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L930-L938) [modules/goals/public.py:867-872](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L867-L872)

Task-to-goal linking and locking are guarded as well. `require_active_goal_link` raises when the goal is missing, belongs to another workspace, or is not active (`modules/goals/public.py:405-421`). `_lock_goal` raises when the locked row is missing (`modules/goals/public.py:400-401`). `lock_owned_goal_links` rejects more than two goal IDs or duplicate IDs (`modules/goals/public.py:432-433`), and raises when the locked rows do not match the requested IDs (`modules/goals/public.py:449-450`). `reconcile_task_milestone` rejects more than two locked goals (`modules/goals/public.py:497-498`) and goals at `MAX_REVISION` (`modules/goals/public.py:529-534`).

Sources: [modules/goals/public.py:405-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L405-L421) [modules/goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401) [modules/goals/public.py:432-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L432-L433) [modules/goals/public.py:449-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L449-L450) [modules/goals/public.py:497-498](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L497-L498) [modules/goals/public.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L529-L534)

Export and seeding have their own guards. `validate_export_fences` in `modules/goals/public.py` raises for a foreign owner, a record kind other than `"goals"`, or more than 100 fences (`modules/goals/public.py:239-240`). It returns an error result, rather than raising, when the observed count differs from `expected_snapshot_count` (`modules/goals/public.py:247-250`). The tasks counterpart returns an error result in the same way (`modules/tasks/public.py:240-243`). `export_page` raises when the owner, record kind, or `limit` is out of range, in both the goals and tasks modules (`modules/goals/public.py:173-174`, `modules/tasks/public.py:154-155`). `get_goal` raises when no goal is found (`modules/goals/public.py:737-738`). `_admit_seed` raises `TypeError` when the scope is not a workspace or internal job scope, or when the feature flag is not a boolean (`modules/goals/seed.py:22-23`, `modules/goals/seed.py:26-27`). It raises `ForbiddenError` when a workspace scope lacks the owner role (`modules/goals/seed.py:24-25`).
