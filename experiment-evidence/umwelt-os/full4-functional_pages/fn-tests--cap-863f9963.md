# Test Scenarios: Dashboard and gadget configuration

> The Coverage column lists the tests whose names match a scenario. A cell with — means no test was linked here; it does not say that none exists.

## UC-DASH-08: Delete a dashboard group

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DASH-08-01 | DELETE /api/v1/dashboards/{dashboard_id}/groups/{group_id}: main flow [dashboard/routes.py:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L271-L272) | the postconditions hold | — |

## UC-DASH-11: GET /api/v1/dashboards

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DASH-11-01 | GET /api/v1/dashboards: main flow [dashboard/routes.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L105-L106) | the postconditions hold | — |

## UC-DASH-09: Retrieve a dashboard

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DASH-09-01 | GET /api/v1/dashboards/{dashboard_id}: main flow [dashboard/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L138-L139) | the postconditions hold | — |
| TS-UC-DASH-09-02 | Exception E1: guard [dashboard/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L138-L139) | Dashboard not found; no data changed | — |
| TS-UC-DASH-09-03 | Boundary values of Dashboard revision [dashboard/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L138-L139) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of Dashboard revision

| Value | Result |
|---|---|
| 0 | rejected [dashboard/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L138-L139) |
| 1 | accepted [dashboard/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L138-L139) |

## UC-DASH-12: Retrieve dashboard groups

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DASH-12-01 | GET /api/v1/dashboards/{dashboard_id}/groups: main flow [dashboard/routes.py:203-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L203-L204) | the postconditions hold | — |
| TS-UC-DASH-12-02 | Exception E1: guard [dashboard/routes.py:203-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L203-L204) | Dashboard not found; no data changed | — |
| TS-UC-DASH-12-03 | Boundary values of Dashboard revision [dashboard/routes.py:203-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L203-L204) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of Dashboard revision

| Value | Result |
|---|---|
| 0 | rejected [dashboard/routes.py:203-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L203-L204) |
| 1 | accepted [dashboard/routes.py:203-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L203-L204) |

## UC-DASH-10: View a gadget definition

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DASH-10-01 | GET /api/v1/gadget-definitions/{definition_id}: main flow [dashboard/routes.py:503-504](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L503-L504) | the postconditions hold | — |
| TS-UC-DASH-10-02 | Exception E1: guard [dashboard/routes.py:503-504](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L503-L504) | Definition not found; no data changed | — |

## UC-DASH-15: Update a dashboard group

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DASH-15-01 | PATCH /api/v1/dashboards/{dashboard_id}/groups/{group_id}: main flow [dashboard/routes.py:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L247-L248) | the postconditions hold | — |

## UC-DASH-05: Delete dashboard

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DASH-05-01 | delete dashboard: main flow [dashboard/api.ts:409-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L409-L410) | the postconditions hold | — |
| TS-UC-DASH-05-02 | Exception E1: guard [dashboard/api.ts:409-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L409-L410) | ; no data changed | — |

## UC-DASH-07: Delete gadget instance

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DASH-07-01 | delete gadget instance: main flow [dashboard/api.ts:474-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L474-L477) | the postconditions hold | — |
| TS-UC-DASH-07-02 | Exception E1: guard [dashboard/api.ts:474-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L474-L477) | ; no data changed | — |

## UC-DASH-06: Delete gadget definition

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DASH-06-01 | delete gadget definition: main flow [dashboard/api.ts:527-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L527-L527) | the postconditions hold | — |
| TS-UC-DASH-06-02 | Exception E1: guard [dashboard/api.ts:527-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L527-L527) | ; no data changed | — |

## UC-DASH-17: Rename dashboard

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DASH-17-01 | rename dashboard: main flow [dashboard/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L398-L399) | the postconditions hold | — |
| TS-UC-DASH-17-02 | Exception E1: guard [dashboard/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L398-L399) | ; no data changed | — |

## UC-DASH-14: Patch gadget instance

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DASH-14-01 | patch gadget instance: main flow [dashboard/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L457-L458) | the postconditions hold | — |
| TS-UC-DASH-14-02 | Exception E1: guard [dashboard/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L457-L458) | ; no data changed | — |

## UC-DASH-13: Change dashboard gadget template

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DASH-13-01 | patch gadget definition: main flow [dashboard/api.ts:516-516](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L516-L516) | the postconditions hold | — |
| TS-UC-DASH-13-02 | Exception E1: guard [dashboard/api.ts:516-516](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L516-L516) | ; no data changed | — |

## UC-DASH-01: Create dashboard

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DASH-01-01 | create dashboard: main flow [dashboard/api.ts:388-388](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L388-L388) | the postconditions hold | — |
| TS-UC-DASH-01-02 | Exception E1: guard [dashboard/api.ts:388-388](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L388-L388) | ; no data changed | — |

## UC-DASH-02: Create dashboard group

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DASH-02-01 | create dashboard group: main flow [dashboard/api.ts:425-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L425-L426) | the postconditions hold | — |
| TS-UC-DASH-02-02 | Exception E1: guard [dashboard/api.ts:425-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L425-L426) | ; no data changed | — |

## UC-DASH-04: Create gadget instance

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DASH-04-01 | create gadget instance: main flow [dashboard/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L440-L441) | the postconditions hold | — |
| TS-UC-DASH-04-02 | Exception E1: guard [dashboard/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L440-L441) | ; no data changed | — |

## UC-DASH-03: Create gadget definition

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DASH-03-01 | create gadget definition: main flow [dashboard/api.ts:506-506](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L506-L506) | the postconditions hold | — |
| TS-UC-DASH-03-02 | Exception E1: guard [dashboard/api.ts:506-506](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L506-L506) | ; no data changed | — |
| TS-UC-DASH-03-03 | Exception E2: guard [dashboard/api.ts:506-506](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L506-L506) | source_ids must contain distinct values; no data changed | — |

## UC-DASH-16: Preview highlight rules

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DASH-16-01 | preview highlight rules: main flow [dashboard/api.ts:593-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L593-L593) | the postconditions hold | — |
| TS-UC-DASH-16-02 | Exception E1: guard [dashboard/api.ts:593-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L593-L593) | ; no data changed | — |
| TS-UC-DASH-16-03 | Exception E2: guard [dashboard/api.ts:593-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L593-L593) | source_ids must contain distinct values; no data changed | — |
| TS-UC-DASH-16-04 | Exception E3: guard [dashboard/api.ts:593-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L593-L593) | A positive actor ID is required; no data changed | — |
| TS-UC-DASH-16-05 | Exception E4: guard [dashboard/api.ts:593-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L593-L593) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-DASH-16-06 | Exception E5: guard [dashboard/api.ts:593-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L593-L593) | A positive membership revision is required; no data changed | — |
| TS-UC-DASH-16-07 | Exception E6: guard [dashboard/api.ts:593-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L593-L593) | Too many previews; no data changed | — |

## UC-DASH-18: Replace dashboard layout

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DASH-18-01 | replace dashboard layout: main flow [dashboard/api.ts:491-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L491-L492) | the postconditions hold | — |
| TS-UC-DASH-18-02 | Exception E1: guard [dashboard/api.ts:491-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L491-L492) | ; no data changed | — |

## UC-DASH-19: list gadget definitions

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DASH-19-01 | list gadget definitions: main flow [dashboard/api.ts:501-501](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L501-L501) | the postconditions hold | — |

## UC-DASH-21: evaluate gadget highlights

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DASH-21-01 | evaluate gadget highlights: main flow [dashboard/api.ts:584-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L584-L584) [observations/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L69-L69) | the postconditions hold | — |

## UC-DASH-20: get gadget definition usage

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DASH-20-01 | get gadget definition usage: main flow [dashboard/api.ts:603-603](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L603-L603) | the postconditions hold | — |

