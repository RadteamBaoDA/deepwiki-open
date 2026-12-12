# UC-TAS-03: Mark task state from task list

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-TAS-03 [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)
- Goal: Let a user change a task's state from the task list while the system checks that the update is valid and still applies to the current task. [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)
- Actors: User (not determined) [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)
- Trigger: Mark {title} {state} on task list [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)
- Confidence: inferred [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)

## Main Flow

1. User (not determined) opens task list and chooses "Mark {title} {state}". [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)
2. The system checks that TaskUpdate.expected_revision, TaskUpdate.title, exc, locator, model_fields_set allows the action (task patch must contain at least one mutation field; TaskUpdate.expected_revision.range; TaskUpdate.title.max_length; TaskUpdate.title.min_length; exc is TaskMissing; exc is task conflict; exc is ValueError; locator is None and not await session.scalar(...)). [tasks/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L71) [tasks/schemas.py:57-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L57-L57)

## Alternative and Exception Flows

- If the update contains only the expected revision, the system rejects it with the message "task patch must contain at least one mutation field". [tasks/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L71)
- If the condition is not met, the system shows "". [tasks/routes.py:43-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L47)
- If the task has changed since the user last read it, the system rejects the update as a conflict and returns the current revision. [tasks/routes.py:48-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L55)
- If the submitted values are invalid, the system rejects the update as an invalid task request and shows the reason. [tasks/routes.py:56-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L60)
- If the task's goal link has moved or the task cannot be found in the user's workspace, the system stops the update. [tasks/public.py:537-544](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L537-L544)

## Business Rules

- BR-GEN-30: Milestone title must be at most 500 characters. [goals/schemas.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L33-L33) [tasks/schemas.py:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L18-L18)
- BR-GEN-31: Milestone title must be at least 1 characters. [goals/schemas.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L33-L33) [tasks/schemas.py:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L18-L18)
- BR-GEN-55: The operation is handled as a task conflict when a task conflict error occurs. [tasks/routes.py:48-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L55)
- BR-GEN-56: The operation is handled as a missing task when a task-missing error occurs. [tasks/routes.py:43-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L47)
- BR-GEN-57: An invalid value error is handled as rejected input. [tasks/routes.py:56-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L60)
- BR-TAS-05: The condition of this rule could not be worded in business terms. [tasks/schemas.py:57-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L57-L57)
- BR-TAS-18: A task request without a locator is rejected when no matching session can be found. [tasks/public.py:537-544](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L537-L544)
- BR-TAS-21: A task patch is rejected with "task patch must contain at least one mutation field" when it contains only the expected revision and no actual change. [tasks/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L71)

## Screens

- task list [tasks/task-list.tsx:83-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L83-L99)

## Test Scenarios

- [Test Scenarios: Owner task and goal management](fn-tests--cap-81273fd8) [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)

## Traceability

| Item | Code |
|---|---|
| S1 | `updateTask` [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |
| S2 | `TaskUpdate.due_fields_are_exclusive` [tasks/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L71) [tasks/schemas.py:57-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L57-L57) [tasks/schemas.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L49-L49) [tasks/routes.py:43-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L47) [tasks/routes.py:48-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L55) [tasks/routes.py:56-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L60) [tasks/public.py:537-544](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L537-L544) |
| E1 | `TaskUpdate.due_fields_are_exclusive` [tasks/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L71) |
| E2 | `_call` [tasks/routes.py:43-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L47) |
| E3 | `_call` [tasks/routes.py:48-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L55) |
| E4 | `_call` [tasks/routes.py:56-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L60) |
| E5 | `_task_goal_locator` [tasks/public.py:537-544](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L537-L544) |
| UC-TAS-03 | `updateTask` [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |
