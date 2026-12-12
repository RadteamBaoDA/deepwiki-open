# UC-GOA-06: Update goal

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-GOA-06 | A workspace the user updates an existing goal's details, milestones, and linked entities after the changes pass validation. | User with workspace write access | User with workspace write access chooses "Edit goal" on Goal detail | inferred [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Goal detail
  participant s1 as System
  participant d1 as Data Goal
  a1->>u1: Edit goal
  u1->>s1: Update goal
  s1->>s1: checks fields
  s1->>s1: checks
  s1->>s1: checks
  s1->>d1: updates
  s1-->>u1: result
  break goal patch must contain at least one mutation field
  s1-->>u1: goal patch must contain at least one mutation field
  end
  break Milestone IDs must be unique
  s1-->>u1: Milestone IDs must be unique
  end
  break title cannot be cleared
  s1-->>u1: title cannot be cleared
  end
  break status cannot be cleared
  s1-->>u1: status cannot be cleared
  end
  Note over s1: 9 more exceptions: see table
```

[goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56)

## Preconditions

- Requires workspace write. [goals/routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L127-L127)

## Main Flow

1. A user with workspace write access chooses Edit goal on the Goal detail screen to update the goal. [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56)
2. The system checks that the request does not break this rule: BR-GOA-40: Rejected with "goal patch must contain at least one mutation field" when the goal update contains no field other than the expected revision. [goals/schemas.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L82-L83)
3. The system checks that the request does not break this rule: BR-GOA-57: Rejected with "Milestone IDs must be unique" when the goal's milestone IDs contain duplicates. [goals/schemas.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L105-L106)
4. The system checks that the request does not break this rule: BR-GOA-55: Rejected with "A goal may contain at most 100 milestone, task, and entity references" when the goal's milestones, distinct linked tasks and entity references together total more than 100. [goals/schemas.py:134-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L134-L136)
5. The system checks the update request. [goals/schemas.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L76-L76)
6. The system recalculates the goal progress. [goals/public.py:714-714](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L714-L714) [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)
7. The system saves the updated Goal. [goals/public.py:716-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L716-L722)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "goal patch must contain at least one mutation field" when the goal update contains no field other than the expected revision [goals/schemas.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L82-L83) | 422: "Request validation failed" (detail: "goal patch must contain at least one mutation field") | — | [BR-GOA-40](fn-rules--cap-3f0d8680) |
| E2 | Rejected with "Milestone IDs must be unique" when the goal's milestone IDs contain duplicates [goals/schemas.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L105-L106) | 422: "Request validation failed" (detail: "Milestone IDs must be unique") | — | [BR-GOA-57](fn-rules--cap-3f0d8680) |
| E3 | Rejected with "title cannot be cleared" when the update includes a title with an empty value [goals/schemas.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L84-L85) | 422: "Request validation failed" (detail: "title cannot be cleared") | — | [BR-GOA-34](fn-rules--cap-3f0d8680) |
| E4 | The update is rejected with the message "status cannot be cleared" when the patch sets the status to empty. [goals/schemas.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L86-L87) [goals/public.py:671-672](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L671-L672) | 422: "Request validation failed" (detail: "status cannot be cleared") | — | [BR-GOA-32](fn-rules--cap-3f0d8680), [BR-GOA-94](fn-rules--cap-3f0d8680) |
| E5 | Rejected with "manual_progress cannot be cleared" when the update includes manual progress with an empty value [goals/schemas.py:88-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L88-L89) | 422: "Request validation failed" (detail: "manual_progress cannot be cleared") | — | [BR-GOA-31](fn-rules--cap-3f0d8680) |
| E6 | Rejected with "entity_ids must contain unique IDs" when the entity list is provided and contains duplicate IDs [goals/schemas.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L90-L91) | 422: "Request validation failed" (detail: "entity_ids must contain unique IDs") | — | [BR-GOA-76](fn-rules--cap-3f0d8680) |
| E7 | Rejected with "A goal may contain at most 100 milestone and entity references" when milestones and entity references are both supplied and together exceed 100 [goals/schemas.py:92-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L92-L97) | 422: "Request validation failed" (detail: "A goal may contain at most 100 milestone and entity references") | — | [BR-GOA-77](fn-rules--cap-3f0d8680) |
| E8 | Rejected when the goal is not found [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401)  | 404: Goal not found | — | [BR-GOA-73](fn-rules--cap-3f0d8680) |
| E9 | The update is rejected as a goal conflict when the submitted expected revision differs from the goal's current revision. [goals/public.py:656-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L656-L661)  | 409: goal conflict | This goal changed elsewhere. Your draft is retained; review current fields before retrying. [goals/goal-form.tsx:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L116-L116) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-GOA-69](fn-rules--cap-3f0d8680), [BR-GOA-45](fn-rules--cap-3f0d8680) |
| E10 | Rejected with "Historical task links must also be present in the milestone list" (HTTP 422) when some retained historical task links are missing from the milestone list [tasks/public.py:944-945](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L944-L945)  | 422: Historical task links must also be present in the milestone list | — | [BR-GOA-68](fn-rules--cap-3f0d8680) |
| E11 | Rejected with "Milestone task links must identify live tasks or existing tombstone history for this goal" (HTTP 422) when the linked tasks found do not match the requested task list, or a deleted task is included that is not allowed as existing history for this goal [tasks/public.py:960-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L960-L965)  | 422: Milestone task links must identify live tasks or existing tombstone history for this goal | — | [BR-GOA-79](fn-rules--cap-3f0d8680) |
| E12 | Rejected with "A goal may contain at most 100 milestone, task, and entity references" (HTTP 422) when the combined count of current milestones, linked task IDs and current entities is over 100 [goals/public.py:690-691](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L690-L691)  | 422: A goal may contain at most 100 milestone, task, and entity references | — | [BR-GOA-48](fn-rules--cap-3f0d8680) |
| E13 | Rejected with "entity_ids must identify current canonical entities" (HTTP 422) when `entities.get_entity_refs(session, list(entity_ids), for_write=True, scope=scope, multi_workspace_enabled=multi_workspace_enabled) raises LookupError` [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365)  | 422: entity_ids must identify current canonical entities | — | [BR-GOA-39](fn-rules--cap-3f0d8680) |

### Consistency checks on stored data

| # | When | Result | Rule |
|---|---|---|---|
| C1 | Rejected with "A goal may contain at most 100 milestone, task, and entity references" when the goal's milestones, distinct linked tasks and entity references together total more than 100 [goals/schemas.py:134-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L134-L136) | A goal may contain at most 100 milestone, task, and entity references | [BR-GOA-55](fn-rules--cap-3f0d8680) |


## Postconditions

- The system saves the updated Goal. [goals/public.py:716-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L716-L722)

## Business Rules

[BR-GOA-09](fn-rules--cap-3f0d8680), [BR-GOA-101](fn-rules--cap-3f0d8680), [BR-GOA-31](fn-rules--cap-3f0d8680), [BR-GOA-32](fn-rules--cap-3f0d8680), [BR-GOA-34](fn-rules--cap-3f0d8680), [BR-GOA-39](fn-rules--cap-3f0d8680), [BR-GOA-40](fn-rules--cap-3f0d8680), [BR-GOA-45](fn-rules--cap-3f0d8680), [BR-GOA-48](fn-rules--cap-3f0d8680), [BR-GOA-55](fn-rules--cap-3f0d8680), [BR-GOA-57](fn-rules--cap-3f0d8680), [BR-GOA-68](fn-rules--cap-3f0d8680), [BR-GOA-69](fn-rules--cap-3f0d8680), [BR-GOA-73](fn-rules--cap-3f0d8680), [BR-GOA-76](fn-rules--cap-3f0d8680), [BR-GOA-77](fn-rules--cap-3f0d8680), [BR-GOA-79](fn-rules--cap-3f0d8680), [BR-GOA-94](fn-rules--cap-3f0d8680), [BR-GOA-99](fn-rules--cap-3f0d8680) [goals/schemas.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L76-L76) [tasks/routes.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L183-L183)

## Test Scenarios

- [Test Scenarios: Goal and task management](fn-tests--cap-3f0d8680) [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56)

## Traceability

| Item | Code |
|---|---|
| S1 | `updateGoal` [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) |
| S2 | `GoalUpdate.patch_has_mutation` [goals/schemas.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L82-L83) |
| S3 | `GoalUpdate.unique_milestones` [goals/schemas.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L105-L106) |
| S4 | `GoalRead.references_fit_goal_bound` [goals/schemas.py:134-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L134-L136) |
| S5 | — [goals/schemas.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L76-L76) |
| S6 | `update_goal` [goals/public.py:714-714](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L714-L714) [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302) |
| S7 | `update_goal` [goals/public.py:716-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L716-L722) |
| E1 | `GoalUpdate.patch_has_mutation` [goals/schemas.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L82-L83) |
| E2 | `GoalUpdate.unique_milestones` [goals/schemas.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L105-L106) |
| E3 | `GoalUpdate.patch_has_mutation` [goals/schemas.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L84-L85) |
| E4 | `GoalUpdate.patch_has_mutation` [goals/schemas.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L86-L87) [goals/public.py:671-672](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L671-L672)  |
| E5 | `GoalUpdate.patch_has_mutation` [goals/schemas.py:88-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L88-L89) |
| E6 | `GoalUpdate.patch_has_mutation` [goals/schemas.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L90-L91) |
| E7 | `GoalUpdate.patch_has_mutation` [goals/schemas.py:92-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L92-L97) |
| E8 | `_lock_goal` [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401)  |
| E9 | `update_goal` [goals/public.py:656-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L656-L661)  [goals/public.py:662-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L662-L667) |
| E10 | `validate_linked_tasks` [tasks/public.py:944-945](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L944-L945)  |
| E11 | `validate_linked_tasks` [tasks/public.py:960-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L960-L965)  |
| E12 | `update_goal` [goals/public.py:690-691](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L690-L691)  |
| E13 | `validate_entity_references_for_write` [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365)  |
| C1 | `GoalRead.references_fit_goal_bound` [goals/schemas.py:134-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L134-L136) |
| UC-GOA-06 | `updateGoal` [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) |
