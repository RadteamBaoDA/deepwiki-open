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
  break task missing
  s1-->>u1: task missing
  end
  break rejected
  s1-->>u1: A task mutation may link at most two di…
  end
  break rejected
  s1-->>u1: Goal link is missing or foreign
  end
  Note over s1: 11 more exceptions: see table
```

[tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)

## Preconditions

- Requires workspace write. [tasks/routes.py:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L159-L159)

## Main Flow

1. The user with workspace write access submits the task form to update the task. [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)
2. The system checks that the update changes at least one field beyond the expected revision and rejects it otherwise. [tasks/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L71)
3. The system validates the incoming update request. [tasks/schemas.py:57-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L57-L57) [tasks/schemas.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L49-L49)
4. The system reads the goal records needed for the task update. [goals/public.py:436-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L436-L447)
5. The system confirms that the task exists and has not been deleted, and rejects the update if it does not. [tasks/public.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L599-L600)
6. The system checks that the request does not break this rule: due_date and due_at are mutually exclusive. [tasks/public.py:613-614](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L613-L614)
7. The system calculates the completion time for the task. [tasks/public.py:516-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L516-L520)
8. The system saves the updated task. [tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639)
9. The system recalculates the progress of the affected goal. [goals/public.py:525-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L525-L525) [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)
10. The system may save the recalculated progress to the goal. [goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "task patch must contain at least one mutation field" when the patch contains no field other than the expected revision [tasks/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L71) | task patch must contain at least one mutation field |  | [BR-TAS-40](fn-rules--cap-81273fd8) |
| E2 | Rejected when no goal link is given and the task ID does not match a non-deleted task in the caller's workspace [tasks/public.py:537-544](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L537-L544) | task missing |  | [BR-TAS-34](fn-rules--cap-81273fd8) |
| E3 | Rejected with "A task mutation may link at most two distinct goals" when the task mutation links more than two goals or repeats the same goal [goals/public.py:432-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L432-L433) | A task mutation may link at most two distinct goals |  | [BR-TAS-29](fn-rules--cap-81273fd8) |
| E4 | Rejected with "Goal link is missing or foreign" when the goals found for the submitted goal IDs do not exactly match the goal IDs requested [goals/public.py:449-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L449-L450) | Goal link is missing or foreign |  | [BR-TAS-50](fn-rules--cap-81273fd8) |
| E5 | Rejected when no non-deleted task in the workspace matches the requested task [tasks/public.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L599-L600) | task missing |  | [BR-TAS-41](fn-rules--cap-81273fd8) |
| E6 | Rejected with "Task link changed during update" when the task's goal link has changed since the task was read [tasks/public.py:553-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L553-L554) | Task link changed during update | This task changed elsewhere. Your draft is retained; review the current task before retrying. [tasks/task-form.tsx:146-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L146-L146) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-TAS-43](fn-rules--cap-81273fd8) |
| E7 | Rejected with "Expected revision {expected_revision} but task is at {task.revision}" when the task revision differs from the expected revision [tasks/public.py:555-560](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L555-L560) | Expected revision {expected_revision} but task is at {task.revision} | This task changed elsewhere. Your draft is retained; review the current task before retrying. [tasks/task-form.tsx:146-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L146-L146) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-TAS-44](fn-rules--cap-81273fd8) |
| E8 | Rejected with "Task revision counter has reached the maximum safe integer limit" when the task revision is at or above the maximum safe integer limit [tasks/public.py:561-566](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L561-L566) | Task revision counter has reached the maximum safe integer limit | This task changed elsewhere. Your draft is retained; review the current task before retrying. [tasks/task-form.tsx:146-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L146-L146) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-TAS-46](fn-rules--cap-81273fd8) |
| E9 | Rejected with "due_date and due_at are mutually exclusive" when the resulting task would have both a due date and a due time set [tasks/public.py:613-614](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L613-L614) | due_date and due_at are mutually exclusive |  | [BR-TAS-35](fn-rules--cap-81273fd8) |
| E10 | Rejected with "goal_id must identify an active goal owned by this account" when no active goal in the account's workspace matches the given goal identifier [goals/public.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L420-L421) | goal_id must identify an active goal owned by this account |  | [BR-TAS-24](fn-rules--cap-81273fd8) |
| E11 | Rejected with "entity_ids must identify current canonical entities" (condition: entities.get_entity_refs raises LookupError) [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365) | entity_ids must identify current canonical entities |  | [BR-GEN-55](fn-rules--cap-gen) |
| E12 | Rejected with "title cannot be cleared" when the title is included in the update and is being cleared [tasks/public.py:626-627](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L626-L627) | title cannot be cleared |  | [BR-GEN-36](fn-rules--cap-gen) |
| E13 | Rejected with "completed_at is only valid for a done task" when the completion time is included in the update as a non-empty value while the resulting status is not "done" [tasks/public.py:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L628-L629) | completed_at is only valid for a done task |  | [BR-TAS-51](fn-rules--cap-81273fd8) |
| E14 | Rejected with "Task progress reconciliation is bounded to two goals" when the task change affects more than two goals that need progress reconciliation [goals/public.py:497-498](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L497-L498) | Task progress reconciliation is bounded to two goals |  | [BR-TAS-30](fn-rules--cap-81273fd8) |
| E15 | Rejected with "Goal revision counter has reached the maximum safe integer limit" when the goal's revision counter has reached the maximum safe limit [goals/public.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L529-L534) | Goal revision counter has reached the maximum safe integer limit |  | [BR-TAS-25](fn-rules--cap-81273fd8) |


## Postconditions

- The system saves the updated task. [tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639)
- The system may save the recalculated progress to the goal. [goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537)

## Business Rules

[BR-GEN-36](fn-rules--cap-gen), [BR-GEN-55](fn-rules--cap-gen), [BR-GOA-23](fn-rules--cap-3f0d8680), [BR-GOA-24](fn-rules--cap-3f0d8680), [BR-TAS-09](fn-rules--cap-81273fd8), [BR-TAS-19](fn-rules--cap-81273fd8), [BR-TAS-21](fn-rules--cap-81273fd8), [BR-TAS-24](fn-rules--cap-81273fd8), [BR-TAS-25](fn-rules--cap-81273fd8), [BR-TAS-29](fn-rules--cap-81273fd8), [BR-TAS-30](fn-rules--cap-81273fd8), [BR-TAS-34](fn-rules--cap-81273fd8), [BR-TAS-35](fn-rules--cap-81273fd8), [BR-TAS-40](fn-rules--cap-81273fd8), [BR-TAS-41](fn-rules--cap-81273fd8), [BR-TAS-43](fn-rules--cap-81273fd8), [BR-TAS-44](fn-rules--cap-81273fd8), [BR-TAS-46](fn-rules--cap-81273fd8), [BR-TAS-50](fn-rules--cap-81273fd8), [BR-TAS-51](fn-rules--cap-81273fd8), [BR-TAS-59](fn-rules--cap-81273fd8) [goals/public.py:669-670](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L669-L670) [tasks/public.py:626-627](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L626-L627)

## Test Scenarios

- [Test Scenarios: Owner task and goal management](fn-tests--cap-81273fd8) [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)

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
| E2 | `_task_goal_locator` [tasks/public.py:537-544](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L537-L544) |
| E3 | `lock_owned_goal_links` [goals/public.py:432-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L432-L433) |
| E4 | `lock_owned_goal_links` [goals/public.py:449-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L449-L450) |
| E5 | `update_task` [tasks/public.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L599-L600) |
| E6 | `_require_update_revision` [tasks/public.py:553-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L553-L554) |
| E7 | `_require_update_revision` [tasks/public.py:555-560](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L555-L560) |
| E8 | `_require_update_revision` [tasks/public.py:561-566](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L561-L566) |
| E9 | `update_task` [tasks/public.py:613-614](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L613-L614) |
| E10 | `require_active_goal_link` [goals/public.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L420-L421) |
| E11 | `validate_entity_references_for_write` [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365) |
| E12 | `update_task` [tasks/public.py:626-627](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L626-L627) |
| E13 | `update_task` [tasks/public.py:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L628-L629) |
| E14 | `reconcile_task_milestone` [goals/public.py:497-498](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L497-L498) |
| E15 | `reconcile_task_milestone` [goals/public.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L529-L534) |
| UC-TAS-05 | `updateTask` [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |
