# Test Scenarios: Entity Knowledge Graph Curation

> Coverage is estimated from test names.

## UC-ENT-06: Delete an entity

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ENT-06-01 | DELETE /api/v1/entities/{Entity}: main flow [entities/routes.py:486-487](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L486-L487) | the postconditions hold | — |
| TS-UC-ENT-06-02 | Exception E1: guard [entities/routes.py:486-487](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L486-L487) | Entity not found; no data changed | — |

## UC-ENT-07: Delete a relationship

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ENT-07-01 | DELETE /api/v1/relationships/{relationship_id}: main flow [relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95) | the postconditions hold | — |
| TS-UC-ENT-07-02 | Exception E1: guard [relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95) | Relationship not found; no data changed | — |
| TS-UC-ENT-07-03 | Exception E2: validation [relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95) | Owner action reason must contain 1 to 300 characters; reason cannot be blank; no data changed | — |
| TS-UC-ENT-07-04 | Boundary values of Reason [relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of Reason

| Value | Result |
|---|---|
| 0 | rejected [relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95) |
| 1 | accepted [relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95) |
| 300 | accepted [relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95) |
| 301 | rejected [relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95) |

## UC-ENT-08: Retrieve entity extractions for a document version

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ENT-08-01 | GET /api/v1/entities/extractions/{document_version_id}: main flow [entities/routes.py:51-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L51-L53) | the postconditions hold | — |

## UC-ENT-14: Suppress entity evidence memberships

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ENT-14-01 | POST /api/v1/entities/{Entity}/suppressions: main flow [entities/routes.py:421-422](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L421-L422) | the postconditions hold | — |
| TS-UC-ENT-14-02 | Exception E1: validation [entities/routes.py:421-422](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L421-L422) | Evidence membership IDs must be unique; no data changed | — |
| TS-UC-ENT-14-03 | Exception E2: validation [entities/routes.py:421-422](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L421-L422) | Owner action reason must contain 1 to 300 characters; reason cannot be blank; no data changed | — |
| TS-UC-ENT-14-04 | Boundary values of Reason [entities/routes.py:421-422](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L421-L422) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of Reason

| Value | Result |
|---|---|
| 0 | rejected [entities/routes.py:421-422](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L421-L422) |
| 1 | accepted [entities/routes.py:421-422](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L421-L422) |
| 300 | accepted [entities/routes.py:421-422](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L421-L422) |
| 301 | rejected [entities/routes.py:421-422](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L421-L422) |

## UC-ENT-04: Record a relationship between two entities

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ENT-04-01 | POST /api/v1/relationships: main flow [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67) | the postconditions hold | — |
| TS-UC-ENT-04-02 | Exception E1: validation [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67) | Source type does not match the registered provider; no data changed | — |
| TS-UC-ENT-04-03 | Exception E2: validation [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67) | Owner action reason must contain 1 to 300 characters; reason cannot be blank; no data changed | — |
| TS-UC-ENT-04-04 | Exception E3: validation [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67) | score must be finite and between 0 and 1; no data changed | — |
| TS-UC-ENT-04-05 | Boundary values of Reason [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of Reason

| Value | Result |
|---|---|
| 0 | rejected [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67) |
| 1 | accepted [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67) |
| 300 | accepted [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67) |
| 301 | rejected [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67) |

## UC-ENT-05: Delete entity alias

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ENT-05-01 | delete entity alias: main flow [knowledge/api.ts:423-423](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L423-L423) | the postconditions hold | — |
| TS-UC-ENT-05-02 | Exception E1: guard [knowledge/api.ts:423-423](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L423-L423) | ; no data changed | — |

## UC-ENT-15: Update entity

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ENT-15-01 | update entity: main flow [knowledge/api.ts:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L628-L629) | the postconditions hold | — |
| TS-UC-ENT-15-02 | Exception E1: guard [knowledge/api.ts:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L628-L629) | ; no data changed | — |
| TS-UC-ENT-15-03 | Exception E2: guard [knowledge/api.ts:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L628-L629) | Entity not found; no data changed | — |

## UC-ENT-03: Create entity

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ENT-03-01 | create entity: main flow [knowledge/api.ts:407-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L407-L407) | the postconditions hold | — |
| TS-UC-ENT-03-02 | Exception E1: guard [knowledge/api.ts:407-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L407-L407) | ; no data changed | — |
| TS-UC-ENT-03-03 | Exception E2: guard [knowledge/api.ts:407-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L407-L407) | name cannot be blank; no data changed | — |

## UC-ENT-02: Assign entity review evidence

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ENT-02-01 | assign entity review: main flow [knowledge/api.ts:600-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L600-L600) | the postconditions hold | — |
| TS-UC-ENT-02-02 | Exception E1: guard [knowledge/api.ts:600-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L600-L600) | ; no data changed | — |

## UC-ENT-12: Resolve relationship review candidate

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ENT-12-01 | resolve relationship review: main flow [knowledge/api.ts:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L616-L616) | the postconditions hold | — |
| TS-UC-ENT-12-02 | Exception E1: guard [knowledge/api.ts:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L616-L616) | ; no data changed | — |

## UC-ENT-01: Add entity alias

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ENT-01-01 | add entity alias: main flow [knowledge/api.ts:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L415-L415) | the postconditions hold | — |
| TS-UC-ENT-01-02 | Exception E1: guard [knowledge/api.ts:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L415-L415) | ; no data changed | — |

## UC-ENT-10: Preview merge entity

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ENT-10-01 | preview merge entity: main flow [knowledge/api.ts:639-640](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L639-L640) | the postconditions hold | — |
| TS-UC-ENT-10-02 | Exception E1: guard [knowledge/api.ts:639-640](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L639-L640) | ; no data changed | — |

## UC-ENT-11: Preview entity split

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ENT-11-01 | preview split entity: main flow [knowledge/api.ts:662-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L662-L663) | the postconditions hold | — |
| TS-UC-ENT-11-02 | Exception E1: guard [knowledge/api.ts:662-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L662-L663) | ; no data changed | — |

## UC-ENT-09: Merge entity

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ENT-09-01 | merge entity: main flow [knowledge/api.ts:674-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L674-L675) | the postconditions hold | — |
| TS-UC-ENT-09-02 | Exception E1: guard [knowledge/api.ts:674-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L674-L675) | ; no data changed | — |

## UC-ENT-13: Split entity

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ENT-13-01 | split entity: main flow [knowledge/api.ts:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L698-L699) | the postconditions hold | — |
| TS-UC-ENT-13-02 | Exception E1: guard [knowledge/api.ts:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L698-L699) | ; no data changed | — |

## UC-ENT-20: Refresh entities

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ENT-20-01 | Refresh entities: main flow [knowledge/api.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L396-L396) | the postconditions hold | — |

## UC-ENT-21: list entity review

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ENT-21-01 | list entity review: main flow [knowledge/api.ts:583-583](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L583-L583) | the postconditions hold | — |

## UC-ENT-16: Review the canonical entity

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ENT-16-01 | Review the canonical entity: main flow [knowledge/api.ts:400-400](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L400-L400) [knowledge/api.ts:432-432](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L432-L432) | the postconditions hold | — |

## UC-ENT-19: Review the canonical entity

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ENT-19-01 | Review the canonical entity: main flow [knowledge/api.ts:439-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L439-L439) | the postconditions hold | — |

## UC-ENT-18: Load more evidence

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ENT-18-01 | Load more evidence: main flow [observations/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L85-L85) | the postconditions hold | — |

## UC-ENT-17: Load more relationships

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ENT-17-01 | Load more relationships: main flow [knowledge/api.ts:526-526](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L526-L526) | the postconditions hold | — |

