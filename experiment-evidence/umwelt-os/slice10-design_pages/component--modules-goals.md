# component--modules-goals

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

This component is the goals module of the owner-scoped web and API application. It handles owner-scoped goal management: listing, reading, creating, updating, and deleting goals, with revision-fenced updates and deletes in the public goals service. Its public facade is `modules/goals/public.py`, which exposes `list_goals`, `get_goal`, `create_goal`, `update_goal`, and `delete_goal`.
Sources: [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262)

In the repository, the module lives under `modules/goals/`. Its `descriptor.py` declares the module's id, version, dependencies, routes, events, tools, and erasure settings, and core registration reads that metadata. Its REST routes are in `modules/goals/routes.py`, its persistence model is in `modules/goals/models.py`, and its request validation is in `modules/goals/schemas.py`.
Sources: [modules/goals/models.py:30-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L30-L112)

## Responsibilities

- Manages owner-scoped goals: `list_goals`, `get_goal`, `create_goal`, `update_goal`, and `delete_goal` in the public goals service, with revision-fenced updates and deletes.
  Sources: [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262)

- Reconciles milestone completion with linked tasks through `reconcile_task_milestone`, which persists each affected goal once and is bounded to two goals per call.
  Sources: [modules/goals/public.py:486-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L486-L537)

- Accepts AI-proposed goal plans idempotently through `accept_plan`. A repeated `proposal_id` with the same content replays the stored task manifest, and the same ID with different content is rejected.
  Sources: [modules/goals/public.py:1036-1123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1036-L1123)

- Produces paginated goal export snapshots with per-record digests through `export_page`, and rechecks them before publication through `validate_export_fences`.
  Sources: [modules/goals/public.py:161-223](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L161-L223)

- Exposes goal operations over protected REST routes under `/api/v1/goals`, where a shared helper maps domain exceptions to HTTP responses.
  Sources: [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185)

- Exposes goal agent tools through `register_goal_tools`: read tools `goals.list` and `goals.get`, and approval-gated write tools `goals.create`, `goals.update`, and `goals.delete`.
  Sources: [modules/goals/tools.py:1-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L1-L253)

- Declares the `goals` table ownership for account erasure through `AccountErasureOwner`. Callers must validate the persisted deletion operation before acting on it.
  Sources: [modules/goals/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L1-L14)

## Key Files and Symbols

`modules/goals/descriptor.py` declares the goals module's descriptor metadata, including its id, version, dependencies, routes, events, tools, and erasure settings. Core registration reads this metadata. The file also creates a module-level descriptor instance.

Sources: [modules/goals/descriptor.py:1-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L1-L42)

`modules/goals/__init__.py` is a one-line package entry point.

Sources: [modules/goals/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/__init__.py#L1-L1)

`lock_owned_goal_links` in `modules/goals/public.py` is the locking helper used before task mutations. It accepts at most two distinct goal IDs and rejects duplicates with a `ValueError`. It locks the matching owner goals in stable ID order, using `with_for_update()` on rows scoped to the caller's `workspace_id`, and runs before task locks are taken. If any requested goal is missing or belongs to another workspace, it raises a `ValueError`.

Sources: [modules/goals/public.py:424-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L424-L450)

`GoalRead` in `modules/goals/schemas.py` is the public read projection for goals. Its `references_fit_goal_bound` model validator enforces the persisted aggregate bound. The combined count of milestones, distinct linked task IDs, and entity IDs must not exceed 100, or the validator raises a `ValueError`.

Sources: [modules/goals/schemas.py:130-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L130-L138)

## Interfaces and Dependencies

The goals module exposes six HTTP endpoints under `/api/v1/goals`. Each route is registered in `modules/goals/routes.py` and maps to a handler function.

| Method | Path | Handler |
|---|---|---|
| GET | `/api/v1/goals` | `list_goals` |
| POST | `/api/v1/goals` | `create_goal` |
| GET | `/api/v1/goals/{goal_id}` | `get_goal` |
| PATCH | `/api/v1/goals/{goal_id}` | `update_goal` |
| DELETE | `/api/v1/goals/{goal_id}` | `delete_goal` |
| POST | `/api/v1/goals/{goal_id}/accept-plan` | `accept_plan` |

Sources: [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63) [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87) [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107) [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123) [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145) [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167)

The module depends on `core.workspaces.admission.admit_scope` for owner-scope admission. The private `_admit` helper in `modules/goals/public.py` wraps that call with the `goal workspace` scope label and sets admin viewers to read-only when a lock is taken. `_admit` does not commit, so the caller owns the transaction and the lock ordering.

Sources: [modules/goals/public.py:88-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L88-L111)

## Data and State

The goals module stores everything in one table, `goals`, mapped by the private SQLAlchemy model `Goal`. Each row is scoped by `workspace_id` and `owner_id`. Its `id` defaults to a uuid7 value. Progress, status, and revision are plain columns. Milestones, entity references, and accepted proposals are JSON lists that default to empty, and the model declares no relations.
Sources: [modules/goals/models.py:30-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L30-L112)

The `Goal` entity holds the fields that the persistence layer uses directly: `title`, `description`, `desired_outcome`, `deadline`, `progress`, and `manual_progress`. It also holds `milestones`, `entity_ids`, `accepted_proposals`, and `revision`, which starts at 1 and is used for revision-aware updates.
Sources: [modules/goals/models.py:30-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L30-L112)

Writes to goals go through the public functions in `modules/goals/public.py`, which the `GoalService` facade exposes over an async SQLAlchemy session:

- `create_goal` adds a new `Goal` to the session.
- `update_goal` applies changes through `commit_with_replay`.
- `delete_goal` removes the row through `session.delete`.
- `accept_plan` replaces `goal.milestones` with the accepted milestone values. This is how an accepted plan updates the goal. Its task creation is handled in the tasks module.
- `reconcile_task_milestone` updates `goal.milestones` and reassigns `goal.progress` when a linked task changes.

Sources: [modules/goals/public.py:564-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L564-L581); [modules/goals/public.py:716-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L716-L722); [modules/goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829); [modules/goals/public.py:1089-1089](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1089-L1089); [modules/goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537)

Reads use `get_goal` (a scalar lookup), `list_goals` (a scalar sequence), and `list_deadlines_within`, a bounded query for goals with near deadlines. `lock_owned_goal_links` reads owned goal rows under a lock before related links change.
Sources: [modules/goals/public.py:734-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L734-L736); [modules/goals/public.py:770-770](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L770-L770); [modules/goals/public.py:1240-1251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1240-L1251); [modules/goals/public.py:436-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L436-L447)

The agent tools in `modules/goals/tools.py` do not touch the table directly. Their `_list`, `_get`, `_create`, `_update`, and `_delete` helpers call the matching public functions, so every agent-initiated change follows the same path as the web and API changes.
Sources: [modules/goals/tools.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L63-L63); [modules/goals/tools.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L76-L76); [modules/goals/tools.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L115-L115); [modules/goals/tools.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L127-L127); [modules/goals/tools.py:146-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L146-L146)

Demo data is seeded by `ensure_demo_goals`. For each fixture it checks whether the workspace-scoped goal already exists. If it does, the row is counted and left untouched, including its revision. If not, a new `Goal` is added with stable workspace-derived IDs for its milestones and linked task IDs. The function calls `flush` but never `commit`, so the seeded goals stay in the caller's transaction.
Sources: [modules/goals/seed.py:122-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L122-L127); [modules/goals/seed.py:131-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L131-L155); [modules/goals/seed.py:104-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L104-L158)

Paginated export is built from snapshots in `public.py`. Pages carry content digests, and `validate_export_fences` re-checks those digests before a page is published. The export models in `schemas.py` hold the revision fences, the bounded goal pages, and the validation results.
Sources: [modules/goals/public.py:161-223](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L161-L223); [modules/goals/public.py:226-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L226-L279); [modules/goals/schemas.py:130-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L130-L138)

## Error Handling

Input validation happens in two layers. Pydantic schemas in `modules/goals/schemas.py` reject malformed payloads at the model level, and service functions in `modules/goals/public.py` reject requests that conflict with stored state. Most service guards raise `ValueError`. The export fence checks are the exception: `validate_export_fences` returns a result instead of raising.

Sources: [modules/goals/schemas.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L33-L33) [modules/goals/schemas.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L37-L37) [modules/goals/schemas.py:40-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L40-L40)

The schema field constraints bound each input. `GoalCreate.title` requires 1 to 500 characters, `GoalCreate.progress` must fall between 0.0 and 100.0, and `GoalCreate.milestones` accepts at most 100 items. The export models also constrain their fields: `GoalExportFence.revision` must be between 1 and 9007199254740991, `GoalExportFence.content_digest` must match `^[0-9a-f]{64}$`, and `GoalExportPage.fences` and `GoalExportPage.items` are each capped at 100 entries. `GoalExportPage.payload_bytes` is capped at 16777216.

Sources: [modules/goals/schemas.py:249-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L249-L250) [modules/goals/schemas.py:258-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L258-L258) [modules/goals/schemas.py:262-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L262-L264)

Model validators reject patches and proposals that are internally inconsistent. The table below lists the main cases.

| Guard | Rejects when | Outcome |
|---|---|---|
| `GoalCreate.unique_milestones` | Milestone IDs repeat | Raise |
| `GoalCreate.references_fit_goal_bound` | Milestones plus entity IDs exceed 100, or entity IDs repeat | Raise |
| `GoalUpdate.patch_has_mutation` | The patch contains only `expected_revision`, clears `title`, `status`, or `manual_progress`, repeats entity IDs, or exceeds 100 references | Raise |
| `GoalRead.references_fit_goal_bound` | Milestones plus linked tasks plus entities exceed 100 | Raise |
| `PlanProposal.task_instants_are_aware` | A task due time has no timezone, or both `due_at` and `due_date` are set | Raise |
| `PlanProposal.references_fit_proposal_bound` | Milestones plus tasks exceed 100, or the combined entity set exceeds 100 | Raise |

Sources: [modules/goals/schemas.py:55-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L55-L58) [modules/goals/schemas.py:78-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L78-L98) [modules/goals/schemas.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L105-L106) [modules/goals/schemas.py:134-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L134-L136) [modules/goals/schemas.py:181-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L181-L207)

Service guards check ownership, revisions, and plan limits before any write. `create_goal` rejects task links on a new goal, and `require_active_goal_link` rejects task links to goals that are missing, foreign, or not active. `update_goal` and `delete_goal` compare `expected_revision` against the stored revision and refuse to proceed once `MAX_REVISION` is reached. `reconcile_task_milestone` applies the same revision ceiling and limits the number of locked goals to 2. `lock_owned_goal_links` rejects duplicate or missing goal IDs. `_check_plan_bounds` rejects manifests with 1000 or more entries, more than 100 references, out-of-range task indexes, and duplicate milestone IDs. `_replay_accepted_plan` rejects a replay whose content hash differs from the earlier acceptance.

Sources: [modules/goals/public.py:400-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L421) [modules/goals/public.py:432-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L432-L450) [modules/goals/public.py:497-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L497-L534) [modules/goals/public.py:540-551](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L540-L551) [modules/goals/public.py:656-691](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L656-L691) [modules/goals/public.py:809-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L820) [modules/goals/public.py:867-938](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L867-L938) [modules/goals/public.py:1073-1074](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1073-L1074)

Plan acceptance has its own gates in `_require_plan_acceptable`. It rejects inactive goals, stale proposals whose `expected_revision` no longer matches the goal, goals whose revision is exhausted, and manifests of 1000 or more entries. `accept_plan` also caps the entity lock set at 100.

Sources: [modules/goals/public.py:1016-1033](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1016-L1033) [modules/goals/public.py:1073-1074](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1073-L1074)

Export requests are checked before paging begins. `export_page` in both the goals and tasks modules raises when the owner does not match the actor, the record kind is wrong, or `limit` falls outside 1 to 100. `validate_export_fences` in the goals module raises for mismatched owners or record kinds, or more than 100 fences. If the observed count differs from `expected_snapshot_count`, `validate_export_fences` in both modules returns an error result rather than raising. This allows the caller to detect a stale snapshot.

Sources: [modules/goals/public.py:173-174](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L173-L174) [modules/tasks/public.py:154-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L154-L155) [modules/goals/public.py:239-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L239-L250) [modules/tasks/public.py:240-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L240-L243)

Reads and seeding use separate guards. `get_goal` raises when the goal does not exist. `_admit_seed` requires an explicit workspace scope, rejects non-owner roles with `ForbiddenError`, and requires `multi_workspace_enabled` to be a boolean, raising `TypeError` when it is not.

Sources: [modules/goals/public.py:737-738](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L737-L738) [modules/goals/seed.py:18-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L18-L32)
