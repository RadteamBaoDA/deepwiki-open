# UC-GOA-03: Update goal

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-GOA-03 [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56)
- Goal: The system updates Goal. [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56)
- Actors: User (not determined) [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56)
- Trigger: User (not determined) chooses "Edit goal" on Goal detail [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56)
- Confidence: inferred [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56)

## Preconditions

- Requires workspace write. [goals/routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L127-L127)

## Main Flow

1. User (not determined) opens Goal detail and chooses "Edit goal". [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56)
2. The system checks that the update changes at least one field besides the expected revision, and rejects it with "goal patch must contain at least one mutation field" if it does not. [goals/schemas.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L82-L83)
3. The system checks that the update request is valid. [goals/schemas.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L76-L76)
4. The system compares the expected revision in the request with the current revision of the Goal, and reports a stale_revision conflict if they differ. [goals/public.py:656-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L656-L661)
5. The system checks that the current revision of the Goal has not reached the maximum safe integer limit, and reports a revision_exhausted conflict if it has. [goals/public.py:662-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L662-L667)
6. The system recalculates the goal progress. [goals/public.py:714-714](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L714-L714) [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)
7. The system updates the Goal record. [goals/public.py:716-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L716-L722)

## Alternative and Exception Flows

- If the update contains no change besides the expected revision, the system rejects it with "goal patch must contain at least one mutation field". [goals/schemas.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L82-L83)
- If the Goal cannot be found, the system reports that the goal is missing. [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401)
- If the condition is not met, the request is rejected (goal conflict). [goals/public.py:656-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L656-L661)
- If the condition is not met, the request is rejected (goal conflict). [goals/public.py:662-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L662-L667)
- If the update tries to clear the title, the system rejects it with "title cannot be cleared". [goals/public.py:669-670](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L669-L670)
- If the update tries to clear the status, the system rejects it with "status cannot be cleared". [goals/public.py:671-672](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L671-L672)
- A goal may link at most 100 unique milestone tasks, so the system rejects a milestone list with more than 100 entries or with duplicate tasks using the message "A goal may link at most 100 unique milestone tasks". [tasks/public.py:942-943](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L942-L943)
- Historical task links must also be present in the milestone list, otherwise the system rejects the update with "Historical task links must also be present in the milestone list". [tasks/public.py:944-945](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L944-L945)
- Milestone task links must identify live tasks or existing tombstone history for this goal, otherwise the system rejects the update with "Milestone task links must identify live tasks or existing tombstone history for this goal". [tasks/public.py:960-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L960-L965)
- Linked task lookup requires at most 100 unique IDs, otherwise the system rejects the lookup with "Linked task lookup requires at most 100 unique IDs". [tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917)
- A goal may contain at most 100 milestone, task, and entity references, otherwise the system rejects the update with "A goal may contain at most 100 milestone, task, and entity references". [goals/public.py:690-691](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L690-L691)
- The entity references must identify current canonical entities, otherwise the system rejects the update with "entity_ids must identify current canonical entities". [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365)

## Postconditions

- The system updates the Goal record. [goals/public.py:716-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L716-L722)

## Business Rules

- BR-GEN-33: Rejected with "title cannot be cleared" when the title is included in the fields to update but no title value is provided [goals/public.py:669-670](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L669-L670) [tasks/public.py:626-627](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L626-L627)
- BR-GEN-49: Rejected with "entity_ids must identify current canonical entities" when one or more referenced entities cannot be resolved [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365)
- BR-GEN-56: Rejected with "Linked task lookup requires at most 100 unique IDs" when the task ids number more than 100 or contain duplicate values [tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917)
- BR-GEN-72: Rejected when no row is found [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401)
- BR-GOA-11: Rejected with "goal patch must contain at least one mutation field" [goals/schemas.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L82-L83)
- BR-GOA-14: Rejected when the goal revision is at or above the maximum allowed revision (code revision_exhausted) [goals/public.py:815-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L815-L820) [goals/public.py:662-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L662-L667)
- BR-GOA-15: Rejected with "A goal may contain at most 100 milestone, task, and entity references" when the combined count of current milestones, linked tasks, and current entities exceeds 100 [goals/public.py:690-691](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L690-L691)
- BR-GOA-18: Rejected with "A goal may link at most 100 unique milestone tasks" when the task ids number more than 100 or contain duplicate values [tasks/public.py:942-943](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L942-L943)
- BR-GOA-19: Rejected with "Historical task links must also be present in the milestone list" when every ID in the allowed-deleted task list is included in the goal's task IDs [tasks/public.py:944-945](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L944-L945)
- BR-GOA-20: Rejected when the expected revision in the payload differs from the goal's revision (code stale_revision) [goals/public.py:656-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L656-L661)
- BR-GOA-21: Rejected with "Milestone task links must identify live tasks or existing tombstone history for this goal" when the set of looked-up identifiers differs from the set of task identifiers, or any row has a deletion timestamp set and its identifier is not among the allowed deleted identifiers [tasks/public.py:960-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L960-L965)
- BR-GOA-22: Rejected with "status cannot be cleared" when a status change is included in the goal update but no status value is provided [goals/public.py:671-672](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L671-L672)
- BR-GOA-23: Deleting a task, updating a goal, marking a task, updating a task, or creating a task applies a calculation with no further details specified. [goals/public.py:714-714](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L714-L714) [goals/public.py:525-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L525-L525)
- BR-GOA-24: A goal's status is evaluated against the states complete and completed whenever goals or tasks are deleted, updated, marked, created, accepted in a plan, viewed, or searched. [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)
- BR-TAS-08: Goal expected revision must be at least 1 [goals/schemas.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L76-L76) [tasks/routes.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L183-L183)

## Screens

- Goal detail [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56)

## Test Scenarios

- [Test Scenarios: Owner goal and task management](fn-tests--cap-3f0d8680) [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56)

## Traceability

| Item | Code |
|---|---|
| S1 | `updateGoal` [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) |
| S2 | `GoalUpdate.patch_has_mutation` [goals/schemas.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L82-L83) |
| S3 | — [goals/schemas.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L76-L76) |
| S4 | `update_goal` [goals/public.py:656-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L656-L661) |
| S5 | `update_goal` [goals/public.py:662-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L662-L667) |
| S6 | `update_goal` [goals/public.py:714-714](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L714-L714) [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302) |
| S7 | `update_goal` [goals/public.py:716-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L716-L722) |
| E1 | `GoalUpdate.patch_has_mutation` [goals/schemas.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L82-L83) |
| E2 | `_lock_goal` [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401) |
| E3 | `update_goal` [goals/public.py:656-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L656-L661) |
| E4 | `update_goal` [goals/public.py:662-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L662-L667) |
| E5 | `update_goal` [goals/public.py:669-670](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L669-L670) |
| E6 | `update_goal` [goals/public.py:671-672](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L671-L672) |
| E7 | `validate_linked_tasks` [tasks/public.py:942-943](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L942-L943) |
| E8 | `validate_linked_tasks` [tasks/public.py:944-945](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L944-L945) |
| E9 | `validate_linked_tasks` [tasks/public.py:960-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L960-L965) |
| E10 | `linked_task_completion` [tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917) |
| E11 | `update_goal` [goals/public.py:690-691](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L690-L691) |
| E12 | `validate_entity_references_for_write` [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365) |
| UC-GOA-03 | `updateGoal` [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) |
