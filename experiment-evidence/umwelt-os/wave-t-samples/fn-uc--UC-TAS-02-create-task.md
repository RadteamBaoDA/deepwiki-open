# UC-TAS-02: create task

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-TAS-02 | not stated | User with workspace write access | User with workspace write access submits Task form | inferred [apps/web/src/modules/tasks/api.ts:60-60]() |

- Side effects (conditional): Goal [apps/web/src/modules/tasks/api.ts:60-60]()

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Task form
  participant s1 as System
  participant d1 as Data Task
  participant d2 as Data Goal
  a1->>u1: create task
  u1->>s1: create task
  s1->>s1: checks due date, due at
  s1->>s1: validates the request
  s1->>d1: creates
  s1->>s1: checks locked goal ids
  opt may update Goal
  s1->>d2: updates
  end
  s1-->>u1: result
  break rejected
  s1-->>u1: due_date and due_at are mutually exclus…
  end
  break rejected
  s1-->>u1: entity_ids must identify current canoni…
  end
  break rejected
  s1-->>u1: goal_id must identify an active goal ow…
  end
  break rejected
  s1-->>u1: Task progress reconciliation is bounded…
  end
  Note over s1: 1 more exceptions: see table
```

[apps/web/src/modules/tasks/api.ts:60-60]()

## Preconditions

- Requires workspace write. [modules/tasks/routes.py:122-122]()

## Main Flow

1. User with workspace write access submits Task form. [apps/web/src/modules/tasks/api.ts:60-60]()
2. The system checks that the request does not break this rule: due_date and due_at are mutually exclusive. [modules/tasks/schemas.py:37-38]()
3. The system validates the request. [modules/tasks/schemas.py:19-19]() [modules/tasks/schemas.py:31-31]()
4. The system creates Persistence model representing an actionable owner task.. [modules/tasks/public.py:443-443]()
5. The system checks that the request does not break this rule: Task progress reconciliation is bounded to two goals. [modules/goals/public.py:497-498]()
6. The system recalculates goal progress. [modules/goals/public.py:525-525]() [modules/goals/public.py:300-302]()
7. The system checks that the request does not break this rule: Goal revision counter has reached the maximum safe integer limit. [modules/goals/public.py:529-534]()
8. The system may update Goal. [modules/goals/public.py:535-537]()

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the system shows "due_date and due_at are mutually exclusive". [modules/tasks/schemas.py:37-38]() | due_date and due_at are mutually exclusive |  | [BR-TAS-37](fn-rules--cap-81273fd8) |
| E2 | If the condition is not met, the system shows "entity_ids must identify current canonical entities". [modules/tasks/public.py:364-365]() | entity_ids must identify current canonical entities |  | BR-GEN-55 |
| E3 | If the condition is not met, the system shows "goal_id must identify an active goal owned by this account". [modules/goals/public.py:420-421]() | goal_id must identify an active goal owned by this account |  | [BR-TAS-24](fn-rules--cap-81273fd8) |
| E4 | If the condition is not met, the system shows "Task progress reconciliation is bounded to two goals". [modules/goals/public.py:497-498]() | Task progress reconciliation is bounded to two goals |  | [BR-TAS-29](fn-rules--cap-81273fd8) |
| E5 | If the condition is not met, the system shows "Goal revision counter has reached the maximum safe integer limit". [modules/goals/public.py:529-534]() | Goal revision counter has reached the maximum safe integer limit |  | [BR-TAS-25](fn-rules--cap-81273fd8) |


## Postconditions

- The system creates Persistence model representing an actionable owner task.. [modules/tasks/public.py:443-443]()
- The system may update Goal. [modules/goals/public.py:535-537]()

## Business Rules

BR-GEN-55, [BR-GOA-23](fn-rules--cap-3f0d8680), [BR-GOA-24](fn-rules--cap-3f0d8680), [BR-TAS-02](fn-rules--cap-81273fd8), [BR-TAS-03](fn-rules--cap-81273fd8), [BR-TAS-06](fn-rules--cap-81273fd8), [BR-TAS-10](fn-rules--cap-81273fd8), [BR-TAS-14](fn-rules--cap-81273fd8), [BR-TAS-18](fn-rules--cap-81273fd8), [BR-TAS-20](fn-rules--cap-81273fd8), [BR-TAS-24](fn-rules--cap-81273fd8), [BR-TAS-25](fn-rules--cap-81273fd8), [BR-TAS-29](fn-rules--cap-81273fd8), [BR-TAS-37](fn-rules--cap-81273fd8) [modules/tasks/public.py:364-365]() [modules/goals/public.py:714-714]()

## Test Scenarios

- [Test Scenarios: Persistence model representing an actionable owner task.](fn-tests--cap-81273fd8) [apps/web/src/modules/tasks/api.ts:60-60]()

## Traceability

| Item | Code |
|---|---|
| S1 | `createTask` [apps/web/src/modules/tasks/api.ts:60-60]() |
| S2 | `TaskCreate.due_fields_are_exclusive` [modules/tasks/schemas.py:37-38]() |
| S3 | — [modules/tasks/schemas.py:19-19]() [modules/tasks/schemas.py:31-31]() [modules/tasks/schemas.py:39-40]() [modules/tasks/schemas.py:18-18]() |
| S4 | `create_task_in_uow` [modules/tasks/public.py:443-443]() |
| S5 | `reconcile_task_milestone` [modules/goals/public.py:497-498]() |
| S6 | `reconcile_task_milestone` [modules/goals/public.py:525-525]() [modules/goals/public.py:300-302]() |
| S7 | `reconcile_task_milestone` [modules/goals/public.py:529-534]() |
| S8 | `reconcile_task_milestone` [modules/goals/public.py:535-537]() |
| E1 | `TaskCreate.due_fields_are_exclusive` [modules/tasks/schemas.py:37-38]() |
| E2 | `validate_entity_references_for_write` [modules/tasks/public.py:364-365]() |
| E3 | `require_active_goal_link` [modules/goals/public.py:420-421]() |
| E4 | `reconcile_task_milestone` [modules/goals/public.py:497-498]() |
| E5 | `reconcile_task_milestone` [modules/goals/public.py:529-534]() |
| UC-TAS-02 | `createTask` [apps/web/src/modules/tasks/api.ts:60-60]() |
