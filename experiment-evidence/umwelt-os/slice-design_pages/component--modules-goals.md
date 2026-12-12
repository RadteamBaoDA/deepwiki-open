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

The Goals Module is a backend feature module in the repository. It provides the goal HTTP endpoints, the goal data entities, and the validation and guard rules for goal behavior, including the entities used for goal export. It exposes the protected REST routes under `/api/v1/goals` for listing, creating, reading, updating, and deleting owner goals, and for accepting plan proposals.

Sources: [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185)

Within the repository, the module follows the feature-module pattern: `modules/goals/public.py` is its public surface, and the export paging, scoping, and checkpoint validation helpers sit behind that surface. This page covers the module's responsibilities, files, interfaces, data, and error handling. Related flows, architecture, and the Tasks Module are documented on their own pages.

Sources: [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185)

## Responsibilities

- Exposes the protected REST routes under `/api/v1/goals` for listing, creating, reading, updating, and deleting owner goals, and for accepting plan proposals.
  Sources: [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185)

- Translates domain exceptions into HTTP responses through the `_call` helper: `GoalMissing` becomes 404, `GoalConflict` becomes 409, and `ValueError` becomes 422.
  Sources: [modules/goals/routes.py:38-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L38-L59)

- Reads goals with owner scope and bounded cursor pages. `get_goal` and `list_goals` refresh linked progress and project only current entity references.
  Sources: [modules/goals/public.py:729-748](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L729-L748) [modules/goals/public.py:751-791](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L751-L791)

- Patches goals under revision checks (`update_goal`) and deletes them under an expected revision (`delete_goal`), which detaches linked tasks first.
  Sources: [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726) [modules/goals/public.py:794-836](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L794-L836)

- Accepts a content-bound plan proposal once with `accept_plan`, and replays the stored manifest when the same proposal is submitted again.
  Sources: [modules/goals/public.py:1036-1110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1036-L1110) [modules/goals/public.py:851-891](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L851-L891)

- Registers goal agent tools on the `ToolRegistry`. Read tools are `goals.list` and `goals.get`, and write tools (`goals.create`, `goals.update`, `goals.delete`) run through the approved-write lifecycle.
  Sources: [modules/goals/tools.py:1-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L1-L253)

- Produces bounded owner export pages with per-goal digests (`export_page`) and rechecks them before publication (`validate_export_fences`).
  Sources: [modules/goals/public.py:161-223](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L161-L223) [modules/goals/public.py:226-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L226-L279)

- Computes automatic progress from milestone completion and reads linked task completion through the tasks public contract.
  Sources: [modules/goals/public.py:296-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L296-L302) [modules/goals/public.py:453-470](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L453-L470)

- Declares the `goals` table ownership for account erasure. Callers must validate the persisted deletion operation before acting on it.
  Sources: [modules/goals/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L1-L14)

## Key Files and Symbols

The main implementation is `modules/goals/public.py`, which serves as the module's public surface. Its key symbols include `export_page`, `validate_export_fences`, `_admit`, `_goal_export_read`, `_goal_export_scope`, `_encode_goal_export_cursor`, `_decode_goal_export_cursor`, and `__getattr__`. The export-related helpers (`export_page`, `validate_export_fences`, and the `_goal_export_*` and cursor functions) handle goal export paging, scoping, and checkpoint validation.

Sources: [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262); [modules/goals/public.py:161-223](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L161-L223); [modules/goals/public.py:226-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L226-L279); [modules/goals/public.py:88-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L88-L111); [modules/goals/public.py:139-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L139-L158)

`modules/goals/descriptor.py` declares the module's descriptor metadata for core registration: id, version, dependencies, routes, events, tools, and erasure settings. It also creates a module-level descriptor instance that core uses when it loads the module.

Sources: [modules/goals/descriptor.py:1-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L1-L42)

`modules/goals/__init__.py` is a one-line file that marks the directory as a package. It contains no logic of its own.

Sources: [modules/goals/__init__.py:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/__init__.py#L1-L1)

`GoalRead` in `modules/goals/schemas.py` is the public read projection for goals. Its `references_fit_goal_bound` model validator enforces the persisted limit of 100 combined milestone, linked task, and entity references on each goal.

Sources: [modules/goals/schemas.py:130-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L130-L138)

## Interfaces and Dependencies

The goals module exposes six HTTP endpoints, each mapped to a handler in `modules/goals/routes.py`.

| Method | Path | Handler |
|---|---|---|
| GET | /api/v1/goals | `list_goals` |
| POST | /api/v1/goals | `create_goal` |
| GET | /{goal_id} | `get_goal` |
| PATCH | /{goal_id} | `update_goal` |
| DELETE | /{goal_id} | `delete_goal` |
| POST | /{goal_id}/accept-plan | `accept_plan` |

Sources: [modules/goals/routes.py:62-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L83) [modules/goals/routes.py:86-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L103) [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107) [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123) [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145) [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167)

The module's main outbound dependency in the provided context is the private helper `_admit` in `modules/goals/public.py`. It is a thin wrapper around `core.workspaces.admission.admit_scope`. It requires owner scope, passes `ALL_SCOPE_TYPES` as the allowed scopes, and uses the label "goal workspace". Admin viewers are read-only when a lock is taken. The helper does not commit, so the caller owns the transaction and the lock ordering.

Sources: [modules/goals/public.py:88-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L88-L111)

The provided context does not show any events that this module publish

## Data and State

The module persists goals in the `goals` table through the private SQLAlchemy model `Goal`. Each row is scoped by `workspace_id` and identified by a `uuid7` `id`. It is tied to an owner through `owner_id`. Goal progress is stored as `progress` with a `manual_progress` flag. Lifecycle is tracked by `status`, which defaults to `active`, and by `revision`, which starts at 1. The JSON-backed fields `milestones`, `entity_ids`, and `accepted_proposals` default to empty lists. The model defines no relations.

Sources: [modules/goals/models.py:30-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L30-L112)

```mermaid
graph TD
    A[create_goal / ensure_demo_goals] -->|session.add, flush| B[Goal row in goals table]
    B --> C[update_goal: fields and milestones]
    C -->|revision and updated_at change| B
    B --> D[accept plan proposal: commit_with_replay]
    D --> B
    B --> E[delete_goal: row removed]
```

Sources: [modules/goals/tools.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L115-L115) [modules/goals/tools.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L127-L127) [modules/goals/tools.py:146-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L146-L146) [modules/goals/public.py:581-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L581-L581) [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726) [modules/goals/public.py:1102-1103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1102-L1103) [modules/goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829) [modules/goals/seed.py:131-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L131-L155)

Public functions in `tools.py` wrap the public module operations. `create_goal` (line 115), `update_goal` (line 127), and `delete_goal` (line 146) delegate to the public layer. `get_goal` (line 76) and `list_goals` (line 63) read goals. Creation adds a new `Goal` with `session.add`. Updates run in `update_goal`, which replaces `goal.milestones` with the new milestone list. Accepting a plan proposal writes through `commit_with_replay`. Deletion removes the goal row.

Sources: [modules/goals/tools.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L63-L63) [modules/goals/tools.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L76-L76) [modules/goals/tools.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L115-L115) [modules/goals/tools.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L127-L127) [modules/goals/tools.py:146-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L146-L146) [modules/goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537) [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726) [modules/goals/public.py:1102-1103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1102-L1103)

Reads use `session.scalar` or `session.scalars`. `lock_goal_read` and `require_active_goal_read` fetch a goal before a write and check that it is active. `list_deadlines_within` reads goals with deadlines in a date window. `list_goals_reads_goal` and `get_goal_reads_goal` serve the list and detail views.

Sources: [modules/goals/public.py:391-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L391-L399) [modules/goals/public.py:413-419](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L413-L419) [modules/goals/

## Error Handling

The goals module rejects bad input at the schema layer. `GoalCreate` requires `title` to be between 1 and 500 characters, caps `description` at 10000 characters, limits `progress` to 0.0 through 100.0, and caps `milestones` and `entity_ids` at 100 items each. Milestone IDs must be unique. A goal's combined milestone and entity references may not exceed 100.
Sources: [modules/goals/schemas.py:33-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L33-L37) [modules/goals/schemas.py:40-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L40-L41) [modules/goals/schemas.py:45-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L45-L50) [modules/goals/schemas.py:55-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L55-L58)

`GoalUpdate.patch_has_mutation` (a model validator) guards partial updates. It rejects a patch whose only field is `expected_revision`, and it rejects null values for `title`, `status`, and `manual_progress`, which are non-nullable. It also rejects duplicate `entity_ids` and combined references above 100.
Sources: [modules/goals/schemas.py:78-98]
