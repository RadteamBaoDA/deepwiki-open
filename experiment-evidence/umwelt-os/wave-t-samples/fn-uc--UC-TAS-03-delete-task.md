# UC-TAS-03: delete task

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-TAS-03 | not stated | User with workspace write access | User with workspace write access chooses "Delete task" on Task detail | inferred [apps/web/src/modules/tasks/api.ts:85-85]() |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Task detail
  participant s1 as System
  participant d1 as Data Task
  a1->>u1: Delete task
  u1->>s1: delete task
  s1->>s1: checks goal id, task id
  s1->>s1: checks task
  s1->>s1: checks task revision, expected revision
  s1->>d1: updates
  Note over d1: status set from request
  s1-->>u1: result
  break task missing
  s1-->>u1: task missing
  end
  break task conflict
  s1-->>u1: Task revision is stale no deletion was…
  end
  break rejected
  s1-->>u1: Task revision is stale no deletion was…
  end
  Note over s1: 1 more exceptions: see table
```

[apps/web/src/modules/tasks/api.ts:85-85]()

## Preconditions

- Requires workspace write. [modules/tasks/routes.py:180-180]()

## Main Flow

1. User with workspace write access opens Task detail and chooses "Delete task". [apps/web/src/modules/tasks/api.ts:85-85]()
2. The system verifies goal id, task id. [modules/tasks/public.py:795-802]()
3. The system verifies task. [modules/tasks/public.py:815-816]()
4. The system checks that the request does not break this rule: stale_revision. [modules/tasks/public.py:817-822]()
5. The system updates Persistence model representing an actionable owner task.. [modules/tasks/public.py:831-832]()
6. The state of Persistence model representing an actionable owner task. changes. [modules/tasks/public.py:831-831]()
7. The system recalculates task revision. [modules/tasks/public.py:832-832]()

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (task missing). [modules/tasks/public.py:795-802]() | task missing |  | [BR-TAS-26](fn-rules--cap-81273fd8) |
| E2 | If the condition is not met, the request is rejected (task missing). [modules/tasks/public.py:815-816]() | task missing |  | [BR-TAS-39](fn-rules--cap-81273fd8) |
| E3 | If the condition is not met, the request is rejected (task conflict). [modules/tasks/public.py:817-822]() | task conflict | Task revision is stale; no deletion was replayed. [apps/web/src/modules/tasks/task-detail.tsx:180-180]() [apps/web/locales/en-us/taskGoal.json:1-1]() | [BR-TAS-41](fn-rules--cap-81273fd8) |
| E4 | If the condition is not met, the system shows "Task revision counter has reached the maximum safe integer limit". [modules/tasks/public.py:823-828]() | Task revision counter has reached the maximum safe integer limit | Task revision is stale; no deletion was replayed. [apps/web/src/modules/tasks/task-detail.tsx:180-180]() [apps/web/locales/en-us/taskGoal.json:1-1]() | [BR-TAS-42](fn-rules--cap-81273fd8) |


## Postconditions

- The system updates Persistence model representing an actionable owner task.. [modules/tasks/public.py:831-832]()
- The state of Persistence model representing an actionable owner task. changes. [modules/tasks/public.py:831-831]()

## Business Rules

[BR-TAS-07](fn-rules--cap-81273fd8), [BR-TAS-08](fn-rules--cap-81273fd8), [BR-TAS-26](fn-rules--cap-81273fd8), [BR-TAS-39](fn-rules--cap-81273fd8), [BR-TAS-41](fn-rules--cap-81273fd8), [BR-TAS-42](fn-rules--cap-81273fd8), [BR-TAS-47](fn-rules--cap-81273fd8), [BR-TAS-52](fn-rules--cap-81273fd8) [modules/tasks/routes.py:183-183]() [modules/goals/schemas.py:76-76]()

## Test Scenarios

- [Test Scenarios: Persistence model representing an actionable owner task.](fn-tests--cap-81273fd8) [apps/web/src/modules/tasks/api.ts:85-85]()

## Traceability

| Item | Code |
|---|---|
| S1 | `deleteTask` [apps/web/src/modules/tasks/api.ts:85-85]() |
| S2 | `delete_task` [modules/tasks/public.py:795-802]() |
| S3 | `delete_task` [modules/tasks/public.py:815-816]() |
| S4 | `delete_task` [modules/tasks/public.py:817-822]() |
| S5 | `delete_task` [modules/tasks/public.py:831-832]() |
| S6 | `delete_task` [modules/tasks/public.py:831-831]() |
| S7 | `delete_task` [modules/tasks/public.py:832-832]() |
| E1 | `delete_task` [modules/tasks/public.py:795-802]() |
| E2 | `delete_task` [modules/tasks/public.py:815-816]() |
| E3 | `delete_task` [modules/tasks/public.py:817-822]() |
| E4 | `delete_task` [modules/tasks/public.py:823-828]() |
| UC-TAS-03 | `deleteTask` [apps/web/src/modules/tasks/api.ts:85-85]() |
