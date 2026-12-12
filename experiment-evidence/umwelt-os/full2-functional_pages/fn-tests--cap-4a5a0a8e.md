# Test Scenarios: AI Model and Privacy Settings

> Coverage is estimated from test names.

## UC-MOD-06: Read model settings

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MOD-06-01 | GET /api/v1/settings/models: main flow [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305) | the postconditions hold | — |
| TS-UC-MOD-06-02 | Exception E1: guard [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305) | A positive actor ID is required; no data changed | — |
| TS-UC-MOD-06-03 | Exception E2: guard [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-MOD-06-04 | Exception E3: guard [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305) | A positive membership revision is required; no data changed | — |
| TS-UC-MOD-06-05 | Exception E4: guard [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305) | A valid workspace ID is required; no data changed | — |
| TS-UC-MOD-06-06 | Exception E5: guard [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305) | A positive actor ID is required; no data changed | — |
| TS-UC-MOD-06-07 | Exception E6: guard [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-MOD-06-08 | Exception E7: guard [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-MOD-06-09 | Exception E8: guard [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305) | Explicit owner scope is required; no data changed | — |
| TS-UC-MOD-06-10 | Exception E9: guard [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305) | Explicit configured feature flag is required; no data changed | — |
| TS-UC-MOD-06-11 | Exception E10: guard [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305) | Multi-workspace execution is disabled; no data changed | — |
| TS-UC-MOD-06-12 | Exception E11: guard [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305) | Cache scope does not match execution configuration; no data changed | — |
| TS-UC-MOD-06-13 | Exception E12: validation [settings/routes.py:304-305](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L304-L305) | Duplicate model id; no data changed | — |

## UC-MOD-07: Read privacy settings

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MOD-07-01 | GET /api/v1/settings/privacy: main flow [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350) | the postconditions hold | — |
| TS-UC-MOD-07-02 | Exception E1: guard [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350) | A positive actor ID is required; no data changed | — |
| TS-UC-MOD-07-03 | Exception E2: guard [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-MOD-07-04 | Exception E3: guard [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350) | A positive membership revision is required; no data changed | — |
| TS-UC-MOD-07-05 | Exception E4: guard [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350) | A valid workspace ID is required; no data changed | — |
| TS-UC-MOD-07-06 | Exception E5: guard [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350) | A positive actor ID is required; no data changed | — |
| TS-UC-MOD-07-07 | Exception E6: guard [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-MOD-07-08 | Exception E7: guard [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-MOD-07-09 | Exception E8: guard [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350) | Explicit owner scope is required; no data changed | — |
| TS-UC-MOD-07-10 | Exception E9: guard [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350) | Explicit configured feature flag is required; no data changed | — |
| TS-UC-MOD-07-11 | Exception E10: guard [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350) | Multi-workspace execution is disabled; no data changed | — |
| TS-UC-MOD-07-12 | Exception E11: guard [settings/routes.py:349-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L349-L350) | Cache scope does not match execution configuration; no data changed | — |

## UC-MOD-04: Update model role settings

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MOD-04-01 | PATCH /api/v1/settings/models: main flow [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) | the postconditions hold | — |
| TS-UC-MOD-04-02 | Exception E1: guard [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) | A positive actor ID is required; no data changed | — |
| TS-UC-MOD-04-03 | Exception E2: guard [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-MOD-04-04 | Exception E3: guard [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) | A positive membership revision is required; no data changed | — |
| TS-UC-MOD-04-05 | Exception E4: guard [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) | A valid workspace ID is required; no data changed | — |
| TS-UC-MOD-04-06 | Exception E5: guard [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) | A positive actor ID is required; no data changed | — |
| TS-UC-MOD-04-07 | Exception E6: guard [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-MOD-04-08 | Exception E7: guard [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-MOD-04-09 | Exception E8: guard [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) | Explicit owner scope is required; no data changed | — |
| TS-UC-MOD-04-10 | Exception E9: guard [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) | Explicit configured feature flag is required; no data changed | — |
| TS-UC-MOD-04-11 | Exception E10: guard [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) | Multi-workspace execution is disabled; no data changed | — |
| TS-UC-MOD-04-12 | Exception E11: guard [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) | Cache scope does not match execution configuration; no data changed | — |
| TS-UC-MOD-04-13 | Exception E12: guard [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) | Unknown or empty model role mapping; no data changed | — |
| TS-UC-MOD-04-14 | Exception E13: guard [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) | Authentication required; no data changed | — |
| TS-UC-MOD-04-15 | Exception E14: validation [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) | Home Assistant entity IDs must be unique entity identifiers; Home Assistant entity IDs must be unique entity identifiers; no data changed | — |
| TS-UC-MOD-04-16 | Exception E15: validation [settings/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L315-L316) | Duplicate model id; no data changed | — |

## UC-MOD-05: Update privacy settings

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MOD-05-01 | PATCH /api/v1/settings/privacy: main flow [settings/routes.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L355-L356) | the postconditions hold | — |
| TS-UC-MOD-05-02 | Exception E1: guard [settings/routes.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L355-L356) | A positive actor ID is required; no data changed | — |
| TS-UC-MOD-05-03 | Exception E2: guard [settings/routes.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L355-L356) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-MOD-05-04 | Exception E3: guard [settings/routes.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L355-L356) | A positive membership revision is required; no data changed | — |
| TS-UC-MOD-05-05 | Exception E4: guard [settings/routes.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L355-L356) | A valid workspace ID is required; no data changed | — |
| TS-UC-MOD-05-06 | Exception E5: guard [settings/routes.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L355-L356) | A positive actor ID is required; no data changed | — |
| TS-UC-MOD-05-07 | Exception E6: guard [settings/routes.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L355-L356) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-MOD-05-08 | Exception E7: guard [settings/routes.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L355-L356) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-MOD-05-09 | Exception E8: guard [settings/routes.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L355-L356) | Explicit owner scope is required; no data changed | — |
| TS-UC-MOD-05-10 | Exception E9: guard [settings/routes.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L355-L356) | Explicit configured feature flag is required; no data changed | — |
| TS-UC-MOD-05-11 | Exception E10: guard [settings/routes.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L355-L356) | Multi-workspace execution is disabled; no data changed | — |
| TS-UC-MOD-05-12 | Exception E11: guard [settings/routes.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L355-L356) | Cache scope does not match execution configuration; no data changed | — |
| TS-UC-MOD-05-13 | Exception E12: guard [settings/routes.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L355-L356) | Authentication required; no data changed | — |
| TS-UC-MOD-05-14 | Exception E13: validation [settings/routes.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L355-L356) | Home Assistant entity IDs must be unique entity identifiers; Home Assistant entity IDs must be unique entity identifiers; no data changed | — |

## UC-MOD-08: Review AI settings test result state

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MOD-08-01 | use ai settings state ModelTestResultRecord: main flow [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556) | the postconditions hold | — |
| TS-UC-MOD-08-02 | Exception E1: guard [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556) | ; no data changed | — |
| TS-UC-MOD-08-03 | Exception E2: guard [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556) | A positive actor ID is required; no data changed | — |
| TS-UC-MOD-08-04 | Exception E3: guard [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-MOD-08-05 | Exception E4: guard [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556) | A positive membership revision is required; no data changed | — |
| TS-UC-MOD-08-06 | Exception E5: guard [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556) | A valid workspace ID is required; no data changed | — |
| TS-UC-MOD-08-07 | Exception E6: guard [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556) | A positive actor ID is required; no data changed | — |
| TS-UC-MOD-08-08 | Exception E7: guard [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-MOD-08-09 | Exception E8: guard [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-MOD-08-10 | Exception E9: guard [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556) | Explicit owner scope is required; no data changed | — |
| TS-UC-MOD-08-11 | Exception E10: guard [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556) | Explicit configured feature flag is required; no data changed | — |
| TS-UC-MOD-08-12 | Exception E11: guard [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556) | Multi-workspace execution is disabled; no data changed | — |
| TS-UC-MOD-08-13 | Exception E12: guard [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556) | Cache scope does not match execution configuration; no data changed | — |
| TS-UC-MOD-08-14 | Exception E13: guard [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556) | Authentication required; no data changed | — |

## UC-MOD-09: Use visualization router state

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MOD-09-01 | use viz router state ModelTestResultRecord: main flow [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518) | the postconditions hold | — |
| TS-UC-MOD-09-02 | Exception E1: guard [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518) | ; no data changed | — |
| TS-UC-MOD-09-03 | Exception E2: guard [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518) | A positive actor ID is required; no data changed | — |
| TS-UC-MOD-09-04 | Exception E3: guard [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-MOD-09-05 | Exception E4: guard [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518) | A positive membership revision is required; no data changed | — |
| TS-UC-MOD-09-06 | Exception E5: guard [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518) | A valid workspace ID is required; no data changed | — |
| TS-UC-MOD-09-07 | Exception E6: guard [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518) | A positive actor ID is required; no data changed | — |
| TS-UC-MOD-09-08 | Exception E7: guard [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-MOD-09-09 | Exception E8: guard [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-MOD-09-10 | Exception E9: guard [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518) | Explicit owner scope is required; no data changed | — |
| TS-UC-MOD-09-11 | Exception E10: guard [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518) | Explicit configured feature flag is required; no data changed | — |
| TS-UC-MOD-09-12 | Exception E11: guard [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518) | Multi-workspace execution is disabled; no data changed | — |
| TS-UC-MOD-09-13 | Exception E12: guard [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518) | Cache scope does not match execution configuration; no data changed | — |
| TS-UC-MOD-09-14 | Exception E13: guard [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518) | Authentication required; no data changed | — |
| TS-UC-MOD-09-15 | Exception E14: guard [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518) | ; no data changed | likely covered by uses a key namespace that account erasure clears [app-shell/chat-controller-draft.test.tsx:55-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/chat-controller-draft.test.tsx#L55-L63); likely covered by test_typesafe_key_is_encrypted_and_never_in_repr [settings/test_viz_router.py:140-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/settings/test_viz_router.py#L140-L185); likely covered by test_route_keyed_kind_missing_credential_or_endpoint [settings/test_viz_router.py:536-563](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/settings/test_viz_router.py#L536-L563) |
| TS-UC-MOD-09-16 | Exception E15: guard [settings/viz-router-card.tsx:489-489](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L489-L489) [settings/viz-router-card.tsx:518-518](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/viz-router-card.tsx#L518-L518) | Model gateway is not configured; no data changed | — |

## UC-MOD-01: Create workflow

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MOD-01-01 | create workflow: main flow [connectors/n8n.py:354-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L354-L358) | the postconditions hold | — |
| TS-UC-MOD-01-02 | Exception E1: guard [connectors/n8n.py:354-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L354-L358) | n8n workflow create response omitted its ID; no data changed | — |

## UC-MOD-02: set active

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MOD-02-01 | set active: main flow [connectors/n8n.py:379-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L379-L382) | the postconditions hold | — |

## UC-MOD-03: Update workflow

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MOD-03-01 | update workflow: main flow [connectors/n8n.py:368-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L368-L371) | the postconditions hold | — |

## UC-MOD-10: find workflows

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MOD-10-01 | find workflows: main flow [connectors/n8n.py:316-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L316-L320) [connectors/n8n.py:341-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L341-L344) | the postconditions hold | — |

