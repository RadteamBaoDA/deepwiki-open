# UC-GOA-03: Update goal

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-GOA-03 | Users with workspace write access change an existing goal's details and progress while preventing conflicting edits from overwriting each other. | User with workspace write access | User with workspace write access chooses "Edit goal" on Goal detail | inferred [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) |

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
  break goal missing
  s1-->>u1: goal missing
  end
  break goal conflict
  s1-->>u1: goal conflict
  end
  break rejected
  s1-->>u1: title cannot be cleared
  end
  Note over s1: 8 more exceptions: see table
```

[goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56)

## Preconditions

- Requires workspace write. [goals/routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L127-L127)

## Main Flow

1. The user with workspace write access chooses Edit goal on the Goal detail screen to update the goal. [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56)
2. The system checks that the update changes at least one field, because a request that only carries the expected revision is rejected. [goals/schemas.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L82-L83)
3. The system checks that the update request is well formed. [goals/schemas.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L76-L76)
4. The system rejects the update when the expected revision differs from the goal's current revision. [goals/public.py:656-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L656-L661)
5. The system rejects the update when the goal revision has reached the maximum safe integer limit. [goals/public.py:662-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L662-L667)
6. The system recalculates the goal progress. [goals/public.py:714-714](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L714-L714) [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)
7. The system saves the updated goal. [goals/public.py:716-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L716-L722)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "goal patch must contain at least one mutation field" when the goal update contains no field other than the expected revision [goals/schemas.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L82-L83) | goal patch must contain at least one mutation field |  | [BR-GOA-11](fn-rules--cap-3f0d8680) |
| E2 | Rejected when no matching goal row is found [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401) | goal missing |  | [BR-GEN-91](fn-rules--cap-gen) |
| E3 | Rejected when the expected revision in the payload differs from the goal's current revision (code stale_revision) [goals/public.py:656-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L656-L661) | goal conflict |  | [BR-GOA-20](fn-rules--cap-3f0d8680) |
| E4 | Rejected when the goal's revision counter has reached the maximum safe limit (code revision_exhausted) [goals/public.py:662-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L662-L667) | goal conflict |  | [BR-GOA-14](fn-rules--cap-3f0d8680) |
| E5 | Rejected with "title cannot be cleared" when the title is included in the update and is being cleared [goals/public.py:669-670](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L669-L670) | title cannot be cleared |  | [BR-GEN-36](fn-rules--cap-gen) |
| E6 | Rejected with "status cannot be cleared" when the status is included in the update as an empty value [goals/public.py:671-672](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L671-L672) | status cannot be cleared |  | [BR-GOA-22](fn-rules--cap-3f0d8680) |
| E7 | Rejected with "A goal may link at most 100 unique milestone tasks" when the goal's milestone task links number more than 100 or repeat a task [tasks/public.py:942-943](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L942-L943) | A goal may link at most 100 unique milestone tasks |  | [BR-GOA-18](fn-rules--cap-3f0d8680) |
| E8 | Rejected with "Historical task links must also be present in the milestone list" when a retained historical task link is not present in the goal's milestone task list [tasks/public.py:944-945](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L944-L945) | Historical task links must also be present in the milestone list |  | [BR-GOA-19](fn-rules--cap-3f0d8680) |
| E9 | Rejected with "Milestone task links must identify live tasks or existing tombstone history for this goal" when the task IDs do not match the live tasks identified for this goal, or any linked task is deleted and not among the allowed deleted task IDs [tasks/public.py:960-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L960-L965) | Milestone task links must identify live tasks or existing tombstone history for this goal |  | [BR-GOA-21](fn-rules--cap-3f0d8680) |
| E10 | Rejected with "Linked task lookup requires at most 100 unique IDs" when the linked task lookup includes more than 100 task IDs or contains duplicate task IDs [tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917) | Linked task lookup requires at most 100 unique IDs |  | [BR-GEN-71](fn-rules--cap-gen) |
| E11 | Rejected with "A goal may contain at most 100 milestone, task, and entity references" when the combined number of milestones, linked tasks and entity references on the goal exceeds 100 [goals/public.py:690-691](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L690-L691) | A goal may contain at most 100 milestone, task, and entity references |  | [BR-GOA-15](fn-rules--cap-3f0d8680) |
| E12 | Rejected with "entity_ids must identify current canonical entities" (condition: entities.get_entity_refs raises LookupError) [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365) | entity_ids must identify current canonical entities |  | [BR-GEN-55](fn-rules--cap-gen) |


## Postconditions

- The system saves the updated goal. [goals/public.py:716-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L716-L722)

## Business Rules

[BR-GEN-36](fn-rules--cap-gen), [BR-GEN-55](fn-rules--cap-gen), [BR-GEN-71](fn-rules--cap-gen), [BR-GEN-91](fn-rules--cap-gen), [BR-GOA-11](fn-rules--cap-3f0d8680), [BR-GOA-14](fn-rules--cap-3f0d8680), [BR-GOA-15](fn-rules--cap-3f0d8680), [BR-GOA-18](fn-rules--cap-3f0d8680), [BR-GOA-19](fn-rules--cap-3f0d8680), [BR-GOA-20](fn-rules--cap-3f0d8680), [BR-GOA-21](fn-rules--cap-3f0d8680), [BR-GOA-22](fn-rules--cap-3f0d8680), [BR-GOA-23](fn-rules--cap-3f0d8680), [BR-GOA-24](fn-rules--cap-3f0d8680), [BR-TAS-08](fn-rules--cap-81273fd8) [goals/public.py:669-670](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L669-L670) [tasks/public.py:626-627](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L626-L627)

## Test Scenarios

- [Test Scenarios: Owner goal and task management](fn-tests--cap-3f0d8680) [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56)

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
| E2 | `_lock_goal` [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401) |
| E3 | `update_goal` [goals/public.py:656-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L656-L661) |
| E4 | `update_goal` [goals/public.py:662-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L662-L667) |
| E5 | `update_goal` [goals/public.py:669-670](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L669-L670) |
| E6 | `update_goal` [goals/public.py:671-672](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L671-L672) |
| E7 | `validate_linked_tasks` [tasks/public.py:942-943](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L942-L943) |
| E8 | `validate_linked_tasks` [tasks/public.py:944-945](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L944-L945) |
| E9 | `validate_linked_tasks` [tasks/public.py:960-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L960-L965) |
| E10 | `linked_task_completion` [tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917) |
| E11 | `update_goal` [goals/public.py:690-691](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L690-L691) |
| E12 | `validate_entity_references_for_write` [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365) |
| UC-GOA-03 | `updateGoal` [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) |
