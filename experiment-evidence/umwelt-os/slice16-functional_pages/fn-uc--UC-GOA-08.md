# UC-GOA-08: Update a task

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-GOA-08 | The system updates Task. | User with workspace write access | User with workspace write access submits Task form | inferred [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |

- Side effects (conditional): Goal (milestones, progress, revision) when milestones or progress changed [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Task form
  participant s1 as System
  participant d1 as Data Goal
  participant d2 as Data Task
  a1->>u1: Update a task
  u1->>s1: Update a task
  s1->>s1: checks model fields set
  s1->>s1: checks
  s1->>s1: checks
  s1->>d1: reads
  s1->>d2: updates
  opt may update Goal
  s1->>d1: updates
  end
  s1-->>u1: result
  break rejected
  s1-->>u1: task patch must contain at least one mu…
  end
  break rejected
  s1-->>u1: instant timestamps must include a timez…
  end
  break rejected
  s1-->>u1: title cannot be cleared
  end
  break rejected
  s1-->>u1: status cannot be cleared
  end
  Note over s1: 10 more exceptions: see table
```

[tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)

## Preconditions

- Requires workspace write. [tasks/routes.py:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L159-L159)

## Main Flow

1. A user with workspace write access submits the update task action from the Task form. [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)
2. The system checks that the request does not break this rule: task patch must contain at least one mutation field. [tasks/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L71)
3. The system checks that the request does not break this rule: instant timestamps must include a timezone offset. [tasks/schemas.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L63-L64)
4. The system checks that the request does not break this rule: title cannot be cleared. [tasks/schemas.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L72-L73)
5. The system checks the request. [tasks/schemas.py:57-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L57-L57) [tasks/schemas.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L49-L49)
6. The system reads the Goal linked to the task. [goals/public.py:436-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L436-L447)
7. The system recalculates task completed at. [tasks/public.py:516-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L516-L520)
8. The system updates the Task. [tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639)
9. The system calculates the goal progress. [goals/public.py:525-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L525-L525) [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)
10. The system may update Goal (milestones, progress, revision) when milestones or progress changed. [goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "task patch must contain at least one mutation field" when the patch contains no mutation field beyond the expected revision [tasks/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L71) | 422: task patch must contain at least one mutation field |  | [BR-GOA-82](fn-rules--cap-3f0d8680) |
| E2 | Rejected with "instant timestamps must include a timezone offset" when a provided due or completion timestamp has no timezone offset [tasks/schemas.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L63-L64) | 422: instant timestamps must include a timezone offset |  | [BR-GOA-94](fn-rules--cap-3f0d8680) |
| E3 | The request is rejected with the message "title cannot be cleared" when the title is set to empty. [tasks/schemas.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L72-L73) [tasks/public.py:626-627](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L626-L627) | 422: title cannot be cleared |  | [BR-GOA-38](fn-rules--cap-3f0d8680), [BR-GOA-36](fn-rules--cap-3f0d8680) |
| E4 | Rejected with "status cannot be cleared" when the patch includes status and it is being cleared to empty [tasks/schemas.py:74-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L74-L75) | 422: status cannot be cleared |  | [BR-GOA-35](fn-rules--cap-3f0d8680) |
| E5 | The request is rejected with the message "due_date and due_at are mutually exclusive" when both due representations are set in the same patch. [tasks/schemas.py:76-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L76-L77) [tasks/public.py:613-614](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L613-L614) | 422: due_date and due_at are mutually exclusive |  | [BR-GOA-78](fn-rules--cap-3f0d8680), [BR-GOA-71](fn-rules--cap-3f0d8680) |
| E6 | Rejected with "entity_ids must contain at most 100 unique IDs" when entity IDs are supplied and either repeat an ID or number more than 100 [tasks/schemas.py:78-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L78-L81) | 422: entity_ids must contain at most 100 unique IDs |  | [BR-GOA-79](fn-rules--cap-3f0d8680) |
| E7 | The request is rejected with the outcome "Task not found" when the task cannot be found. [tasks/public.py:537-544](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L537-L544) [tasks/routes.py:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L43) | 404: Task not found |  | [BR-GOA-70](fn-rules--cap-3f0d8680), [BR-GOA-84](fn-rules--cap-3f0d8680) |
| E8 | Rejected with "Goal link is missing or foreign" (HTTP 422) when the goals found for the task do not exactly match the requested goal links [goals/public.py:449-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L449-L450) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) | 422: Goal link is missing or foreign |  | [BR-GOA-96](fn-rules--cap-3f0d8680) |
| E9 | Rejected with "Task link changed during update" (HTTP 409) when the task's goal link no longer matches the goal read earlier [tasks/public.py:553-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L553-L554) [tasks/routes.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L48) | 409: Task link changed during update | This task changed elsewhere. Your draft is retained; review the current task before retrying. [tasks/task-form.tsx:146-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L146-L146) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-GOA-87](fn-rules--cap-3f0d8680) |
| E10 | Rejected with "Expected revision {expected_revision} but task is at {task.revision}" (HTTP 409) when the task revision differs from the expected revision [tasks/public.py:555-560](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L555-L560) [tasks/routes.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L48) | 409: Expected revision {expected_revision} but task is at {task.revision} | This task changed elsewhere. Your draft is retained; review the current task before retrying. [tasks/task-form.tsx:146-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L146-L146) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-GOA-88](fn-rules--cap-3f0d8680) |
| E11 | Rejected with "goal_id must identify an active goal owned by this account" (HTTP 422) when no active goal with the given id exists in this account's workspace [goals/public.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L420-L421) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) | 422: goal_id must identify an active goal owned by this account |  | [BR-GOA-45](fn-rules--cap-3f0d8680) |
| E12 | Rejected with "entity_ids must identify current canonical entities" (HTTP 422) (condition: entities.get_entity_refs raises LookupError) [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) | 422: entity_ids must identify current canonical entities |  | [BR-GOA-42](fn-rules--cap-3f0d8680) |
| E13 | Rejected with "completed_at is only valid for a done task" (HTTP 422) when a completion timestamp is being set while the resulting status is not "done" [tasks/public.py:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L628-L629) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) | 422: completed_at is only valid for a done task |  | [BR-GOA-97](fn-rules--cap-3f0d8680) |
| E14 | Rejected with "Goal revision counter has reached the maximum safe integer limit" when the goal's revision counter has reached the maximum safe limit (shown as "Goal revision counter has reached the maximum safe integer limit" on UC-GOA-05) (shown as "Goal revision counter has reached the maximum safe integer limit" on UC-GOA-07) (shown as "Goal revision counter has reached the maximum safe integer limit" on UC-GOA-08) (shown as "Goal revision counter has reached the maximum safe integer limit" on UC-GOA-01) [goals/public.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L529-L534)  | 409: Goal revision counter has reached the maximum safe integer limit | This task changed elsewhere. Your draft is retained; review the current task before retrying. [tasks/task-form.tsx:146-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L146-L146) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-GOA-47](fn-rules--cap-3f0d8680) |

### Consistency checks on stored data

| # | When | Result | Rule |
|---|---|---|---|
| C1 | Rejected with "Task revision counter has reached the maximum safe integer limit" (HTTP 409) when the task revision has reached the maximum safe limit [tasks/public.py:561-566](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L561-L566) [tasks/routes.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L48) | Task revision counter has reached the maximum safe integer limit | [BR-GOA-90](fn-rules--cap-3f0d8680) |


## Postconditions

- The system updates the Task. [tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639)
- The system may update Goal (milestones, progress, revision) when milestones or progress changed. [goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537)

## Business Rules

[BR-GOA-10](fn-rules--cap-3f0d8680), [BR-GOA-104](fn-rules--cap-3f0d8680), [BR-GOA-106](fn-rules--cap-3f0d8680), [BR-GOA-108](fn-rules--cap-3f0d8680), [BR-GOA-26](fn-rules--cap-3f0d8680), [BR-GOA-30](fn-rules--cap-3f0d8680), [BR-GOA-35](fn-rules--cap-3f0d8680), [BR-GOA-36](fn-rules--cap-3f0d8680), [BR-GOA-38](fn-rules--cap-3f0d8680), [BR-GOA-42](fn-rules--cap-3f0d8680), [BR-GOA-45](fn-rules--cap-3f0d8680), [BR-GOA-47](fn-rules--cap-3f0d8680), [BR-GOA-70](fn-rules--cap-3f0d8680), [BR-GOA-71](fn-rules--cap-3f0d8680), [BR-GOA-78](fn-rules--cap-3f0d8680), [BR-GOA-79](fn-rules--cap-3f0d8680), [BR-GOA-82](fn-rules--cap-3f0d8680), [BR-GOA-84](fn-rules--cap-3f0d8680), [BR-GOA-87](fn-rules--cap-3f0d8680), [BR-GOA-88](fn-rules--cap-3f0d8680), [BR-GOA-90](fn-rules--cap-3f0d8680), [BR-GOA-94](fn-rules--cap-3f0d8680), [BR-GOA-96](fn-rules--cap-3f0d8680), [BR-GOA-97](fn-rules--cap-3f0d8680) [tasks/schemas.py:57-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L57-L57) [goals/public.py:714-714](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L714-L714)

## Test Scenarios

- [Test Scenarios: Goal and task planning](fn-tests--cap-3f0d8680) [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)

## Traceability

| Item | Code |
|---|---|
| S1 | `updateTask` [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |
| S2 | `TaskUpdate.due_fields_are_exclusive` [tasks/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L71) |
| S3 | `TaskUpdate.instants_must_be_aware` [tasks/schemas.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L63-L64) |
| S4 | `TaskUpdate.due_fields_are_exclusive` [tasks/schemas.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L72-L73) |
| S5 | — [tasks/schemas.py:57-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L57-L57) [tasks/schemas.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L49-L49) |
| S6 | `lock_owned_goal_links` [goals/public.py:436-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L436-L447) |
| S7 | `_apply_task_patch` [tasks/public.py:516-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L516-L520) |
| S8 | `update_task` [tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639) |
| S9 | `reconcile_task_milestone` [goals/public.py:525-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L525-L525) [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302) |
| S10 | `reconcile_task_milestone` [goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537) |
| E1 | `TaskUpdate.due_fields_are_exclusive` [tasks/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L71) |
| E2 | `TaskUpdate.instants_must_be_aware` [tasks/schemas.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L63-L64) |
| E3 | `TaskUpdate.due_fields_are_exclusive` [tasks/schemas.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L72-L73) [tasks/public.py:626-627](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L626-L627) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) |
| E4 | `TaskUpdate.due_fields_are_exclusive` [tasks/schemas.py:74-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L74-L75) |
| E5 | `TaskUpdate.due_fields_are_exclusive` [tasks/schemas.py:76-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L76-L77) [tasks/public.py:613-614](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L613-L614) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) |
| E6 | `TaskUpdate.due_fields_are_exclusive` [tasks/schemas.py:78-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L78-L81) |
| E7 | `_task_goal_locator` [tasks/public.py:537-544](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L537-L544) [tasks/routes.py:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L43) [tasks/public.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L599-L600) |
| E8 | `lock_owned_goal_links` [goals/public.py:449-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L449-L450) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) |
| E9 | `_require_update_revision` [tasks/public.py:553-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L553-L554) [tasks/routes.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L48) |
| E10 | `_require_update_revision` [tasks/public.py:555-560](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L555-L560) [tasks/routes.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L48) |
| E11 | `require_active_goal_link` [goals/public.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L420-L421) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) |
| E12 | `validate_entity_references_for_write` [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) |
| E13 | `update_task` [tasks/public.py:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L628-L629) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) |
| E14 | `reconcile_task_milestone` [goals/public.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L529-L534)  [tasks/routes.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L48) |
| C1 | `_require_update_revision` [tasks/public.py:561-566](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L561-L566) [tasks/routes.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L48) |
| UC-GOA-08 | `updateTask` [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |
