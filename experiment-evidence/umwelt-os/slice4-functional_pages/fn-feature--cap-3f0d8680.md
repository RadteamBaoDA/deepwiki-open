# Strategic goal and owner task management

## What It Is For

The Strategic goal and owner task management feature lets owners plan and track their goals, milestones, and tasks in one place. [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) [goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13) Owners can search and view their goals. [goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424) They can edit goal details from the goal screen, and the system saves a change only after it passes all validation checks. [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) Deleting a goal is allowed only while the goal is still current and its version count is within the allowed limit. [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) Progress is calculated as the share of completed milestones out of all milestones, shown as a percentage rounded to one decimal place. [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) A goal can hold at most 100 milestones, and each milestone name is limited to 100 characters. [goals/models.py:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L58-L58) [goals/goal-form.tsx:87-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L87-L87) Creating a task from a submitted form also updates the related goal. [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) An update is refused if it would clear a goal's title. [goals/public.py:669-670](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L669-L670) [tasks/public.py:626-627](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L626-L627) A new goal cannot link to tasks before it has been saved. [goals/public.py:548-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L548-L549) A goal change must include at least one field beyond the version check. [goals/schemas.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L82-L83) Operations on a goal that does not exist are refused. [goals/public.py:737-738](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L737-L738) Updates based on an outdated version of a goal are refused, and so are updates to a goal whose version count has reached its maximum. [goals/public.py:809-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L814) [goals/public.py:815-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L815-L820)

## Who Uses It

- User

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-GOA-03 | [Delete goal](fn-uc--UC-GOA-03) | command | User (not determined) [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) |
| UC-GOA-04 | [Edit goal details](fn-uc--UC-GOA-04) | command | User (not determined) [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) |
| UC-GOA-01 | [Create owner goal](fn-uc--UC-GOA-01) | command | User (not determined) [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) |
| UC-GOA-02 | [Create owner task from submitted task form](fn-uc--UC-GOA-02) | command | User (not determined) [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) |
| UC-GOA-06 | View/Search Goal | query | User (not determined) [goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424) |
| UC-GOA-05 | View/Search Goal | query | User (not determined) [goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13) |

### UC-GOA-06: View/Search Goal

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-GOA-06 [goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424)
- Goal: not stated [goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424)
- Actors: User (not determined) [goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424)
- Trigger: — on action.refreshCurrentGoal [goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424)
- Confidence: inferred [goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424)

#### Main Flow

1. User (not determined) opens action.refreshCurrentGoal. [goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424)
2. The system checks that goal allows the action (goal is None). [goals/public.py:737-738](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L737-L738)
3. The system calculates progress (completed milestones * 100.0 / total milestones, rounded to 1 decimal). [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)
4. The system checks that task_ids allows the action (Linked task lookup requires at most 100 unique IDs). [tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "". [goals/public.py:737-738](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L737-L738)
- If the condition is not met, the system shows "Linked task lookup requires at most 100 unique IDs". [tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917)
- If the request fails, the system shows "". [goals/goal-form.tsx:383-383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L383-L383)

#### Business Rules

- BR-GOA-07: A goal operation is rejected when the requested goal does not exist. [goals/public.py:737-738](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L737-L738)
- BR-GOA-15: A linked task lookup requires at most 100 unique IDs, with no repeated IDs in the request. [tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917)
- BR-GOA-21: The calculation sets the state to complete. [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)

#### Screens

- action.refreshCurrentGoal [goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424)

#### Test Scenarios

- [Test Scenarios: Strategic goal and owner task management](fn-tests--cap-3f0d8680) [goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424)



### UC-GOA-05: View/Search Goal

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-GOA-05 [goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13)
- Goal: not stated [goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13)
- Actors: User (not determined) [goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13)
- Trigger: load next owner page on goal list [goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13)
- Confidence: inferred [goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13)

#### Main Flow

1. User (not determined) opens goal list and chooses "load next owner page". [goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13)
2. The system calculates progress (completed milestones * 100.0 / total milestones, rounded to 1 decimal). [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)
3. The system checks that task_ids allows the action (Linked task lookup requires at most 100 unique IDs). [tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "Linked task lookup requires at most 100 unique IDs". [tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917)

#### Business Rules

- BR-GOA-15: A linked task lookup requires at most 100 unique IDs, with no repeated IDs in the request. [tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917)
- BR-GOA-21: The calculation sets the state to complete. [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)

#### Screens

- goal list [goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13)

#### Test Scenarios

- [Test Scenarios: Strategic goal and owner task management](fn-tests--cap-3f0d8680) [goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13)



## Screens

| Screen | Route |
|---|---|
| goal detail  | — |
| goal list  | — |
| Could not save the task changes.  | — |
| action.refreshCurrentGoal  | — |

## Data

- Goal [goals/models.py:30-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L30-L112)
- Task [tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

## Rules

The business rules of this feature are listed in [Business Rules: Strategic goal and owner task management](fn-rules--cap-3f0d8680) [goals/models.py:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L58-L58) [goals/goal-form.tsx:87-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L87-L87).

## Traceability

| Use case | Code |
|---|---|
| UC-GOA-03 | `deleteGoal` [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) |
| UC-GOA-04 | `updateGoal` [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) |
| UC-GOA-01 | `createGoal` [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) |
| UC-GOA-02 | `createTask` [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) |
| UC-GOA-06 | — [goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424) |
| UC-GOA-05 | — [goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13) |
