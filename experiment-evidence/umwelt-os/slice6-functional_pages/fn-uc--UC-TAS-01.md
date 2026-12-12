# UC-TAS-01: Accept plan proposal into tasks

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-TAS-01 [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)
- Goal: The system creates Task. [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)
- Actors: User (not determined) [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)
- Trigger: User (not determined) chooses "Accept plan" on Proposal review [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)
- Side effects (conditional): Task [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)
- Confidence: inferred [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)

> Note: +2 more in the rule catalogue [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)

## Preconditions

- Requires workspace write. [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)

## Main Flow

1. User (not determined) opens Proposal review and chooses "Accept plan". [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)
2. The system checks that the proposal's due date and time include a timezone offset. [goals/schemas.py:190-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L190-L193)
3. The system checks that the task index stays within its value limit. [goals/schemas.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L163-L163)
4. The system checks whether the requested goal record exists and stops if it is empty. [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401)
5. The system checks that the proposal references at most 100 unique entities before locking them. [goals/public.py:1073-1074](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1073-L1074)
6. The system checks that the description is at most 10000 characters long, the due time includes a timezone offset, entity references contain at most 100 unique IDs, and the title is between 1 and 500 characters long. [tasks/schemas.py:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L19-L19) [tasks/schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L31-L31)
7. The system creates a Task record for each accepted item. [tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443)
8. The system calculates progress (completed milestones * 100.0 / total milestones, rounded to 1 decimal). [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)

## Alternative and Exception Flows

- The system rejects the plan with "proposal due_at must include a timezone offset" when the due date and time has no timezone offset. [goals/schemas.py:190-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L190-L193)
- If the condition is not met, the request is rejected (goal missing). [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401)
- The system rejects the proposal with "proposal_id was already accepted with different content" when a previously accepted proposal is resubmitted with different content. [goals/public.py:867-872](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L867-L872)
- The system rejects the request with "Accepted task manifest exceeds 100 entries" when more than 100 task IDs are listed. [tasks/public.py:869-870](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L869-L870)
- If the condition is not met, the system shows "Plan proposals can only be accepted by an active goal". [goals/public.py:1016-1019](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1016-L1019)
- The system rejects the proposal with "Expected revision {proposal.expected_revision} but goal is at {goal.revision}" when the expected revision does not match the goal's current revision. [goals/public.py:1020-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1020-L1025)
- The system rejects the proposal with "Goal revision counter has reached the maximum safe integer limit" when the goal revision has reached its maximum. [goals/public.py:1026-1031](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1026-L1031)
- The system rejects the proposal with "A goal may retain at most 1000 accepted proposal manifests" when the goal already holds 1000 or more accepted proposal manifests. [goals/public.py:1032-1033](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1032-L1033)
- The system rejects the proposal with "A goal may contain at most 100 milestone, task, and entity references" when the total number of references exceeds 100. [goals/public.py:919-920](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L919-L920)
- The system rejects the proposal with "milestone task_index must refer to a task in this proposal" when a milestone points to a task outside the proposal. [goals/public.py:921-925](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L921-L925)
- The system rejects the proposal with "Proposal milestone ID is already present on this goal" when a milestone ID duplicates one already on the goal. [goals/public.py:930-938](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L930-L938)
- The system rejects the proposal with "A proposal may reference at most 100 unique entities" when it references more than 100 unique entities. [goals/public.py:1073-1074](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1073-L1074)
- The system rejects the proposal with "entity_ids must identify current canonical entities" when an entity reference cannot be found as a current entity. [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365)
- The system rejects the task with "due_date and due_at are mutually exclusive" when both a due date and a due time are provided. [tasks/schemas.py:37-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L37-L38)
- If the condition is not met, the system shows "goal_id must identify an active goal owned by this account". [goals/public.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L420-L421)

## Postconditions

- The system creates a Task record for each accepted item. [tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443)

## Business Rules

- BR-GEN-08: Description must be at most 10000 characters long [tasks/schemas.py:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L19-L19) [tasks/task-form.tsx:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L58-L58)
- BR-GEN-10: Due_at must include a timezone offset [tasks/schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L31-L31)
- BR-GEN-12: Entity_ids must contain at most 100 unique IDs [tasks/schemas.py:39-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L39-L40)
- BR-GEN-123: The state is calculated as complete for the update goal, create goal, accept plan Task, create task, and View/Search Goal operations. [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)
- BR-GEN-34: Milestone title must be between 1 and 500 characters long [tasks/schemas.py:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L18-L18)
- BR-GEN-37: Milestone title must be between 1 and 500 characters long [tasks/schemas.py:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L18-L18)
- BR-GEN-59: Rejected with "entity_ids must identify current canonical entities" when looking up the entity references raises a lookup error [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365)
- BR-GEN-97: Rejected when the target record is not found [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401)
- BR-GEN-99: Rejected with "due_date and due_at are mutually exclusive" when both a due date and a due time are set [tasks/schemas.py:37-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L37-L38)
- BR-TAS-07: Invalid task materialization idempotency scope [tasks/public.py:412-412](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L412)
- BR-TAS-11: Invalid task materialization idempotency scope [tasks/public.py:412-412](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L412)
- BR-TAS-13: Task index has a value limit [goals/schemas.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L163-L163)
- BR-TAS-17: Rejected with "Server-generated accepted task ID is already occupied" when a matching task already exists [tasks/public.py:415-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L415-L426)
- BR-TAS-18: Rejected with "goal_id must identify an active goal owned by this account" when no goal in the active state is found [goals/public.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L420-L421)
- BR-TAS-19: Rejected with "Goal revision counter has reached the maximum safe integer limit" when the goal's revision is greater than or equal to the maximum allowed revision [goals/public.py:1026-1031](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1026-L1031) [goals/public.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L529-L534)
- BR-TAS-21: Rejected with "milestone task_index must refer to a task in this proposal" when an item has a task index that is set and is greater than or equal to the number of tasks in the proposal [goals/public.py:921-925](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L921-L925)
- BR-TAS-22: Rejected with "A proposal may reference at most 100 unique entities" when the number of entity locks is greater than 100 [goals/public.py:1073-1074](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1073-L1074)
- BR-TAS-24: Rejected with "A goal may retain at most 1000 accepted proposal manifests" when the manifest has 1000 or more entries [goals/public.py:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L905-L906) [goals/public.py:1032-1033](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1032-L1033)
- BR-TAS-25: Rejected with "Proposal milestone ID is already present on this goal" when the proposal milestone IDs contain duplicates or any further check in the expression holds [goals/public.py:930-938](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L930-L938)
- BR-TAS-26: Rejected with "Accepted task manifest exceeds 100 entries" when the task IDs number more than 100 [tasks/public.py:869-870](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L869-L870)
- BR-TAS-28: Rejected with "Invalid task materialization idempotency scope" [tasks/public.py:412-413](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L413)
- BR-TAS-29: Rejected with "proposal_id was already accepted with different content" when the content fingerprint recorded for the previous version differs from the current fingerprint [goals/public.py:867-872](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L867-L872)
- BR-TAS-30: Rejected with "Expected revision {proposal.expected_revision} but goal is at {goal.revision}" when the expected revision in the proposal does not match the current revision of the goal [goals/public.py:1020-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1020-L1025)
- BR-TAS-33: Rejected with "proposal due_at must include a timezone offset" when the task's due time has no timezone information, or its UTC offset is undefined [goals/schemas.py:190-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L190-L193)
- BR-TAS-36: Rejected with "A goal may contain at most 100 milestone, task, and entity references" when the total number of references is greater than 100 [goals/public.py:919-920](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L919-L920)
- BR-TAS-39: Rejected with "Plan proposals can only be accepted by an active goal" when the goal is not in the active state [goals/public.py:1016-1019](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1016-L1019)

## Screens

- Proposal review [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)

## Test Scenarios

- [Test Scenarios: Owner task management](fn-tests--cap-81273fd8) [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)

## Open Questions

- +2 more in the rule catalogue [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)

## Traceability

| Item | Code |
|---|---|
| S1 | `acceptPlan` [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) |
| S2 | `PlanProposal.task_instants_are_aware` [goals/schemas.py:190-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L190-L193) |
| S3 | — [goals/schemas.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L163-L163) |
| S4 | `_lock_goal` [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401) |
| S5 | `accept_plan` [goals/public.py:1073-1074](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1073-L1074) |
| S6 | — [tasks/schemas.py:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L19-L19) [tasks/schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L31-L31) [tasks/schemas.py:39-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L39-L40) [tasks/schemas.py:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L18-L18) |
| S7 | `create_task_in_uow` [tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443) |
| S8 | `_calculate_progress` [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302) |
| E1 | `PlanProposal.task_instants_are_aware` [goals/schemas.py:190-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L190-L193) |
| E2 | `_lock_goal` [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401) |
| E3 | `_replay_accepted_plan` [goals/public.py:867-872](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L867-L872) |
| E4 | `accepted_task_results` [tasks/public.py:869-870](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L869-L870) |
| E5 | `_require_plan_acceptable` [goals/public.py:1016-1019](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1016-L1019) |
| E6 | `_require_plan_acceptable` [goals/public.py:1020-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1020-L1025) |
| E7 | `_require_plan_acceptable` [goals/public.py:1026-1031](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1026-L1031) |
| E8 | `_require_plan_acceptable` [goals/public.py:1032-1033](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1032-L1033) |
| E9 | `_check_plan_bounds` [goals/public.py:919-920](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L919-L920) |
| E10 | `_check_plan_bounds` [goals/public.py:921-925](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L921-L925) |
| E11 | `_check_plan_bounds` [goals/public.py:930-938](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L930-L938) |
| E12 | `accept_plan` [goals/public.py:1073-1074](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1073-L1074) |
| E13 | `validate_entity_references_for_write` [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365) |
| E14 | `TaskCreate.due_fields_are_exclusive` [tasks/schemas.py:37-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L37-L38) |
| E15 | `require_active_goal_link` [goals/public.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L420-L421) |
| UC-TAS-01 | `acceptPlan` [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) |
