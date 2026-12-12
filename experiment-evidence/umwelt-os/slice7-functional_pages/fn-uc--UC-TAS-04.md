# UC-TAS-04: Mark task state

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-TAS-04 [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)
- Goal: The system updates Task. [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)
- Actors: User (not determined) [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)
- Trigger: User (not determined) chooses "Mark {title} {state}" on Task list [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)
- Side effects (conditional): Goal [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)
- Confidence: inferred [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)

> Note: +1 more in the rule catalogue [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)

## Preconditions

- Requires workspace write. [tasks/routes.py:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L159-L159)

## Main Flow

1. User (not determined) opens Task list and chooses "Mark {title} {state}". [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)
2. The system checks that the task update changes at least one field besides the expected revision. [tasks/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L71)
3. The system checks the incoming request. [tasks/schemas.py:57-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L57-L57) [tasks/schemas.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L49-L49)
4. The system reads the linked Goal. [goals/public.py:436-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L436-L447)
5. The system checks that the task is still available for update. [tasks/public.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L599-L600)
6. The system checks that the due date and due time are not both set. [tasks/public.py:613-614](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L613-L614)
7. The system recalculates task completed at. [tasks/public.py:516-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L516-L520)
8. The system updates the Task. [tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639)
9. The system calculates the goal progress. [goals/public.py:525-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L525-L525) [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)
10. The system may update the Goal with the recalculated progress. [goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537)

## Alternative and Exception Flows

- If the update contains no change besides the expected revision, the system rejects it with the message "task patch must contain at least one mutation field". [tasks/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L71)
- If the task cannot be found for this account or has been deleted, the system rejects the update as task missing. [tasks/public.py:537-544](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L537-L544)
- If the task would link to more than two goals or to the same goal twice, the system rejects it with the message "A task mutation may link at most two distinct goals". [goals/public.py:432-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L432-L433)
- If a linked goal is missing or belongs to another owner, the system rejects it with the message "Goal link is missing or foreign". [goals/public.py:449-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L449-L450)
- If the task is not found, the system rejects the update as task missing. [tasks/public.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L599-L600)
- If the task's goal link changed during the update, the system rejects it with the message "Task link changed during update". [tasks/public.py:553-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L553-L554)
- If the expected revision does not match the task's current revision, the system rejects it with the message "Expected revision {expected_revision} but task is at {task.revision}". [tasks/public.py:555-560](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L555-L560)
- If the task revision has reached the maximum safe integer limit, the system rejects the update with the message "Task revision counter has reached the maximum safe integer limit". [tasks/public.py:561-566](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L561-L566)
- If both a due date and a due time are set, the system rejects the update with the message "due_date and due_at are mutually exclusive". [tasks/public.py:613-614](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L613-L614)
- If the condition is not met, the system shows "goal_id must identify an active goal owned by this account". [goals/public.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L420-L421)
- If the referenced entities are not current canonical entities, the system rejects it with the message "entity_ids must identify current canonical entities". [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365)
- If the title is cleared, the system rejects it with the message "title cannot be cleared". [tasks/public.py:626-627](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L626-L627)
- If the condition is not met, the system shows "completed_at is only valid for a done task". [tasks/public.py:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L628-L629)
- If more than two goals would need progress reconciliation, the system rejects it with the message "Task progress reconciliation is bounded to two goals". [goals/public.py:497-498](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L497-L498)
- If more than 100 task IDs are requested or any ID is repeated, the system rejects the lookup with the message "Linked task lookup requires at most 100 unique IDs". [tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917)

## Postconditions

- The system updates the Task. [tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639)
- The system may update the Goal with the recalculated progress. [goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537)

## Business Rules

- BR-GEN-33: Rejected with "title cannot be cleared" when the title is included in the fields to update but no title value is provided [goals/public.py:669-670](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L669-L670) [tasks/public.py:626-627](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L626-L627)
- BR-GEN-49: Rejected with "entity_ids must identify current canonical entities" when one or more referenced entities cannot be resolved [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365)
- BR-GEN-56: Rejected with "Linked task lookup requires at most 100 unique IDs" when the task ids number more than 100 or contain duplicate values [tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917)
- BR-GOA-23: Deleting a task, updating a goal, marking a task, updating a task, or creating a task applies a calculation with no further details specified. [goals/public.py:714-714](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L714-L714) [goals/public.py:525-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L525-L525)
- BR-GOA-24: A goal's status is evaluated against the states complete and completed whenever goals or tasks are deleted, updated, marked, created, accepted in a plan, viewed, or searched. [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)
- BR-TAS-09: Task expected revision has a value limit [tasks/schemas.py:57-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L57-L57)
- BR-TAS-19: Task title must be between 1 and 500 characters long [tasks/schemas.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L49-L49)
- BR-TAS-21: Task title must be between 1 and 500 characters long [tasks/schemas.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L49-L49)
- BR-TAS-24: Rejected with "goal_id must identify an active goal owned by this account" when the goal is not found in the active state [goals/public.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L420-L421)
- BR-TAS-25: Rejected with "Goal revision counter has reached the maximum safe integer limit" when the goal revision is at or above the maximum allowed revision [goals/public.py:1026-1031](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1026-L1031) [goals/public.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L529-L534)
- BR-TAS-29: Rejected with "A task mutation may link at most two distinct goals" when the goal count exceeds 2, or the goal IDs contain duplicates [goals/public.py:432-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L432-L433)
- BR-TAS-30: Rejected with "Task progress reconciliation is bounded to two goals" when the locked goal count exceeds 2 [goals/public.py:497-498](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L497-L498)
- BR-TAS-34: Rejected when the locator is missing and the session lookup returns no value [tasks/public.py:537-544](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L537-L544)
- BR-TAS-35: Rejected with "due_date and due_at are mutually exclusive" when the next due date and the next due time are both set [tasks/public.py:613-614](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L613-L614)
- BR-TAS-40: Rejected with "task patch must contain at least one mutation field" [tasks/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L71)
- BR-TAS-41: Rejected when the task does not exist [tasks/public.py:815-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L815-L816) [tasks/public.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L599-L600)
- BR-TAS-43: Rejected with "Task link changed during update" when the task's goal differs from the locator [tasks/public.py:553-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L553-L554)
- BR-TAS-44: Rejected with "Expected revision {expected_revision} but task is at {task.revision}" when the task revision differs from the expected revision [tasks/public.py:555-560](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L555-L560)
- BR-TAS-46: Rejected with "Task revision counter has reached the maximum safe integer limit" when the task revision is at or above the maximum revision [tasks/public.py:823-828](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L823-L828) [tasks/public.py:561-566](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L561-L566)
- BR-TAS-50: Rejected with "Goal link is missing or foreign" when the set of task IDs in the returned rows differs from the requested goal IDs [goals/public.py:449-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L449-L450)
- BR-TAS-51: Rejected with "completed_at is only valid for a done task" when a completion time is supplied while the resulting task state is not done; states: complete, completed, done [tasks/public.py:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L628-L629)
- BR-TAS-59: A task's state is evaluated against the states complete and completed when it is marked from the task list or updated through the task form. [tasks/public.py:516-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L516-L520)

## Screens

- Task list [tasks/task-list.tsx:83-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L83-L99)

## Test Scenarios

- [Test Scenarios: Owner task and goal management](fn-tests--cap-81273fd8) [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)

## Open Questions

- +1 more in the rule catalogue [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)

## Traceability

| Item | Code |
|---|---|
| S1 | `updateTask` [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |
| S2 | `TaskUpdate.due_fields_are_exclusive` [tasks/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L71) |
| S3 | — [tasks/schemas.py:57-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L57-L57) [tasks/schemas.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L49-L49) |
| S4 | `lock_owned_goal_links` [goals/public.py:436-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L436-L447) |
| S5 | `update_task` [tasks/public.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L599-L600) |
| S6 | `update_task` [tasks/public.py:613-614](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L613-L614) |
| S7 | `_apply_task_patch` [tasks/public.py:516-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L516-L520) |
| S8 | `update_task` [tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639) |
| S9 | `reconcile_task_milestone` [goals/public.py:525-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L525-L525) [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302) |
| S10 | `reconcile_task_milestone` [goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537) |
| E1 | `TaskUpdate.due_fields_are_exclusive` [tasks/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L71) |
| E2 | `_task_goal_locator` [tasks/public.py:537-544](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L537-L544) |
| E3 | `lock_owned_goal_links` [goals/public.py:432-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L432-L433) |
| E4 | `lock_owned_goal_links` [goals/public.py:449-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L449-L450) |
| E5 | `update_task` [tasks/public.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L599-L600) |
| E6 | `_require_update_revision` [tasks/public.py:553-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L553-L554) |
| E7 | `_require_update_revision` [tasks/public.py:555-560](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L555-L560) |
| E8 | `_require_update_revision` [tasks/public.py:561-566](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L561-L566) |
| E9 | `update_task` [tasks/public.py:613-614](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L613-L614) |
| E10 | `require_active_goal_link` [goals/public.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L420-L421) |
| E11 | `validate_entity_references_for_write` [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365) |
| E12 | `update_task` [tasks/public.py:626-627](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L626-L627) |
| E13 | `update_task` [tasks/public.py:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L628-L629) |
| E14 | `reconcile_task_milestone` [goals/public.py:497-498](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L497-L498) |
| E15 | `linked_task_completion` [tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917) |
| UC-TAS-04 | `updateTask` [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |
