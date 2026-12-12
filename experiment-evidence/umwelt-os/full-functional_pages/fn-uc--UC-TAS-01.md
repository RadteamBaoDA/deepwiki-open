# UC-TAS-01: Accept plan proposal into goal tasks

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-TAS-01 [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)
- Goal: The system creates Task. [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)
- Actors: User (not determined) [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)
- Trigger: User (not determined) chooses "Accept plan" on Proposal review [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)
- Confidence: inferred [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)

> Note: +2 more in the rule catalogue [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)

## Main Flow

1. User (not determined) opens Proposal review and chooses "Accept plan". [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)
2. The system checks that the proposed due time includes a timezone offset. [goals/schemas.py:190-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L190-L193)
3. The system checks that the task index value stays within its allowed limit. [goals/schemas.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L163-L163)
4. The system checks whether the goal record exists. [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401)
5. The system checks that the proposal references no more than 100 unique entities before locking them. [goals/public.py:1073-1074](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1073-L1074)
6. The system validates the submitted task fields: the description is at most 10000 characters, the due time includes a timezone offset, the entity references contain at most 100 unique IDs, and the title is between 1 and 500 characters. [tasks/schemas.py:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L19-L19) [tasks/schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L31-L31)
7. The system creates the Task. [tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443)
8. The system calculates progress (completed milestones * 100.0 / total milestones, rounded to 1 decimal). [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)

## Alternative and Exception Flows

- The proposal is refused when its due time lacks a timezone offset, with the message 'proposal due_at must include a timezone offset'. [goals/schemas.py:190-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L190-L193)
- The request is refused when the goal cannot be found, because the goal is missing. [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401)
- The request is refused when the same proposal was already accepted with different content, with the message 'proposal_id was already accepted with different content'. [goals/public.py:867-872](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L867-L872)
- The accepted task list is refused when it exceeds 100 entries, with the message 'Accepted task manifest exceeds 100 entries'. [tasks/public.py:869-870](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L869-L870)
- If the condition is not met, the system shows "Plan proposals can only be accepted by an active goal". [goals/public.py:1016-1019](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1016-L1019)
- The proposal is refused when its expected revision differs from the goal's current revision, with the message 'Expected revision {proposal.expected_revision} but goal is at {goal.revision}'. [goals/public.py:1020-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1020-L1025)
- The request is refused when the goal's revision counter has reached the maximum safe integer limit, with the message 'Goal revision counter has reached the maximum safe integer limit'. [goals/public.py:1026-1031](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1026-L1031)
- The request is refused when the goal already retains 1000 accepted proposal manifests, with the message 'A goal may retain at most 1000 accepted proposal manifests'. [goals/public.py:1032-1033](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1032-L1033)
- The proposal is refused when the goal would hold more than 100 milestone, task, and entity references, with the message 'A goal may contain at most 100 milestone, task, and entity references'. [goals/public.py:919-920](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L919-L920)
- The proposal is refused when a milestone points to a task position that is not in this proposal, with the message 'milestone task_index must refer to a task in this proposal'. [goals/public.py:921-925](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L921-L925)
- The proposal is refused when a milestone ID is already present on this goal or is repeated within the proposal, with the message 'Proposal milestone ID is already present on this goal'. [goals/public.py:930-938](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L930-L938)
- The proposal is refused when it references more than 100 unique entities, with the message 'A proposal may reference at most 100 unique entities'. [goals/public.py:1073-1074](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1073-L1074)
- The proposal is refused when its entity references do not identify current canonical entities, with the message 'entity_ids must identify current canonical entities'. [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365)
- The proposal is refused when both a due date and a due time are supplied, with the message 'due_date and due_at are mutually exclusive'. [tasks/schemas.py:37-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L37-L38)
- If the condition is not met, the system shows "goal_id must identify an active goal owned by this account". [goals/public.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L420-L421)

## Postconditions

- The system creates the Task. [tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443)

## Business Rules

- BR-GEN-05: Description must be at most 10000 characters long [tasks/schemas.py:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L19-L19) [tasks/task-form.tsx:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L58-L58)
- BR-GEN-06: Due_at must include a timezone offset [tasks/schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L31-L31)
- BR-GEN-08: Entity_ids must contain at most 100 unique IDs [tasks/schemas.py:39-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L39-L40)
- BR-GEN-11: Invalid task materialization idempotency scope [tasks/public.py:412-412](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L412)
- BR-GEN-20: Invalid task materialization idempotency scope [tasks/public.py:412-412](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L412)
- BR-GEN-25: Milestone title must be between 1 and 500 characters long [goals/schemas.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L33-L33) [tasks/schemas.py:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L18-L18)
- BR-GEN-26: Milestone title must be between 1 and 500 characters long [goals/schemas.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L33-L33) [tasks/schemas.py:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L18-L18)
- BR-GEN-32: The condition of this rule could not be worded in business terms. [tasks/public.py:415-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L415-L426)
- BR-GEN-34: Requests are rejected with the message "entity_ids must identify current canonical entities" when the referenced entities cannot be looked up as current canonical entities. [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365)
- BR-GEN-39: The request is rejected with the message "goal_id must identify an active goal owned by this account" when the goal is missing for an active account. [goals/public.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L420-L421)
- BR-GEN-40: The request is rejected with the message "Goal revision counter has reached the maximum safe integer limit" when the goal's revision has reached the maximum allowed value. [goals/public.py:1026-1031](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1026-L1031) [goals/public.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L529-L534)
- BR-GEN-53: The condition of this rule could not be worded in business terms. [tasks/public.py:412-413](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L413)
- BR-GEN-56: A request is rejected when no matching record can be found. [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401)
- BR-GEN-58: A task cannot specify both a due date and a due time, and such a request fails with "due_date and due_at are mutually exclusive". [tasks/schemas.py:37-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L37-L38)
- BR-GOA-40: The item is marked as complete. [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)
- BR-TAS-10: Task index has a value limit [goals/schemas.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L163-L163)
- BR-TAS-13: A milestone is rejected with the message "milestone task_index must refer to a task in this proposal" when its task index is set but is at or beyond the number of tasks in the proposal. [goals/public.py:921-925](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L921-L925)
- BR-TAS-14: The request is rejected with the message "A proposal may reference at most 100 unique entities" when the entity lock set exceeds 100. [goals/public.py:1073-1074](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1073-L1074)
- BR-TAS-15: A goal may retain at most 1000 accepted proposal manifests, so a new manifest is rejected once the goal holds 1000 or more. [goals/public.py:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L905-L906) [goals/public.py:1032-1033](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1032-L1033)
- BR-TAS-16: "Proposal milestone ID is already present on this goal" is returned when proposal milestone IDs repeat within the proposal or match a milestone ID already on the goal. [goals/public.py:930-938](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L930-L938)
- BR-TAS-17: "Accepted task manifest exceeds 100 entries" is returned when a task manifest contains more than 100 task IDs. [tasks/public.py:869-870](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L869-L870)
- BR-TAS-19: A proposal that was already accepted cannot be accepted again with different content, and such a request fails with "proposal_id was already accepted with different content". [goals/public.py:867-872](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L867-L872)
- BR-TAS-20: A proposal is rejected with "Expected revision {proposal.expected_revision} but goal is at {goal.revision}" when its expected revision does not match the goal's current revision. [goals/public.py:1020-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1020-L1025)
- BR-TAS-23: A task proposal is rejected with the message "proposal due_at must include a timezone offset" when its due date has no timezone offset. [goals/schemas.py:190-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L190-L193)
- BR-TAS-26: A goal may contain at most 100 milestone, task, and entity references, and any addition that exceeds this limit is refused with the message "A goal may contain at most 100 milestone, task, and entity references". [goals/public.py:919-920](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L919-L920)
- BR-TAS-30: Plan proposals can be accepted only by an active goal, and the system rejects acceptance from any goal not in the active state with the message 'Plan proposals can only be accepted by an active goal.' [goals/public.py:1016-1019](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1016-L1019)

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
