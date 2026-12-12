# UC-TAS-01: Accept plan proposal

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-TAS-01 | The system creates Task. | User with workspace write access | User with workspace write access chooses "Accept plan" on Proposal review | inferred [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) |

- Side effects (conditional): Task [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Proposal review
  participant s1 as System
  participant d1 as Data Task
  a1->>u1: Accept plan
  u1->>s1: Accept plan proposal
  s1->>s1: checks task due at
  s1->>s1: validates the request
  s1->>s1: checks row
  s1->>d1: creates
  s1-->>u1: result
  break rejected
  s1-->>u1: proposal due_at must include a timezone…
  end
  break rejected
  s1-->>u1: Goal not found
  end
  break rejected
  s1-->>u1: Goal revision conflict. No new acceptan…
  end
  break rejected
  s1-->>u1: Accepted task manifest exceeds 100 entr…
  end
  Note over s1: 13 more exceptions: see table
```

[goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)

## Preconditions

- Requires workspace write. [goals/routes.py:171-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L171-L171)

## Main Flow

1. The user with workspace write access chooses Accept plan on the Proposal review screen. [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)
2. The system checks that the task due time includes a timezone offset and rejects the request if it does not. [goals/schemas.py:190-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L190-L193)
3. The system validates the incoming accept request. [goals/schemas.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L163-L163)
4. The system looks up the goal and rejects the request if the goal is not found. [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401)
5. The system checks that the request does not break this rule: A proposal may reference at most 100 unique entities. [goals/public.py:1073-1074](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1073-L1074)
6. The system checks that the proposal due time includes a timezone offset and that the entity IDs contain at most 100 unique IDs. [tasks/schemas.py:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L19-L19) [tasks/schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L31-L31)
7. The system recalculates completed at. [tasks/public.py:438-438](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L438-L438)
8. The system creates the Task. [tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443)
9. The system calculates the progress of the goal. [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "proposal due_at must include a timezone offset" when a proposed task has a due instant without a timezone offset [goals/schemas.py:190-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L190-L193) | proposal due_at must include a timezone offset |  | [BR-TAS-42](fn-rules--cap-81273fd8) |
| E2 | Rejected when the goal row is missing [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401)  | 404: Goal not found |  | [BR-GEN-91](fn-rules--cap-gen) |
| E3 | Rejected with "proposal_id was already accepted with different content" when the content fingerprint stored for the previous acceptance differs from the current fingerprint [goals/public.py:867-872](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L867-L872)  | 409: proposal_id was already accepted with different content | Goal revision conflict. No new acceptance was replayed; proposal and draft remain visible. [goals/proposal-review.tsx:117-117](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L117-L117) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-TAS-37](fn-rules--cap-81273fd8) |
| E4 | Rejected with "Accepted task manifest exceeds 100 entries" when the accepted task manifest contains more than 100 entries [tasks/public.py:869-870](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L869-L870)  | 422: Accepted task manifest exceeds 100 entries |  | [BR-TAS-33](fn-rules--cap-81273fd8) |
| E5 | Rejected with "Plan proposals can only be accepted by an active goal" when the goal's status is not "active" [goals/public.py:1016-1019](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1016-L1019)  | 409: Plan proposals can only be accepted by an active goal | Goal revision conflict. No new acceptance was replayed; proposal and draft remain visible. [goals/proposal-review.tsx:117-117](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L117-L117) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-TAS-52](fn-rules--cap-81273fd8) |
| E6 | Rejected with "Expected revision {proposal.expected_revision} but goal is at {goal.revision}" when the proposal's expected revision differs from the goal's current revision [goals/public.py:1020-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1020-L1025)  | 409: Expected revision {proposal.expected_revision} but goal is at {goal.revision} | Goal revision conflict. No new acceptance was replayed; proposal and draft remain visible. [goals/proposal-review.tsx:117-117](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L117-L117) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-TAS-38](fn-rules--cap-81273fd8) |
| E7 | Rejected with "Goal revision counter has reached the maximum safe integer limit" when the goal revision is at or above the maximum safe revision limit [goals/public.py:1026-1031](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1026-L1031)  | 409: Goal revision counter has reached the maximum safe integer limit | Goal revision conflict. No new acceptance was replayed; proposal and draft remain visible. [goals/proposal-review.tsx:117-117](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L117-L117) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-TAS-25](fn-rules--cap-81273fd8) |
| E8 | Rejected with "A goal may retain at most 1000 accepted proposal manifests" when the goal already retains 1000 or more accepted proposal manifests [goals/public.py:1032-1033](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1032-L1033)  | 422: A goal may retain at most 1000 accepted proposal manifests |  | [BR-TAS-31](fn-rules--cap-81273fd8) |
| E9 | Rejected with "A goal may contain at most 100 milestone, task, and entity references" when the total number of goal references is greater than 100 [goals/public.py:919-920](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L919-L920)  | 422: A goal may contain at most 100 milestone, task, and entity references |  | [BR-TAS-47](fn-rules--cap-81273fd8) |
| E10 | Rejected with "milestone task_index must refer to a task in this proposal" when any milestone refers to a task index that is outside the proposal's task list [goals/public.py:921-925](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L921-L925)  | 422: milestone task_index must refer to a task in this proposal |  | [BR-TAS-27](fn-rules--cap-81273fd8) |
| E11 | Rejected with "Proposal milestone ID is already present on this goal" when the proposal's milestone IDs contain duplicates or any proposal milestone ID is already present on the goal [goals/public.py:930-938](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L930-L938)  | 409: Proposal milestone ID is already present on this goal | Goal revision conflict. No new acceptance was replayed; proposal and draft remain visible. [goals/proposal-review.tsx:117-117](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L117-L117) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-TAS-32](fn-rules--cap-81273fd8) |
| E12 | Rejected with "A proposal may reference at most 100 unique entities" when the plan proposal references more than 100 unique entities [goals/public.py:1073-1074](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1073-L1074)  | 422: A proposal may reference at most 100 unique entities |  | [BR-TAS-28](fn-rules--cap-81273fd8) |
| E13 | Rejected with "entity_ids must identify current canonical entities" (condition: entities.get_entity_refs raises LookupError) [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365)  | 422: entity_ids must identify current canonical entities |  | [BR-GEN-55](fn-rules--cap-gen) |
| E14 | Rejected with "due_date and due_at are mutually exclusive" when both a due date and a due timestamp are set [tasks/schemas.py:37-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L37-L38) | due_date and due_at are mutually exclusive |  | [BR-TAS-39](fn-rules--cap-81273fd8) |
| E15 | Rejected with "goal_id must identify an active goal owned by this account" when no active goal owned by this account matches the given goal identifier [goals/public.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L420-L421)  | 422: goal_id must identify an active goal owned by this account |  | [BR-TAS-24](fn-rules--cap-81273fd8) |
| E16 | Rejected with "Invalid task materialization idempotency scope" when the payload's goal_id differs from the goal_id given, the idempotency key is empty, the key is longer than 128 characters, or the position is less than 0 or not less than 100 (only when `idempotency_key is not None`) [tasks/public.py:412-413](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L413)  | 422: Invalid task materialization idempotency scope |  | [BR-TAS-36](fn-rules--cap-81273fd8) |
| E17 | Rejected with "Server-generated accepted task ID is already occupied" when a task with the server-generated accepted task ID already exists in the workspace (only when `idempotency_key is not None`) [tasks/public.py:415-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L415-L426) | Server-generated accepted task ID is already occupied |  | [BR-TAS-23](fn-rules--cap-81273fd8) |


## Postconditions

- The system creates the Task. [tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443)

## Business Rules

[BR-GEN-55](fn-rules--cap-gen), [BR-GEN-91](fn-rules--cap-gen), [BR-GOA-24](fn-rules--cap-3f0d8680), [BR-TAS-02](fn-rules--cap-81273fd8), [BR-TAS-03](fn-rules--cap-81273fd8), [BR-TAS-06](fn-rules--cap-81273fd8), [BR-TAS-10](fn-rules--cap-81273fd8), [BR-TAS-14](fn-rules--cap-81273fd8), [BR-TAS-16](fn-rules--cap-81273fd8), [BR-TAS-18](fn-rules--cap-81273fd8), [BR-TAS-20](fn-rules--cap-81273fd8), [BR-TAS-23](fn-rules--cap-81273fd8), [BR-TAS-24](fn-rules--cap-81273fd8), [BR-TAS-25](fn-rules--cap-81273fd8), [BR-TAS-27](fn-rules--cap-81273fd8), [BR-TAS-28](fn-rules--cap-81273fd8), [BR-TAS-31](fn-rules--cap-81273fd8), [BR-TAS-32](fn-rules--cap-81273fd8), [BR-TAS-33](fn-rules--cap-81273fd8), [BR-TAS-36](fn-rules--cap-81273fd8), [BR-TAS-37](fn-rules--cap-81273fd8), [BR-TAS-38](fn-rules--cap-81273fd8), [BR-TAS-39](fn-rules--cap-81273fd8), [BR-TAS-42](fn-rules--cap-81273fd8), [BR-TAS-47](fn-rules--cap-81273fd8), [BR-TAS-52](fn-rules--cap-81273fd8), [BR-TAS-54](fn-rules--cap-81273fd8) [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365) [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401)

## Test Scenarios

- [Test Scenarios: Owner task and strategic goal planning](fn-tests--cap-81273fd8) [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)

## Traceability

| Item | Code |
|---|---|
| S1 | `acceptPlan` [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) |
| S2 | `PlanProposal.task_instants_are_aware` [goals/schemas.py:190-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L190-L193) |
| S3 | — [goals/schemas.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L163-L163) |
| S4 | `_lock_goal` [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401) |
| S5 | `accept_plan` [goals/public.py:1073-1074](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1073-L1074) |
| S6 | — [tasks/schemas.py:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L19-L19) [tasks/schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L31-L31) [tasks/schemas.py:39-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L39-L40) [tasks/schemas.py:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L18-L18) |
| S7 | `create_task_in_uow` [tasks/public.py:438-438](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L438-L438) |
| S8 | `create_task_in_uow` [tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443) |
| S9 | `_calculate_progress` [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302) |
| E1 | `PlanProposal.task_instants_are_aware` [goals/schemas.py:190-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L190-L193) |
| E2 | `_lock_goal` [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401)  |
| E3 | `_replay_accepted_plan` [goals/public.py:867-872](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L867-L872)  |
| E4 | `accepted_task_results` [tasks/public.py:869-870](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L869-L870)  |
| E5 | `_require_plan_acceptable` [goals/public.py:1016-1019](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1016-L1019)  |
| E6 | `_require_plan_acceptable` [goals/public.py:1020-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1020-L1025)  |
| E7 | `_require_plan_acceptable` [goals/public.py:1026-1031](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1026-L1031)  |
| E8 | `_require_plan_acceptable` [goals/public.py:1032-1033](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1032-L1033)  |
| E9 | `_check_plan_bounds` [goals/public.py:919-920](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L919-L920)  |
| E10 | `_check_plan_bounds` [goals/public.py:921-925](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L921-L925)  |
| E11 | `_check_plan_bounds` [goals/public.py:930-938](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L930-L938)  |
| E12 | `accept_plan` [goals/public.py:1073-1074](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1073-L1074)  |
| E13 | `validate_entity_references_for_write` [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365)  |
| E14 | `TaskCreate.due_fields_are_exclusive` [tasks/schemas.py:37-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L37-L38) |
| E15 | `require_active_goal_link` [goals/public.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L420-L421)  |
| E16 | `create_task_in_uow` [tasks/public.py:412-413](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L413)  |
| E17 | `create_task_in_uow` [tasks/public.py:415-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L415-L426) |
| UC-TAS-01 | `acceptPlan` [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) |
