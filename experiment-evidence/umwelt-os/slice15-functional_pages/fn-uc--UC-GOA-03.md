# UC-GOA-03: Update goal

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-GOA-03 | The system updates Goal. | User with workspace write access | User with workspace write access chooses "Edit goal" on Goal detail | inferred [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Goal detail
  participant s1 as System
  participant d1 as Data Goal
  a1->>u1: Edit goal
  u1->>s1: Update goal
  s1->>s1: checks fields
  s1->>s1: validates the request
  s1->>s1: checks payload expected revision, goal…
  s1->>d1: updates
  s1-->>u1: result
  break rejected
  s1-->>u1: goal patch must contain at least one mu…
  end
  break rejected
  s1-->>u1: Goal not found
  end
  break goal conflict
  s1-->>u1: Goal revision is stale no deletion was…
  end
  break rejected
  s1-->>u1: title cannot be cleared
  end
  Note over s1: 7 more exceptions: see table
```

[goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56)

## Preconditions

- Requires workspace write. [goals/routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L127-L127)

## Main Flow

1. The user with workspace write access chooses Edit goal on the Goal detail screen. [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56)
2. The system checks that the update changes at least one field beyond the revision number and rejects a revision-only request. [goals/schemas.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L82-L83)
3. The system checks that the submitted update request is well formed. [goals/schemas.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L76-L76)
4. The system checks that the revision the user submitted matches the goal's current revision and rejects the update as stale if it does not. [goals/public.py:656-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L656-L661)
5. The system checks that the goal's revision counter has not reached its maximum limit and rejects the update if it has. [goals/public.py:662-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L662-L667)
6. The system recalculates the goal's progress. [goals/public.py:714-714](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L714-L714) [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)
7. The system saves the updated Goal. [goals/public.py:716-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L716-L722)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "goal patch must contain at least one mutation field" when the goal update's only submitted field is the expected revision [goals/schemas.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L82-L83) | goal patch must contain at least one mutation field |  | [BR-GOA-11](fn-rules--cap-3f0d8680) |
| E2 | Rejected when the goal row is missing [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401)  | 404: Goal not found |  | [BR-GEN-91](fn-rules--cap-gen) |
| E3 | The update is rejected as a goal conflict when the submitted revision does not match the goal's current revision. [goals/public.py:656-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L656-L661)  | 409: goal conflict | Goal revision is stale; no deletion was replayed. [goals/goal-detail.tsx:490-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L490-L490) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-GOA-20](fn-rules--cap-3f0d8680), [BR-GOA-14](fn-rules--cap-3f0d8680) |
| E4 | Rejected with "title cannot be cleared" when a title change is included in the update and the title is cleared [goals/public.py:669-670](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L669-L670)  | 422: title cannot be cleared |  | [BR-GEN-36](fn-rules--cap-gen) |
| E5 | Rejected with "status cannot be cleared" when the goal status is included in the update with no value [goals/public.py:671-672](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L671-L672)  | 422: status cannot be cleared |  | [BR-GOA-22](fn-rules--cap-3f0d8680) |
| E6 | Rejected with "A goal may link at most 100 unique milestone tasks" when the goal links more than 100 milestone tasks or repeats a milestone task [tasks/public.py:942-943](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L942-L943)  | 422: A goal may link at most 100 unique milestone tasks |  | [BR-GOA-18](fn-rules--cap-3f0d8680) |
| E7 | Rejected with "Historical task links must also be present in the milestone list" when the historical task links to keep are not all contained in the goal's milestone task list [tasks/public.py:944-945](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L944-L945)  | 422: Historical task links must also be present in the milestone list |  | [BR-GOA-19](fn-rules--cap-3f0d8680) |
| E8 | Rejected with "Milestone task links must identify live tasks or existing tombstone history for this goal" when the set of matched task IDs differs from the requested task IDs, or any matched task is deleted and not among the allowed deleted IDs [tasks/public.py:960-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L960-L965)  | 422: Milestone task links must identify live tasks or existing tombstone history for this goal |  | [BR-GOA-21](fn-rules--cap-3f0d8680) |
| E9 | Rejected with "Linked task lookup requires at most 100 unique IDs" when the list contains more than 100 task IDs or repeats a task ID [tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917)  | 422: Linked task lookup requires at most 100 unique IDs |  | [BR-GEN-71](fn-rules--cap-gen) |
| E10 | Rejected with "A goal may contain at most 100 milestone, task, and entity references" when the goal would hold more than 100 milestone, task and entity references combined [goals/public.py:690-691](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L690-L691)  | 422: A goal may contain at most 100 milestone, task, and entity references |  | [BR-GOA-15](fn-rules--cap-3f0d8680) |
| E11 | Rejected with "entity_ids must identify current canonical entities" (condition: entities.get_entity_refs raises LookupError) [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365)  | 422: entity_ids must identify current canonical entities |  | [BR-GEN-55](fn-rules--cap-gen) |


## Postconditions

- The system saves the updated Goal. [goals/public.py:716-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L716-L722)

## Business Rules

[BR-GEN-36](fn-rules--cap-gen), [BR-GEN-55](fn-rules--cap-gen), [BR-GEN-71](fn-rules--cap-gen), [BR-GEN-91](fn-rules--cap-gen), [BR-GOA-11](fn-rules--cap-3f0d8680), [BR-GOA-14](fn-rules--cap-3f0d8680), [BR-GOA-15](fn-rules--cap-3f0d8680), [BR-GOA-18](fn-rules--cap-3f0d8680), [BR-GOA-19](fn-rules--cap-3f0d8680), [BR-GOA-20](fn-rules--cap-3f0d8680), [BR-GOA-21](fn-rules--cap-3f0d8680), [BR-GOA-22](fn-rules--cap-3f0d8680), [BR-GOA-23](fn-rules--cap-3f0d8680), [BR-GOA-24](fn-rules--cap-3f0d8680), [BR-TAS-08](fn-rules--cap-81273fd8) [goals/public.py:669-670](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L669-L670) [tasks/public.py:626-627](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L626-L627)

## Test Scenarios

- [Test Scenarios: Goal and task management](fn-tests--cap-3f0d8680) [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56)

## Traceability

| Item | Code |
|---|---|
| S1 | `updateGoal` [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) |
| S2 | `GoalUpdate.patch_has_mutation` [goals/schemas.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L82-L83) |
| S3 | — [goals/schemas.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L76-L76) |
| S4 | `update_goal` [goals/public.py:656-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L656-L661) |
| S5 | `update_goal` [goals/public.py:662-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L662-L667) |
| S6 | `update_goal` [goals/public.py:714-714](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L714-L714) [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302) |
| S7 | `update_goal` [goals/public.py:716-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L716-L722) |
| E1 | `GoalUpdate.patch_has_mutation` [goals/schemas.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L82-L83) |
| E2 | `_lock_goal` [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401)  |
| E3 | `update_goal` [goals/public.py:656-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L656-L661)  [goals/public.py:662-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L662-L667) |
| E4 | `update_goal` [goals/public.py:669-670](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L669-L670)  |
| E5 | `update_goal` [goals/public.py:671-672](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L671-L672)  |
| E6 | `validate_linked_tasks` [tasks/public.py:942-943](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L942-L943)  |
| E7 | `validate_linked_tasks` [tasks/public.py:944-945](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L944-L945)  |
| E8 | `validate_linked_tasks` [tasks/public.py:960-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L960-L965)  |
| E9 | `linked_task_completion` [tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917)  |
| E10 | `update_goal` [goals/public.py:690-691](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L690-L691)  |
| E11 | `validate_entity_references_for_write` [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365)  |
| UC-GOA-03 | `updateGoal` [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) |
