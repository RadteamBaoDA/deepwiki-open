# Test Scenarios: Workspace AI and privacy settings

> Coverage is estimated from test names.

## UC-MOD-05: Retrieve model settings for an external client

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MOD-05-01 | GET /api/v1/settings/models: main flow [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305) | the postconditions hold | — |
| TS-UC-MOD-05-02 | Exception E1: guard [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305) | A positive actor ID is required; no data changed | — |
| TS-UC-MOD-05-03 | Exception E2: guard [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-MOD-05-04 | Exception E3: guard [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305) | A positive membership revision is required; no data changed | — |
| TS-UC-MOD-05-05 | Exception E4: guard [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305) | A valid workspace ID is required; no data changed | — |
| TS-UC-MOD-05-06 | Exception E5: guard [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305) | A positive actor ID is required; no data changed | — |
| TS-UC-MOD-05-07 | Exception E6: guard [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-MOD-05-08 | Exception E7: guard [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-MOD-05-09 | Exception E8: guard [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305) | Explicit owner scope is required; no data changed | — |
| TS-UC-MOD-05-10 | Exception E9: guard [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305) | Explicit configured feature flag is required; no data changed | — |
| TS-UC-MOD-05-11 | Exception E10: guard [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305) | Multi-workspace execution is disabled; no data changed | — |
| TS-UC-MOD-05-12 | Exception E11: guard [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305) | Cache scope does not match execution configuration; no data changed | — |
| TS-UC-MOD-05-13 | Exception E12: validation [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305) | Duplicate model id; no data changed | — |

## UC-MOD-06: Read privacy settings for an external client

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MOD-06-01 | GET /api/v1/settings/privacy: main flow [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350) | the postconditions hold | — |
| TS-UC-MOD-06-02 | Exception E1: guard [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350) | A positive actor ID is required; no data changed | — |
| TS-UC-MOD-06-03 | Exception E2: guard [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-MOD-06-04 | Exception E3: guard [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350) | A positive membership revision is required; no data changed | — |
| TS-UC-MOD-06-05 | Exception E4: guard [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350) | A valid workspace ID is required; no data changed | — |
| TS-UC-MOD-06-06 | Exception E5: guard [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350) | A positive actor ID is required; no data changed | — |
| TS-UC-MOD-06-07 | Exception E6: guard [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-MOD-06-08 | Exception E7: guard [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-MOD-06-09 | Exception E8: guard [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350) | Explicit owner scope is required; no data changed | — |
| TS-UC-MOD-06-10 | Exception E9: guard [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350) | Explicit configured feature flag is required; no data changed | — |
| TS-UC-MOD-06-11 | Exception E10: guard [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350) | Multi-workspace execution is disabled; no data changed | — |
| TS-UC-MOD-06-12 | Exception E11: guard [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350) | Cache scope does not match execution configuration; no data changed | — |

## UC-MOD-02: Update model settings

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MOD-02-01 | PATCH /api/v1/settings/models: main flow [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) | the postconditions hold | — |
| TS-UC-MOD-02-02 | Exception E1: guard [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) | A positive actor ID is required; no data changed | — |
| TS-UC-MOD-02-03 | Exception E2: guard [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-MOD-02-04 | Exception E3: guard [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) | A positive membership revision is required; no data changed | — |
| TS-UC-MOD-02-05 | Exception E4: guard [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) | A valid workspace ID is required; no data changed | — |
| TS-UC-MOD-02-06 | Exception E5: guard [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) | A positive actor ID is required; no data changed | — |
| TS-UC-MOD-02-07 | Exception E6: guard [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-MOD-02-08 | Exception E7: guard [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-MOD-02-09 | Exception E8: guard [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) | Explicit owner scope is required; no data changed | — |
| TS-UC-MOD-02-10 | Exception E9: guard [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) | Explicit configured feature flag is required; no data changed | — |
| TS-UC-MOD-02-11 | Exception E10: guard [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) | Multi-workspace execution is disabled; no data changed | — |
| TS-UC-MOD-02-12 | Exception E11: guard [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) | Cache scope does not match execution configuration; no data changed | — |
| TS-UC-MOD-02-13 | Exception E12: guard [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) | Unknown or empty model role mapping; no data changed | — |
| TS-UC-MOD-02-14 | Exception E13: guard [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) | Authentication required; no data changed | — |
| TS-UC-MOD-02-15 | Exception E14: validation [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) | Home Assistant entity IDs must be unique entity identifiers; Home Assistant entity IDs must be unique entity identifiers; no data changed | — |
| TS-UC-MOD-02-16 | Exception E15: validation [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) | Duplicate model id; no data changed | — |

## UC-MOD-03: Update privacy settings

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MOD-03-01 | PATCH /api/v1/settings/privacy: main flow [settings/routes.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L355-L356) | the postconditions hold | — |
| TS-UC-MOD-03-02 | Exception E1: guard [settings/routes.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L355-L356) | A positive actor ID is required; no data changed | — |
| TS-UC-MOD-03-03 | Exception E2: guard [settings/routes.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L355-L356) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-MOD-03-04 | Exception E3: guard [settings/routes.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L355-L356) | A positive membership revision is required; no data changed | — |
| TS-UC-MOD-03-05 | Exception E4: guard [settings/routes.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L355-L356) | A valid workspace ID is required; no data changed | — |
| TS-UC-MOD-03-06 | Exception E5: guard [settings/routes.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L355-L356) | A positive actor ID is required; no data changed | — |
| TS-UC-MOD-03-07 | Exception E6: guard [settings/routes.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L355-L356) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-MOD-03-08 | Exception E7: guard [settings/routes.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L355-L356) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-MOD-03-09 | Exception E8: guard [settings/routes.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L355-L356) | Explicit owner scope is required; no data changed | — |
| TS-UC-MOD-03-10 | Exception E9: guard [settings/routes.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L355-L356) | Explicit configured feature flag is required; no data changed | — |
| TS-UC-MOD-03-11 | Exception E10: guard [settings/routes.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L355-L356) | Multi-workspace execution is disabled; no data changed | — |
| TS-UC-MOD-03-12 | Exception E11: guard [settings/routes.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L355-L356) | Cache scope does not match execution configuration; no data changed | — |
| TS-UC-MOD-03-13 | Exception E12: guard [settings/routes.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L355-L356) | Authentication required; no data changed | — |
| TS-UC-MOD-03-14 | Exception E13: validation [settings/routes.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L355-L356) | Home Assistant entity IDs must be unique entity identifiers; Home Assistant entity IDs must be unique entity identifiers; no data changed | — |

## UC-MOD-04: poll pick session

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MOD-04-01 | poll pick session: main flow [pick/api.ts:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L22-L22) | the postconditions hold | — |
| TS-UC-MOD-04-02 | Exception E1: guard [pick/api.ts:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L22-L22) | ; no data changed | — |
| TS-UC-MOD-04-03 | Exception E2: guard [pick/api.ts:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L22-L22) | ; no data changed | — |
| TS-UC-MOD-04-04 | Exception E3: guard [pick/api.ts:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L22-L22) | ; no data changed | — |
| TS-UC-MOD-04-05 | Exception E4: guard [pick/api.ts:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L22-L22) | ; no data changed | — |

## UC-MOD-12: Use the AI settings state

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MOD-12-01 | use ai settings state ModelTestResultRecord: main flow [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556) | the postconditions hold | — |
| TS-UC-MOD-12-02 | Exception E1: guard [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556) | ; no data changed | — |
| TS-UC-MOD-12-03 | Exception E2: guard [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556) | A positive actor ID is required; no data changed | — |
| TS-UC-MOD-12-04 | Exception E3: guard [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-MOD-12-05 | Exception E4: guard [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556) | A positive membership revision is required; no data changed | — |
| TS-UC-MOD-12-06 | Exception E5: guard [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556) | A valid workspace ID is required; no data changed | — |
| TS-UC-MOD-12-07 | Exception E6: guard [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556) | A positive actor ID is required; no data changed | — |
| TS-UC-MOD-12-08 | Exception E7: guard [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-MOD-12-09 | Exception E8: guard [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-MOD-12-10 | Exception E9: guard [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556) | Explicit owner scope is required; no data changed | — |
| TS-UC-MOD-12-11 | Exception E10: guard [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556) | Explicit configured feature flag is required; no data changed | — |
| TS-UC-MOD-12-12 | Exception E11: guard [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556) | Multi-workspace execution is disabled; no data changed | — |
| TS-UC-MOD-12-13 | Exception E12: guard [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556) | Cache scope does not match execution configuration; no data changed | — |
| TS-UC-MOD-12-14 | Exception E13: guard [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556) | Authentication required; no data changed | — |

## UC-MOD-14: Use the visualization router state for model test results

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MOD-14-01 | use viz router state ModelTestResultRecord: main flow [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518) | the postconditions hold | — |
| TS-UC-MOD-14-02 | Exception E1: guard [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518) | ; no data changed | — |
| TS-UC-MOD-14-03 | Exception E2: guard [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518) | A positive actor ID is required; no data changed | — |
| TS-UC-MOD-14-04 | Exception E3: guard [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-MOD-14-05 | Exception E4: guard [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518) | A positive membership revision is required; no data changed | — |
| TS-UC-MOD-14-06 | Exception E5: guard [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518) | A valid workspace ID is required; no data changed | — |
| TS-UC-MOD-14-07 | Exception E6: guard [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518) | A positive actor ID is required; no data changed | — |
| TS-UC-MOD-14-08 | Exception E7: guard [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-MOD-14-09 | Exception E8: guard [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-MOD-14-10 | Exception E9: guard [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518) | Explicit owner scope is required; no data changed | — |
| TS-UC-MOD-14-11 | Exception E10: guard [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518) | Explicit configured feature flag is required; no data changed | — |
| TS-UC-MOD-14-12 | Exception E11: guard [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518) | Multi-workspace execution is disabled; no data changed | — |
| TS-UC-MOD-14-13 | Exception E12: guard [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518) | Cache scope does not match execution configuration; no data changed | — |
| TS-UC-MOD-14-14 | Exception E13: guard [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518) | ; no data changed | likely covered by uses a key namespace that account erasure clears [app-shell/chat-controller-draft.test.tsx:55-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/chat-controller-draft.test.tsx#L55-L63); likely covered by test_typesafe_key_is_encrypted_and_never_in_repr [settings/test_viz_router.py:140-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/settings/test_viz_router.py#L140-L185); likely covered by test_route_keyed_kind_missing_credential_or_endpoint [settings/test_viz_router.py:536-563](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/settings/test_viz_router.py#L536-L563) |
| TS-UC-MOD-14-15 | Exception E14: guard [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518) | ; no data changed | — |
| TS-UC-MOD-14-16 | Exception E15: guard [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518) | ; no data changed | — |

## UC-MOD-15: Use web search editor

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MOD-15-01 | use web search editor: main flow [settings/web-search-settings.tsx:233-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L233-L233) [settings/web-search-settings.tsx:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L271-L272) | the postconditions hold | — |
| TS-UC-MOD-15-02 | Exception E1: guard [settings/web-search-settings.tsx:233-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L233-L233) [settings/web-search-settings.tsx:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L271-L272) | ; no data changed | — |
| TS-UC-MOD-15-03 | Exception E2: guard [settings/web-search-settings.tsx:233-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L233-L233) [settings/web-search-settings.tsx:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L271-L272) | Authentication required; no data changed | — |
| TS-UC-MOD-15-04 | Exception E3: guard [settings/web-search-settings.tsx:233-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L233-L233) [settings/web-search-settings.tsx:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L271-L272) | ; no data changed | — |
| TS-UC-MOD-15-05 | Exception E4: guard [settings/web-search-settings.tsx:233-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L233-L233) [settings/web-search-settings.tsx:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L271-L272) | Web search endpoint is invalid; no data changed | — |
| TS-UC-MOD-15-06 | Exception E5: guard [settings/web-search-settings.tsx:233-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L233-L233) [settings/web-search-settings.tsx:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L271-L272) | Web search endpoint is invalid; no data changed | — |
| TS-UC-MOD-15-07 | Exception E6: guard [settings/web-search-settings.tsx:233-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L233-L233) [settings/web-search-settings.tsx:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L271-L272) | Web search endpoint host is not allowed by deployment policy; no data changed | — |
| TS-UC-MOD-15-08 | Exception E7: guard [settings/web-search-settings.tsx:233-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L233-L233) [settings/web-search-settings.tsx:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L271-L272) | ; no data changed | likely covered by test_query_over_400_rejected_without_http [chat/test_web_search.py:182-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_web_search.py#L182-L204) |
| TS-UC-MOD-15-09 | Exception E8: guard [settings/web-search-settings.tsx:233-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L233-L233) [settings/web-search-settings.tsx:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L271-L272) | ; no data changed | — |
| TS-UC-MOD-15-10 | Exception E9: guard [settings/web-search-settings.tsx:233-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L233-L233) [settings/web-search-settings.tsx:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L271-L272) | ; no data changed | — |
| TS-UC-MOD-15-11 | Exception E10: guard [settings/web-search-settings.tsx:233-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L233-L233) [settings/web-search-settings.tsx:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L271-L272) | ; no data changed | — |

## UC-MOD-01: Create pick session

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MOD-01-01 | create pick session: main flow [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | the postconditions hold | — |
| TS-UC-MOD-01-02 | Exception E1: guard [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | ; no data changed | — |
| TS-UC-MOD-01-03 | Exception E2: guard [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | ; no data changed | — |
| TS-UC-MOD-01-04 | Exception E3: guard [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | ; no data changed | — |
| TS-UC-MOD-01-05 | Role OwnerWrite without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-MOD-01-06 | Role workspace context with role owner without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-MOD-01-07 | Role workspace read without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-MOD-01-08 | Role WorkspaceWrite without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-MOD-01-09 | Role admin viewer without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-MOD-01-10 | Role admin_viewer without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-MOD-01-11 | Role administrator viewer without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-MOD-01-12 | Role browser.owner_principal without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-MOD-01-13 | Role instance operator without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-MOD-01-14 | Role instance_admin without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-MOD-01-15 | Role instance_operator without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-MOD-01-16 | Role member without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-MOD-01-17 | Role non-admin viewer without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-MOD-01-18 | Role owner or admin_viewer role without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-MOD-01-19 | Role owner read admission for rest-sample without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-MOD-01-20 | Role owner role without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-MOD-01-21 | Role owner, admin_viewer without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-MOD-01-22 | Role owner_admin_viewer_role without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-MOD-01-23 | Role require account without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-MOD-01-24 | Role require account write without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-MOD-01-25 | Role run owner without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-MOD-01-26 | Role scope.role without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-MOD-01-27 | Role task write tools without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-MOD-01-28 | Role umwelt_app without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-MOD-01-29 | Role umwelt_chat_sql_reader without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-MOD-01-30 | Role unauthenticated caller without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |

## UC-MOD-07: Request search reindex

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MOD-07-01 | request search reindex: main flow [settings/embedding-dimensions.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/embedding-dimensions.tsx#L54-L54) | the postconditions hold | — |
| TS-UC-MOD-07-02 | Exception E1: guard [settings/embedding-dimensions.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/embedding-dimensions.tsx#L54-L54) | ; no data changed | — |
| TS-UC-MOD-07-03 | Exception E2: guard [settings/embedding-dimensions.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/embedding-dimensions.tsx#L54-L54) | Configure and permit a remote embedding model first; no data changed | — |
| TS-UC-MOD-07-04 | Exception E3: guard [settings/embedding-dimensions.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/embedding-dimensions.tsx#L54-L54) | An index generation for another gateway is still running; no data changed | — |
| TS-UC-MOD-07-05 | Exception E4: guard [settings/embedding-dimensions.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/embedding-dimensions.tsx#L54-L54) | Index generation is not available; no data changed | — |

## UC-MOD-09: Use AI discovery

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MOD-09-01 | use ai discovery: main flow [settings/ai-settings.tsx:770-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L770-L771) | the postconditions hold | — |
| TS-UC-MOD-09-02 | Exception E1: guard [settings/ai-settings.tsx:770-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L770-L771) | ; no data changed | — |
| TS-UC-MOD-09-03 | Exception E2: guard [settings/ai-settings.tsx:770-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L770-L771) | Configure a gateway credential first; no data changed | — |
| TS-UC-MOD-09-04 | Exception E3: guard [settings/ai-settings.tsx:770-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L770-L771) | Authentication required; no data changed | — |

## UC-MOD-10: Test draft AI model settings

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MOD-10-01 | use ai model actions: main flow [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906) | the postconditions hold | — |
| TS-UC-MOD-10-02 | Exception E1: guard [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906) | ; no data changed | — |
| TS-UC-MOD-10-03 | Exception E2: guard [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906) | Configure a gateway credential first; no data changed | — |
| TS-UC-MOD-10-04 | Exception E3: guard [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906) | Authentication required; no data changed | — |
| TS-UC-MOD-10-05 | Exception E4: guard [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906) | Enter the draft gateway credential to probe; no data changed | — |
| TS-UC-MOD-10-06 | Exception E5: guard [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906) | Probe denied by privacy policy; no data changed | — |
| TS-UC-MOD-10-07 | Exception E6: guard [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906) | Probe denied by privacy policy; no data changed | — |

## UC-MOD-13: Submit workspace mutation requests

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MOD-13-01 | mutation fn: main flow [settings/provider-review.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L281-L281) [settings/provider-review.tsx:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L279-L280) | the postconditions hold | — |
| TS-UC-MOD-13-02 | Exception E1: guard [settings/provider-review.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L281-L281) [settings/provider-review.tsx:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L279-L280) | ; no data changed | — |

## UC-MOD-08: Scan pick session

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MOD-08-01 | scan pick session: main flow [pick/api.ts:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L27-L27) | the postconditions hold | — |
| TS-UC-MOD-08-02 | Exception E1: guard [pick/api.ts:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L27-L27) | ; no data changed | — |
| TS-UC-MOD-08-03 | Exception E2: guard [pick/api.ts:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L27-L27) | ; no data changed | — |
| TS-UC-MOD-08-04 | Exception E3: guard [pick/api.ts:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L27-L27) | ; no data changed | — |
| TS-UC-MOD-08-05 | Exception E4: guard [pick/api.ts:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L27-L27) | ; no data changed | — |

## UC-MOD-11: Cancel changes

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MOD-11-01 | finish test: main flow [settings/ai-settings.tsx:884-885](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L884-L885) | the postconditions hold | — |
| TS-UC-MOD-11-02 | Exception E1: guard [settings/ai-settings.tsx:884-885](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L884-L885) | ; no data changed | — |
| TS-UC-MOD-11-03 | Exception E2: guard [settings/ai-settings.tsx:884-885](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L884-L885) | Test result could not be stored; no data changed | — |

## UC-MOD-16: Pick a prompt from your phone

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MOD-16-01 | Pick a prompt from your phone: main flow [pick/api.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L12-L12) | the postconditions hold | — |

