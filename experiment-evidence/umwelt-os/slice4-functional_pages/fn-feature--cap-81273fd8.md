# Owner task and goal management

## What It Is For

Owners can list, view, create, edit, delete and complete tasks in the web app. Task screens also let the owner fetch and update individual tasks, so changes stay current. [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) Owners can search and view tasks to find the items they need. [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34) Deleting a task happens on the task detail screen, and the deleted task no longer appears in live views. [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) From the task list, an owner can change a task's state, and the system confirms that the change is valid for the current task before applying it. [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) For goals, owners review AI-proposed goal plans and accept them. Once a plan is accepted, progress is shown as the share of milestones completed, expressed as a percentage rounded to one decimal place. [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) A milestone that points to a task in the plan must match a task that exists in that plan, or the plan is rejected with a clear message. [goals/public.py:921-925](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L921-L925) Search text is limited to 300 characters, and time zone entries are limited to 64 characters. [tasks/schemas.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L157-L157) [tasks/routes.py:77-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L77-L77) Result lists can show between 1 and 100 items per page. [tasks/routes.py:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L79-L79) Revision numbers used to prevent conflicting edits must be at least 1 and no greater than a very large upper limit. [tasks/routes.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L183-L183) [goals/schemas.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L76-L76) A task request that does not reference a goal is rejected when the session has no live task. [tasks/public.py:795-802](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L795-L802)

## Who Uses It

- User

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-TAS-02 | [Delete task](fn-uc--UC-TAS-02) | command | User (not determined) [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) |
| UC-TAS-03 | [Mark task state from task list](fn-uc--UC-TAS-03) | command | User (not determined) [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |
| UC-TAS-01 | [Accept goal plan proposal](fn-uc--UC-TAS-01) | command | User (not determined) [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) |
| UC-TAS-04 | View/Search Task | query | User (not determined) [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34) |

### UC-TAS-04: View/Search Task

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-TAS-04 [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34)
- Goal: not stated [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34)
- Actors: User (not determined) [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34)
- Trigger: Review current task on task list [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34)
- Confidence: inferred [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34)

#### Main Flow

1. User (not determined) opens task list and chooses "Review current task". [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34)
2. The system checks that allows the action (instant filters must include a timezone offset; TaskFilter.cursor:max_length; TaskFilter.limit:range; TaskFilter.q:max_length; TaskFilter.timezone:max_length; ValidationError raised while building task filter; exc is TaskMissing; exc is task conflict; exc is ValueError; timezone must be a valid IANA timezone; task is None). [tasks/schemas.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L166-L167) [tasks/schemas.py:160-160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L160-L160)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "instant filters must include a timezone offset". [tasks/schemas.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L166-L167)
- If the condition is not met, the system shows "". [tasks/routes.py:99-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L99-L107)
- If the condition is not met, the system shows "". [tasks/routes.py:43-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L47)
- If the condition is not met, the system shows "". [tasks/routes.py:48-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L55)
- If the condition is not met, the system shows "". [tasks/routes.py:56-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L60)
- If the condition is not met, the system shows "timezone must be a valid IANA timezone". [tasks/public.py:746-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L746-L747)
- If the condition is not met, the system shows "". [tasks/public.py:680-681](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L680-L681)

#### Business Rules

- BR-ACC-02: cursor must be at most 512 characters. [tasks/schemas.py:160-160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L160-L160) [tasks/routes.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L80-L80)
- BR-GEN-55: The operation is handled as a task conflict when a task conflict error occurs. [tasks/routes.py:48-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L55)
- BR-GEN-56: The operation is handled as a missing task when a task-missing error occurs. [tasks/routes.py:43-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L47)
- BR-GEN-57: An invalid value error is handled as rejected input. [tasks/routes.py:56-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L60)
- BR-TAS-01: The condition of this rule could not be worded in business terms. [tasks/schemas.py:162-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L162-L168)
- BR-TAS-02: The condition of this rule could not be worded in business terms. [tasks/schemas.py:162-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L162-L168)
- BR-TAS-06: limit must be at most 100. [tasks/routes.py:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L79-L79)
- BR-TAS-07: limit must be at least 1. [tasks/routes.py:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L79-L79)
- BR-TAS-08: The condition of this rule could not be worded in business terms. [tasks/schemas.py:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L159-L159)
- BR-TAS-09: q must be at most 300 characters. [tasks/schemas.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L157-L157) [tasks/routes.py:77-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L77-L77)
- BR-TAS-11: Time zone must be at most 64 characters. [tasks/schemas.py:158-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L158-L158) [tasks/routes.py:78-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L78-L78)
- BR-TAS-22: A request for a task that does not exist is rejected. [tasks/public.py:815-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L815-L816) [tasks/public.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L599-L600)
- BR-TAS-27: A task filter that fails validation while it is being built is rejected. [tasks/routes.py:99-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L99-L107)
- BR-TAS-28: Instant filters must include a timezone offset, so a value with no timezone or no UTC offset is rejected with the message "instant filters must include a timezone offset". [tasks/schemas.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L166-L167)
- BR-TAS-29: The timezone must be a valid IANA timezone, and the request is rejected with the message "timezone must be a valid IANA timezone" when the supplied timezone cannot be resolved. [tasks/public.py:746-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L746-L747)

#### Screens

- task list [tasks/task-list.tsx:83-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L83-L99)

#### Test Scenarios

- [Test Scenarios: Owner task and goal management](fn-tests--cap-81273fd8) [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34)



## Screens

| Screen | Route |
|---|---|
| proposal review  | — |
| task detail  | — |
| task list [tasks/task-list.tsx:83-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L83-L99) | — |

## Data

- Task [tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

## Rules

The business rules of this feature are listed in [Business Rules: Owner task and goal management](fn-rules--cap-81273fd8) [tasks/schemas.py:162-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L162-L168) [tasks/routes.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L183-L183).

## Traceability

| Use case | Code |
|---|---|
| UC-TAS-02 | `deleteTask` [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) |
| UC-TAS-03 | `updateTask` [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |
| UC-TAS-01 | `acceptPlan` [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) |
| UC-TAS-04 | — [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34) |
