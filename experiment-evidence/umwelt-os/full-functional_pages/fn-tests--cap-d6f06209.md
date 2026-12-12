# Test Scenarios: Workspace knowledge document and graph management

> Coverage is estimated from test names.

## UC-DOC-06: List documents

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DOC-06-01 | GET /api/v1/documents: main flow [documents/routes.py:215-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L215-L216) | the postconditions hold | — |

## UC-DOC-07: GET /api/v1/documents/provider-snapshots

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DOC-07-01 | GET /api/v1/documents/provider-snapshots: main flow [documents/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L165-L166) | the postconditions hold | — |
| TS-UC-DOC-07-02 | Exception E1: guard [documents/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L165-L166) | Instance operator identity is required; no data changed | — |
| TS-UC-DOC-07-03 | Exception E2: guard [documents/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L165-L166) | A valid workspace owner is required; no data changed | — |
| TS-UC-DOC-07-04 | Exception E3: guard [documents/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L165-L166) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-DOC-07-05 | Exception E4: guard [documents/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L165-L166) | A positive actor ID is required; no data changed | — |
| TS-UC-DOC-07-06 | Exception E5: guard [documents/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L165-L166) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-DOC-07-07 | Exception E6: guard [documents/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L165-L166) | A positive membership revision is required; no data changed | — |

## UC-DOC-03: Submit a document to a workspace

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DOC-03-01 | POST /api/v1/documents: main flow [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352) | the postconditions hold | — |
| TS-UC-DOC-03-02 | Exception E1: guard [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352) | A positive actor ID is required; no data changed | — |
| TS-UC-DOC-03-03 | Exception E2: guard [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-DOC-03-04 | Exception E3: guard [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352) | A positive membership revision is required; no data changed | — |
| TS-UC-DOC-03-05 | Exception E4: guard [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352) | Instance operator identity is required; no data changed | — |
| TS-UC-DOC-03-06 | Exception E5: guard [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352) | A valid workspace owner is required; no data changed | — |
| TS-UC-DOC-03-07 | Exception E6: guard [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-DOC-03-08 | Exception E7: guard [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352) | A valid workspace ID is required; no data changed | — |
| TS-UC-DOC-03-09 | Exception E8: guard [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352) | A valid workspace owner is required; no data changed | — |
| TS-UC-DOC-03-10 | Exception E9: guard [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352) | A positive actor ID is required; no data changed | — |
| TS-UC-DOC-03-11 | Exception E10: guard [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-DOC-03-12 | Exception E11: guard [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-DOC-03-13 | Exception E12: guard [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352) | Authentication required; no data changed | — |

## UC-DOC-08: POST /api/v1/documents/provider-snapshots

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DOC-08-01 | POST /api/v1/documents/provider-snapshots: main flow [documents/routes.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L143-L144) | the postconditions hold | — |
| TS-UC-DOC-08-02 | Exception E1: guard [documents/routes.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L143-L144) | version_ids must be unique; no data changed | — |
| TS-UC-DOC-08-03 | Exception E2: guard [documents/routes.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L143-L144) | Instance operator identity is required; no data changed | — |
| TS-UC-DOC-08-04 | Exception E3: guard [documents/routes.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L143-L144) | A valid workspace owner is required; no data changed | — |
| TS-UC-DOC-08-05 | Exception E4: guard [documents/routes.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L143-L144) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-DOC-08-06 | Exception E5: guard [documents/routes.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L143-L144) | A positive actor ID is required; no data changed | — |
| TS-UC-DOC-08-07 | Exception E6: guard [documents/routes.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L143-L144) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-DOC-08-08 | Exception E7: guard [documents/routes.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L143-L144) | A positive membership revision is required; no data changed | — |

## UC-DOC-04: Delete document

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DOC-04-01 | delete document: main flow [knowledge/api.ts:378-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L378-L378) | the postconditions hold | — |
| TS-UC-DOC-04-02 | Exception E1: guard [knowledge/api.ts:378-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L378-L378) | ; no data changed | — |
| TS-UC-DOC-04-03 | Exception E2: guard [knowledge/api.ts:378-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L378-L378) | Unknown cleanup owner code; no data changed | — |
| TS-UC-DOC-04-04 | Exception E3: guard [knowledge/api.ts:378-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L378-L378) | A positive actor ID is required; no data changed | — |
| TS-UC-DOC-04-05 | Exception E4: guard [knowledge/api.ts:378-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L378-L378) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-DOC-04-06 | Exception E5: guard [knowledge/api.ts:378-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L378-L378) | A positive membership revision is required; no data changed | — |
| TS-UC-DOC-04-07 | Exception E6: guard [knowledge/api.ts:378-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L378-L378) | Instance operator identity is required; no data changed | — |
| TS-UC-DOC-04-08 | Exception E7: guard [knowledge/api.ts:378-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L378-L378) | A valid workspace owner is required; no data changed | — |
| TS-UC-DOC-04-09 | Exception E8: guard [knowledge/api.ts:378-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L378-L378) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-DOC-04-10 | Exception E9: guard [knowledge/api.ts:378-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L378-L378) | A valid workspace ID is required; no data changed | — |
| TS-UC-DOC-04-11 | Exception E10: guard [knowledge/api.ts:378-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L378-L378) | A valid workspace owner is required; no data changed | — |
| TS-UC-DOC-04-12 | Exception E11: guard [knowledge/api.ts:378-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L378-L378) | A positive actor ID is required; no data changed | — |
| TS-UC-DOC-04-13 | Exception E12: guard [knowledge/api.ts:378-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L378-L378) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-DOC-04-14 | Exception E13: guard [knowledge/api.ts:378-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L378-L378) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-DOC-04-15 | Exception E14: guard [knowledge/api.ts:378-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L378-L378) | Authentication required; no data changed | — |

## UC-DOC-05: Remove tracked topic

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DOC-05-01 | delete topic: main flow [news/api.ts:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L52-L52) | the postconditions hold | — |
| TS-UC-DOC-05-02 | Exception E1: guard [news/api.ts:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L52-L52) | ; no data changed | — |

## UC-DOC-12: Update document

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DOC-12-01 | update document: main flow [knowledge/api.ts:362-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L362-L362) | the postconditions hold | — |
| TS-UC-DOC-12-02 | Exception E1: guard [knowledge/api.ts:362-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L362-L362) | ; no data changed | — |
| TS-UC-DOC-12-03 | Exception E2: guard [knowledge/api.ts:362-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L362-L362) | A positive actor ID is required; no data changed | — |
| TS-UC-DOC-12-04 | Exception E3: guard [knowledge/api.ts:362-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L362-L362) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-DOC-12-05 | Exception E4: guard [knowledge/api.ts:362-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L362-L362) | A positive membership revision is required; no data changed | — |
| TS-UC-DOC-12-06 | Exception E5: guard [knowledge/api.ts:362-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L362-L362) | Instance operator identity is required; no data changed | — |
| TS-UC-DOC-12-07 | Exception E6: guard [knowledge/api.ts:362-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L362-L362) | A valid workspace owner is required; no data changed | — |
| TS-UC-DOC-12-08 | Exception E7: guard [knowledge/api.ts:362-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L362-L362) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-DOC-12-09 | Exception E8: guard [knowledge/api.ts:362-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L362-L362) | A valid workspace ID is required; no data changed | — |
| TS-UC-DOC-12-10 | Exception E9: guard [knowledge/api.ts:362-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L362-L362) | A valid workspace owner is required; no data changed | — |
| TS-UC-DOC-12-11 | Exception E10: guard [knowledge/api.ts:362-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L362-L362) | A positive actor ID is required; no data changed | — |
| TS-UC-DOC-12-12 | Exception E11: guard [knowledge/api.ts:362-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L362-L362) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-DOC-12-13 | Exception E12: guard [knowledge/api.ts:362-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L362-L362) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-DOC-12-14 | Exception E13: guard [knowledge/api.ts:362-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L362-L362) | Authentication required; no data changed | — |

## UC-DOC-13: Edit tracked topic

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DOC-13-01 | Edit (Remove tracked topic?): main flow [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) | the postconditions hold | — |
| TS-UC-DOC-13-02 | Exception E1: guard [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) | ; no data changed | — |
| TS-UC-DOC-13-03 | Exception E2: guard [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) | Keywords cannot be null; use an empty list to clear them; no data changed | — |
| TS-UC-DOC-13-04 | Exception E3: guard [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) | Topic name cannot be null; no data changed | — |
| TS-UC-DOC-13-05 | Exception E4: guard [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) | At least one topic field must be updated; no data changed | — |
| TS-UC-DOC-13-06 | Exception E5: guard [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) | Entity IDs cannot be null; use an empty list to clear them; no data changed | — |

## UC-DOC-14: Save identity

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DOC-14-01 | Save identity (Confirm alias removal): main flow [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) | the postconditions hold | — |
| TS-UC-DOC-14-02 | Exception E1: guard [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) | ; no data changed | — |
| TS-UC-DOC-14-03 | Exception E2: guard [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) | Keywords cannot be null; use an empty list to clear them; no data changed | — |
| TS-UC-DOC-14-04 | Exception E3: guard [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) | Topic name cannot be null; no data changed | — |
| TS-UC-DOC-14-05 | Exception E4: guard [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) | At least one topic field must be updated; no data changed | — |
| TS-UC-DOC-14-06 | Exception E5: guard [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) | Entity IDs cannot be null; use an empty list to clear them; no data changed | — |

## UC-DOC-15: Update onboarding topic

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DOC-15-01 | update topic (Onboarding topics): main flow [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) | the postconditions hold | — |
| TS-UC-DOC-15-02 | Exception E1: guard [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) | ; no data changed | — |
| TS-UC-DOC-15-03 | Exception E2: guard [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) | Keywords cannot be null; use an empty list to clear them; no data changed | — |
| TS-UC-DOC-15-04 | Exception E3: guard [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) | Topic name cannot be null; no data changed | — |
| TS-UC-DOC-15-05 | Exception E4: guard [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) | At least one topic field must be updated; no data changed | — |
| TS-UC-DOC-15-06 | Exception E5: guard [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) | Entity IDs cannot be null; use an empty list to clear them; no data changed | — |

## UC-DOC-16: Upload chat attachment

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DOC-16-01 | upload chat attachment: main flow [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877) | the postconditions hold | — |
| TS-UC-DOC-16-02 | Exception E1: guard [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877) | ; no data changed | — |

## UC-DOC-01: Add topic

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DOC-01-01 | Add topic (Remove tracked topic?): main flow [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34) | the postconditions hold | — |
| TS-UC-DOC-01-02 | Exception E1: guard [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34) | ; no data changed | — |

## UC-DOC-02: Add confirmed alias

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DOC-02-01 | Add confirmed alias (Confirm alias removal): main flow [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34) | the postconditions hold | — |
| TS-UC-DOC-02-02 | Exception E1: guard [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34) | ; no data changed | — |

## UC-DOC-11: Update Document content

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DOC-11-01 | update content Document: main flow [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) | the postconditions hold | — |
| TS-UC-DOC-11-02 | Exception E1: guard [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) | ; no data changed | — |
| TS-UC-DOC-11-03 | Exception E2: guard [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) | A positive actor ID is required; no data changed | — |
| TS-UC-DOC-11-04 | Exception E3: guard [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-DOC-11-05 | Exception E4: guard [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) | A positive membership revision is required; no data changed | — |
| TS-UC-DOC-11-06 | Exception E5: guard [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) | Instance operator identity is required; no data changed | — |
| TS-UC-DOC-11-07 | Exception E6: guard [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) | A valid workspace owner is required; no data changed | — |
| TS-UC-DOC-11-08 | Exception E7: guard [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-DOC-11-09 | Exception E8: guard [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) | A valid workspace ID is required; no data changed | — |
| TS-UC-DOC-11-10 | Exception E9: guard [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) | A valid workspace owner is required; no data changed | — |
| TS-UC-DOC-11-11 | Exception E10: guard [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) | A positive actor ID is required; no data changed | — |
| TS-UC-DOC-11-12 | Exception E11: guard [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-DOC-11-13 | Exception E12: guard [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-DOC-11-14 | Exception E13: guard [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) | Authentication required; no data changed | — |
| TS-UC-DOC-11-15 | Exception E14: guard [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) | Document not found | — |

## UC-DOC-09: Mark media document read

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DOC-09-01 | Mark read (Media collection): main flow [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | the postconditions hold | — |
| TS-UC-DOC-09-02 | Exception E1: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | ; no data changed | — |
| TS-UC-DOC-09-03 | Exception E2: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | At least one interaction state is required; no data changed | — |
| TS-UC-DOC-09-04 | Exception E3: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | A positive actor ID is required; no data changed | — |
| TS-UC-DOC-09-05 | Exception E4: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-DOC-09-06 | Exception E5: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | A positive membership revision is required; no data changed | — |
| TS-UC-DOC-09-07 | Exception E6: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | Instance operator identity is required; no data changed | — |
| TS-UC-DOC-09-08 | Exception E7: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | A valid workspace owner is required; no data changed | — |
| TS-UC-DOC-09-09 | Exception E8: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-DOC-09-10 | Exception E9: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | A valid workspace ID is required; no data changed | — |
| TS-UC-DOC-09-11 | Exception E10: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | A valid workspace owner is required; no data changed | — |
| TS-UC-DOC-09-12 | Exception E11: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | A positive actor ID is required; no data changed | — |
| TS-UC-DOC-09-13 | Exception E12: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-DOC-09-14 | Exception E13: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-DOC-09-15 | Exception E14: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | Authentication required; no data changed | — |
| TS-UC-DOC-09-16 | Exception E15: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | Document version is stale or unavailable; no data changed | — |

## UC-DOC-10: Bookmark a Video panel document

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DOC-10-01 | Bookmark (Video panel): main flow [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | the postconditions hold | — |
| TS-UC-DOC-10-02 | Exception E1: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | ; no data changed | — |
| TS-UC-DOC-10-03 | Exception E2: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | At least one interaction state is required; no data changed | — |
| TS-UC-DOC-10-04 | Exception E3: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | A positive actor ID is required; no data changed | — |
| TS-UC-DOC-10-05 | Exception E4: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-DOC-10-06 | Exception E5: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | A positive membership revision is required; no data changed | — |
| TS-UC-DOC-10-07 | Exception E6: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | Instance operator identity is required; no data changed | — |
| TS-UC-DOC-10-08 | Exception E7: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | A valid workspace owner is required; no data changed | — |
| TS-UC-DOC-10-09 | Exception E8: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-DOC-10-10 | Exception E9: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | A valid workspace ID is required; no data changed | — |
| TS-UC-DOC-10-11 | Exception E10: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | A valid workspace owner is required; no data changed | — |
| TS-UC-DOC-10-12 | Exception E11: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | A positive actor ID is required; no data changed | — |
| TS-UC-DOC-10-13 | Exception E12: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-DOC-10-14 | Exception E13: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-DOC-10-15 | Exception E14: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | Authentication required; no data changed | — |
| TS-UC-DOC-10-16 | Exception E15: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | Document version is stale or unavailable; no data changed | — |

## UC-DOC-17: Refresh document list

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DOC-17-01 | Refresh document list: main flow [knowledge/api.ts:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L273-L273) | the postconditions hold | — |

## UC-DOC-20: get chat attachment

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DOC-20-01 | get chat attachment: main flow [chat/api.ts:887-887](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L887-L887) | the postconditions hold | — |

## UC-DOC-18: list gadget document projections

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DOC-18-01 | list gadget document projections: main flow [knowledge/api.ts:321-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L321-L321) | the postconditions hold | — |

## UC-DOC-19: get topic

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-DOC-19-01 | get topic: main flow [news/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L29-L29) | the postconditions hold | — |

