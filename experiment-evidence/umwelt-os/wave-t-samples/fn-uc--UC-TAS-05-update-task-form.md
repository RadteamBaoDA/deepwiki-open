# UC-TAS-05: update task (Task form)

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-TAS-05 | not stated | User with workspace write access | User with workspace write access submits Task form | inferred [apps/web/src/modules/tasks/api.ts:72-72]() |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Task form
  participant s1 as System
  participant d1 as Data Task
  a1->>u1: update task Task form
  u1->>s1: update task Task form
  s1->>s1: checks model fields set
  s1->>s1: validates the request
  s1->>s1: checks locator
  s1->>d1: updates
  s1-->>u1: result
  break rejected
  s1-->>u1: task patch must contain at least one mu…
  end
  break task missing
  s1-->>u1: task missing
  end
```

[apps/web/src/modules/tasks/api.ts:72-72]()

## Preconditions

- Requires workspace write. [modules/tasks/routes.py:159-159]()

## Main Flow

1. User with workspace write access submits Task form. [apps/web/src/modules/tasks/api.ts:72-72]()
2. The system checks that the request does not break this rule: task patch must contain at least one mutation field. [modules/tasks/schemas.py:70-71]()
3. The system validates the request. [modules/tasks/schemas.py:57-57]() [modules/tasks/schemas.py:49-49]()
4. The system verifies locator. [modules/tasks/public.py:537-544]()
5. The system updates Persistence model representing an actionable owner task.. [modules/tasks/public.py:639-639]()

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the system shows "task patch must contain at least one mutation field". [modules/tasks/schemas.py:70-71]() | task patch must contain at least one mutation field |  | [BR-TAS-38](fn-rules--cap-81273fd8) |
| E2 | If the condition is not met, the request is rejected (task missing). [modules/tasks/public.py:537-544]() | task missing |  | [BR-TAS-33](fn-rules--cap-81273fd8) |


## Postconditions

- The system updates Persistence model representing an actionable owner task.. [modules/tasks/public.py:639-639]()

## Business Rules

[BR-TAS-09](fn-rules--cap-81273fd8), [BR-TAS-19](fn-rules--cap-81273fd8), [BR-TAS-21](fn-rules--cap-81273fd8), [BR-TAS-33](fn-rules--cap-81273fd8), [BR-TAS-38](fn-rules--cap-81273fd8) [modules/tasks/schemas.py:57-57]() [modules/tasks/schemas.py:49-49]()

## Test Scenarios

- [Test Scenarios: Persistence model representing an actionable owner task.](fn-tests--cap-81273fd8) [apps/web/src/modules/tasks/api.ts:72-72]()

## Traceability

| Item | Code |
|---|---|
| S1 | `updateTask` [apps/web/src/modules/tasks/api.ts:72-72]() |
| S2 | `TaskUpdate.due_fields_are_exclusive` [modules/tasks/schemas.py:70-71]() |
| S3 | — [modules/tasks/schemas.py:57-57]() [modules/tasks/schemas.py:49-49]() |
| S4 | `_task_goal_locator` [modules/tasks/public.py:537-544]() |
| S5 | `update_task` [modules/tasks/public.py:639-639]() |
| E1 | `TaskUpdate.due_fields_are_exclusive` [modules/tasks/schemas.py:70-71]() |
| E2 | `_task_goal_locator` [modules/tasks/public.py:537-544]() |
| UC-TAS-05 | `updateTask` [apps/web/src/modules/tasks/api.ts:72-72]() |
