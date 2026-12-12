# Test Scenarios: Manage dashboards, daily briefs and data sources

> The Coverage column lists the tests whose names match a scenario. A cell with — means no test was linked here; it does not say that none exists.

## UC-DAS2-12: Read a shared brief in a workspace

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS2-12-01 | GET /api/v1/briefs/{brief_id}: main flow [dashboard/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L943-L944) | the postconditions hold | — |
| TS-UC-DAS2-12-02 | Exception E1: guard [dashboard/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L943-L944) | Brief not found; no data changed | — |
| TS-UC-DAS2-12-03 | Exception E2: guard [dashboard/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L943-L944) | A positive actor ID is required; no data changed | — |
| TS-UC-DAS2-12-04 | Exception E3: guard [dashboard/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L943-L944) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-DAS2-12-05 | Exception E4: guard [dashboard/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L943-L944) | A positive membership revision is required; no data changed | — |
| TS-UC-DAS2-12-06 | Exception E5: guard [dashboard/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L943-L944) | A PublicationFence is required; no data changed | — |
| TS-UC-DAS2-12-07 | Exception E6: guard [dashboard/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L943-L944) | Authentication required; no data changed | — |
| TS-UC-DAS2-12-08 | Exception E7: validation [dashboard/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L943-L944) | dueInstantOffsetRequired; no data changed | — |

## UC-DAS2-09: Review live map terms

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS2-09-01 | GET /api/v1/live-map/terms-review: main flow [dashboard/live_config_routes.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L129-L130) | the postconditions hold | — |
| TS-UC-DAS2-09-02 | Boundary values of Row citations [dashboard/live_config_routes.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L129-L130) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of Row citations

| Value | Result |
|---|---|
| 40 | accepted [dashboard/live_config_routes.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L129-L130) |
| 41 | rejected [dashboard/live_config_routes.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L129-L130) |

## UC-DAS2-08: Generate daily brief

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS2-08-01 | POST /api/v1/briefs/generate: main flow [dashboard/routes.py:854-854](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L854-L854) | the postconditions hold | — |

## UC-DAS2-01: Apply dashboard preset

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS2-01-01 | Apply preset (Preset picker): main flow [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) | the postconditions hold | — |
| TS-UC-DAS2-01-02 | Exception E1: guard [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) | ; no data changed | — |
| TS-UC-DAS2-01-03 | Exception E2: guard [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) | replace mode requires target, expected_revision, and replace_confirmed; no data changed | — |
| TS-UC-DAS2-01-04 | Exception E3: guard (only when `self.mode == "append"`) [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) | append mode requires target and expected_revision, without replace_confirmed; no data changed | — |
| TS-UC-DAS2-01-05 | Exception E4: guard (only when `self.mode == "create"`) [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) | create mode cannot include replacement fields; no data changed | — |

## UC-DAS2-02: Apply bulk gadget step

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS2-02-01 | Apply (Bulk gadget step): main flow [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) | the postconditions hold | — |
| TS-UC-DAS2-02-02 | Exception E1: guard [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) | ; no data changed | — |
| TS-UC-DAS2-02-03 | Exception E2: guard [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) | replace mode requires target, expected_revision, and replace_confirmed; no data changed | — |
| TS-UC-DAS2-02-04 | Exception E3: guard (only when `self.mode == "append"`) [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) | append mode requires target and expected_revision, without replace_confirmed; no data changed | — |
| TS-UC-DAS2-02-05 | Exception E4: guard (only when `self.mode == "create"`) [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) | create mode cannot include replacement fields; no data changed | — |

## UC-DAS2-03: Add Gmail source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS2-03-01 | Add Gmail source (Starter pack wizard): main flow [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) | the postconditions hold | — |
| TS-UC-DAS2-03-02 | Exception E1: guard [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) | ; no data changed | — |
| TS-UC-DAS2-03-03 | Exception E2: guard [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) | replace mode requires target, expected_revision, and replace_confirmed; no data changed | — |
| TS-UC-DAS2-03-04 | Exception E3: guard (only when `self.mode == "append"`) [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) | append mode requires target and expected_revision, without replace_confirmed; no data changed | — |
| TS-UC-DAS2-03-05 | Exception E4: guard (only when `self.mode == "create"`) [dashboard/api.ts:634-634](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L634-L634) | create mode cannot include replacement fields; no data changed | — |

## UC-DAS2-10: Preview bulk gadget step

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS2-10-01 | Preview (Bulk gadget step): main flow [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613) | the postconditions hold | — |
| TS-UC-DAS2-10-02 | Exception E1: guard [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613) | ; no data changed | — |
| TS-UC-DAS2-10-03 | Exception E2: guard [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613) | slot {slot_id} must contain distinct source IDs; no data changed | — |

## UC-DAS2-11: Add Gmail source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS2-11-01 | Add Gmail source (Starter pack wizard): main flow [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613) | the postconditions hold | — |
| TS-UC-DAS2-11-02 | Exception E1: guard [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613) | ; no data changed | — |
| TS-UC-DAS2-11-03 | Exception E2: guard [dashboard/api.ts:613-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L613-L613) | slot {slot_id} must contain distinct source IDs; no data changed | — |

## UC-DAS2-04: Connect an API to a workspace source list

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS2-04-01 | Connect an API (Source list): main flow [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | the postconditions hold | — |
| TS-UC-DAS2-04-02 | Exception E1: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | ; no data changed | — |
| TS-UC-DAS2-04-03 | Exception E2: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | Source type does not match the registered provider; no data changed | — |
| TS-UC-DAS2-04-04 | Exception E3: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | Provider is not registered; no data changed | — |
| TS-UC-DAS2-04-05 | Exception E4: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | Instance operator identity is required; no data changed | — |
| TS-UC-DAS2-04-06 | Exception E5: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | A valid workspace owner is required; no data changed | — |
| TS-UC-DAS2-04-07 | Exception E6: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-DAS2-04-08 | Exception E7: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | A positive actor ID is required; no data changed | — |
| TS-UC-DAS2-04-09 | Exception E8: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-DAS2-04-10 | Exception E9: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | A positive membership revision is required; no data changed | — |
| TS-UC-DAS2-04-11 | Exception E10: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | Workspace owner required; no data changed | — |
| TS-UC-DAS2-04-12 | Exception E11: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | Local-service connectors are restricted to the instance operator; no data changed | — |
| TS-UC-DAS2-04-13 | Exception E12: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | This built-in source is already added. Resume it from the sources table instead.; no data changed | — |

## UC-DAS2-05: Continue source setup from the provider step

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS2-05-01 | Continue (Provider step): main flow [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | the postconditions hold | — |
| TS-UC-DAS2-05-02 | Exception E1: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | ; no data changed | — |
| TS-UC-DAS2-05-03 | Exception E2: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | Source type does not match the registered provider; no data changed | — |
| TS-UC-DAS2-05-04 | Exception E3: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | Provider is not registered; no data changed | — |
| TS-UC-DAS2-05-05 | Exception E4: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | Instance operator identity is required; no data changed | — |
| TS-UC-DAS2-05-06 | Exception E5: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | A valid workspace owner is required; no data changed | — |
| TS-UC-DAS2-05-07 | Exception E6: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-DAS2-05-08 | Exception E7: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | A positive actor ID is required; no data changed | — |
| TS-UC-DAS2-05-09 | Exception E8: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-DAS2-05-10 | Exception E9: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | A positive membership revision is required; no data changed | — |
| TS-UC-DAS2-05-11 | Exception E10: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | Workspace owner required; no data changed | — |
| TS-UC-DAS2-05-12 | Exception E11: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | Local-service connectors are restricted to the instance operator; no data changed | — |
| TS-UC-DAS2-05-13 | Exception E12: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | This built-in source is already added. Resume it from the sources table instead.; no data changed | — |

## UC-DAS2-06: Add source to workspace

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS2-06-01 | Add source (Datasource picker): main flow [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | the postconditions hold | — |
| TS-UC-DAS2-06-02 | Exception E1: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | ; no data changed | — |
| TS-UC-DAS2-06-03 | Exception E2: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | Source type does not match the registered provider; no data changed | — |
| TS-UC-DAS2-06-04 | Exception E3: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | Provider is not registered; no data changed | — |
| TS-UC-DAS2-06-05 | Exception E4: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | Instance operator identity is required; no data changed | — |
| TS-UC-DAS2-06-06 | Exception E5: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | A valid workspace owner is required; no data changed | — |
| TS-UC-DAS2-06-07 | Exception E6: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-DAS2-06-08 | Exception E7: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | A positive actor ID is required; no data changed | — |
| TS-UC-DAS2-06-09 | Exception E8: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-DAS2-06-10 | Exception E9: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | A positive membership revision is required; no data changed | — |
| TS-UC-DAS2-06-11 | Exception E10: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | Workspace owner required; no data changed | — |
| TS-UC-DAS2-06-12 | Exception E11: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | Local-service connectors are restricted to the instance operator; no data changed | — |
| TS-UC-DAS2-06-13 | Exception E12: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | This built-in source is already added. Resume it from the sources table instead.; no data changed | — |

## UC-DAS2-07: Add Gmail source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS2-07-01 | Add Gmail source (Starter pack wizard): main flow [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | the postconditions hold | — |
| TS-UC-DAS2-07-02 | Exception E1: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | ; no data changed | — |
| TS-UC-DAS2-07-03 | Exception E2: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | Source type does not match the registered provider; no data changed | — |
| TS-UC-DAS2-07-04 | Exception E3: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | Provider is not registered; no data changed | — |
| TS-UC-DAS2-07-05 | Exception E4: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | Instance operator identity is required; no data changed | — |
| TS-UC-DAS2-07-06 | Exception E5: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | A valid workspace owner is required; no data changed | — |
| TS-UC-DAS2-07-07 | Exception E6: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-DAS2-07-08 | Exception E7: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | A positive actor ID is required; no data changed | — |
| TS-UC-DAS2-07-09 | Exception E8: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-DAS2-07-10 | Exception E9: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | A positive membership revision is required; no data changed | — |
| TS-UC-DAS2-07-11 | Exception E10: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | Workspace owner required; no data changed | — |
| TS-UC-DAS2-07-12 | Exception E11: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | Local-service connectors are restricted to the instance operator; no data changed | — |
| TS-UC-DAS2-07-13 | Exception E12: guard [sources/api.ts:575-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L575-L576) | This built-in source is already added. Resume it from the sources table instead.; no data changed | — |

## UC-DAS2-13: get brief slot owner

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS2-13-01 | get brief slot owner: main flow [dashboard/daily-api.ts:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L54-L54) | the postconditions hold | — |

## UC-DAS2-16: View/Search Run history

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS2-16-01 | View/Search Run history: main flow [sources/api.ts:563-563](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L563-L563) [sources/api.ts:1039-1039](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1039-L1039) | the postconditions hold | — |

## UC-DAS2-15: list dashboard presets

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS2-15-01 | list dashboard presets: main flow [dashboard/api.ts:608-608](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L608-L608) [dashboard/api.ts:536-536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L536-L536) | the postconditions hold | — |

## UC-DAS2-17: load

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS2-17-01 | load: main flow [gadgets/weather-raster.ts:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L110-L110) | the postconditions hold | — |

## UC-DAS2-14: Run history

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DAS2-14-01 | Run history: main flow [sources/api.ts:513-513](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L513-L513) | the postconditions hold | — |

