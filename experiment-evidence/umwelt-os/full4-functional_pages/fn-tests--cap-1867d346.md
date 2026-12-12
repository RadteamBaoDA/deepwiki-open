# Test Scenarios: External data source collection and connectors

> The Coverage column lists the tests whose names match a scenario. A cell with — means no test was linked here; it does not say that none exists.

## UC-CON2-10: Retrieve an approval by identifier

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON2-10-01 | GET /api/v1/approvals/{approval_id}: main flow [agents/routes.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L292-L293) | the postconditions hold | — |
| TS-UC-CON2-10-02 | Exception E1: guard [agents/routes.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L292-L293) | invariant violated: unexpected type for flag; no data changed | — |

## UC-CON2-09: GET /api/v1/connectors/{source_id}/oauth/google/status

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON2-09-01 | GET /api/v1/connectors/{source_id}/oauth/google/status: main flow [connectors/oauth_routes.py:678-679](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L678-L679) | the postconditions hold | — |
| TS-UC-CON2-09-02 | Exception E1: guard [connectors/oauth_routes.py:678-679](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L678-L679) | Workspace owner required; no data changed | — |
| TS-UC-CON2-09-03 | Exception E2: guard [connectors/oauth_routes.py:678-679](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L678-L679) | Source not found; no data changed | — |
| TS-UC-CON2-09-04 | Exception E3: guard [connectors/oauth_routes.py:678-679](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L678-L679) | Connector source not found; no data changed | — |

## UC-CON2-18: Request collection for a connected data source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON2-18-01 | POST /api/v1/connectors/sources/{source_id}/collect: main flow [connectors/routes.py:964-972](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L964-L972) | the postconditions hold | — |

## UC-CON2-13: Request a crawl of a connector source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON2-13-01 | POST /api/v1/connectors/sources/{source_id}/crawl: main flow [connectors/routes.py:1563-1568](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1563-L1568) | the postconditions hold | — |

## UC-CON2-08: Decide an approval request

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON2-08-01 | decide approval: main flow [agents/api.ts:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L125-L125) | the postconditions hold | — |
| TS-UC-CON2-08-02 | Exception E1: guard [agents/api.ts:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L125-L125) | ; no data changed | — |

## UC-CON2-14: Connect an API

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON2-14-01 | Connect an API (Source list): main flow [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007) | the postconditions hold | — |
| TS-UC-CON2-14-02 | Exception E1: guard [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007) | ; no data changed | — |

## UC-CON2-15: Connect a source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON2-15-01 | Connect a source (Builtin pick step): main flow [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007) | the postconditions hold | — |
| TS-UC-CON2-15-02 | Exception E1: guard [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007) | ; no data changed | — |

## UC-CON2-16: Trigger an immediate collection for a data source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON2-16-01 | Collect now (Run history): main flow [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007) | the postconditions hold | — |
| TS-UC-CON2-16-02 | Exception E1: guard [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007) | ; no data changed | — |

## UC-CON2-17: Trigger collection for a connector source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON2-17-01 | Collect now (N 8 n settings workspace): main flow [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007) | the postconditions hold | — |
| TS-UC-CON2-17-02 | Exception E1: guard [sources/api.ts:1007-1007](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1007-L1007) | ; no data changed | — |

## UC-CON2-02: Connect an API

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON2-02-01 | Connect an API (Source list): main flow [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934) | the postconditions hold | — |
| TS-UC-CON2-02-02 | Exception E1: guard [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934) | ; no data changed | — |

## UC-CON2-03: Save and enable a connector

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON2-03-01 | Save & enable (Editor footer actions): main flow [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934) | the postconditions hold | — |
| TS-UC-CON2-03-02 | Exception E1: guard [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934) | ; no data changed | — |

## UC-CON2-04: Save and test connector fetch

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON2-04-01 | Save and test fetch (Configured editor): main flow [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934) | the postconditions hold | — |
| TS-UC-CON2-04-02 | Exception E1: guard [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934) | ; no data changed | — |

## UC-CON2-05: Add Gmail source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON2-05-01 | Add Gmail source (Starter pack wizard): main flow [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934) | the postconditions hold | — |
| TS-UC-CON2-05-02 | Exception E1: guard [sources/api.ts:934-934](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L934-L934) | ; no data changed | — |

## UC-CON2-06: Deactivate connector

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON2-06-01 | Deactivate (N 8 n settings workspace): main flow [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949) | the postconditions hold | — |
| TS-UC-CON2-06-02 | Exception E1: guard [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949) | ; no data changed | — |

## UC-CON2-07: Save and test source fetch

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON2-07-01 | Save and test fetch (Source editor body): main flow [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949) | the postconditions hold | — |
| TS-UC-CON2-07-02 | Exception E1: guard [sources/api.ts:949-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L949-L949) | ; no data changed | — |

## UC-CON2-19: Validate draft connector

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON2-19-01 | validate draft connector: main flow [sources/api.ts:631-632](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L631-L632) | the postconditions hold | — |
| TS-UC-CON2-19-02 | Exception E1: guard [sources/api.ts:631-632](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L631-L632) | ; no data changed | — |

## UC-CON2-01: Acknowledge provider terms

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON2-01-01 | acknowledge provider terms: main flow [sources/api.ts:1075-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1075-L1075) | the postconditions hold | — |
| TS-UC-CON2-01-02 | Exception E1: guard [sources/api.ts:1075-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1075-L1075) | ; no data changed | — |

## UC-CON2-11: Save connector configuration

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON2-11-01 | Save configuration (Editor footer actions): main flow [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642) | the postconditions hold | — |
| TS-UC-CON2-11-02 | Exception E1: guard [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642) | ; no data changed | — |

## UC-CON2-12: Save and test connector fetch settings

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON2-12-01 | Save and test fetch (Source editor body): main flow [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642) | the postconditions hold | — |
| TS-UC-CON2-12-02 | Exception E1: guard [sources/api.ts:641-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L641-L642) | ; no data changed | — |

## UC-CON2-21: Acknowledge terms

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON2-21-01 | Acknowledge terms: main flow [sources/api.ts:1064-1064](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1064-L1064) | the postconditions hold | — |

## UC-CON2-20: Remove

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON2-20-01 | Remove: main flow [sources/api.ts:1060-1060](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1060-L1060) | the postconditions hold | — |

## UC-CON2-22: Save configuration

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-CON2-22-01 | Save configuration: main flow [sources/api.ts:585-585](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L585-L585) | the postconditions hold | — |

