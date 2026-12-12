# UC-TAS-05: Update task

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-TAS-05 | The system updates Task. | User with workspace write access | User with workspace write access submits Task form | inferred [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |

- Side effects (conditional): Goal [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Task form
  participant s1 as System
  participant d1 as Data Goal
  participant d2 as Data Task
  a1->>u1: Update task
  u1->>s1: Update task
  s1->>s1: checks model fields set
  s1->>s1: validates the request
  s1->>d1: reads
  s1->>s1: checks task
  s1->>d2: updates
  opt may update Goal
  s1->>d1: updates
  end
  s1-->>u1: result
  break rejected
  s1-->>u1: task patch must contain at least one mu…
  end
  break rejected
  s1-->>u1: Task not found
  end
  break rejected
  s1-->>u1: Goal link is missing or foreign
  end
  break rejected
  s1-->>u1: This task changed elsewhere. Your draft…
  end
  Note over s1: 8 more exceptions: see table
```

[tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)

## Preconditions

- Requires workspace write. [tasks/routes.py:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L159-L159)

## Main Flow

1. The user with workspace write access submits the updated task from the task form. [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)
2. The system checks that the request does not break this rule: task patch must contain at least one mutation field. [tasks/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L71)
3. The system validates the incoming update request. [tasks/schemas.py:57-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L57-L57) [tasks/schemas.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L49-L49)
4. The system reads the goal record linked to the task. [goals/public.py:436-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L436-L447)
5. The system verifies task. [tasks/public.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L599-L600)
6. The system checks that the request does not break this rule: due_date and due_at are mutually exclusive. [tasks/public.py:613-614](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L613-L614)
7. The system calculates the completion time for the task. [tasks/public.py:516-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L516-L520)
8. The system saves the updated task. [tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639)
9. The system recalculates the progress of the goal. [goals/public.py:525-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L525-L525) [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)
10. The system may save the goal with its recalculated progress. [goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "task patch must contain at least one mutation field" when the patch contains no field other than the expected revision [tasks/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L71) | task patch must contain at least one mutation field |  | [BR-TAS-40](fn-rules--cap-81273fd8) |
| E2 | If the condition is not met, the system shows "Task not found". [tasks/public.py:537-544](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L537-L544) [tasks/routes.py:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L43) | 404: Task not found |  | [BR-TAS-34](fn-rules--cap-81273fd8), [BR-TAS-41](fn-rules--cap-81273fd8) |
| E3 | Rejected with "Goal link is missing or foreign" when the goals returned by the lookup do not exactly match the goal IDs requested [goals/public.py:449-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L449-L450) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) | 422: Goal link is missing or foreign |  | [BR-TAS-50](fn-rules--cap-81273fd8) |
| E4 | Rejected with "Task link changed during update" when the task's goal link differs from the value read before the update [tasks/public.py:553-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L553-L554) [tasks/routes.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L48) | 409: Task link changed during update | This task changed elsewhere. Your draft is retained; review the current task before retrying. [tasks/task-form.tsx:146-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L146-L146) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-TAS-43](fn-rules--cap-81273fd8) |
| E5 | Rejected with "Expected revision {expected_revision} but task is at {task.revision}" when the task's current revision differs from the expected revision [tasks/public.py:555-560](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L555-L560) [tasks/routes.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L48) | 409: Expected revision {expected_revision} but task is at {task.revision} | This task changed elsewhere. Your draft is retained; review the current task before retrying. [tasks/task-form.tsx:146-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L146-L146) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-TAS-44](fn-rules--cap-81273fd8) |
| E6 | Rejected with "Task revision counter has reached the maximum safe integer limit" when the task's revision counter is at or above the maximum safe integer limit [tasks/public.py:561-566](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L561-L566) [tasks/routes.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L48) | 409: Task revision counter has reached the maximum safe integer limit | This task changed elsewhere. Your draft is retained; review the current task before retrying. [tasks/task-form.tsx:146-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L146-L146) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-TAS-46](fn-rules--cap-81273fd8) |
| E7 | Rejected with "due_date and due_at are mutually exclusive" when the resulting task would have both a due date and a due time [tasks/public.py:613-614](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L613-L614) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) | 422: due_date and due_at are mutually exclusive |  | [BR-TAS-35](fn-rules--cap-81273fd8) |
| E8 | Rejected with "goal_id must identify an active goal owned by this account" when no active goal owned by this account matches the given goal identifier [goals/public.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L420-L421) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) | 422: goal_id must identify an active goal owned by this account |  | [BR-TAS-24](fn-rules--cap-81273fd8) |
| E9 | Rejected with "entity_ids must identify current canonical entities" (condition: entities.get_entity_refs raises LookupError) [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) | 422: entity_ids must identify current canonical entities |  | [BR-GEN-55](fn-rules--cap-gen) |
| E10 | Rejected with "title cannot be cleared" when a title change is included in the update and the title is cleared [tasks/public.py:626-627](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L626-L627) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) | 422: title cannot be cleared |  | [BR-GEN-36](fn-rules--cap-gen) |
| E11 | Rejected with "completed_at is only valid for a done task" when a completion time is being set on a task whose next status is not "done" [tasks/public.py:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L628-L629) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) | 422: completed_at is only valid for a done task |  | [BR-TAS-51](fn-rules--cap-81273fd8) |
| E12 | Rejected with "Goal revision counter has reached the maximum safe integer limit" when the goal revision is at or above the maximum safe revision limit [goals/public.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L529-L534)  | 409: Goal revision counter has reached the maximum safe integer limit | This task changed elsewhere. Your draft is retained; review the current task before retrying. [tasks/task-form.tsx:146-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L146-L146) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-TAS-25](fn-rules--cap-81273fd8) |


## Postconditions

- The system saves the updated task. [tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639)
- The system may save the goal with its recalculated progress. [goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537)

## Business Rules

[BR-GEN-36](fn-rules--cap-gen), [BR-GEN-55](fn-rules--cap-gen), [BR-GOA-23](fn-rules--cap-3f0d8680), [BR-GOA-24](fn-rules--cap-3f0d8680), [BR-TAS-09](fn-rules--cap-81273fd8), [BR-TAS-19](fn-rules--cap-81273fd8), [BR-TAS-21](fn-rules--cap-81273fd8), [BR-TAS-24](fn-rules--cap-81273fd8), [BR-TAS-25](fn-rules--cap-81273fd8), [BR-TAS-34](fn-rules--cap-81273fd8), [BR-TAS-35](fn-rules--cap-81273fd8), [BR-TAS-40](fn-rules--cap-81273fd8), [BR-TAS-41](fn-rules--cap-81273fd8), [BR-TAS-43](fn-rules--cap-81273fd8), [BR-TAS-44](fn-rules--cap-81273fd8), [BR-TAS-46](fn-rules--cap-81273fd8), [BR-TAS-50](fn-rules--cap-81273fd8), [BR-TAS-51](fn-rules--cap-81273fd8), [BR-TAS-59](fn-rules--cap-81273fd8) [goals/public.py:669-670](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L669-L670) [tasks/public.py:626-627](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L626-L627)

## Test Scenarios

- [Test Scenarios: Owner task and strategic goal planning](fn-tests--cap-81273fd8) [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)

## Traceability

| Item | Code |
|---|---|
| S1 | `updateTask` [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |
| S2 | `TaskUpdate.due_fields_are_exclusive` [tasks/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L71) |
| S3 | — [tasks/schemas.py:57-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L57-L57) [tasks/schemas.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L49-L49) |
| S4 | `lock_owned_goal_links` [goals/public.py:436-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L436-L447) |
| S5 | `update_task` [tasks/public.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L599-L600) |
| S6 | `update_task` [tasks/public.py:613-614](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L613-L614) |
| S7 | `_apply_task_patch` [tasks/public.py:516-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L516-L520) |
| S8 | `update_task` [tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639) |
| S9 | `reconcile_task_milestone` [goals/public.py:525-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L525-L525) [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302) |
| S10 | `reconcile_task_milestone` [goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537) |
| E1 | `TaskUpdate.due_fields_are_exclusive` [tasks/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L71) |
| E2 | `_task_goal_locator` [tasks/public.py:537-544](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L537-L544) [tasks/routes.py:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L43) [tasks/public.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L599-L600) |
| E3 | `lock_owned_goal_links` [goals/public.py:449-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L449-L450) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) |
| E4 | `_require_update_revision` [tasks/public.py:553-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L553-L554) [tasks/routes.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L48) |
| E5 | `_require_update_revision` [tasks/public.py:555-560](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L555-L560) [tasks/routes.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L48) |
| E6 | `_require_update_revision` [tasks/public.py:561-566](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L561-L566) [tasks/routes.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L48) |
| E7 | `update_task` [tasks/public.py:613-614](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L613-L614) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) |
| E8 | `require_active_goal_link` [goals/public.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L420-L421) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) |
| E9 | `validate_entity_references_for_write` [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) |
| E10 | `update_task` [tasks/public.py:626-627](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L626-L627) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) |
| E11 | `update_task` [tasks/public.py:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L628-L629) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) |
| E12 | `reconcile_task_milestone` [goals/public.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L529-L534)  [tasks/routes.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L48) |
| UC-TAS-05 | `updateTask` [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |
