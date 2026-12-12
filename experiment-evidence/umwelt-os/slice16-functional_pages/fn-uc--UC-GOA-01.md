# UC-GOA-01: Accept proposed goal plan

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
  u1->>s1: Accept proposed goal plan
  s1->>s1: checks task due at
  s1->>s1: checks
  s1->>s1: checks
  s1->>d1: reads
  opt may create Task
  s1->>d1: creates
  end
  s1->>d2: updates
  s1-->>u1: result
  break rejected
  s1-->>u1: proposal due_at must include a timezone…
  end
  break rejected
  s1-->>u1: Proposal milestone IDs must be unique
  end
  break rejected
  s1-->>u1: proposal due_date and due_at are mutual…
  end
  break rejected
  s1-->>u1: proposal entity_ids must contain at mos…
  end
  Note over s1: 16 more exceptions: see table
```

[goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)

## Preconditions

- Requires workspace write. [goals/routes.py:171-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L171-L171)

## Main Flow

1. The User with workspace write access chooses Accept plan on the Proposal review screen to accept the plan for the Goal. [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)
2. The system checks that the request does not break this rule: proposal due_at must include a timezone offset. [goals/schemas.py:190-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L190-L193)
3. The system checks that the request does not break this rule: Proposal milestone IDs must be unique. [goals/schemas.py:181-182](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L181-L182)
4. The system checks that the request does not break this rule: proposal due_date and due_at are mutually exclusive. [goals/schemas.py:194-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L194-L195)
5. The system checks that the due time includes a timezone offset and that the entity list contains at most 100 unique IDs. [goals/schemas.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L163-L163) [tasks/schemas.py:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L19-L19)
6. The system reads the Task. [tasks/public.py:416-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L416-L421)
7. The system recalculates completed at. [tasks/public.py:438-438](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L438-L438)
8. The system may create Task. [tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443)
9. The system updates the Goal. [goals/public.py:1089-1089](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1089-L1089)
10. The system calculates the progress. [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "proposal due_at must include a timezone offset" when the proposed task's due instant lacks a timezone offset [goals/schemas.py:190-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L190-L193) | 422: proposal due_at must include a timezone offset |  | [BR-GOA-86](fn-rules--cap-3f0d8680) |
| E2 | Rejected with "Proposal milestone IDs must be unique" when the proposal's explicit milestones contain duplicate milestone IDs [goals/schemas.py:181-182](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L181-L182) | 422: Proposal milestone IDs must be unique |  | [BR-GOA-62](fn-rules--cap-3f0d8680) |
| E3 | Rejected with "proposal due_date and due_at are mutually exclusive" when the proposed task sets both a due date and a due instant (also checked later at [tasks/schemas.py:37-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L37-L38)) [goals/schemas.py:194-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L194-L195) | 422: proposal due_date and due_at are mutually exclusive |  | [BR-GOA-85](fn-rules--cap-3f0d8680) |
| E4 | Rejected with "proposal entity_ids must contain at most 100 unique IDs" when a proposal task's entity IDs contain duplicates or number more than 100 (also checked later at [tasks/schemas.py:39-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L39-L40)) [goals/schemas.py:196-197](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L196-L197) | 422: proposal entity_ids must contain at most 100 unique IDs |  | [BR-GOA-66](fn-rules--cap-3f0d8680) |
| E5 | Rejected with "A proposal may contain at most 100 milestone and task references" when the proposal's milestones and tasks together exceed 100 references [goals/schemas.py:203-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L203-L204) | 422: A proposal may contain at most 100 milestone and task references |  | [BR-GOA-60](fn-rules--cap-3f0d8680) |
| E6 | The plan is rejected when the proposal may reference at most 100 unique entities and this limit is exceeded. [goals/schemas.py:206-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L206-L207) [goals/public.py:1073-1074](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1073-L1074) | 422: A proposal may reference at most 100 unique entities |  | [BR-GOA-53](fn-rules--cap-3f0d8680), [BR-GOA-52](fn-rules--cap-3f0d8680) |
| E7 | Rejected when the goal is not found [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401)  | 404: Goal not found |  | [BR-GOA-77](fn-rules--cap-3f0d8680) |
| E8 | Rejected with "proposal_id was already accepted with different content" (HTTP 409) when the stored content fingerprint for the proposal differs from the submitted fingerprint [goals/public.py:867-872](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L867-L872)  | 409: proposal_id was already accepted with different content | Goal revision conflict. No new acceptance was replayed; proposal and draft remain visible. [goals/proposal-review.tsx:117-117](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L117-L117) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-GOA-75](fn-rules--cap-3f0d8680) |
| E9 | Rejected with "Accepted task manifest exceeds 100 entries" (HTTP 422) when the accepted task manifest exceeds 100 entries [tasks/public.py:869-870](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L869-L870)  | 422: Accepted task manifest exceeds 100 entries |  | [BR-GOA-69](fn-rules--cap-3f0d8680) |
| E10 | Rejected with "Plan proposals can only be accepted by an active goal" (HTTP 409) when the goal status is not "active" [goals/public.py:1016-1019](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1016-L1019)  | 409: Plan proposals can only be accepted by an active goal | Goal revision conflict. No new acceptance was replayed; proposal and draft remain visible. [goals/proposal-review.tsx:117-117](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L117-L117) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-GOA-99](fn-rules--cap-3f0d8680) |
| E11 | Rejected with "Expected revision {proposal.expected_revision} but goal is at {goal.revision}" (HTTP 409) when the proposal's expected revision differs from the goal's current revision [goals/public.py:1020-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1020-L1025)  | 409: Expected revision {proposal.expected_revision} but goal is at {goal.revision} | Goal revision conflict. No new acceptance was replayed; proposal and draft remain visible. [goals/proposal-review.tsx:117-117](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L117-L117) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-GOA-76](fn-rules--cap-3f0d8680) |
| E12 | Rejected with "Goal revision counter has reached the maximum safe integer limit" when the goal's revision counter has reached the maximum safe limit (shown as "Goal revision counter has reached the maximum safe integer limit" on UC-GOA-05) (shown as "Goal revision counter has reached the maximum safe integer limit" on UC-GOA-07) (shown as "Goal revision counter has reached the maximum safe integer limit" on UC-GOA-08) (shown as "Goal revision counter has reached the maximum safe integer limit" on UC-GOA-01) [goals/public.py:1026-1031](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1026-L1031)  | 409: Goal revision counter has reached the maximum safe integer limit | Goal revision conflict. No new acceptance was replayed; proposal and draft remain visible. [goals/proposal-review.tsx:117-117](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L117-L117) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-GOA-47](fn-rules--cap-3f0d8680) |
| E13 | Rejected with "A goal may retain at most 1000 accepted proposal manifests" (HTTP 422) when the goal already holds at least 1000 accepted proposal manifests [goals/public.py:1032-1033](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1032-L1033)  | 422: A goal may retain at most 1000 accepted proposal manifests |  | [BR-GOA-56](fn-rules--cap-3f0d8680) |
| E14 | Rejected with "A goal may contain at most 100 milestone, task, and entity references" (HTTP 422) when the total of milestone, task and entity references exceeds 100 [goals/public.py:919-920](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L919-L920)  | 422: A goal may contain at most 100 milestone, task, and entity references |  | [BR-GOA-91](fn-rules--cap-3f0d8680) |
| E15 | Rejected with "milestone task_index must refer to a task in this proposal" (HTTP 422) when any milestone points to a task index beyond the proposal's task list [goals/public.py:921-925](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L921-L925)  | 422: milestone task_index must refer to a task in this proposal |  | [BR-GOA-50](fn-rules--cap-3f0d8680) |
| E16 | Rejected with "Proposal milestone ID is already present on this goal" (HTTP 409) when the proposal's milestone IDs repeat, or any of them already exists on the goal [goals/public.py:930-938](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L930-L938)  | 409: Proposal milestone ID is already present on this goal | Goal revision conflict. No new acceptance was replayed; proposal and draft remain visible. [goals/proposal-review.tsx:117-117](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L117-L117) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-GOA-63](fn-rules--cap-3f0d8680) |
| E17 | Rejected with "entity_ids must identify current canonical entities" (HTTP 422) (condition: entities.get_entity_refs raises LookupError) [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365)  | 422: entity_ids must identify current canonical entities |  | [BR-GOA-42](fn-rules--cap-3f0d8680) |
| E18 | Rejected with "goal_id must identify an active goal owned by this account" (HTTP 422) when no active goal with the given id exists in this account's workspace Normally pre-empted by E10. [goals/public.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L420-L421)  | 422: goal_id must identify an active goal owned by this account |  | [BR-GOA-45](fn-rules--cap-3f0d8680) |
| E19 | Rejected with "Invalid task materialization idempotency scope" (HTTP 422) when the goal in the payload differs from the goal being accepted, the idempotency key is empty or longer than 128 characters, or the position is not at least 0 and below 100 (only when `idempotency_key is not None`) [tasks/public.py:412-413](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L413)  | 422: Invalid task materialization idempotency scope |  | [BR-GOA-74](fn-rules--cap-3f0d8680) |
| E20 | Rejected with "Server-generated accepted task ID is already occupied" when a task already exists with the server-generated task ID in this workspace (only when `idempotency_key is not None`) [tasks/public.py:415-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L415-L426) | Server-generated accepted task ID is already occupied |  | [BR-GOA-41](fn-rules--cap-3f0d8680) |

### Consistency checks on stored data

| # | When | Result | Rule |
|---|---|---|---|
| C1 | Rejected with "A goal may contain at most 100 milestone, task, and entity references" when the goal's milestone, linked task and entity references together exceed 100 [goals/schemas.py:134-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L134-L136) | A goal may contain at most 100 milestone, task, and entity references | [BR-GOA-58](fn-rules--cap-3f0d8680) |
| C2 | Rejected with "due_at must include a timezone offset" when the due date is provided without a timezone offset [tasks/schemas.py:30-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L30-L31) | due_at must include a timezone offset | [BR-GOA-92](fn-rules--cap-3f0d8680) |


## Postconditions

- The system may create Task. [tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443)
- The system updates the Goal. [goals/public.py:1089-1089](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1089-L1089)

## Business Rules

[BR-GOA-02](fn-rules--cap-3f0d8680), [BR-GOA-03](fn-rules--cap-3f0d8680), [BR-GOA-07](fn-rules--cap-3f0d8680), [BR-GOA-101](fn-rules--cap-3f0d8680), [BR-GOA-106](fn-rules--cap-3f0d8680), [BR-GOA-11](fn-rules--cap-3f0d8680), [BR-GOA-18](fn-rules--cap-3f0d8680), [BR-GOA-21](fn-rules--cap-3f0d8680), [BR-GOA-25](fn-rules--cap-3f0d8680), [BR-GOA-29](fn-rules--cap-3f0d8680), [BR-GOA-41](fn-rules--cap-3f0d8680), [BR-GOA-42](fn-rules--cap-3f0d8680), [BR-GOA-45](fn-rules--cap-3f0d8680), [BR-GOA-47](fn-rules--cap-3f0d8680), [BR-GOA-50](fn-rules--cap-3f0d8680), [BR-GOA-52](fn-rules--cap-3f0d8680), [BR-GOA-53](fn-rules--cap-3f0d8680), [BR-GOA-56](fn-rules--cap-3f0d8680), [BR-GOA-58](fn-rules--cap-3f0d8680), [BR-GOA-60](fn-rules--cap-3f0d8680), [BR-GOA-62](fn-rules--cap-3f0d8680), [BR-GOA-63](fn-rules--cap-3f0d8680), [BR-GOA-64](fn-rules--cap-3f0d8680), [BR-GOA-66](fn-rules--cap-3f0d8680), [BR-GOA-69](fn-rules--cap-3f0d8680), [BR-GOA-74](fn-rules--cap-3f0d8680), [BR-GOA-75](fn-rules--cap-3f0d8680), [BR-GOA-76](fn-rules--cap-3f0d8680), [BR-GOA-77](fn-rules--cap-3f0d8680), [BR-GOA-78](fn-rules--cap-3f0d8680), [BR-GOA-85](fn-rules--cap-3f0d8680), [BR-GOA-86](fn-rules--cap-3f0d8680), [BR-GOA-91](fn-rules--cap-3f0d8680), [BR-GOA-92](fn-rules--cap-3f0d8680), [BR-GOA-99](fn-rules--cap-3f0d8680) [tasks/schemas.py:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L19-L19) [tasks/task-form.tsx:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L58-L58)

## Test Scenarios

- [Test Scenarios: Goal and task planning](fn-tests--cap-3f0d8680) [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)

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
| E9 | `accepted_task_results` [tasks/public.py:869-870](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L869-L870)  |
| E10 | `_require_plan_acceptable` [goals/public.py:1016-1019](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1016-L1019)  |
| E11 | `_require_plan_acceptable` [goals/public.py:1020-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1020-L1025)  |
| E12 | `_require_plan_acceptable` [goals/public.py:1026-1031](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1026-L1031)  |
| E13 | `_require_plan_acceptable` [goals/public.py:1032-1033](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1032-L1033)  |
| E14 | `_check_plan_bounds` [goals/public.py:919-920](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L919-L920)  |
| E15 | `_check_plan_bounds` [goals/public.py:921-925](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L921-L925)  |
| E16 | `_check_plan_bounds` [goals/public.py:930-938](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L930-L938)  |
| E17 | `validate_entity_references_for_write` [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365)  |
| E18 | `require_active_goal_link` [goals/public.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L420-L421)  |
| E19 | `create_task_in_uow` [tasks/public.py:412-413](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L413)  |
| E20 | `create_task_in_uow` [tasks/public.py:415-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L415-L426) |
| C1 | `GoalRead.references_fit_goal_bound` [goals/schemas.py:134-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L134-L136) |
| C2 | `TaskCreate.due_at_must_be_aware` [tasks/schemas.py:30-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L30-L31) |
| UC-GOA-01 | `acceptPlan` [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) |
