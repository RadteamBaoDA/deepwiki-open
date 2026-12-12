# Test Scenarios: Workspace Knowledge Graph and Document Management

> The Coverage column lists the tests whose names match a scenario. A cell with — means no test was linked here; it does not say that none exists.

## UC-REL-02: Delete a relationship

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-REL-02-01 | DELETE /api/v1/relationships/{relationship_id}: main flow [relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95) | the postconditions hold | — |
| TS-UC-REL-02-02 | Exception E1: guard [relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95) | Relationship not found; no data changed | — |
| TS-UC-REL-02-03 | Exception E2: validation [relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95) | reason cannot be blank; Owner action reason must contain 1 to 300 characters; no data changed | — |
| TS-UC-REL-02-04 | Boundary values of Reason [relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of Reason

| Value | Result |
|---|---|
| 0 | rejected [relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95) |
| 1 | accepted [relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95) |
| 300 | accepted [relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95) |
| 301 | rejected [relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95) |

## UC-REL-03: List workspace documents

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-REL-03-01 | GET /api/v1/documents: main flow [documents/routes.py:215-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L215-L216) | the postconditions hold | — |

## UC-REL-04: GET /api/v1/documents/provider-snapshots

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-REL-04-01 | GET /api/v1/documents/provider-snapshots: main flow [documents/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L165-L166) | the postconditions hold | — |
| TS-UC-REL-04-02 | Exception E1: guard [documents/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L165-L166) | Instance operator identity is required; no data changed | — |
| TS-UC-REL-04-03 | Exception E2: guard [documents/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L165-L166) | A valid workspace owner is required; no data changed | — |
| TS-UC-REL-04-04 | Exception E3: guard [documents/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L165-L166) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-REL-04-05 | Exception E4: guard [documents/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L165-L166) | A positive actor ID is required; no data changed | — |
| TS-UC-REL-04-06 | Exception E5: guard [documents/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L165-L166) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-REL-04-07 | Exception E6: guard [documents/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L165-L166) | A positive membership revision is required; no data changed | — |
| TS-UC-REL-04-08 | Exception E7: guard [documents/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L165-L166) | Workspace owner required; no data changed | — |

## UC-REL-05: POST /api/v1/documents/provider-snapshots

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-REL-05-01 | POST /api/v1/documents/provider-snapshots: main flow [documents/routes.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L143-L144) | the postconditions hold | — |
| TS-UC-REL-05-02 | Exception E1: guard [documents/routes.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L143-L144) | version_ids must be unique; no data changed | — |
| TS-UC-REL-05-03 | Exception E2: guard [documents/routes.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L143-L144) | Instance operator identity is required; no data changed | — |
| TS-UC-REL-05-04 | Exception E3: guard [documents/routes.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L143-L144) | A valid workspace owner is required; no data changed | — |
| TS-UC-REL-05-05 | Exception E4: guard [documents/routes.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L143-L144) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-REL-05-06 | Exception E5: guard [documents/routes.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L143-L144) | A positive actor ID is required; no data changed | — |
| TS-UC-REL-05-07 | Exception E6: guard [documents/routes.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L143-L144) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-REL-05-08 | Exception E7: guard [documents/routes.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L143-L144) | A positive membership revision is required; no data changed | — |
| TS-UC-REL-05-09 | Exception E8: guard [documents/routes.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L143-L144) | Workspace owner required; no data changed | — |

## UC-REL-01: Create a relationship between two entities

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-REL-01-01 | POST /api/v1/relationships: main flow [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67) | the postconditions hold | — |
| TS-UC-REL-01-02 | Exception E1: validation [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67) | score must be finite and between 0 and 1; no data changed | — |
| TS-UC-REL-01-03 | Exception E2: validation [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67) | reason cannot be blank; Owner action reason must contain 1 to 300 characters; no data changed | — |
| TS-UC-REL-01-04 | Exception E3: validation [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67) | Source type does not match the registered provider; no data changed | — |
| TS-UC-REL-01-05 | Boundary values of Reason [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of Reason

| Value | Result |
|---|---|
| 0 | rejected [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67) |
| 1 | accepted [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67) |
| 300 | accepted [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67) |
| 301 | rejected [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67) |

## UC-REL-08: Refresh document list

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-REL-08-01 | Refresh document list: main flow [knowledge/api.ts:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L273-L273) | the postconditions hold | — |

## UC-REL-09: list gadget document projections

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-REL-09-01 | list gadget document projections: main flow [knowledge/api.ts:321-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L321-L321) | the postconditions hold | — |

## UC-REL-07: Load more evidence

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-REL-07-01 | Load more evidence: main flow [observations/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L85-L85) | the postconditions hold | — |

## UC-REL-06: Load more relationships

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-REL-06-01 | Load more relationships: main flow [knowledge/api.ts:526-526](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L526-L526) | the postconditions hold | — |

