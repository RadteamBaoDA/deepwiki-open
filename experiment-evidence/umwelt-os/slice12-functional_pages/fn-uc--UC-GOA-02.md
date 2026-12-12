# UC-GOA-02: Delete goal

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-GOA-02 [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69)
- Goal: A user removes a strategic goal from their plan after the goal passes its revision checks. [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69)
- Actors: User (not determined) [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69)
- Trigger: User (not determined) chooses "Delete goal" on Goal detail [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69)
- Confidence: inferred [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69)

## Preconditions

- Requires workspace write. [goals/routes.py:148-148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L148-L148)

## Main Flow

1. The user chooses Delete goal on the Goal detail screen. [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69)
2. The system checks that the goal row is available. [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401)
3. The system checks that the goal's current revision matches the expected revision, and applies the stale_revision rule if it does not. [goals/public.py:809-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L814)
4. The system checks that the goal's revision is below the maximum revision limit, and applies the revision_exhausted rule if it has reached that limit. [goals/public.py:815-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L815-L820)
5. The system deletes the goal. [goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829)

## Alternative and Exception Flows

- The system stops with a goal conflict when the goal's revision differs from the expected revision. [goals/public.py:809-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L814)
- The system stops with a goal conflict when the goal's revision has reached the maximum revision limit. [goals/public.py:815-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L815-L820)
- The system stops with a task conflict reporting that a linked task revision counter is exhausted. [tasks/public.py:990-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L990-L991)
- Internal checks: BR-GEN-72 [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401)

## Postconditions

- The system deletes the goal. [goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829)

## Business Rules

- BR-GEN-72: Rejected when the goal record is missing [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401)
- BR-GOA-10: Rejected with "A linked task revision counter is exhausted" when any linked task's revision counter is exhausted [tasks/public.py:990-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L990-L991)
- BR-GOA-13: Rejected when the goal's current revision differs from the expected revision (code stale_revision) [goals/public.py:809-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L814)
- BR-GOA-14: Rejected when the goal revision is greater than or equal to the maximum revision limit (code revision_exhausted) [goals/public.py:815-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L815-L820) [goals/public.py:662-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L662-L667)

## Screens

- Goal detail [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69)

## Test Scenarios

- [Test Scenarios: Goal and task management](fn-tests--cap-3f0d8680) [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69)

## Traceability

| Item | Code |
|---|---|
| S1 | `deleteGoal` [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) |
| S2 | `_lock_goal` [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401) |
| S3 | `delete_goal` [goals/public.py:809-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L814) |
| S4 | `delete_goal` [goals/public.py:815-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L815-L820) |
| S5 | `delete_goal` [goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829) |
| E1 | `delete_goal` [goals/public.py:809-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L814) |
| E2 | `delete_goal` [goals/public.py:815-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L815-L820) |
| E3 | `detach_goal_tasks` [tasks/public.py:990-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L990-L991) |
| UC-GOA-02 | `deleteGoal` [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) |
