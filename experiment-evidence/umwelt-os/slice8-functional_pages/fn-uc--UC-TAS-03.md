# UC-TAS-03: Delete task

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-TAS-03 [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)
- Goal: Remove a task from live views while keeping its history, after confirming it has not changed since the user last saw it. [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)
- Actors: User (not determined) [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)
- Trigger: User (not determined) chooses "Delete task" on Task detail [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)
- Side effects (conditional): Goal [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)
- Confidence: inferred [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)

## Preconditions

- Requires workspace write. [tasks/routes.py:180-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L180-L180)

## Main Flow

1. The user chooses the delete task action on the task detail screen. [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)
2. The system checks that the task is still live in the current workspace and that the goal reference is valid. [tasks/public.py:795-802](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L795-L802)
3. The system reads the goal linked to the task and locks it for the change. [goals/public.py:436-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L436-L447)
4. The system checks that the task still exists and is live in the current workspace. [tasks/public.py:815-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L815-L816)
5. The system checks that the task's current revision matches the revision the user expected, so that no other change has been made since. [tasks/public.py:817-822](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L817-L822)
6. The system updates the task record to mark it as deleted. [tasks/public.py:831-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L832)
7. The system sets the task's deletion time to the current UTC time, keeping its status and completion history unchanged. [tasks/public.py:831-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L831)
8. The system recalculates the goal progress and advances the task's revision number by one. [tasks/public.py:832-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L832-L832) [goals/public.py:525-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L525-L525)
9. The system may update the goal to reflect the removed task. [goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537)

## Alternative and Exception Flows

- If no goal is linked and the task cannot be found as live in the current workspace, the deletion is rejected because the task is missing. [tasks/public.py:795-802](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L795-L802)
- If the task cannot be found when the system re-checks it before locking, the deletion is rejected because the task is missing. [tasks/public.py:815-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L815-L816)
- If the condition is not met, the request is rejected (task conflict). [tasks/public.py:817-822](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L817-L822)
- If the task's revision number has reached the maximum safe limit, the deletion is rejected with the message "Task revision counter has reached the maximum safe integer limit". [tasks/public.py:823-828](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L823-L828)
- Internal checks: BR-GEN-56, BR-TAS-25, BR-TAS-29, BR-TAS-30, BR-TAS-50 [tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917) [goals/public.py:1026-1031](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1026-L1031)

## Postconditions

- The system updates the task record to mark it as deleted. [tasks/public.py:831-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L832)
- The system sets the task's deletion time to the current UTC time, keeping its status and completion history unchanged. [tasks/public.py:831-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L831)
- The system may update the goal to reflect the removed task. [goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537)

## Business Rules

- BR-GEN-56: Rejected with "Linked task lookup requires at most 100 unique IDs" when the list of linked task IDs contains more than 100 entries or repeats a task ID [tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917)
- BR-GOA-23: No calculation logic is specified for this rule. [goals/public.py:714-714](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L714-L714) [goals/public.py:525-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L525-L525)
- BR-GOA-24: No calculation logic is specified for this rule. [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)
- BR-TAS-07: Expected revision must be at most 9007199254740991 [tasks/routes.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L183-L183)
- BR-TAS-08: Goal expected revision must be at least 1 [goals/schemas.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L76-L76) [tasks/routes.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L183-L183)
- BR-TAS-25: Rejected with "Goal revision counter has reached the maximum safe integer limit" when the goal revision counter is at or above the maximum revision limit [goals/public.py:1026-1031](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1026-L1031) [goals/public.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L529-L534)
- BR-TAS-26: Rejected when no goal is specified and no non-deleted task with the given identifier exists in the current workspace [tasks/public.py:795-802](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L795-L802)
- BR-TAS-29: Rejected with "A task mutation may link at most two distinct goals" when more than two goals are linked or the linked goal identifiers are not distinct [goals/public.py:432-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L432-L433)
- BR-TAS-30: Rejected with "Task progress reconciliation is bounded to two goals" when more than two goals need task progress reconciliation [goals/public.py:497-498](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L497-L498)
- BR-TAS-41: Rejected when the task is missing [tasks/public.py:815-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L815-L816) [tasks/public.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L599-L600)
- BR-TAS-45: Rejected when the task revision differs from the expected revision (code stale_revision) [tasks/public.py:817-822](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L817-L822)
- BR-TAS-46: Rejected with "Task revision counter has reached the maximum safe integer limit" when the task revision has reached the maximum safe limit [tasks/public.py:823-828](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L823-L828) [tasks/public.py:561-566](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L561-L566)
- BR-TAS-50: Rejected with "Goal link is missing or foreign" when the goals found for the task do not exactly match the goal links submitted [goals/public.py:449-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L449-L450)
- BR-TAS-53: Task can change from any state to datetime.now(UTC). [tasks/public.py:831-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L831)
- BR-TAS-60: No calculation logic is specified for this rule. [tasks/public.py:832-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L832-L832)

## Screens

- Task detail [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)

## Test Scenarios

- [Test Scenarios: Owner task and goal management](fn-tests--cap-81273fd8) [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)

## Traceability

| Item | Code |
|---|---|
| S1 | `deleteTask` [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) |
| S2 | `delete_task` [tasks/public.py:795-802](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L795-L802) |
| S3 | `lock_owned_goal_links` [goals/public.py:436-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L436-L447) |
| S4 | `delete_task` [tasks/public.py:815-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L815-L816) |
| S5 | `delete_task` [tasks/public.py:817-822](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L817-L822) |
| S6 | `delete_task` [tasks/public.py:831-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L832) |
| S7 | `delete_task` [tasks/public.py:831-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L831) |
| S8 | `delete_task` [tasks/public.py:832-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L832-L832) [goals/public.py:525-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L525-L525) [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302) |
| S9 | `reconcile_task_milestone` [goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537) |
| E1 | `delete_task` [tasks/public.py:795-802](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L795-L802) |
| E2 | `delete_task` [tasks/public.py:815-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L815-L816) |
| E3 | `delete_task` [tasks/public.py:817-822](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L817-L822) |
| E4 | `delete_task` [tasks/public.py:823-828](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L823-L828) |
| UC-TAS-03 | `deleteTask` [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) |
