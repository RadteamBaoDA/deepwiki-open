# UC-TAS-05: Update task

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-TAS-05 [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)
- Goal: Allow a user to change an existing task's details from the Task form, with validation and revision checks. [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)
- Actors: User (not determined) [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)
- Trigger: User (not determined) submits Task form [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)
- Confidence: inferred [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)

## Preconditions

- Requires workspace write. [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)

## Main Flow

1. User (not determined) submits Task form. [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)
2. The system checks that the task update includes at least one field to change. [tasks/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L71)
3. The system checks the request: the expected revision has a value limit, the title must be at most 500 characters long, and the title must be at least 1 characters long. [tasks/schemas.py:57-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L57-L57) [tasks/schemas.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L49-L49)
4. The system checks that the request does not break this rule: locator is None and not await session.scalar(...). [tasks/public.py:537-544](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L537-L544)

## Alternative and Exception Flows

- If the update contains no mutation field beyond the expected revision, the update is rejected with the message "task patch must contain at least one mutation field". [tasks/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L71)
- If the condition is not met, the request is rejected (task missing). [tasks/public.py:537-544](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L537-L544)

## Business Rules

- BR-TAS-06: Expected revision must be between 1 and 9007199254740991 [tasks/schemas.py:57-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L57-L57)
- BR-TAS-15: Milestone title must be between 1 and 500 characters long [tasks/schemas.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L49-L49)
- BR-TAS-16: Milestone title must be between 1 and 500 characters long [tasks/schemas.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L49-L49)
- BR-TAS-27: Rejected when no locator is provided and the session lookup returns no value [tasks/public.py:537-544](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L537-L544)
- BR-TAS-31: Rejected with "task patch must contain at least one mutation field" when no field other than the expected revision is supplied [tasks/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L71)

## Screens

- Task form [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)

## Test Scenarios

- [Test Scenarios: Owner task management](fn-tests--cap-81273fd8) [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)

## Traceability

| Item | Code |
|---|---|
| S1 | `updateTask` [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |
| S2 | `TaskUpdate.due_fields_are_exclusive` [tasks/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L71) |
| S3 | — [tasks/schemas.py:57-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L57-L57) [tasks/schemas.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L49-L49) |
| S4 | `_task_goal_locator` [tasks/public.py:537-544](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L537-L544) |
| E1 | `TaskUpdate.due_fields_are_exclusive` [tasks/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L71) |
| E2 | `_task_goal_locator` [tasks/public.py:537-544](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L537-L544) |
| UC-TAS-05 | `updateTask` [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |
