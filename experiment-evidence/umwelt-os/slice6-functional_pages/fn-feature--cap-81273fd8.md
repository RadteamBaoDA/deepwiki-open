# Owner task management

## What It Is For

Owner task management lets owners fetch, open, update, and delete their tasks from the task screens. [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) Owners can view and search their tasks, and search results are returned in pages of between 1 and 100 items. [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34) The position marker used to move through search results may be at most 512 characters long. [tasks/schemas.py:160-160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L160-L160) [tasks/routes.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L80-L80) Time-based filters must include a timezone offset so that dates are read consistently. [tasks/schemas.py:162-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L162-L168) Owners can change a task's state directly from the task list. Owners edit a task's details in the task form, where the system validates the changes and checks the task's revision before saving. [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) Revision numbers must be whole numbers from 1 to 9007199254740991, and revision checks guard edits against conflicting changes made at the same time. [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) Deleting a task hides it from live views but keeps its lifecycle history. [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) Tasks can also be created by accepting an AI-proposed plan, and the idempotency scope used for that process must be valid or the request is rejected. [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) [tasks/public.py:412-412](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L412)

## Who Uses It

- User

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-TAS-03 | [Delete task](fn-uc--UC-TAS-03) | command | User (not determined) [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) |
| UC-TAS-04 | [Mark task state](fn-uc--UC-TAS-04) | command | User (not determined) [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |
| UC-TAS-05 | [Update task](fn-uc--UC-TAS-05) | command | User (not determined) [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |
| UC-TAS-01 | [Accept plan proposal into tasks](fn-uc--UC-TAS-01) | command | User (not determined) [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) |
| UC-TAS-02 | [Create task](fn-uc--UC-TAS-02) | command | User (not determined) [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) |
| UC-TAS-06 | View/Search Task | query | User (not determined) [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34) |

### UC-TAS-06: View/Search Task

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-TAS-06 [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34)
- Goal: not stated [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34)
- Actors: User (not determined) [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34)
- Trigger: User (not determined) chooses "Review current task" on Task list [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34)
- Confidence: inferred [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34)

#### Preconditions

- Requires workspace observer read. [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34)

#### Main Flow

1. User (not determined) opens Task list and chooses "Review current task". [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34)
2. The system checks that the request does not break this rule: instant filters must include a timezone offset. [tasks/schemas.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L166-L167)
3. The system validates the request. [tasks/schemas.py:160-160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L160-L160) [tasks/schemas.py:162-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L162-L168)
4. The system checks that the request does not break this rule: timezone must be a valid IANA timezone. [tasks/public.py:746-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L746-L747)
5. The system checks that the request does not break this rule: task is None. [tasks/public.py:680-681](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L680-L681)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "instant filters must include a timezone offset". [tasks/schemas.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L166-L167)
- If the condition is not met, the system shows "timezone must be a valid IANA timezone". [tasks/public.py:746-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L746-L747)
- If the condition is not met, the request is rejected (task missing). [tasks/public.py:680-681](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L680-L681)

#### Business Rules

- BR-TAS-01: Cursor must be at most 512 characters long [tasks/schemas.py:160-160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L160-L160) [tasks/routes.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L80-L80)
- BR-TAS-02: Instant filters must include a timezone offset [tasks/schemas.py:162-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L162-L168)
- BR-TAS-03: Instant filters must include a timezone offset [tasks/schemas.py:162-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L162-L168)
- BR-TAS-08: Limit must be between 1 and 100 [tasks/routes.py:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L79-L79)
- BR-TAS-09: Limit must be between 1 and 100 [tasks/routes.py:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L79-L79)
- BR-TAS-10: Limit must be between 1 and 100 [tasks/schemas.py:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L159-L159)
- BR-TAS-12: Q must be at most 300 characters long [tasks/schemas.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L157-L157) [tasks/routes.py:77-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L77-L77)
- BR-TAS-14: Time zone must be at most 64 characters long [tasks/schemas.py:158-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L158-L158) [tasks/routes.py:78-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L78-L78)
- BR-TAS-32: Rejected when the task is absent [tasks/public.py:815-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L815-L816) [tasks/public.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L599-L600)
- BR-TAS-37: Rejected with "instant filters must include a timezone offset" when a value is provided and it either has no timezone information or has no UTC offset [tasks/schemas.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L166-L167)
- BR-TAS-38: Rejected with "timezone must be a valid IANA timezone" when the filter timezone is not a valid, known timezone name [tasks/public.py:746-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L746-L747)

#### Screens

- Task list [tasks/task-list.tsx:83-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L83-L99)

#### Test Scenarios

- [Test Scenarios: Owner task management](fn-tests--cap-81273fd8) [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34)



## Screens

| Screen | Route |
|---|---|
| Proposal review  | — |
| Task detail  | — |
| Task list [tasks/task-list.tsx:83-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L83-L99) | — |

## Data

- Task [tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

## Rules

The business rules of this feature are listed in [Business Rules: Owner task management](fn-rules--cap-81273fd8) [tasks/schemas.py:160-160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L160-L160) [tasks/routes.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L80-L80).

## Traceability

| Use case | Code |
|---|---|
| UC-TAS-03 | `deleteTask` [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) |
| UC-TAS-04 | `updateTask` [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |
| UC-TAS-05 | `updateTask` [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |
| UC-TAS-01 | `acceptPlan` [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) |
| UC-TAS-02 | `createTask` [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) |
| UC-TAS-06 | — [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34) |
