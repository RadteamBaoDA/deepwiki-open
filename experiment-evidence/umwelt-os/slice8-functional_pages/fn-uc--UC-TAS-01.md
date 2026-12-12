# UC-TAS-01: Accept plan proposal to create goal tasks

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-TAS-01 [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)
- Goal: The system creates Task. [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)
- Actors: User (not determined) [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)
- Trigger: User (not determined) chooses "Accept plan" on Proposal review [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)
- Side effects (conditional): Task [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)
- Confidence: inferred [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)

> Note: +1 more in the rule catalogue [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)

## Preconditions

- Requires workspace write. [goals/routes.py:171-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L171-L171)

## Main Flow

1. The user chooses Accept plan on the Proposal review screen to accept the plan as a task. [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)
2. The system checks that the proposed due date includes a timezone offset. [goals/schemas.py:190-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L190-L193)
3. The system validates the incoming acceptance request. [goals/schemas.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L163-L163)
4. The system confirms that the target goal record exists and can be locked for update. [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401)
5. The system checks that the proposal references no more than 100 unique entities and locks those entities before creating tasks. [goals/public.py:1073-1074](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1073-L1074)
6. The system checks that the request has a due date with a timezone offset and no more than 100 unique entity IDs. [tasks/schemas.py:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L19-L19) [tasks/schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L31-L31)
7. The system calculates the completion time for the accepted task. [tasks/public.py:438-438](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L438-L438)
8. The system creates the Task record for the accepted plan. [tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443)
9. The system calculates the progress of the goal after the new task is added. [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)

## Alternative and Exception Flows

- The system rejects the proposal with the message "proposal due_at must include a timezone offset" when the due date has no timezone information. [goals/schemas.py:190-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L190-L193)
- The system rejects the request with the message "proposal_id was already accepted with different content" when the same proposal was previously accepted with different content. [goals/public.py:867-872](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L867-L872)
- The system rejects the request with the message "Accepted task manifest exceeds 100 entries" when more than 100 accepted task IDs are listed. [tasks/public.py:869-870](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L869-L870)
- If the condition is not met, the system shows "Plan proposals can only be accepted by an active goal". [goals/public.py:1016-1019](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1016-L1019)
- The system rejects the request with the message "Expected revision {proposal.expected_revision} but goal is at {goal.revision}" when the proposal was based on an outdated goal revision. [goals/public.py:1020-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1020-L1025)
- The system rejects the request with the message "Goal revision counter has reached the maximum safe integer limit" when the goal revision counter is exhausted. [goals/public.py:1026-1031](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1026-L1031)
- The system rejects the request with the message "A goal may retain at most 1000 accepted proposal manifests" when the goal already holds 1000 accepted proposal manifests. [goals/public.py:1032-1033](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1032-L1033)
- The system rejects the request with the message "A goal may contain at most 100 milestone, task, and entity references" when the total of milestone, task, and entity references would exceed 100. [goals/public.py:919-920](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L919-L920)
- The system rejects the request with the message "milestone task_index must refer to a task in this proposal" when a milestone points to a task that is not part of the proposal. [goals/public.py:921-925](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L921-L925)
- The system rejects the proposal when a proposed milestone ID is already present on the goal or appears more than once in the proposal. [goals/public.py:930-938](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L930-L938)
- The system rejects the request with the message "A proposal may reference at most 100 unique entities" when the proposal references more than 100 unique entities. [goals/public.py:1073-1074](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1073-L1074)
- The system rejects the request with the message "entity_ids must identify current canonical entities" when an entity reference cannot be found as a current entity. [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365)
- The system rejects the request with the message "due_date and due_at are mutually exclusive" when both a due date and a due time are provided. [tasks/schemas.py:37-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L37-L38)
- If the condition is not met, the system shows "goal_id must identify an active goal owned by this account". [goals/public.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L420-L421)
- The system rejects the request with the message "Invalid task materialization idempotency scope" when the idempotency key does not match the goal, is empty, is longer than 128 characters, or has a position outside the allowed range. (only when `idempotency_key is not None`) [tasks/public.py:412-413](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L413)
- Internal checks: BR-GEN-72 [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401)

## Postconditions

- The system creates the Task record for the accepted plan. [tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443)

## Business Rules

- BR-GEN-49: Rejected with "entity_ids must identify current canonical entities" (condition: entities.get_entity_refs raises LookupError) [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365)
- BR-GEN-72: Rejected when the goal row cannot be found for the workspace [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401)
- BR-GOA-24: No calculation logic is specified for this rule. [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)
- BR-TAS-02: Description must be at most 10000 characters long [tasks/schemas.py:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L19-L19) [tasks/task-form.tsx:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L58-L58)
- BR-TAS-03: Due_at must include a timezone offset [tasks/schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L31-L31)
- BR-TAS-06: Entity_ids must contain at most 100 unique IDs [tasks/schemas.py:39-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L39-L40)
- BR-TAS-10: Invalid task materialization idempotency scope [tasks/public.py:412-412](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L412)
- BR-TAS-14: Invalid task materialization idempotency scope [tasks/public.py:412-412](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L412)
- BR-TAS-16: Proposal milestone task index has a value limit [goals/schemas.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L163-L163)
- BR-TAS-18: Task title must be between 1 and 500 characters long [tasks/schemas.py:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L18-L18)
- BR-TAS-20: Task title must be between 1 and 500 characters long [tasks/schemas.py:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L18-L18)
- BR-TAS-23: Rejected with "Server-generated accepted task ID is already occupied" when a task with the server-generated ID already exists in the caller's workspace (only when `idempotency_key is not None`) [tasks/public.py:415-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L415-L426)
- BR-TAS-24: Rejected with "goal_id must identify an active goal owned by this account" [goals/public.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L420-L421)
- BR-TAS-25: Rejected with "Goal revision counter has reached the maximum safe integer limit" when the goal revision counter is at or above the maximum revision limit [goals/public.py:1026-1031](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1026-L1031) [goals/public.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L529-L534)
- BR-TAS-27: Rejected with "milestone task_index must refer to a task in this proposal" when any milestone's task index points to a position beyond the last task in the proposal [goals/public.py:921-925](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L921-L925)
- BR-TAS-28: Rejected with "A proposal may reference at most 100 unique entities" when the number of unique entities referenced by the proposal exceeds 100 [goals/public.py:1073-1074](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1073-L1074)
- BR-TAS-31: Rejected with "A goal may retain at most 1000 accepted proposal manifests" when the goal already holds at least 1000 accepted proposal manifests [goals/public.py:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L905-L906) [goals/public.py:1032-1033](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1032-L1033)
- BR-TAS-32: Rejected with "Proposal milestone ID is already present on this goal" when the proposal's milestone IDs contain a duplicate or any of them already appears among the goal's milestones [goals/public.py:930-938](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L930-L938)
- BR-TAS-33: Rejected with "Accepted task manifest exceeds 100 entries" when the accepted task manifest contains more than 100 task IDs [tasks/public.py:869-870](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L869-L870)
- BR-TAS-36: Rejected with "Invalid task materialization idempotency scope" when the payload's goal differs from the scoped goal, the idempotency key is empty or longer than 128 characters, or the position is below 0 or at least 100 (only when `idempotency_key is not None`) [tasks/public.py:412-413](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L413)
- BR-TAS-37: Rejected with "proposal_id was already accepted with different content" when the stored content hash for the proposal differs from the submitted content fingerprint [goals/public.py:867-872](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L867-L872)
- BR-TAS-38: Rejected with "Expected revision {proposal.expected_revision} but goal is at {goal.revision}" when the proposal's expected revision differs from the goal's current revision [goals/public.py:1020-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1020-L1025)
- BR-TAS-39: Rejected with "due_date and due_at are mutually exclusive" when both a due date and a due time are set [tasks/schemas.py:37-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L37-L38)
- BR-TAS-42: Rejected with "proposal due_at must include a timezone offset" when the task has a due instant that lacks a timezone offset [goals/schemas.py:190-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L190-L193)
- BR-TAS-47: Rejected with "A goal may contain at most 100 milestone, task, and entity references" when the total of milestone, task, and entity references exceeds 100 [goals/public.py:919-920](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L919-L920)
- BR-TAS-52: Rejected with "Plan proposals can only be accepted by an active goal" when the goal's status is anything other than active [goals/public.py:1016-1019](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1016-L1019)
- BR-TAS-54: No calculation logic is specified for this rule. [tasks/public.py:438-438](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L438-L438)

## Screens

- Proposal review [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)

## Test Scenarios

- [Test Scenarios: Owner task and goal management](fn-tests--cap-81273fd8) [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)

## Open Questions

- +1 more in the rule catalogue [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)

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
| E2 | `_replay_accepted_plan` [goals/public.py:867-872](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L867-L872) |
| E3 | `accepted_task_results` [tasks/public.py:869-870](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L869-L870) |
| E4 | `_require_plan_acceptable` [goals/public.py:1016-1019](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1016-L1019) |
| E5 | `_require_plan_acceptable` [goals/public.py:1020-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1020-L1025) |
| E6 | `_require_plan_acceptable` [goals/public.py:1026-1031](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1026-L1031) |
| E7 | `_require_plan_acceptable` [goals/public.py:1032-1033](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1032-L1033) |
| E8 | `_check_plan_bounds` [goals/public.py:919-920](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L919-L920) |
| E9 | `_check_plan_bounds` [goals/public.py:921-925](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L921-L925) |
| E10 | `_check_plan_bounds` [goals/public.py:930-938](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L930-L938) |
| E11 | `accept_plan` [goals/public.py:1073-1074](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1073-L1074) |
| E12 | `validate_entity_references_for_write` [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365) |
| E13 | `TaskCreate.due_fields_are_exclusive` [tasks/schemas.py:37-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L37-L38) |
| E14 | `require_active_goal_link` [goals/public.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L420-L421) |
| E15 | `create_task_in_uow` [tasks/public.py:412-413](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L413) |
| UC-TAS-01 | `acceptPlan` [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) |
