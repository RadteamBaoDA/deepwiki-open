# UC-GOA-03: Delete goal

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-GOA-03 [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69)
- Goal: The user removes a goal from the goal detail screen only when the goal is still current and its revision counter is within the allowed limit. [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69)
- Actors: User (not determined) [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69)
- Trigger: Delete goal on goal detail [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69)
- Confidence: inferred [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69)

## Main Flow

1. The user selects Delete goal on the goal detail screen. [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69)
2. The system checks that the goal still exists, that its revision matches the revision the user expected, and that its revision has not reached the maximum limit, and reports stale_revision or revision_exhausted if a check fails. [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401) [goals/public.py:809-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L814)
3. The system deletes the goal. [goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829)

## Alternative and Exception Flows

- If the goal no longer exists, the system rejects the deletion because the goal is missing. [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401)
- If the goal's revision differs from the revision the user expected, the system stops with outcome stale_revision. [goals/public.py:809-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L814)
- If the goal's revision has reached the maximum limit, the system stops with outcome revision_exhausted. [goals/public.py:815-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L815-L820)

## Postconditions

- The system deletes the goal. [goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829)

## Business Rules

- BR-GEN-97: An operation stops when the required record cannot be found. [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401)
- BR-GOA-08: A goal update is rejected with the message "stale_revision" when the submitted revision does not match the goal's current revision. [goals/public.py:809-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L814)
- BR-GOA-09: A goal update is rejected with the message "revision_exhausted" when the goal's revision has reached the maximum allowed value. [goals/public.py:815-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L815-L820) [goals/public.py:662-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L662-L667)

## Screens

- goal detail [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69)

## Test Scenarios

- [Test Scenarios: Strategic goal and owner task management](fn-tests--cap-3f0d8680) [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69)

## Traceability

| Item | Code |
|---|---|
| S1 | `deleteGoal` [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) |
| S2 | `_lock_goal` [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401) [goals/public.py:809-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L814) [goals/public.py:815-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L815-L820) |
| S3 | `delete_goal` [goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829) |
| E1 | `_lock_goal` [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401) |
| E2 | `delete_goal` [goals/public.py:809-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L814) |
| E3 | `delete_goal` [goals/public.py:815-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L815-L820) |
| UC-GOA-03 | `deleteGoal` [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) |
