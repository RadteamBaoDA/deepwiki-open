# Test Scenarios: Knowledge Entity Management

> The Coverage column lists the tests whose names match a scenario. A cell with — means no test was linked here; it does not say that none exists.

## UC-ENT-05: Delete a workspace entity

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ENT-05-01 | DELETE /api/v1/entities/{Entity}: main flow [entities/routes.py:486-487](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L486-L487) | the postconditions hold | — |
| TS-UC-ENT-05-02 | Exception E1: guard [entities/routes.py:486-487](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L486-L487) | Entity not found; no data changed | — |
| TS-UC-ENT-05-03 | Exception E2: guard [entities/routes.py:486-487](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L486-L487) | ; no data changed | — |

## UC-ENT-06: GET /api/v1/entities/extractions/{document_version_id}

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ENT-06-01 | GET /api/v1/entities/extractions/{document_version_id}: main flow [entities/routes.py:51-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L51-L53) | the postconditions hold | — |
| TS-UC-ENT-06-02 | Exception E1: guard [entities/routes.py:51-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L51-L53) | Entity extraction status not found; no data changed | — |

## UC-ENT-04: Delete entity alias

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ENT-04-01 | delete entity alias: main flow [knowledge/api.ts:423-423](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L423-L423) | the postconditions hold | — |
| TS-UC-ENT-04-02 | Exception E1: guard [knowledge/api.ts:423-423](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L423-L423) | ; no data changed | — |
| TS-UC-ENT-04-03 | Exception E2: guard [knowledge/api.ts:423-423](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L423-L423) | Alias not found; no data changed | — |

## UC-ENT-13: Update entity

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ENT-13-01 | update entity: main flow [knowledge/api.ts:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L628-L629) | the postconditions hold | — |
| TS-UC-ENT-13-02 | Exception E1: guard [knowledge/api.ts:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L628-L629) | ; no data changed | — |
| TS-UC-ENT-13-03 | Exception E2: guard [knowledge/api.ts:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L628-L629) | Entity not found; no data changed | — |

## UC-ENT-03: Create entity

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ENT-03-01 | create entity: main flow [knowledge/api.ts:407-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L407-L407) | the postconditions hold | — |
| TS-UC-ENT-03-02 | Exception E1: guard [knowledge/api.ts:407-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L407-L407) | ; no data changed | — |
| TS-UC-ENT-03-03 | Exception E2: guard [knowledge/api.ts:407-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L407-L407) | name cannot be blank; no data changed | — |

## UC-ENT-02: Assign and confirm evidence

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ENT-02-01 | assign entity review: main flow [knowledge/api.ts:600-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L600-L600) | the postconditions hold | — |
| TS-UC-ENT-02-02 | Exception E1: guard [knowledge/api.ts:600-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L600-L600) | ; no data changed | — |

## UC-ENT-10: Resolve relationship review

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ENT-10-01 | resolve relationship review: main flow [knowledge/api.ts:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L616-L616) | the postconditions hold | — |
| TS-UC-ENT-10-02 | Exception E1: guard [knowledge/api.ts:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L616-L616) | ; no data changed | — |

## UC-ENT-01: Add entity alias

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ENT-01-01 | add entity alias: main flow [knowledge/api.ts:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L415-L415) | the postconditions hold | — |
| TS-UC-ENT-01-02 | Exception E1: guard [knowledge/api.ts:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L415-L415) | ; no data changed | — |
| TS-UC-ENT-01-03 | Exception E2: guard [knowledge/api.ts:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L415-L415) | Entity not found; no data changed | — |

## UC-ENT-08: Preview merge entity

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ENT-08-01 | preview merge entity: main flow [knowledge/api.ts:639-640](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L639-L640) | the postconditions hold | — |
| TS-UC-ENT-08-02 | Exception E1: guard [knowledge/api.ts:639-640](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L639-L640) | ; no data changed | — |

## UC-ENT-09: Preview split entity

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ENT-09-01 | preview split entity: main flow [knowledge/api.ts:662-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L662-L663) | the postconditions hold | — |
| TS-UC-ENT-09-02 | Exception E1: guard [knowledge/api.ts:662-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L662-L663) | ; no data changed | — |

## UC-ENT-07: Merge entity

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ENT-07-01 | merge entity: main flow [knowledge/api.ts:674-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L674-L675) | the postconditions hold | — |
| TS-UC-ENT-07-02 | Exception E1: guard [knowledge/api.ts:674-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L674-L675) | ; no data changed | — |
| TS-UC-ENT-07-03 | Exception E2: guard [knowledge/api.ts:674-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L674-L675) | ; no data changed | — |

## UC-ENT-11: Split an entity

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ENT-11-01 | split entity: main flow [knowledge/api.ts:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L698-L699) | the postconditions hold | — |
| TS-UC-ENT-11-02 | Exception E1: guard [knowledge/api.ts:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L698-L699) | ; no data changed | — |
| TS-UC-ENT-11-03 | Exception E2: guard [knowledge/api.ts:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L698-L699) | ; no data changed | — |

## UC-ENT-12: Suppress entity evidence

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ENT-12-01 | suppress entity evidence: main flow [knowledge/api.ts:710-710](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L710-L710) | the postconditions hold | — |
| TS-UC-ENT-12-02 | Exception E1: guard [knowledge/api.ts:710-710](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L710-L710) | ; no data changed | — |

## UC-ENT-16: Refresh entities

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ENT-16-01 | Refresh entities: main flow [knowledge/api.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L396-L396) | the postconditions hold | — |

## UC-ENT-17: Load more review candidates

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ENT-17-01 | Load more review candidates: main flow [knowledge/api.ts:583-583](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L583-L583) | the postconditions hold | — |

## UC-ENT-14: Review the canonical entity

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ENT-14-01 | Review the canonical entity: main flow [knowledge/api.ts:400-400](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L400-L400) [knowledge/api.ts:432-432](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L432-L432) | the postconditions hold | — |

## UC-ENT-15: Review the canonical entity

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ENT-15-01 | Review the canonical entity: main flow [knowledge/api.ts:439-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L439-L439) | the postconditions hold | — |

