# Owner task management

## What It Is For

The owner task management feature lets each owner manage their own tasks in the web app, including listing, viewing, creating, editing, and deleting them. [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) Owners can also mark a task's title and current state from the task list so that the task reflects its status. [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) To prevent overwriting newer changes, edits are protected by revision-based conflict handling. [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) If an edit conflicts with a later version of the task, the system treats it as a conflict outcome. [tasks/routes.py:48-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L55) Revision numbers must be whole numbers within a defined range, which helps reject invalid version values. [tasks/routes.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L183-L183) [goals/schemas.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L76-L76) When a user deletes a task or submits a task form, the system checks the result and reports a missing task, a conflict, or invalid input. [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) Task lists are limited to between 1 and 100 items per request, which keeps responses manageable. [tasks/routes.py:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L79-L79) Search text used to find tasks is capped at 300 characters. [tasks/schemas.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L157-L157) [tasks/routes.py:77-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L77-L77) Together, these controls help owners keep accurate task records while guarding against lost updates and invalid input. [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29)

## Who Uses It

- User

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-TAS-02 | [Delete task](fn-uc--UC-TAS-02) | command | User (not determined) [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) |
| UC-TAS-03 | [Mark task state](fn-uc--UC-TAS-03) | command | User (not determined) [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |
| UC-TAS-01 | [Submit task form](fn-uc--UC-TAS-01) | command | User (not determined) [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) |
| UC-TAS-04 | Review current task | query | User (not determined) [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34) |

### UC-TAS-04: Review current task

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-TAS-04 [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34)
- Goal: not stated [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34)
- Actors: User (not determined) [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34)
- Trigger: Review current task on task list [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34)
- Confidence: inferred [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34)

#### Preconditions

- No precondition found in code. [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34)

#### Main Flow

1. User (not determined) opens task list and chooses "Review current task". [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34)
2. The system checks that exc allows the action (ValidationError raised while building task filter; exc is TaskMissing; exc is task conflict; exc is ValueError). [tasks/routes.py:99-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L99-L107) [tasks/routes.py:43-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L47)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "". [tasks/routes.py:99-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L99-L107)
- If the condition is not met, the system shows "". [tasks/routes.py:43-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L47)
- If the condition is not met, the system shows "". [tasks/routes.py:48-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L55)
- If the condition is not met, the system shows "". [tasks/routes.py:56-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L60)

#### Postconditions

- No change to data or messages found in code. [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34)

#### Business Rules

- BR-ACC-02: cursor must be at most 512 characters. [tasks/schemas.py:160-160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L160-L160) [tasks/routes.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L80-L80)
- BR-TAS-03: limit must be at most 100. [tasks/routes.py:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L79-L79)
- BR-TAS-04: limit must be at least 1. [tasks/routes.py:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L79-L79)
- BR-TAS-05: q must be at most 300 characters. [tasks/schemas.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L157-L157) [tasks/routes.py:77-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L77-L77)
- BR-TAS-06: Time zone must be at most 64 characters. [tasks/schemas.py:158-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L158-L158) [tasks/routes.py:78-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L78-L78)
- BR-TAS-07: A task operation that raises a task conflict error is treated as a conflict outcome. [tasks/routes.py:48-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L55)
- BR-TAS-08: A task operation that raises a task missing error is treated as a missing task outcome. [tasks/routes.py:43-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L47)
- BR-TAS-09: A task operation that raises a value error is treated as an invalid input outcome. [tasks/routes.py:56-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L60)
- BR-TAS-10: A validation error raised while building a task filter causes the request to be rejected. [tasks/routes.py:99-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L99-L107)

#### Screens

- task list [tasks/task-list.tsx:83-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L83-L99)

#### Test Scenarios

- [Test Scenarios: Owner task management](fn-tests--cap-38ee0e6f) [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34)



## Screens

| Screen | Route |
|---|---|
| task detail  | — |
| Could not save the task changes.  | — |
| task list [tasks/task-list.tsx:83-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L83-L99) | — |

## Rules

The business rules of this feature are listed in [Business Rules: Owner task management](fn-rules--cap-38ee0e6f) [tasks/routes.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L183-L183) [goals/schemas.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L76-L76).

## Traceability

| Use case | Code |
|---|---|
| UC-TAS-02 | `deleteTask` [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) |
| UC-TAS-03 | `updateTask` [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |
| UC-TAS-01 | `createTask` [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) |
| UC-TAS-04 | — [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34) |
