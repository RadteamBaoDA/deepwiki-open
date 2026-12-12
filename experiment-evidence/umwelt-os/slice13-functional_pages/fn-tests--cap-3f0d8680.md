# Test Scenarios: Owner goal and task management

> Coverage is estimated from test names.

## UC-GOA-02: Delete goal

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-02-01 | delete goal: main flow [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) | the postconditions hold | — |
| TS-UC-GOA-02-02 | Exception E1: guard [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) | ; no data changed | — |
| TS-UC-GOA-02-03 | Exception E2: guard [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) | ; no data changed | — |
| TS-UC-GOA-02-04 | Exception E3: guard [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) | ; no data changed | — |
| TS-UC-GOA-02-05 | Exception E4: guard [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) | Goal revision is stale; no deletion was replayed.; no data changed | — |

## UC-GOA-03: Update goal

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-03-01 | update goal: main flow [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | the postconditions hold | — |
| TS-UC-GOA-03-02 | Exception E1: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | goal patch must contain at least one mutation field; no data changed | — |
| TS-UC-GOA-03-03 | Exception E2: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | ; no data changed | — |
| TS-UC-GOA-03-04 | Exception E3: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | ; no data changed | — |
| TS-UC-GOA-03-05 | Exception E4: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | ; no data changed | — |
| TS-UC-GOA-03-06 | Exception E5: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | title cannot be cleared; no data changed | — |
| TS-UC-GOA-03-07 | Exception E6: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | status cannot be cleared; no data changed | — |
| TS-UC-GOA-03-08 | Exception E7: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | A goal may link at most 100 unique milestone tasks; no data changed | — |
| TS-UC-GOA-03-09 | Exception E8: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | Historical task links must also be present in the milestone list; no data changed | — |
| TS-UC-GOA-03-10 | Exception E9: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | Milestone task links must identify live tasks or existing tombstone history for this goal; no data changed | — |
| TS-UC-GOA-03-11 | Exception E10: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | Linked task lookup requires at most 100 unique IDs; no data changed | — |
| TS-UC-GOA-03-12 | Exception E11: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | A goal may contain at most 100 milestone, task, and entity references; no data changed | — |
| TS-UC-GOA-03-13 | Exception E12: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | entity_ids must identify current canonical entities; no data changed | — |

## UC-GOA-01: Create owner goal

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-01-01 | create goal: main flow [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) | the postconditions hold | — |
| TS-UC-GOA-01-02 | Exception E1: guard [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) | Milestone IDs must be unique; no data changed | — |
| TS-UC-GOA-01-03 | Exception E2: guard [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) | A new goal cannot link tasks before it exists; no data changed | — |
| TS-UC-GOA-01-04 | Exception E3: guard [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) | A goal may contain at most 100 milestone and entity references; no data changed | — |
| TS-UC-GOA-01-05 | Exception E4: guard [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) | entity_ids must identify current canonical entities; no data changed | — |

## UC-GOA-05: View/Search Goal

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-05-01 | View/Search Goal: main flow [goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424) | the postconditions hold | — |

## UC-GOA-04: View/Search Goal

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-04-01 | View/Search Goal: main flow [goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13) | the postconditions hold | — |

