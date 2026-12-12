# UC-GOA-03: Update goal

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-GOA-03 [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56)
- Goal: Let a user edit a goal's details and milestones from the goal detail screen, with revision checks that prevent conflicting or invalid changes. [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56)
- Actors: User (not determined) [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56)
- Trigger: User (not determined) chooses "Edit goal" on Goal detail [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56)
- Confidence: inferred [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56)

## Main Flow

1. User (not determined) opens Goal detail and chooses "Edit goal". [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56)
2. The system checks that the goal patch contains at least one mutation field. [goals/schemas.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L82-L83)
3. The system checks that the expected revision is at least 1. [goals/schemas.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L76-L76)
4. The system checks that the expected revision matches the goal's current revision and rejects the update as stale_revision if it does not. [goals/public.py:656-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L656-L661)
5. The system checks that the goal's revision has not reached the maximum safe integer limit. [goals/public.py:662-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L662-L667)
6. The system calculates goal progress (calculate progress(goal.milestones or []); completed milestones * 100.0 / total milestones, rounded to 1 decimal). [goals/public.py:714-714](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L714-L714) [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)
7. The system updates the goal record with the accepted changes. [goals/public.py:716-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L716-L722)

## Alternative and Exception Flows

- If the patch contains only the expected revision, the update is rejected with the message "goal patch must contain at least one mutation field". [goals/schemas.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L82-L83)
- If the goal cannot be found, the update fails with the state goal missing. [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401)
- If the expected revision differs from the goal's current revision, the update is rejected with the outcome stale_revision. [goals/public.py:656-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L656-L661)
- If the goal's revision has reached the maximum safe integer limit, the update is rejected with the outcome revision_exhausted. [goals/public.py:662-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L662-L667)
- If the patch tries to clear the title, the update is rejected with the message "title cannot be cleared". [goals/public.py:669-670](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L669-L670)
- If the patch tries to clear the status, the update is rejected with the message "status cannot be cleared". [goals/public.py:671-672](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L671-L672)
- If more than 100 milestone tasks are linked or any milestone task is linked more than once, the update is rejected with the message "A goal may link at most 100 unique milestone tasks". [tasks/public.py:942-943](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L942-L943)
- If a retained historical task link is missing from the milestone list, the update is rejected with the message "Historical task links must also be present in the milestone list". [tasks/public.py:944-945](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L944-L945)
- If a milestone link does not identify a live task or existing retained history for this goal, the update is rejected with the message "Milestone task links must identify live tasks or existing tombstone history for this goal". [tasks/public.py:960-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L960-L965)
- If the linked task lookup includes more than 100 IDs or duplicate IDs, the lookup is rejected with the message "Linked task lookup requires at most 100 unique IDs". [tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917)
- If the combined milestones, linked tasks, and entity references exceed 100, the update is rejected with the message "A goal may contain at most 100 milestone, task, and entity references". [goals/public.py:690-691](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L690-L691)
- If an entity reference does not identify a current canonical entity, the update is rejected with the message "entity_ids must identify current canonical entities". [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365)

## Postconditions

- The system updates the goal record with the accepted changes. [goals/public.py:716-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L716-L722)

## Business Rules

- BR-GEN-34: Requests are rejected with the message "entity_ids must identify current canonical entities" when the referenced entities cannot be looked up as current canonical entities. [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365)
- BR-GEN-56: A request is rejected when no matching record can be found. [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401)
- BR-GOA-06: The title cannot be cleared, so an update that submits the title with no value is rejected with "title cannot be cleared". [goals/public.py:669-670](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L669-L670) [tasks/public.py:626-627](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L626-L627)
- BR-GOA-12: The condition of this rule could not be worded in business terms. [goals/schemas.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L82-L83)
- BR-GOA-15: A goal update is rejected with the message "revision_exhausted" when the goal's revision has reached the maximum allowed value. [goals/public.py:815-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L815-L820) [goals/public.py:662-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L662-L667)
- BR-GOA-16: The request is rejected with the message "A goal may contain at most 100 milestone, task, and entity references" when the combined milestones, linked tasks, and entities exceed 100. [goals/public.py:690-691](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L690-L691)
- BR-GOA-21: A goal may link at most 100 unique milestone tasks, so the request is rejected when it links more than 100 tasks or includes duplicate tasks. [tasks/public.py:942-943](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L942-L943)
- BR-GOA-22: A linked task lookup accepts at most 100 unique IDs, so the request is rejected when it contains more than 100 IDs or repeats any ID. [tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917)
- BR-GOA-24: Every historical task link that is to be kept must also appear in the milestone's task list, or the message "Historical task links must also be present in the milestone list" is returned. [tasks/public.py:944-945](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L944-L945)
- BR-GOA-29: A goal update is rejected with "stale_revision" when the expected revision does not match the goal's current revision. [goals/public.py:656-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L656-L661)
- BR-GOA-31: Milestone task links are rejected with "Milestone task links must identify live tasks or existing tombstone history for this goal" when any linked task is not found among the goal's live tasks or is deleted without existing history. [tasks/public.py:960-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L960-L965)
- BR-GOA-36: The system rejects any update that attempts to clear a task's status, with the message 'status cannot be cleared.' [goals/public.py:671-672](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L671-L672)
- BR-GOA-38: A calculation is required under this business rule, but no specific details have been provided. [goals/public.py:714-714](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L714-L714) [goals/public.py:525-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L525-L525)
- BR-GOA-40: The item is marked as complete. [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)
- BR-TAS-04: Expected revision must be between 1 and 9007199254740991 [goals/schemas.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L76-L76) [tasks/routes.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L183-L183)

## Screens

- Goal detail [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56)

## Test Scenarios

- [Test Scenarios: Goal and Task Management](fn-tests--cap-3f0d8680) [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56)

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
