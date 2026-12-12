# Test Scenarios: Content Translation

> The Coverage column lists the tests whose names match a scenario. A cell with — means no test was linked here; it does not say that none exists.

## UC-CONN-04: Delete content translations and translation batches nightly

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CONN-04-01 | nightly: main flow [translations/worker.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L677-L677) [worker/main.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L554-L554) | the postconditions hold | — |

## UC-CONN-01: Translate workspace content into a chosen language

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CONN-01-01 | Translate to {language}: main flow [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) | the postconditions hold | — |
| TS-UC-CONN-01-02 | Exception E1: guard [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) | Workspace session is unavailable; no data changed | — |
| TS-UC-CONN-01-03 | Exception E2: guard [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) | Workspace context is unavailable; no data changed | — |
| TS-UC-CONN-01-04 | Exception E3: guard [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) | ; no data changed | — |
| TS-UC-CONN-01-05 | Exception E4: guard [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) | A valid workspace ID is required; no data changed | — |
| TS-UC-CONN-01-06 | Exception E5: guard [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) | A valid workspace owner is required; no data changed | — |
| TS-UC-CONN-01-07 | Exception E6: guard [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) | Instance operator identity is required; no data changed | — |
| TS-UC-CONN-01-08 | Exception E7: guard [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) | A valid workspace owner is required; no data changed | — |
| TS-UC-CONN-01-09 | Exception E8: guard [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-CONN-01-10 | Exception E9: guard [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) | Explicit boolean multi-workspace gate is required; no data changed | likely covered by enables sequentially [sources/starter-pack-wizard.test.tsx:368-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/starter-pack-wizard.test.tsx#L368-L382) |
| TS-UC-CONN-01-11 | Exception E10: guard [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) | Authentication required; no data changed | — |
| TS-UC-CONN-01-12 | Exception E11: guard [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) | Workspace not found; no data changed | — |
| TS-UC-CONN-01-13 | Exception E12: guard [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) | Workspace not found; no data changed | — |
| TS-UC-CONN-01-14 | Exception E13: guard [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) | Duplicate item references; no data changed | — |
| TS-UC-CONN-01-15 | Exception E14: guard [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) | live_event items require source; no data changed | — |
| TS-UC-CONN-01-16 | Exception E15: guard [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) | A positive actor ID is required; no data changed | — |
| TS-UC-CONN-01-17 | Exception E16: guard [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-CONN-01-18 | Exception E17: guard [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) | A positive membership revision is required; no data changed | — |
| TS-UC-CONN-01-19 | Exception E18: guard [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) | Authentication required; no data changed | — |
| TS-UC-CONN-01-20 | Exception E19: guard [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) | Too many translation batches; no data changed | — |
| TS-UC-CONN-01-21 | Exception E20: guard [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) | Translation queue is full; no data changed | — |
| TS-UC-CONN-01-22 | Exception E21: guard [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) | Authentication required | — |
| TS-UC-CONN-01-23 | Exception E22: guard [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) | Batch not found | — |

## UC-CONN-06: Remove provider credential

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CONN-06-01 | remove provider credential: main flow [sources/api.ts:958-958](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L958-L958) | the postconditions hold | — |
| TS-UC-CONN-06-02 | Exception E1: guard [sources/api.ts:958-958](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L958-L958) | ; no data changed | — |

## UC-CONN-11: Save translation settings

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CONN-11-01 | save translation settings TranslationSettingsRecord: main flow [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | the postconditions hold | — |
| TS-UC-CONN-11-02 | Exception E1: guard [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | ; no data changed | likely covered by test_stale_revision_is_409 [translations/test_translations.py:110-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/translations/test_translations.py#L110-L119) |
| TS-UC-CONN-11-03 | Exception E2: guard [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | A positive actor ID is required; no data changed | — |
| TS-UC-CONN-11-04 | Exception E3: guard [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-CONN-11-05 | Exception E4: guard [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | A positive membership revision is required; no data changed | — |
| TS-UC-CONN-11-06 | Exception E5: guard [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | Authentication required; no data changed | — |
| TS-UC-CONN-11-07 | Exception E6: guard [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | Workspace owner required; no data changed | — |
| TS-UC-CONN-11-08 | Exception E7: guard [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | A valid workspace ID is required; no data changed | — |
| TS-UC-CONN-11-09 | Exception E8: guard [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | A valid workspace owner is required; no data changed | — |
| TS-UC-CONN-11-10 | Exception E9: guard [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | Instance operator identity is required; no data changed | — |
| TS-UC-CONN-11-11 | Exception E10: guard [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | A valid workspace owner is required; no data changed | — |
| TS-UC-CONN-11-12 | Exception E11: guard [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-CONN-11-13 | Exception E12: guard [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | A positive actor ID is required; no data changed | — |
| TS-UC-CONN-11-14 | Exception E13: guard [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-CONN-11-15 | Exception E14: guard [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-CONN-11-16 | Exception E15: guard [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | Explicit boolean multi-workspace gate is required; no data changed | — |
| TS-UC-CONN-11-17 | Exception E16: guard [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | Discover actor and workspace owner before account admission; no data changed | — |
| TS-UC-CONN-11-18 | Exception E17: guard [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | Exact actor session must belong to the initial account set; no data changed | — |
| TS-UC-CONN-11-19 | Exception E18: guard [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | Authentication required; no data changed | — |
| TS-UC-CONN-11-20 | Exception E19: guard [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | Authentication required; no data changed | — |
| TS-UC-CONN-11-21 | Exception E20: guard [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | Authentication required; no data changed | — |
| TS-UC-CONN-11-22 | Exception E21: guard [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | Workspace not found; no data changed | — |
| TS-UC-CONN-11-23 | Exception E22: guard [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | Workspace not found; no data changed | — |
| TS-UC-CONN-11-24 | Exception E23: guard [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | Workspace not found; no data changed | — |
| TS-UC-CONN-11-25 | Exception E24: guard [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | Authentication required; no data changed | — |
| TS-UC-CONN-11-26 | Exception E25: guard [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | Workspace not found; no data changed | — |
| TS-UC-CONN-11-27 | status is blocked [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | action rejected, no data changed | likely covered by test_disable_bumps_revision_and_blocks_pending [translations/test_translations.py:122-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/translations/test_translations.py#L122-L140) |
| TS-UC-CONN-11-28 | status is ready [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) | action rejected, no data changed | — |

## UC-CONN-15: update source status

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CONN-15-01 | update source status: main flow [sources/api.ts:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L533-L534) | the postconditions hold | — |
| TS-UC-CONN-15-02 | Exception E1: guard [sources/api.ts:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L533-L534) | ; no data changed | — |
| TS-UC-CONN-15-03 | Exception E2: guard [sources/api.ts:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L533-L534) | Instance operator identity is required; no data changed | — |
| TS-UC-CONN-15-04 | Exception E3: guard [sources/api.ts:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L533-L534) | A valid workspace owner is required; no data changed | — |
| TS-UC-CONN-15-05 | Exception E4: guard [sources/api.ts:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L533-L534) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-CONN-15-06 | Exception E5: guard [sources/api.ts:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L533-L534) | A positive actor ID is required; no data changed | — |
| TS-UC-CONN-15-07 | Exception E6: guard [sources/api.ts:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L533-L534) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-CONN-15-08 | Exception E7: guard [sources/api.ts:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L533-L534) | A positive membership revision is required; no data changed | — |
| TS-UC-CONN-15-09 | Exception E8: guard [sources/api.ts:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L533-L534) | Workspace owner required; no data changed | — |
| TS-UC-CONN-15-10 | Exception E9: guard [sources/api.ts:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L533-L534) | Source not found; no data changed | — |
| TS-UC-CONN-15-11 | Exception E10: guard [sources/api.ts:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L533-L534) | At least one non-null field is required; no data changed | — |

## UC-CONN-03: Disconnect GitHub OAuth connection

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CONN-03-01 | disconnect git hub o auth: main flow [sources/api.ts:898-898](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L898-L898) | the postconditions hold | — |
| TS-UC-CONN-03-02 | Exception E1: guard [sources/api.ts:898-898](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L898-L898) | ; no data changed | — |

## UC-CONN-05: Refresh GitHub OAuth authorization

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CONN-05-01 | refresh git hub o auth: main flow [sources/api.ts:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L884-L884) | the postconditions hold | — |
| TS-UC-CONN-05-02 | Exception E1: guard [sources/api.ts:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L884-L884) | ; no data changed | — |

## UC-CONN-14: Start GitHub authorization for a connector

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CONN-14-01 | start git hub o auth: main flow [sources/api.ts:874-874](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L874-L874) | the postconditions hold | — |
| TS-UC-CONN-14-02 | Exception E1: guard [sources/api.ts:874-874](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L874-L874) | ; no data changed | — |

## UC-CONN-02: Acknowledge GitHub reconnect

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CONN-02-01 | acknowledge git hub reconnect: main flow [sources/api.ts:916-916](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L916-L916) | the postconditions hold | — |
| TS-UC-CONN-02-02 | Exception E1: guard [sources/api.ts:916-916](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L916-L916) | ; no data changed | — |

## UC-CONN-07: Reset GitHub sync for a connector

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CONN-07-01 | reset git hub sync: main flow [sources/api.ts:860-861](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L860-L861) | the postconditions hold | — |
| TS-UC-CONN-07-02 | Exception E1: guard [sources/api.ts:860-861](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L860-L861) | ; no data changed | — |

## UC-CONN-12: Remove saved provider credential

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CONN-12-01 | Remove saved provider credential (Editor footer actions): main flow [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | the postconditions hold | likely covered by test_world_credential_provider_is_read_from_connector_projection [typing_regressions/test_none_handling_regressions.py:168-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/typing_regressions/test_none_handling_regressions.py#L168-L210) |
| TS-UC-CONN-12-02 | Exception E1: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | ; no data changed | — |
| TS-UC-CONN-12-03 | Exception E2: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | A valid workspace ID is required; no data changed | — |
| TS-UC-CONN-12-04 | Exception E3: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | A valid workspace owner is required; no data changed | — |
| TS-UC-CONN-12-05 | Exception E4: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | A positive actor ID is required; no data changed | — |
| TS-UC-CONN-12-06 | Exception E5: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-CONN-12-07 | Exception E6: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | A positive membership revision is required; no data changed | — |
| TS-UC-CONN-12-08 | Exception E7: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | Workspace owner required; no data changed | — |
| TS-UC-CONN-12-09 | Exception E8: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | Instance operator identity is required; no data changed | — |
| TS-UC-CONN-12-10 | Exception E9: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | A valid workspace owner is required; no data changed | — |
| TS-UC-CONN-12-11 | Exception E10: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-CONN-12-12 | Exception E11: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | A positive actor ID is required; no data changed | — |
| TS-UC-CONN-12-13 | Exception E12: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-CONN-12-14 | Exception E13: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-CONN-12-15 | Exception E14: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | Explicit boolean multi-workspace gate is required; no data changed | — |
| TS-UC-CONN-12-16 | Exception E15: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | Discover actor and workspace owner before account admission; no data changed | — |
| TS-UC-CONN-12-17 | Exception E16: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | Exact actor session must belong to the initial account set; no data changed | — |
| TS-UC-CONN-12-18 | Exception E17: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | Authentication required; no data changed | — |
| TS-UC-CONN-12-19 | Exception E18: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | Authentication required; no data changed | — |
| TS-UC-CONN-12-20 | Exception E19: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | Authentication required; no data changed | — |
| TS-UC-CONN-12-21 | Exception E20: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | Workspace not found; no data changed | — |
| TS-UC-CONN-12-22 | Exception E21: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | Workspace not found; no data changed | — |
| TS-UC-CONN-12-23 | Exception E22: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | Workspace not found; no data changed | — |
| TS-UC-CONN-12-24 | Exception E23: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | Authentication required; no data changed | — |
| TS-UC-CONN-12-25 | Exception E24: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | Workspace not found; no data changed | — |
| TS-UC-CONN-12-26 | Exception E25: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | Workspace not found; no data changed | — |

## UC-CONN-13: Save and test source fetch

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CONN-13-01 | Save and test fetch (Configured editor): main flow [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | the postconditions hold | likely covered by test_world_credential_provider_is_read_from_connector_projection [typing_regressions/test_none_handling_regressions.py:168-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/typing_regressions/test_none_handling_regressions.py#L168-L210) |
| TS-UC-CONN-13-02 | Exception E1: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | ; no data changed | — |
| TS-UC-CONN-13-03 | Exception E2: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | A valid workspace ID is required; no data changed | — |
| TS-UC-CONN-13-04 | Exception E3: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | A valid workspace owner is required; no data changed | — |
| TS-UC-CONN-13-05 | Exception E4: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | A positive actor ID is required; no data changed | — |
| TS-UC-CONN-13-06 | Exception E5: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-CONN-13-07 | Exception E6: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | A positive membership revision is required; no data changed | — |
| TS-UC-CONN-13-08 | Exception E7: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | Workspace owner required; no data changed | — |
| TS-UC-CONN-13-09 | Exception E8: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | Instance operator identity is required; no data changed | — |
| TS-UC-CONN-13-10 | Exception E9: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | A valid workspace owner is required; no data changed | — |
| TS-UC-CONN-13-11 | Exception E10: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-CONN-13-12 | Exception E11: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | A positive actor ID is required; no data changed | — |
| TS-UC-CONN-13-13 | Exception E12: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-CONN-13-14 | Exception E13: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-CONN-13-15 | Exception E14: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | Explicit boolean multi-workspace gate is required; no data changed | — |
| TS-UC-CONN-13-16 | Exception E15: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | Discover actor and workspace owner before account admission; no data changed | — |
| TS-UC-CONN-13-17 | Exception E16: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | Exact actor session must belong to the initial account set; no data changed | — |
| TS-UC-CONN-13-18 | Exception E17: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | Authentication required; no data changed | — |
| TS-UC-CONN-13-19 | Exception E18: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | Authentication required; no data changed | — |
| TS-UC-CONN-13-20 | Exception E19: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | Authentication required; no data changed | — |
| TS-UC-CONN-13-21 | Exception E20: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | Workspace not found; no data changed | — |
| TS-UC-CONN-13-22 | Exception E21: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | Workspace not found; no data changed | — |
| TS-UC-CONN-13-23 | Exception E22: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | Workspace not found; no data changed | — |
| TS-UC-CONN-13-24 | Exception E23: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | Authentication required; no data changed | — |
| TS-UC-CONN-13-25 | Exception E24: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | Workspace not found; no data changed | — |
| TS-UC-CONN-13-26 | Exception E25: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | Workspace not found; no data changed | — |

## UC-CONN-08: Remove saved provider credential

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CONN-08-01 | Remove saved provider credential (Editor footer actions): main flow [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997) | the postconditions hold | — |
| TS-UC-CONN-08-02 | Exception E1: guard [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997) | ; no data changed | — |

## UC-CONN-09: Save and test fetch

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CONN-09-01 | Save and test fetch (Configured editor): main flow [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997) | the postconditions hold | — |
| TS-UC-CONN-09-02 | Exception E1: guard [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997) | ; no data changed | — |

## UC-CONN-10: Save onboarding step

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CONN-10-01 | save onboarding step OnboardingStateRecord: main flow [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27) | the postconditions hold | — |
| TS-UC-CONN-10-02 | Exception E1: guard [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27) | ; no data changed | — |
| TS-UC-CONN-10-03 | Exception E2: guard [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27) | Positive actor and explicit configured feature flag are required; no data changed | — |
| TS-UC-CONN-10-04 | Exception E3: guard [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27) | Explicit boolean multi-workspace gate is required; no data changed | — |
| TS-UC-CONN-10-05 | Exception E4: guard [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27) | Discover actor and workspace owner before account admission; no data changed | — |
| TS-UC-CONN-10-06 | Exception E5: guard [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27) | Exact actor session must belong to the initial account set; no data changed | — |
| TS-UC-CONN-10-07 | Exception E6: guard [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27) | Authentication required; no data changed | — |
| TS-UC-CONN-10-08 | Exception E7: guard [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27) | A positive actor ID is required; no data changed | — |
| TS-UC-CONN-10-09 | Exception E8: guard [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-CONN-10-10 | Exception E9: guard [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27) | A positive membership revision is required; no data changed | — |
| TS-UC-CONN-10-11 | Exception E10: guard [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27) | Authentication required; no data changed | — |
| TS-UC-CONN-10-12 | Exception E11: guard [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27) | Authentication required; no data changed | — |
| TS-UC-CONN-10-13 | Exception E12: guard [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27) | Onboarding state singleton could not be initialized | — |
| TS-UC-CONN-10-14 | Exception E13: guard [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27) | Onboarding progress changed; reload before saving | — |
| TS-UC-CONN-10-15 | Exception E14: guard [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27) | AI and privacy | — |
| TS-UC-CONN-10-16 | Exception E15: guard [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27) | Sample data or import | — |
| TS-UC-CONN-10-17 | Exception E16: guard [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27) | Choose sample data or personal import on its onboarding step | — |
| TS-UC-CONN-10-18 | Exception E17: guard [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27) | Sample data or import | — |
| TS-UC-CONN-10-19 | Exception E18: guard [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27) | Complete the earlier onboarding steps before finishing | — |
| TS-UC-CONN-10-20 | Exception E19: guard [settings/onboarding-api.ts:26-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-api.ts#L26-L27) | Authentication required | — |

## UC-CONN-16: Request content translation batch

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CONN-16-01 | Translate: main flow [news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152) | the postconditions hold | — |
| TS-UC-CONN-16-02 | Exception E1: guard [news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152) | ; no data changed | — |
| TS-UC-CONN-16-03 | Exception E2: guard [news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152) | Duplicate item references; no data changed | — |
| TS-UC-CONN-16-04 | Exception E3: guard [news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152) | live_event items require source; no data changed | — |
| TS-UC-CONN-16-05 | Exception E4: guard [news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152) | A positive actor ID is required; no data changed | — |
| TS-UC-CONN-16-06 | Exception E5: guard [news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-CONN-16-07 | Exception E6: guard [news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152) | A positive membership revision is required; no data changed | — |
| TS-UC-CONN-16-08 | Exception E7: guard [news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152) | Authentication required; no data changed | — |
| TS-UC-CONN-16-09 | Exception E8: guard [news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152) | A valid workspace ID is required; no data changed | — |
| TS-UC-CONN-16-10 | Exception E9: guard [news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152) | A valid workspace owner is required; no data changed | — |
| TS-UC-CONN-16-11 | Exception E10: guard [news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152) | Too many translation batches; no data changed | — |
| TS-UC-CONN-16-12 | Exception E11: guard [news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152) | Translation queue is full; no data changed | — |
| TS-UC-CONN-16-13 | Exception E12: guard [news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152) | Authentication required | — |
| TS-UC-CONN-16-14 | Exception E13: guard [news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152) | Batch not found | — |

## UC-CONN-17: get git hub peers

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CONN-17-01 | get git hub peers: main flow [sources/api.ts:893-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L893-L893) | the postconditions hold | — |

