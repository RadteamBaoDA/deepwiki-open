# Test Scenarios: Connector data source management

> Coverage is estimated from test names.

## UC-CONN-07: Remove provider credential

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CONN-07-01 | remove provider credential: main flow [sources/api.ts:958-958](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L958-L958) | the postconditions hold | — |
| TS-UC-CONN-07-02 | Exception E1: guard [sources/api.ts:958-958](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L958-L958) | ; no data changed | — |

## UC-CONN-12: update source status

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CONN-12-01 | update source status: main flow [sources/api.ts:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L533-L534) | the postconditions hold | — |
| TS-UC-CONN-12-02 | Exception E1: guard [sources/api.ts:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L533-L534) | ; no data changed | — |
| TS-UC-CONN-12-03 | Exception E2: guard [sources/api.ts:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L533-L534) | Instance operator identity is required; no data changed | — |
| TS-UC-CONN-12-04 | Exception E3: guard [sources/api.ts:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L533-L534) | A valid workspace owner is required; no data changed | — |
| TS-UC-CONN-12-05 | Exception E4: guard [sources/api.ts:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L533-L534) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-CONN-12-06 | Exception E5: guard [sources/api.ts:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L533-L534) | A positive actor ID is required; no data changed | — |
| TS-UC-CONN-12-07 | Exception E6: guard [sources/api.ts:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L533-L534) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-CONN-12-08 | Exception E7: guard [sources/api.ts:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L533-L534) | A positive membership revision is required; no data changed | — |
| TS-UC-CONN-12-09 | Exception E8: guard [sources/api.ts:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L533-L534) | Workspace owner required; no data changed | — |
| TS-UC-CONN-12-10 | Exception E9: guard [sources/api.ts:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L533-L534) | At least one non-null field is required; no data changed | — |

## UC-CONN-06: Disconnect GitHub OAuth

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CONN-06-01 | disconnect git hub o auth: main flow [sources/api.ts:898-898](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L898-L898) | the postconditions hold | — |
| TS-UC-CONN-06-02 | Exception E1: guard [sources/api.ts:898-898](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L898-L898) | ; no data changed | — |

## UC-CONN-11: Start GitHub authorization for a connector

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CONN-11-01 | start git hub o auth: main flow [sources/api.ts:874-874](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L874-L874) | the postconditions hold | — |
| TS-UC-CONN-11-02 | Exception E1: guard [sources/api.ts:874-874](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L874-L874) | ; no data changed | — |

## UC-CONN-01: Acknowledge GitHub reconnect

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CONN-01-01 | acknowledge git hub reconnect: main flow [sources/api.ts:916-916](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L916-L916) | the postconditions hold | — |
| TS-UC-CONN-01-02 | Exception E1: guard [sources/api.ts:916-916](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L916-L916) | ; no data changed | — |

## UC-CONN-08: Reset GitHub sync for a connector

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CONN-08-01 | reset git hub sync: main flow [sources/api.ts:860-861](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L860-L861) | the postconditions hold | — |
| TS-UC-CONN-08-02 | Exception E1: guard [sources/api.ts:860-861](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L860-L861) | ; no data changed | — |

## UC-CONN-02: Connect an API source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CONN-02-01 | Connect an API (Source list): main flow [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | the postconditions hold | — |
| TS-UC-CONN-02-02 | Exception E1: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | ; no data changed | — |
| TS-UC-CONN-02-03 | Exception E2: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | Source type does not match the registered provider; no data changed | — |
| TS-UC-CONN-02-04 | Exception E3: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | Provider is not registered; no data changed | — |
| TS-UC-CONN-02-05 | Exception E4: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | Instance operator identity is required; no data changed | — |
| TS-UC-CONN-02-06 | Exception E5: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | A valid workspace owner is required; no data changed | — |
| TS-UC-CONN-02-07 | Exception E6: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-CONN-02-08 | Exception E7: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | A positive actor ID is required; no data changed | — |
| TS-UC-CONN-02-09 | Exception E8: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-CONN-02-10 | Exception E9: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | A positive membership revision is required; no data changed | — |
| TS-UC-CONN-02-11 | Exception E10: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | Workspace owner required; no data changed | — |
| TS-UC-CONN-02-12 | Exception E11: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | Local-service connectors are restricted to the instance operator; no data changed | — |
| TS-UC-CONN-02-13 | Exception E12: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | ; no data changed | — |

## UC-CONN-03: Validate provider selection for a new data source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CONN-03-01 | Continue (Provider step): main flow [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | the postconditions hold | — |
| TS-UC-CONN-03-02 | Exception E1: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | ; no data changed | — |
| TS-UC-CONN-03-03 | Exception E2: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | Source type does not match the registered provider; no data changed | — |
| TS-UC-CONN-03-04 | Exception E3: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | Provider is not registered; no data changed | — |
| TS-UC-CONN-03-05 | Exception E4: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | Instance operator identity is required; no data changed | — |
| TS-UC-CONN-03-06 | Exception E5: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | A valid workspace owner is required; no data changed | — |
| TS-UC-CONN-03-07 | Exception E6: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-CONN-03-08 | Exception E7: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | A positive actor ID is required; no data changed | — |
| TS-UC-CONN-03-09 | Exception E8: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-CONN-03-10 | Exception E9: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | A positive membership revision is required; no data changed | — |
| TS-UC-CONN-03-11 | Exception E10: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | Workspace owner required; no data changed | — |
| TS-UC-CONN-03-12 | Exception E11: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | Local-service connectors are restricted to the instance operator; no data changed | — |
| TS-UC-CONN-03-13 | Exception E12: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | ; no data changed | — |

## UC-CONN-04: Add data source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CONN-04-01 | Add source (Datasource picker): main flow [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | the postconditions hold | — |
| TS-UC-CONN-04-02 | Exception E1: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | ; no data changed | — |
| TS-UC-CONN-04-03 | Exception E2: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | Source type does not match the registered provider; no data changed | — |
| TS-UC-CONN-04-04 | Exception E3: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | Provider is not registered; no data changed | — |
| TS-UC-CONN-04-05 | Exception E4: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | Instance operator identity is required; no data changed | — |
| TS-UC-CONN-04-06 | Exception E5: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | A valid workspace owner is required; no data changed | — |
| TS-UC-CONN-04-07 | Exception E6: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-CONN-04-08 | Exception E7: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | A positive actor ID is required; no data changed | — |
| TS-UC-CONN-04-09 | Exception E8: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-CONN-04-10 | Exception E9: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | A positive membership revision is required; no data changed | — |
| TS-UC-CONN-04-11 | Exception E10: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | Workspace owner required; no data changed | — |
| TS-UC-CONN-04-12 | Exception E11: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | Local-service connectors are restricted to the instance operator; no data changed | — |
| TS-UC-CONN-04-13 | Exception E12: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | ; no data changed | — |

## UC-CONN-05: Add Gmail source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CONN-05-01 | Add Gmail source (Starter pack wizard): main flow [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | the postconditions hold | — |
| TS-UC-CONN-05-02 | Exception E1: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | ; no data changed | — |
| TS-UC-CONN-05-03 | Exception E2: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | Source type does not match the registered provider; no data changed | — |
| TS-UC-CONN-05-04 | Exception E3: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | Provider is not registered; no data changed | — |
| TS-UC-CONN-05-05 | Exception E4: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | Instance operator identity is required; no data changed | — |
| TS-UC-CONN-05-06 | Exception E5: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | A valid workspace owner is required; no data changed | — |
| TS-UC-CONN-05-07 | Exception E6: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-CONN-05-08 | Exception E7: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | A positive actor ID is required; no data changed | — |
| TS-UC-CONN-05-09 | Exception E8: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-CONN-05-10 | Exception E9: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | A positive membership revision is required; no data changed | — |
| TS-UC-CONN-05-11 | Exception E10: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | Workspace owner required; no data changed | — |
| TS-UC-CONN-05-12 | Exception E11: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | Local-service connectors are restricted to the instance operator; no data changed | — |
| TS-UC-CONN-05-13 | Exception E12: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | ; no data changed | — |

## UC-CONN-10: Save world provider credential

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CONN-10-01 | save world provider credential ConnectorWorldCredential: main flow [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | the postconditions hold | likely covered by test_world_credential_provider_is_read_from_connector_projection [typing_regressions/test_none_handling_regressions.py:168-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/typing_regressions/test_none_handling_regressions.py#L168-L210) |
| TS-UC-CONN-10-02 | Exception E1: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | ; no data changed | — |
| TS-UC-CONN-10-03 | Exception E2: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | A valid workspace ID is required; no data changed | — |
| TS-UC-CONN-10-04 | Exception E3: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | A valid workspace owner is required; no data changed | — |
| TS-UC-CONN-10-05 | Exception E4: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | A positive actor ID is required; no data changed | — |
| TS-UC-CONN-10-06 | Exception E5: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-CONN-10-07 | Exception E6: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | A positive membership revision is required; no data changed | — |
| TS-UC-CONN-10-08 | Exception E7: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | Workspace owner required; no data changed | — |
| TS-UC-CONN-10-09 | Exception E8: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | Instance operator identity is required; no data changed | — |
| TS-UC-CONN-10-10 | Exception E9: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | A valid workspace owner is required; no data changed | — |
| TS-UC-CONN-10-11 | Exception E10: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-CONN-10-12 | Exception E11: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | A positive actor ID is required; no data changed | — |
| TS-UC-CONN-10-13 | Exception E12: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-CONN-10-14 | Exception E13: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-CONN-10-15 | Exception E14: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | Authentication required; no data changed | — |
| TS-UC-CONN-10-16 | Exception E15: guard [sources/api.ts:975-975](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L975-L975) | Source not found; no data changed | — |

## UC-CONN-09: save native rest credential

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CONN-09-01 | save native rest credential: main flow [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997) | the postconditions hold | — |
| TS-UC-CONN-09-02 | Exception E1: guard [sources/api.ts:997-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L997-L997) | ; no data changed | — |

## UC-CONN-15: View/Search Run history

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CONN-15-01 | View/Search Run history: main flow [sources/api.ts:563-563](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L563-L563) [sources/api.ts:1039-1039](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1039-L1039) | the postconditions hold | — |

## UC-CONN-13: get git hub peers

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CONN-13-01 | get git hub peers: main flow [sources/api.ts:893-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L893-L893) | the postconditions hold | — |

## UC-CONN-14: Run history

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CONN-14-01 | Run history: main flow [sources/api.ts:513-513](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L513-L513) | the postconditions hold | — |

