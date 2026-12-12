# Test Scenarios: Data ingestion and agent approvals

> Coverage is estimated from test names.

## UC-ING-04: Read an approval

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ING-04-01 | GET /api/v1/approvals/{approval_id}: main flow [agents/routes.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L292-L293) | the postconditions hold | — |
| TS-UC-ING-04-02 | Exception E1: guard [agents/routes.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L292-L293) | invariant violated: unexpected type for flag; no data changed | — |

## UC-ING-02: Retrieve a chat attachment for an external client

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ING-02-01 | GET /api/v1/ingestion/chat-attachments/{document_id}: main flow [ingestion/routes.py:683-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L683-L684) | the postconditions hold | — |
| TS-UC-ING-02-02 | Exception E1: guard [ingestion/routes.py:683-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L683-L684) | A positive actor ID is required; no data changed | — |
| TS-UC-ING-02-03 | Exception E2: guard [ingestion/routes.py:683-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L683-L684) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-ING-02-04 | Exception E3: guard [ingestion/routes.py:683-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L683-L684) | A positive membership revision is required; no data changed | — |
| TS-UC-ING-02-05 | Exception E4: guard [ingestion/routes.py:683-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L683-L684) | Chat attachment not found; no data changed | likely covered by test_attachment_read_hides_documents_outside_the_attachments_source [ingestion/test_chat_attachments.py:357-364](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/ingestion/test_chat_attachments.py#L357-L364) |
| TS-UC-ING-02-06 | Exception E5: guard [ingestion/routes.py:683-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L683-L684) | Workspace owner required; no data changed | likely covered by test_get_attachment_requires_owner_role [ingestion/test_chat_attachments.py:282-286](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/ingestion/test_chat_attachments.py#L282-L286) |

## UC-ING-05: Receive external data batch

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ING-05-01 | POST /api/v1/ingestion/batches: main flow [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | the postconditions hold | — |
| TS-UC-ING-05-02 | Exception E1: guard [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | Cursor exceeds 4096 UTF-8 bytes; no data changed | — |
| TS-UC-ING-05-03 | Exception E2: guard [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | Batch payload exceeds 10 MiB; no data changed | — |
| TS-UC-ING-05-04 | Exception E3: guard [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | provider record metadata is reserved for trusted normalization; no data changed | — |
| TS-UC-ING-05-05 | Exception E4: validation [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | alpha_vantage_result_exceeds_point_limit; no data changed | — |
| TS-UC-ING-05-06 | Boundary values of sourcegeneration [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-ING-05-07 | Boundary values of connectorrevision [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-ING-05-08 | Boundary values of batchkey [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-ING-05-09 | Boundary values of cursorafter [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-ING-05-10 | Boundary values of records [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of sourcegeneration

| Value | Result |
|---|---|
| 0 | rejected [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) |
| 1 | accepted [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) |

### Boundary values of connectorrevision

| Value | Result |
|---|---|
| 0 | rejected [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) |
| 1 | accepted [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) |

### Boundary values of batchkey

| Value | Result |
|---|---|
| 0 | rejected [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) |
| 1 | accepted [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) |
| 255 | accepted [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) |
| 256 | rejected [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) |

### Boundary values of cursorafter

| Value | Result |
|---|---|
| 4096 | accepted [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) |
| 4097 | rejected [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) |

### Boundary values of records

| Value | Result |
|---|---|
| 0 | rejected [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) |
| 1 | accepted [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) |
| 500 | accepted [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) |
| 501 | rejected [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) |

## UC-ING-10: Submit a chat attachment for ingestion

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ING-10-01 | POST /api/v1/ingestion/chat-attachments: main flow [ingestion/routes.py:645-650](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L645-L650) | the postconditions hold | — |

## UC-ING-12: Import finance data from an external client

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ING-12-01 | POST /api/v1/ingestion/finance-import: main flow [ingestion/routes.py:504-509](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L504-L509) | the postconditions hold | — |

## UC-ING-03: Issue collector credential for data source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ING-03-01 | POST /api/v1/ingestion/sources/{source_id}/collector-credential: main flow [ingestion/routes.py:77-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L77-L78) | the postconditions hold | — |
| TS-UC-ING-03-02 | Exception E1: guard [ingestion/routes.py:77-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L77-L78) | A positive actor ID is required; no data changed | — |
| TS-UC-ING-03-03 | Exception E2: guard [ingestion/routes.py:77-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L77-L78) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-ING-03-04 | Exception E3: guard [ingestion/routes.py:77-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L77-L78) | A positive membership revision is required; no data changed | — |
| TS-UC-ING-03-05 | Exception E4: guard [ingestion/routes.py:77-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L77-L78) | Workspace owner required; no data changed | — |
| TS-UC-ING-03-06 | Exception E5: guard [ingestion/routes.py:77-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L77-L78) | Managed collector grants rotate during connector activation; no data changed | — |

## UC-ING-11: Upload a document for ingestion

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ING-11-01 | POST /api/v1/ingestion/upload: main flow [ingestion/routes.py:479-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L479-L485) | the postconditions hold | — |

## UC-ING-01: Decide approval

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ING-01-01 | decide approval: main flow [agents/api.ts:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L125-L125) | the postconditions hold | — |
| TS-UC-ING-01-02 | Exception E1: guard [agents/api.ts:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L125-L125) | ; no data changed | — |

## UC-ING-06: Retry stage: {stage}

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ING-06-01 | Retry stage: {stage} (Sync history): main flow [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | the postconditions hold | — |
| TS-UC-ING-06-02 | Exception E1: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | ; no data changed | — |
| TS-UC-ING-06-03 | Exception E2: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | A positive actor ID is required; no data changed | — |
| TS-UC-ING-06-04 | Exception E3: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-ING-06-05 | Exception E4: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | A positive membership revision is required; no data changed | — |
| TS-UC-ING-06-06 | Exception E5: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | Workspace owner required; no data changed | — |
| TS-UC-ING-06-07 | Exception E6: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | Ingestion run not found; no data changed | — |

## UC-ING-07: Retry a source ingestion run from the source editor

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ING-07-01 | Retry (Source editor body): main flow [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | the postconditions hold | — |
| TS-UC-ING-07-02 | Exception E1: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | ; no data changed | — |
| TS-UC-ING-07-03 | Exception E2: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | A positive actor ID is required; no data changed | — |
| TS-UC-ING-07-04 | Exception E3: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-ING-07-05 | Exception E4: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | A positive membership revision is required; no data changed | — |
| TS-UC-ING-07-06 | Exception E5: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | Workspace owner required; no data changed | — |
| TS-UC-ING-07-07 | Exception E6: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | Ingestion run not found; no data changed | — |

## UC-ING-08: Retry activation

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ING-08-01 | Retry activation (Editor history): main flow [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | the postconditions hold | — |
| TS-UC-ING-08-02 | Exception E1: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | ; no data changed | — |
| TS-UC-ING-08-03 | Exception E2: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | A positive actor ID is required; no data changed | — |
| TS-UC-ING-08-04 | Exception E3: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-ING-08-05 | Exception E4: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | A positive membership revision is required; no data changed | — |
| TS-UC-ING-08-06 | Exception E5: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | Workspace owner required; no data changed | — |
| TS-UC-ING-08-07 | Exception E6: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | Ingestion run not found; no data changed | — |

## UC-ING-09: Retry activation

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ING-09-01 | Retry activation (Run history): main flow [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | the postconditions hold | — |
| TS-UC-ING-09-02 | Exception E1: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | ; no data changed | — |
| TS-UC-ING-09-03 | Exception E2: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | A positive actor ID is required; no data changed | — |
| TS-UC-ING-09-04 | Exception E3: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-ING-09-05 | Exception E4: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | A positive membership revision is required; no data changed | — |
| TS-UC-ING-09-06 | Exception E5: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | Workspace owner required; no data changed | — |
| TS-UC-ING-09-07 | Exception E6: guard [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) | Ingestion run not found; no data changed | — |

## UC-ING-14: Refresh document list

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ING-14-01 | Refresh document list: main flow [sources/api.ts:1017-1017](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1017-L1017) [sources/api.ts:478-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L478-L478) | the postconditions hold | — |

## UC-ING-13: Retry stage: {stage}

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ING-13-01 | Retry stage: {stage}: main flow [sources/api.ts:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1025-L1025) | the postconditions hold | — |

