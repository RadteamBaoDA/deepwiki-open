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

The Goals Backend Module manages owner-scoped strategic goals in the repository. It covers goal create, read, update, and delete, milestone-to-task reconciliation, idempotent acceptance of AI-proposed plans, and digest-validated paginated export snapshots. The module lives under `modules/goals` and exposes its behavior through a public facade in `public.py`, REST routes, agent tools, and module registration metadata. Other modules, including Tasks, reach goal behavior through their public contracts rather than by importing internals.

Sources: [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262), [modules/goals/routes.py:1-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L1-L185), [modules/goals/descriptor.py:1-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L1-L42)

## Responsibilities

- Create, read, list, update, and delete owner goals, scoped to the owner's workspace (`create_goal`, `get_goal`, `list_goals`, `update_goal`, `delete_goal`).
  Sources: [modules/goals/public.py:540-592](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L540-L592), [modules/goals/public.py:729-791](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L729-L791), [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726), [modules/goals/public.py:794-836](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L794-L836)
- Reconcile linked task completion into milestones and progress, and compute automatic progress from milestone state.
  Sources: [modules/goals/public.py:486-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L486-L537), [modules/goals/public.py:296-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L296-L302)
- Accept an AI-proposed plan once, creating tasks and milestones, and replay the stored manifest on repeat calls.
  Sources: [modules/goals/public.py:1036-1123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1036-L1123), [modules/goals/public.py:851-892](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L851-L892)
- Produce bounded export pages with content digests and re-validate those digests before publication.
  Sources: [modules/goals/public.py:161-223](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L161-L223), [modules/goals/public.py:226-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L226-L279)
- Expose read tools and approval-gated write tools for agents.
  Sources: [modules/goals/tools.py:60-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L60-L69), [modules/goals/tools.py:107-153](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L107-L153)
- Provide demo seed data and declare erasure ownership of the `goals` table.
  Sources: [modules/goals/seed.py:104-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L104-L158), [modules/goals/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L1-L14)

## Key Files and Symbols

| File | Key symbols | Role |
|---|---|---|
| `modules/goals/public.py` | `GoalService`, `create_goal`, `update_goal`, `delete_goal`, `accept_plan`, `export_page`, `validate_export_fences`, `GoalConflict` | Domain operations and the public facade |
| `modules/goals/routes.py` | `_call`, `list_goals`, `create_goal`, `get_goal`, `update_goal`, `delete_goal`, `accept_plan` | REST handlers under `/api/v1/goals` |
| `modules/goals/tools.py` | `register_goal_tools`, `_list`, `_get`, `_create`, `_update`, `_delete` | Agent tools on the ToolRegistry |
| `modules/goals/schemas.py` | `GoalCreate`, `GoalUpdate`, `PlanProposal`, `GoalExportFence`, `GoalExportPage` | Pydantic DTOs and validators |
| `modules/goals/models.py` | `Goal` | Private SQLAlchemy model for `goals` |
| `modules/goals/seed.py` | `ensure_demo_goals`, `_admit_seed`, `_ws_id` | Idempotent demo fixtures |
| `modules/goals/descriptor.py` | module descriptor | Registration metadata |
| `modules/goals/erasure.py` | `AccountErasureOwner` | Account-erasure table ownership |

Sources: [modules/goals/public.py:1-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1-L1262), [modules/goals/routes.py:38-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L38-L119), [modules/goals/tools.py:1-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L1-L253), [modules/goals/schemas.py:1-278](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L1-L278), [modules/goals/models.py:1-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L1-L112), [modules/goals/seed.py:1-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L1-L158), [modules/goals/descriptor.py:1-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/descriptor.py#L1-L42), [modules/goals/erasure.py:1-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/erasure.py#L1-L14)

## Interfaces and Dependencies

The module exposes six protected REST routes under `/api/v1/goals`:

| Method and path | Handler |
|---|---|
| `GET /api/v1/goals` | `list_goals` |
| `POST /api/v1/goals` | `create_goal` |
| `GET /api/v1/goals/{goal_id}` | `get_goal` |
| `PATCH /api/v1/goals/{goal_id}` | `update_goal` |
| `DELETE /api/v1/goals/{goal_id}` | `delete_goal` |
| `POST /api/v1/goals/{goal_id}/accept-plan` | `accept_plan` |

Sources: [modules/goals/routes.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L62-L63), [modules/goals/routes.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L86-L87), [modules/goals/routes.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L106-L107), [modules/goals/routes.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L122-L123), [modules/goals/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L144-L145), [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167)

The agent tools are `goals.list` and `goals.get` (reads) and `goals.create`, `goals.update`, and `goals.delete` (writes gated by the approved-write lifecycle). Each write calls the matching public function.

Sources: [modules/goals/tools.py:60-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L60-L69), [modules/goals/tools.py:72-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L72-L84), [modules/goals/tools.py:107-153](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L107-L153)

The module depends on other owners through their public contracts:

- Tasks: `linked_task_completion`, `validate_entity_references_for_write`, `create_task_in_uow`, `detach_goal_tasks`, `accepted_task_results`, and `TaskConflict`.
- Knowledge entities: `get_entity_refs`, used to project only current canonical entities.
- Core workspaces: `admit_scope` through the local `_admit` wrapper.

Sources: [modules/goals/public.py:486-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L486-L537), [modules/goals/public.py:794-836](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L794-L836), [modules/goals/public.py:355-380](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L355-L380), [modules/goals/public.py:88-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L88-L111), [modules/tasks/public.py:340-340](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L340-L340), [modules/tasks/public.py:390-390](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L390-L390), [modules/tasks/public.py:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L856-L856), [modules/tasks/public.py:968-968](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L968-L968)

The following diagram shows the accept-plan flow.

```mermaid
sequenceDiagram
    participant Client
    participant Route as routes accept_plan
    participant Svc as public accept_plan
    participant Tasks as tasks public
    Client->>Route: POST accept-plan
    Route->>Svc: accept_plan(goal_id, proposal)
    Svc->>Svc: _admit and _lock_goal
    alt proposal_id already accepted
        Svc->>Tasks: accepted_task_results
    else new proposal
        Svc->>Svc: _require_plan_acceptable and _check_plan_bounds
        Svc->>Tasks: validate_entity_references_for_write
        Svc->>Tasks: create_task_in_uow per task
        Svc->>Svc: append manifest and increment revision
    end
    Svc-->>Route: PlanAcceptanceResult
    Route-->>Client: response
```

Sources: [modules/goals/routes.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L166-L167), [modules/goals/public.py:1036-1123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1036-L1123), [modules/goals/public.py:851-892](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L851-L892), [modules/goals/public.py:942-1005](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L942-L1005)

## Data and State

The `Goal` entity is stored in the `goals` table. Its key fields are `workspace_id`, `id`, `owner_id`, `title`, `progress`, `manual_progress`, `status`, `milestones`, `entity_ids`, `accepted_proposals`, and `revision`. Milestones, entity references, and accepted-proposal manifests are JSON fields.

Sources: [modules/goals/models.py:30-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L30-L112)

Each write follows a fixed pattern. The goal row is locked with `with_for_update` first, and then task locks are taken. `lock_owned_goal_links` locks at most two goals in ID order before task locks. Writes call `commit_with_replay` and increment `revision`. When `manual_progress` is false, progress is recalculated from milestones. In `update_goal`, a null value for a field is a clear, and in a `PATCH`, each field is set only when present in the request.

Sources: [modules/goals/public.py:383-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L383-L402), [modules/goals/public.py:424-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L424-L450), [modules/goals/public.py:637-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L637-L726), [modules/goals/public.py:486-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L486-L537)

Plan acceptance is idempotent. Each accepted proposal appends a manifest entry with `proposal_id`, `content_hash`, `task_ids`, `milestone_ids`, and `accepted_goal_revision`. A repeat call with the same content replays the stored result, and a repeat with different content is rejected.

Sources: [modules/goals/public.py:1094-1113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1094-L1113), [modules/goals/public.py:851-892](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L851-L892)

Export snapshots are bounded. Each page is limited to 100 items, and each fence stores `revision` and a SHA-256-style `content_digest`. Validation rechecks the snapshot count and each record's digest before publication.

Sources: [modules/goals/public.py:161-223](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L161-L223), [modules/goals/public.py:226-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L226-L279), [modules/goals/schemas.py:249-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L249-L264)

Demo seeding inserts only missing goals and leaves existing rows untouched. It flushes but does not commit, so the caller owns the transaction.

Sources: [modules/goals/seed.py:104-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L104-L158)

## Error Handling

Input and state checks are applied in the service layer and in the DTOs. Failures appear as `ValueError`, `GoalConflict`, or `GoalMissing`. The routes translate them to HTTP responses: `GoalMissing` becomes 404 (`goal_not_found`), `GoalConflict` becomes 409 with `current_revision`, and `ValueError` becomes 422 (`invalid_goal_request`).

Sources: [modules/goals/routes.py:38-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L38-L59)

Key guards:

| Guard | Condition | Outcome |
|---|---|---|
| Revision mismatch | `expected_revision` differs from `goal.revision` (update, delete, plan) | `GoalConflict("stale_revision")` |
| Revision exhausted | `goal.revision >= MAX_REVISION` | `GoalConflict("revision_exhausted")` |
| Inactive goal | `goal.status != "active"` on plan acceptance | `GoalConflict("goal_inactive")` |
| Idempotency reuse | Same `proposal_id` with different content hash | `GoalConflict("idempotency_key_reused")` |
| Milestone ID conflict | Duplicate or existing milestone ID in a plan | `GoalConflict("milestone_id_conflict")` |
| Missing goal | Goal not found in workspace | `GoalMissing` |
| Empty patch | Only `expected_revision` supplied | Validation error |
| Cleared required field | `title` or `status` set to null | `ValueError` |
| Duplicate milestone IDs | Duplicate IDs in `GoalCreate` | Validation error |
| Reference limit | More than 100 milestones, tasks, and entities combined | `ValueError` |
| Plan task index | `task_index` outside the proposal | `ValueError` |
| Naive timestamp | `due_at` without a timezone offset | Validation error |
| Manifest limit | 1000 or more accepted manifests | `ValueError` |
| Lock bounds | More than two goals locked or duplicate goal IDs | `ValueError` |
| Export input | Wrong owner, wrong `record_kind`, or limit outside 1-100 | `ValueError` |
| Export count changed | Snapshot count differs from the expected count | Invalid validation result (`snapshot_count_changed`) |
| Export record changed | Missing record or digest mismatch | Invalid validation result (`record_changed`) |
| Seed scope | Scope is not a workspace or internal job, or role is not owner | `TypeError` or `ForbiddenError` |

Sources: [modules/goals/public.py:656-672](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L656-L672), [modules/goals/public.py:809-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L820), [modules/goals/public.py:1008-1033](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1008-L1033), [modules/goals/public.py:867-872](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L867-L872), [modules/goals/public.py:930-938](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L930-L938), [modules/goals/public.py:548-551](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L548-L551), [modules/goals/public.py:921-925](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L921-L925), [modules/goals/schemas.py:43-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L43-L50), [modules/goals/schemas.py:78-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L78-L98), [modules/goals/schemas.py:185-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L185-L198), [modules/goals/public.py:1073-1074](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1073-L1074), [modules/goals/public.py:424-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L424-L450), [modules/goals/public.py:173-174](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L173-L174), [modules/goals/public.py:239-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L239-L250), [modules/goals/public.py:402-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L402-L421), [modules/goals/seed.py:18-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py#L18-L32)