# Test Scenarios: Upload and ingest source documents

> The Coverage column lists the tests whose names match a scenario. A cell with — means no test was linked here; it does not say that none exists.

## UC-ING-02: Retrieve a chat attachment document

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ING-02-01 | GET /api/v1/ingestion/chat-attachments/{document_id}: main flow [ingestion/routes.py:683-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L683-L684) | the postconditions hold | — |
| TS-UC-ING-02-02 | Exception E1: guard [ingestion/routes.py:683-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L683-L684) | A positive actor ID is required; no data changed | — |
| TS-UC-ING-02-03 | Exception E2: guard [ingestion/routes.py:683-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L683-L684) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-ING-02-04 | Exception E3: guard [ingestion/routes.py:683-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L683-L684) | A positive membership revision is required; no data changed | — |
| TS-UC-ING-02-05 | Exception E4: guard [ingestion/routes.py:683-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L683-L684) | Chat attachment not found; no data changed | likely covered by test_attachment_read_hides_documents_outside_the_attachments_source [ingestion/test_chat_attachments.py:357-364](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/ingestion/test_chat_attachments.py#L357-L364) |
| TS-UC-ING-02-06 | Exception E5: guard [ingestion/routes.py:683-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L683-L684) | Workspace owner required; no data changed | likely covered by test_get_attachment_requires_owner_role [ingestion/test_chat_attachments.py:282-286](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/ingestion/test_chat_attachments.py#L282-L286) |

## UC-ING-10: Upload chat attachments for ingestion

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ING-10-01 | POST /api/v1/ingestion/chat-attachments: main flow [ingestion/routes.py:645-650](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L645-L650) | the postconditions hold | — |

## UC-ING-12: Import finance data into the workspace

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ING-12-01 | POST /api/v1/ingestion/finance-import: main flow [ingestion/routes.py:504-509](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L504-L509) | the postconditions hold | — |

## UC-ING-03: Issue a collector credential for a data source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ING-03-01 | POST /api/v1/ingestion/sources/{source_id}/collector-credential: main flow [ingestion/routes.py:77-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L77-L78) | the postconditions hold | — |
| TS-UC-ING-03-02 | Exception E1: guard [ingestion/routes.py:77-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L77-L78) | A positive actor ID is required; no data changed | — |
| TS-UC-ING-03-03 | Exception E2: guard [ingestion/routes.py:77-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L77-L78) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-ING-03-04 | Exception E3: guard [ingestion/routes.py:77-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L77-L78) | A positive membership revision is required; no data changed | — |
| TS-UC-ING-03-05 | Exception E4: guard [ingestion/routes.py:77-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L77-L78) | Workspace owner required; no data changed | — |
| TS-UC-ING-03-06 | Exception E5: guard [ingestion/routes.py:77-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L77-L78) | Managed collector grants rotate during connector activation; no data changed | — |

## UC-ING-11: Upload a file for ingestion

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ING-11-01 | POST /api/v1/ingestion/upload: main flow [ingestion/routes.py:479-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L479-L485) | the postconditions hold | — |

## UC-ING-04: Poll pick session

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ING-04-01 | poll pick session: main flow [pick/api.ts:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L22-L22) | the postconditions hold | — |
| TS-UC-ING-04-02 | Exception E1: guard [pick/api.ts:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L22-L22) | ; no data changed | — |
| TS-UC-ING-04-03 | Exception E2: guard [pick/api.ts:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L22-L22) | ; no data changed | — |
| TS-UC-ING-04-04 | Exception E3: guard [pick/api.ts:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L22-L22) | ; no data changed | — |
| TS-UC-ING-04-05 | Exception E4: guard [pick/api.ts:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L22-L22) | ; no data changed | — |

## UC-ING-05: Retry stage: {stage}

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ING-05-01 | Retry stage: {stage} (Sync history): main flow [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | the postconditions hold | — |
| TS-UC-ING-05-02 | Exception E1: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | ; no data changed | — |
| TS-UC-ING-05-03 | Exception E2: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | A positive actor ID is required; no data changed | — |
| TS-UC-ING-05-04 | Exception E3: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-ING-05-05 | Exception E4: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | A positive membership revision is required; no data changed | — |
| TS-UC-ING-05-06 | Exception E5: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | Workspace owner required; no data changed | — |
| TS-UC-ING-05-07 | Exception E6: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | Ingestion run not found; no data changed | — |

## UC-ING-06: Retry an ingestion run

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ING-06-01 | Retry (Source editor body): main flow [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | the postconditions hold | — |
| TS-UC-ING-06-02 | Exception E1: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | ; no data changed | — |
| TS-UC-ING-06-03 | Exception E2: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | A positive actor ID is required; no data changed | — |
| TS-UC-ING-06-04 | Exception E3: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-ING-06-05 | Exception E4: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | A positive membership revision is required; no data changed | — |
| TS-UC-ING-06-06 | Exception E5: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | Workspace owner required; no data changed | — |
| TS-UC-ING-06-07 | Exception E6: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | Ingestion run not found; no data changed | — |

## UC-ING-07: Retry activation

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ING-07-01 | Retry activation (Editor history): main flow [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | the postconditions hold | — |
| TS-UC-ING-07-02 | Exception E1: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | ; no data changed | — |
| TS-UC-ING-07-03 | Exception E2: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | A positive actor ID is required; no data changed | — |
| TS-UC-ING-07-04 | Exception E3: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-ING-07-05 | Exception E4: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | A positive membership revision is required; no data changed | — |
| TS-UC-ING-07-06 | Exception E5: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | Workspace owner required; no data changed | — |
| TS-UC-ING-07-07 | Exception E6: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | Ingestion run not found; no data changed | — |

## UC-ING-08: Retry activation

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ING-08-01 | Retry activation (Run history): main flow [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | the postconditions hold | — |
| TS-UC-ING-08-02 | Exception E1: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | ; no data changed | — |
| TS-UC-ING-08-03 | Exception E2: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | A positive actor ID is required; no data changed | — |
| TS-UC-ING-08-04 | Exception E3: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-ING-08-05 | Exception E4: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | A positive membership revision is required; no data changed | — |
| TS-UC-ING-08-06 | Exception E5: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | Workspace owner required; no data changed | — |
| TS-UC-ING-08-07 | Exception E6: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | Ingestion run not found; no data changed | — |

## UC-ING-01: Create pick session

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ING-01-01 | create pick session: main flow [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | the postconditions hold | — |
| TS-UC-ING-01-02 | Exception E1: guard [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | ; no data changed | — |
| TS-UC-ING-01-03 | Exception E2: guard [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | ; no data changed | — |
| TS-UC-ING-01-04 | Exception E3: guard [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | ; no data changed | — |
| TS-UC-ING-01-05 | Role OwnerWrite without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-ING-01-06 | Role workspace context with role owner without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-ING-01-07 | Role workspace read without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-ING-01-08 | Role WorkspaceWrite without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-ING-01-09 | Role admin viewer without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-ING-01-10 | Role admin_viewer without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-ING-01-11 | Role administrator viewer without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-ING-01-12 | Role browser.owner_principal without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-ING-01-13 | Role instance operator without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-ING-01-14 | Role instance_admin without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-ING-01-15 | Role instance_operator without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-ING-01-16 | Role member without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-ING-01-17 | Role non-admin viewer without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-ING-01-18 | Role owner or admin_viewer role without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-ING-01-19 | Role owner read admission for rest-sample without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-ING-01-20 | Role owner role without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-ING-01-21 | Role owner, admin_viewer without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-ING-01-22 | Role owner_admin_viewer_role without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-ING-01-23 | Role require account without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-ING-01-24 | Role require account write without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-ING-01-25 | Role run owner without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-ING-01-26 | Role scope.role without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-ING-01-27 | Role task write tools without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-ING-01-28 | Role umwelt_app without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-ING-01-29 | Role umwelt_chat_sql_reader without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |
| TS-UC-ING-01-30 | Role unauthenticated caller without permission [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | action denied, no data changed | — |

## UC-ING-13: Send workspace-scoped mutation request

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ING-13-01 | mutation fn: main flow [settings/provider-review.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L281-L281) [settings/provider-review.tsx:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L279-L280) | the postconditions hold | — |
| TS-UC-ING-13-02 | Exception E1: guard [settings/provider-review.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L281-L281) [settings/provider-review.tsx:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L279-L280) | ; no data changed | — |

## UC-ING-09: Scan pick session

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ING-09-01 | scan pick session: main flow [pick/api.ts:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L27-L27) | the postconditions hold | — |
| TS-UC-ING-09-02 | Exception E1: guard [pick/api.ts:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L27-L27) | ; no data changed | — |
| TS-UC-ING-09-03 | Exception E2: guard [pick/api.ts:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L27-L27) | ; no data changed | — |
| TS-UC-ING-09-04 | Exception E3: guard [pick/api.ts:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L27-L27) | ; no data changed | — |
| TS-UC-ING-09-05 | Exception E4: guard [pick/api.ts:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L27-L27) | ; no data changed | — |

## UC-ING-16: Refresh document list

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ING-16-01 | Refresh document list: main flow [sources/api.ts:1017-1017](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1017-L1017) [sources/api.ts:478-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L478-L478) | the postconditions hold | — |

## UC-ING-15: Retry stage: {stage}

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ING-15-01 | Retry stage: {stage}: main flow [sources/api.ts:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1025-L1025) | the postconditions hold | — |

## UC-ING-14: Pick a prompt from your phone

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ING-14-01 | Pick a prompt from your phone: main flow [pick/api.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L12-L12) | the postconditions hold | — |

