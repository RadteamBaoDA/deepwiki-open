# UC-GOA-01: Accept plan proposal for goal

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-GOA-01 | The system updates Goal. | User with workspace write access | User with workspace write access chooses "Accept plan" on Proposal review | inferred [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) |

- Side effects (conditional): Task [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Proposal review
  participant s1 as System
  participant d1 as Data Task
  participant d2 as Data Goal
  a1->>u1: Accept plan
  u1->>s1: Accept plan proposal for goal
  s1->>s1: checks task due at
  s1->>s1: checks
  s1->>s1: checks
  s1->>d1: reads
  opt may create Task
  s1->>d1: creates
  end
  s1->>d2: updates
  s1-->>u1: result
  break proposal due_at must include a timezone offset
  s1-->>u1: proposal due_at must include a timezone offset
  end
  break Proposal milestone IDs must be unique
  s1-->>u1: Proposal milestone IDs must be unique
  end
  break proposal due_date and due_at are mutually exclusive
  s1-->>u1: proposal due_date and due_at are mutually exclusive
  end
  break proposal entity_ids must contain at most 100 unique IDs
  s1-->>u1: proposal entity_ids must contain at most 100 unique IDs
  end
  Note over s1: 15 more exceptions: see table
```

[goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)

## Preconditions

- Requires workspace write. [goals/routes.py:171-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L171-L171)

## Main Flow

1. The user with workspace write access chooses Accept plan on the Proposal review screen. [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)
2. The system checks that the request does not break this rule: BR-GOA-82: Rejected with "proposal due_at must include a timezone offset" when a proposed task has a due instant that lacks a timezone offset. [goals/schemas.py:190-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L190-L193)
3. The system checks that the request does not break this rule: BR-GOA-58: Rejected with "Proposal milestone IDs must be unique" when the proposal's explicit milestone IDs contain duplicates. [goals/schemas.py:181-182](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L181-L182)
4. The system checks that the request does not break this rule: BR-GOA-81: Rejected with "proposal due_date and due_at are mutually exclusive" when a proposed task has both a due instant and a due date set. [goals/schemas.py:194-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L194-L195)
5. The system checks that the request due time includes a timezone offset and that it lists at most 100 unique entity IDs. [goals/schemas.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L163-L163) [tasks/schemas.py:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L19-L19)
6. The system reads the target task records. [tasks/public.py:416-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L416-L421)
7. The system recalculates completed at. [tasks/public.py:438-438](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L438-L438)
8. The system may create Task. [tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443)
9. The system updates the goal with the accepted plan. [goals/public.py:1089-1089](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1089-L1089)
10. The system calculates the goal progress. [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "proposal due_at must include a timezone offset" when a proposed task has a due instant that lacks a timezone offset (also checked later at [tasks/schemas.py:30-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L30-L31)) [goals/schemas.py:190-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L190-L193) | 422: "Request validation failed" (detail: "proposal due_at must include a timezone offset") | — | [BR-GOA-82](fn-rules--cap-3f0d8680) |
| E2 | Rejected with "Proposal milestone IDs must be unique" when the proposal's explicit milestone IDs contain duplicates [goals/schemas.py:181-182](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L181-L182) | 422: "Request validation failed" (detail: "Proposal milestone IDs must be unique") | — | [BR-GOA-58](fn-rules--cap-3f0d8680) |
| E3 | Rejected with "proposal due_date and due_at are mutually exclusive" when a proposed task has both a due instant and a due date set (also checked later at [tasks/schemas.py:37-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L37-L38)) [goals/schemas.py:194-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L194-L195) | 422: "Request validation failed" (detail: "proposal due_date and due_at are mutually exclusive") | — | [BR-GOA-81](fn-rules--cap-3f0d8680) |
| E4 | Rejected with "proposal entity_ids must contain at most 100 unique IDs" when the proposal task's entity IDs contain duplicates or more than 100 entries (also checked later at [tasks/schemas.py:39-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L39-L40)) [goals/schemas.py:196-197](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L196-L197) | 422: "Request validation failed" (detail: "proposal entity_ids must contain at most 100 unique IDs") | — | [BR-GOA-62](fn-rules--cap-3f0d8680) |
| E5 | Rejected with "A proposal may contain at most 100 milestone and task references" when the proposal's milestones and tasks together number more than 100 [goals/schemas.py:203-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L203-L204) | 422: "Request validation failed" (detail: "A proposal may contain at most 100 milestone and task references") | — | [BR-GOA-56](fn-rules--cap-3f0d8680) |
| E6 | If the distinct entities referenced across the proposal's tasks number more than 100 or the proposal references more than 100 unique entities, the system shows "A proposal may reference at most 100 unique entities". [goals/schemas.py:206-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L206-L207) [goals/public.py:1073-1074](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1073-L1074) | 422: "Request validation failed" (detail: "A proposal may reference at most 100 unique entities") | — | [BR-GOA-50](fn-rules--cap-3f0d8680), [BR-GOA-49](fn-rules--cap-3f0d8680) |
| E7 | Rejected when the goal is not found [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401)  | 404: Goal not found | — | [BR-GOA-73](fn-rules--cap-3f0d8680) |
| E8 | Rejected with "proposal_id was already accepted with different content" (HTTP 409) when the content of this proposal differs from the content already accepted under the same proposal identifier [goals/public.py:867-872](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L867-L872)  | 409: proposal_id was already accepted with different content | Goal revision conflict. No new acceptance was replayed; proposal and draft remain visible. [goals/proposal-review.tsx:117-117](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L117-L117) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-GOA-71](fn-rules--cap-3f0d8680) |
| E9 | Rejected with "Plan proposals can only be accepted by an active goal" (HTTP 409) when the goal status is not "active" [goals/public.py:1016-1019](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1016-L1019)  | 409: Plan proposals can only be accepted by an active goal | Goal revision conflict. No new acceptance was replayed; proposal and draft remain visible. [goals/proposal-review.tsx:117-117](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L117-L117) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-GOA-95](fn-rules--cap-3f0d8680) |
| E10 | Rejected with "Expected revision (expected revision) but goal is at (revision)" (HTTP 409) when the proposal's expected revision differs from the goal's revision [goals/public.py:1020-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1020-L1025)  | 409: Expected revision (expected revision) but goal is at (revision) | Goal revision conflict. No new acceptance was replayed; proposal and draft remain visible. [goals/proposal-review.tsx:117-117](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L117-L117) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-GOA-72](fn-rules--cap-3f0d8680) |
| E11 | Rejected with "Goal revision counter has reached the maximum safe integer limit" (HTTP 409) when goal.revision is greater than or equal to MAX_REVISION [goals/public.py:1026-1031](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1026-L1031)  | 409: Goal revision counter has reached the maximum safe integer limit | Goal revision conflict. No new acceptance was replayed; proposal and draft remain visible. [goals/proposal-review.tsx:117-117](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L117-L117) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-GOA-44](fn-rules--cap-3f0d8680) |
| E12 | Rejected with "A goal may retain at most 1000 accepted proposal manifests" (HTTP 422) when the goal already retains 1000 or more accepted proposal manifests [goals/public.py:1032-1033](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1032-L1033)  | 422: A goal may retain at most 1000 accepted proposal manifests | — | [BR-GOA-53](fn-rules--cap-3f0d8680) |
| E13 | Rejected with "A goal may contain at most 100 milestone, task, and entity references" (HTTP 422) when the combined count of milestone, task and entity references on a goal exceeds 100 [goals/public.py:919-920](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L919-L920)  | 422: A goal may contain at most 100 milestone, task, and entity references | — | [BR-GOA-87](fn-rules--cap-3f0d8680) |
| E14 | Rejected with "milestone task_index must refer to a task in this proposal" (HTTP 422) when any milestone's task index is set and is at or beyond the number of tasks in the proposal [goals/public.py:921-925](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L921-L925)  | 422: milestone task_index must refer to a task in this proposal | — | [BR-GOA-47](fn-rules--cap-3f0d8680) |
| E15 | Rejected with "Proposal milestone ID is already present on this goal" (HTTP 409) when the proposal milestone IDs contain a duplicate or any proposal milestone ID is already present among the goal's milestones [goals/public.py:930-938](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L930-L938)  | 409: Proposal milestone ID is already present on this goal | Goal revision conflict. No new acceptance was replayed; proposal and draft remain visible. [goals/proposal-review.tsx:117-117](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L117-L117) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-GOA-59](fn-rules--cap-3f0d8680) |
| E16 | Rejected with "entity_ids must identify current canonical entities" (HTTP 422) when `entities.get_entity_refs(session, list(entity_ids), for_write=True, scope=scope, multi_workspace_enabled=multi_workspace_enabled) raises LookupError` [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365)  | 422: entity_ids must identify current canonical entities | — | [BR-GOA-39](fn-rules--cap-3f0d8680) |
| E17 | Rejected with "goal_id must identify an active goal owned by this account" (HTTP 422) when the lookup for a Goal whose id equals goal_id, whose workspace_id equals scope.workspace_id and whose status equals "active" returns None Normally pre-empted by E9. [goals/public.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L420-L421)  | 422: goal_id must identify an active goal owned by this account | — | [BR-GOA-42](fn-rules--cap-3f0d8680) |
| E18 | Rejected with "Invalid task materialization idempotency scope" (HTTP 422) when the payload goal does not match the goal, the idempotency key is empty or longer than 128 characters, or the position is below 0 or at least 100 (only when `idempotency_key is not None`) [tasks/public.py:412-413](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L413)  | 422: Invalid task materialization idempotency scope | — | [BR-GOA-70](fn-rules--cap-3f0d8680) |
| E19 | Rejected with "The request could not be completed" (HTTP 500) when a task with the same server-generated ID already exists in the workspace (only when `idempotency_key is not None`) [tasks/public.py:415-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L415-L426)  | 500: The request could not be completed | — | [BR-GOA-38](fn-rules--cap-3f0d8680) |

### Consistency checks on stored data

| # | When | Result | Rule |
|---|---|---|---|
| C1 | Rejected with "A goal may contain at most 100 milestone, task, and entity references" when the goal's milestones, distinct linked tasks and entity references together total more than 100 [goals/schemas.py:134-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L134-L136) | A goal may contain at most 100 milestone, task, and entity references | [BR-GOA-55](fn-rules--cap-3f0d8680) |


## Postconditions

- The system may create Task. [tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443)
- The system updates the goal with the accepted plan. [goals/public.py:1089-1089](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1089-L1089)

## Business Rules

[BR-GOA-02](fn-rules--cap-3f0d8680), [BR-GOA-03](fn-rules--cap-3f0d8680), [BR-GOA-07](fn-rules--cap-3f0d8680), [BR-GOA-101](fn-rules--cap-3f0d8680), [BR-GOA-11](fn-rules--cap-3f0d8680), [BR-GOA-18](fn-rules--cap-3f0d8680), [BR-GOA-21](fn-rules--cap-3f0d8680), [BR-GOA-25](fn-rules--cap-3f0d8680), [BR-GOA-28](fn-rules--cap-3f0d8680), [BR-GOA-38](fn-rules--cap-3f0d8680), [BR-GOA-39](fn-rules--cap-3f0d8680), [BR-GOA-42](fn-rules--cap-3f0d8680), [BR-GOA-44](fn-rules--cap-3f0d8680), [BR-GOA-47](fn-rules--cap-3f0d8680), [BR-GOA-49](fn-rules--cap-3f0d8680), [BR-GOA-50](fn-rules--cap-3f0d8680), [BR-GOA-53](fn-rules--cap-3f0d8680), [BR-GOA-55](fn-rules--cap-3f0d8680), [BR-GOA-56](fn-rules--cap-3f0d8680), [BR-GOA-58](fn-rules--cap-3f0d8680), [BR-GOA-59](fn-rules--cap-3f0d8680), [BR-GOA-62](fn-rules--cap-3f0d8680), [BR-GOA-70](fn-rules--cap-3f0d8680), [BR-GOA-71](fn-rules--cap-3f0d8680), [BR-GOA-72](fn-rules--cap-3f0d8680), [BR-GOA-73](fn-rules--cap-3f0d8680), [BR-GOA-81](fn-rules--cap-3f0d8680), [BR-GOA-82](fn-rules--cap-3f0d8680), [BR-GOA-87](fn-rules--cap-3f0d8680), [BR-GOA-95](fn-rules--cap-3f0d8680), [BR-GOA-96](fn-rules--cap-3f0d8680) [tasks/schemas.py:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L19-L19) [tasks/task-form.tsx:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L58-L58)

## Test Scenarios

- [Test Scenarios: Goal and task management](fn-tests--cap-3f0d8680) [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)

## Traceability

| Item | Code |
|---|---|
| S1 | `acceptPlan` [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) |
| S2 | `PlanProposal.task_instants_are_aware` [goals/schemas.py:190-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L190-L193) |
| S3 | `PlanProposal.unique_proposal_milestones` [goals/schemas.py:181-182](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L181-L182) |
| S4 | `PlanProposal.task_instants_are_aware` [goals/schemas.py:194-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L194-L195) |
| S5 | — [goals/schemas.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L163-L163) [tasks/schemas.py:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L19-L19) [tasks/schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L31-L31) [tasks/schemas.py:39-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L39-L40) [tasks/schemas.py:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L18-L18) |
| S6 | `create_task_in_uow` [tasks/public.py:416-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L416-L421) |
| S7 | `create_task_in_uow` [tasks/public.py:438-438](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L438-L438) |
| S8 | `create_task_in_uow` [tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443) |
| S9 | `accept_plan` [goals/public.py:1089-1089](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1089-L1089) |
| S10 | `_calculate_progress` [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302) |
| E1 | `PlanProposal.task_instants_are_aware` [goals/schemas.py:190-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L190-L193) |
| E2 | `PlanProposal.unique_proposal_milestones` [goals/schemas.py:181-182](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L181-L182) |
| E3 | `PlanProposal.task_instants_are_aware` [goals/schemas.py:194-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L194-L195) |
| E4 | `PlanProposal.task_instants_are_aware` [goals/schemas.py:196-197](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L196-L197) |
| E5 | `PlanProposal.references_fit_proposal_bound` [goals/schemas.py:203-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L203-L204) |
| E6 | `PlanProposal.references_fit_proposal_bound` [goals/schemas.py:206-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L206-L207) [goals/public.py:1073-1074](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1073-L1074)  |
| E7 | `_lock_goal` [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401)  |
| E8 | `_replay_accepted_plan` [goals/public.py:867-872](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L867-L872)  |
| E9 | `_require_plan_acceptable` [goals/public.py:1016-1019](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1016-L1019)  |
| E10 | `_require_plan_acceptable` [goals/public.py:1020-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1020-L1025)  |
| E11 | `_require_plan_acceptable` [goals/public.py:1026-1031](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1026-L1031)  |
| E12 | `_require_plan_acceptable` [goals/public.py:1032-1033](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1032-L1033)  |
| E13 | `_check_plan_bounds` [goals/public.py:919-920](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L919-L920)  |
| E14 | `_check_plan_bounds` [goals/public.py:921-925](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L921-L925)  |
| E15 | `_check_plan_bounds` [goals/public.py:930-938](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L930-L938)  |
| E16 | `validate_entity_references_for_write` [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365)  |
| E17 | `require_active_goal_link` [goals/public.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L420-L421)  |
| E18 | `create_task_in_uow` [tasks/public.py:412-413](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L413)  |
| E19 | `create_task_in_uow` [tasks/public.py:415-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L415-L426)  |
| C1 | `GoalRead.references_fit_goal_bound` [goals/schemas.py:134-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L134-L136) |
| UC-GOA-01 | `acceptPlan` [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) |
