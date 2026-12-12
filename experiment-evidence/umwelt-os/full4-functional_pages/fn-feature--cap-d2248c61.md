# Upload and ingest source documents

## What It Is For

Upload and ingest source documents lets people bring their own files into a Umwelt-OS workspace, where the platform can use them alongside other data. [ingestion/routes.py:479-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L479-L485) External clients can upload them for ingestion, and a signed-in workspace user can retrieve one only after passing identity, membership, and ownership checks. [ingestion/routes.py:645-650](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L645-L650) [ingestion/routes.py:683-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L683-L684)

```mermaid
flowchart LR
  u1["Retrieve a chat attachment document"]
  a1("User with default workspace read access")
  u2["Upload chat attachments for ingestion"]
  a2("External client")
  u3["Import finance data into the workspace"]
  u4["Issue a collector credential for a data…"]
  a3("Visitor")
  u5["Upload a file for ingestion"]
  u6["Poll pick session"]
  a4("Signed-in user")
  u7["Retry stage stage"]
  u8["Retry an ingestion run"]
  u9["Retry activation"]
  u10["Retry activation"]
  u11["Create pick session"]
  a5("owner")
  u12["Send workspace-scoped mutation request"]
  a6("User not determined")
  a1 --> u1
  a2 --> u2
  a2 --> u3
  a3 --> u4
  a2 --> u5
  a4 --> u6
  a3 --> u7
  a3 --> u8
  a3 --> u9
  a3 --> u10
  a5 --> u11
  a6 --> u12
```

[ingestion/routes.py:683-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L683-L684) [ingestion/routes.py:645-650](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L645-L650)

> 4 more use cases are listed in the table below.

## Who Uses It

- External client
- Signed-in user
- User with owner access

## Use Cases

| Id | Use case | Goal | Trigger | Page |
|---|---|---|---|---|
| UC-ING-02 | Retrieve a chat attachment document |  | GET /api/v1/ingestion/chat-attachments/{document_id} | below [ingestion/routes.py:683-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L683-L684) |
| UC-ING-10 | Upload chat attachments for ingestion | External client calls POST /api/v1/ingestion/chat-attachments. | POST /api/v1/ingestion/chat-attachments | below [ingestion/routes.py:645-650](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L645-L650) |
| UC-ING-12 | Import finance data into the workspace | External client calls POST /api/v1/ingestion/finance-import. | POST /api/v1/ingestion/finance-import | below [ingestion/routes.py:504-509](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L504-L509) |
| UC-ING-03 | Issue a collector credential for a data source |  | POST /api/v1/ingestion/sources/{source_id}/collector-credential | below [ingestion/routes.py:77-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L77-L78) |
| UC-ING-11 | Upload a file for ingestion | External client calls POST /api/v1/ingestion/upload. | POST /api/v1/ingestion/upload | below [ingestion/routes.py:479-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L479-L485) |
| UC-ING-04 | Poll pick session | PickSession changes from picked to consumed. | Signed-in user starts "Poll pick session" on Pick qr dialog | below [pick/api.ts:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L22-L22) |
| UC-ING-05 | Retry stage: {stage} | The system checks that the request does not break this rule: Ingestion run not found. | Visitor chooses "Retry stage: {stage}" on Sync history | below [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) |
| UC-ING-06 | Retry an ingestion run | The system checks that the request does not break this rule: Ingestion run not found. | Visitor chooses "Retry" on Source editor body | below [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) |
| UC-ING-07 | Retry activation | The system checks that the request does not break this rule: Ingestion run not found. | Visitor chooses "Retry activation" on Editor history | below [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) |
| UC-ING-08 | Retry activation | The system checks that the request does not break this rule: Ingestion run not found. | Visitor chooses "Retry activation" on Run history | below [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) |
| UC-ING-01 | Create pick session | The system verifies response. | owner starts "Create pick session" on Pick qr dialog | below [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) |
| UC-ING-13 | Send workspace-scoped mutation request | Submit a workspace-scoped change and return its result only while the workspace remains current. | User (not determined) starts "Send workspace-scoped mutation request" on the screen | below [settings/provider-review.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L281-L281) [settings/provider-review.tsx:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L279-L280) |
| UC-ING-09 | Scan pick session | PickSession changes from waiting to scanned. | Visitor starts "Scan pick session" on Pick phone | below [pick/api.ts:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L27-L27) |
| UC-ING-16 | Refresh document list |  | User with workspace observer read access chooses "Refresh document list" on Upload | below [sources/api.ts:1017-1017](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1017-L1017) [sources/api.ts:478-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L478-L478) |
| UC-ING-15 | Retry stage: {stage} |  | User (not determined) chooses "Retry stage: {stage}" on Sync history | below [sources/api.ts:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1025-L1025) |
| UC-ING-14 | Pick a prompt from your phone |  | owner chooses "Pick a prompt from your phone" on Pick qr button | below [pick/api.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L12-L12) |

### UC-ING-02: Retrieve a chat attachment document

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-ING-02 | Give a signed-in workspace user access to a chat attachment document in their workspace, provided the request passes identity, membership, and ownership checks. | User with default workspace read access | GET /api/v1/ingestion/chat-attachments/{document_id} | inferred [ingestion/routes.py:683-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L683-L684) |

```mermaid
sequenceDiagram
  participant a1 as User with default workspace read access
  participant s1 as System
  a1->>s1: Retrieve a chat attachment document
  s1->>s1: checks user id
  s1->>s1: checks workspace id, role
  s1->>s1: checks membership revision
  s1-->>a1: result
  break rejected
  s1-->>a1: A positive actor ID is required
  end
  break rejected
  s1-->>a1: A valid workspace and membership role a…
  end
  break rejected
  s1-->>a1: A positive membership revision is requi…
  end
  break rejected
  s1-->>a1: Chat attachment not found
  end
  Note over s1: 1 more exceptions: see table
```

[ingestion/routes.py:683-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L683-L684)

#### Preconditions

- Requires default workspace read. [ingestion/routes.py:688-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L688-L688)

#### Main Flow

1. A signed-in user with default workspace read access requests a chat attachment by its document identifier. [ingestion/routes.py:683-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L683-L684)
2. The system checks that the request does not break this rule: A positive actor ID is required. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
3. The system checks that the request does not break this rule: A valid workspace and membership role are required. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
4. The system checks that the request does not break this rule: A positive membership revision is required. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E2 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E3 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E4 | Rejected with "Chat attachment not found" when there is no document, or the document's source is not a chat attachments source within the given scope and workspace mode [ingestion/routes.py:604-610](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L604-L610) | Chat attachment not found |  | [BR-ING-01](fn-rules--cap-d2248c61) |
| E5 | Rejected with "Workspace owner required" when _owner.role is not "owner" [ingestion/routes.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L72-L73) | Workspace owner required |  | [BR-GEN-916](fn-rules--cap-gen) |


#### Business Rules

[BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-3457](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-916](fn-rules--cap-gen), [BR-GEN-951](fn-rules--cap-gen), [BR-ING-01](fn-rules--cap-d2248c61) [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243)

#### Test Scenarios

- [Test Scenarios: Upload and ingest source documents](fn-tests--cap-d2248c61) [ingestion/routes.py:683-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L683-L684)



### UC-ING-10: Upload chat attachments for ingestion

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-ING-10 | External client calls POST /api/v1/ingestion/chat-attachments. | External client | POST /api/v1/ingestion/chat-attachments | confirmed [ingestion/routes.py:645-650](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L645-L650) |

#### Main Flow

1. An external client submits a chat attachment to the ingestion service. [ingestion/routes.py:645-650](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L645-L650)

#### Test Scenarios

- [Test Scenarios: Upload and ingest source documents](fn-tests--cap-d2248c61) [ingestion/routes.py:645-650](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L645-L650)


> Coverage: the analysed code path for this use case is incomplete.


### UC-ING-12: Import finance data into the workspace

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-ING-12 | External client calls POST /api/v1/ingestion/finance-import. | External client | POST /api/v1/ingestion/finance-import | confirmed [ingestion/routes.py:504-509](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L504-L509) |

#### Main Flow

1. The external client submits a finance data import request to the ingestion service. [ingestion/routes.py:504-509](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L504-L509)

#### Test Scenarios

- [Test Scenarios: Upload and ingest source documents](fn-tests--cap-d2248c61) [ingestion/routes.py:504-509](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L504-L509)


> Coverage: the analysed code path for this use case is incomplete.


### UC-ING-03: Issue a collector credential for a data source

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-ING-03 | The system checks that the request does not break this rule: Managed collector grants rotate during connector activation. | Visitor | POST /api/v1/ingestion/sources/{source_id}/collector-credential | inferred [ingestion/routes.py:77-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L77-L78) |

```mermaid
sequenceDiagram
  participant a1 as Visitor
  participant s1 as System
  a1->>s1: Issue a collector credential for a data…
  s1->>s1: validates the request
  s1->>s1: checks user id
  s1->>s1: checks workspace id, role
  s1-->>a1: result
  break rejected
  s1-->>a1: A positive actor ID is required
  end
  break rejected
  s1-->>a1: A valid workspace and membership role a…
  end
  break rejected
  s1-->>a1: A positive membership revision is requi…
  end
  break rejected
  s1-->>a1: Workspace owner required
  end
  Note over s1: 1 more exceptions: see table
```

[ingestion/routes.py:77-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L77-L78)

#### Main Flow

1. A visitor requests a new collector credential for a data source. [ingestion/routes.py:77-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L77-L78)
2. The system checks that the data source identifier matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the request does not break this rule: A positive actor ID is required. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
4. The system checks that the request does not break this rule: A valid workspace and membership role are required. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
5. The system checks that the request does not break this rule: Managed collector grants rotate during connector activation. [ingestion/routes.py:95-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L95-L103)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E2 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E3 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E4 | Rejected with "Workspace owner required" when _owner.role is not "owner" [ingestion/routes.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L72-L73) | Workspace owner required |  | [BR-GEN-916](fn-rules--cap-gen) |
| E5 | Rejected with "Managed collector grants rotate during connector activation" when the connector does not allow external collector credential issuance for the source in the given scope [ingestion/routes.py:95-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L95-L103) | Managed collector grants rotate during connector activation |  | [BR-ING-02](fn-rules--cap-d2248c61) |


#### Business Rules

[BR-GEN-254](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-3457](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-GEN-916](fn-rules--cap-gen), [BR-GEN-951](fn-rules--cap-gen), [BR-ING-02](fn-rules--cap-d2248c61), [BR-OWN-11](fn-rules--cap-9056fbe1) [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)

#### Test Scenarios

- [Test Scenarios: Upload and ingest source documents](fn-tests--cap-d2248c61) [ingestion/routes.py:77-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L77-L78)



### UC-ING-11: Upload a file for ingestion

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-ING-11 | External client calls POST /api/v1/ingestion/upload. | External client | POST /api/v1/ingestion/upload | confirmed [ingestion/routes.py:479-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L479-L485) |

#### Main Flow

1. The external client submits a file upload to the ingestion service. [ingestion/routes.py:479-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L479-L485)

#### Test Scenarios

- [Test Scenarios: Upload and ingest source documents](fn-tests--cap-d2248c61) [ingestion/routes.py:479-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L479-L485)


> Coverage: the analysed code path for this use case is incomplete.


### UC-ING-04: Poll pick session

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-ING-04 | PickSession changes from picked to consumed. | Signed-in user | Signed-in user starts "Poll pick session" on Pick qr dialog | inferred [pick/api.ts:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L22-L22) |

```mermaid
sequenceDiagram
  participant a1 as Signed-in user
  participant u1 as UI Pick qr dialog
  participant s1 as System
  participant d1 as Data PickSession
  a1->>u1: Poll pick session
  u1->>s1: Poll pick session
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  Note over d1: status: picked -> consumed
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break pick unavailable
  s1-->>u1: pick unavailable
  end
  Note over s1: 2 more exceptions: see table
```

[pick/api.ts:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L22-L22)

#### Preconditions

- PickSession state is one of: picked. [pick/api.ts:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L22-L22)
- Requires account. [pick/routes.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/routes.py#L68-L68)

#### Main Flow

1. The signed-in user starts polling the pick session from the Pick QR dialog. [pick/api.ts:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L22-L22)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response reports a failure and, if so, returns that failure to the user. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system moves the pick session from picked to consumed. [pick/public.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L115-L115)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected when the session ID is not an exact 128-bit URL-safe token [pick/public.py:54-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L54-L55) | pick unavailable |  | [BR-GEN-2883](fn-rules--cap-gen) |
| E3 | The condition of this rule could not be worded in business terms. [pick/public.py:111-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L111-L112) | pick unavailable |  | [BR-ING-03](fn-rules--cap-d2248c61) |
| E4 | Rejected when the pick session is missing, not in the expected state, or past its expiry time [pick/public.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L63-L64) | pick unavailable |  | [BR-GEN-2411](fn-rules--cap-gen) |


#### Postconditions

- The system moves the pick session from picked to consumed. [pick/public.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L115-L115)

#### Business Rules

[BR-GEN-2411](fn-rules--cap-gen), [BR-GEN-2883](fn-rules--cap-gen), [BR-ING-03](fn-rules--cap-d2248c61), [BR-ING-06](fn-rules--cap-d2248c61), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [pick/public.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L63-L64) [pick/public.py:54-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L54-L55)

#### Test Scenarios

- [Test Scenarios: Upload and ingest source documents](fn-tests--cap-d2248c61) [pick/api.ts:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L22-L22)



### UC-ING-05: Retry stage: {stage}

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-ING-05 | The system checks that the request does not break this rule: Ingestion run not found. | Visitor | Visitor chooses "Retry stage: {stage}" on Sync history | inferred [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) |

```mermaid
sequenceDiagram
  participant a1 as Visitor
  participant u1 as UI Sync history
  participant s1 as System
  a1->>u1: Retry stage stage
  u1->>s1: Retry stage stage
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks run
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: A positive actor ID is required
  end
  break rejected
  s1-->>u1: A valid workspace and membership role a…
  end
  break rejected
  s1-->>u1: A positive membership revision is requi…
  end
  Note over s1: 2 more exceptions: see table
```

[sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)

#### Main Flow

1. Visitor opens Sync history and chooses "Retry stage: {stage}". [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system looks up the ingestion run and rejects the request if the run is not found. [ingestion/routes.py:250-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L250-L251)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E4 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E5 | Rejected with "Workspace owner required" when _owner.role is not "owner" [ingestion/routes.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L72-L73) | Workspace owner required |  | [BR-GEN-916](fn-rules--cap-gen) |
| E6 | Rejected with "Ingestion run not found" when the ingestion run is not found [ingestion/routes.py:250-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L250-L251) | Ingestion run not found |  | [BR-ING-05](fn-rules--cap-d2248c61) |


#### Business Rules

[BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-3457](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-916](fn-rules--cap-gen), [BR-GEN-951](fn-rules--cap-gen), [BR-ING-05](fn-rules--cap-d2248c61), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243)

#### Test Scenarios

- [Test Scenarios: Upload and ingest source documents](fn-tests--cap-d2248c61) [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)



### UC-ING-06: Retry an ingestion run

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-ING-06 | The system checks that the request does not break this rule: Ingestion run not found. | Visitor | Visitor chooses "Retry" on Source editor body | inferred [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) |

```mermaid
sequenceDiagram
  participant a1 as Visitor
  participant u1 as UI Source editor body
  participant s1 as System
  a1->>u1: Retry
  u1->>s1: Retry an ingestion run
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks run
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: A positive actor ID is required
  end
  break rejected
  s1-->>u1: A valid workspace and membership role a…
  end
  break rejected
  s1-->>u1: A positive membership revision is requi…
  end
  Note over s1: 2 more exceptions: see table
```

[sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)

#### Main Flow

1. The visitor chooses Retry in the source editor body. [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the ingestion run exists and rejects the request if the run is not found. [ingestion/routes.py:250-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L250-L251)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E4 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E5 | Rejected with "Workspace owner required" when _owner.role is not "owner" [ingestion/routes.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L72-L73) | Workspace owner required |  | [BR-GEN-916](fn-rules--cap-gen) |
| E6 | Rejected with "Ingestion run not found" when the ingestion run is not found [ingestion/routes.py:250-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L250-L251) | Ingestion run not found |  | [BR-ING-05](fn-rules--cap-d2248c61) |


#### Business Rules

[BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-3457](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-916](fn-rules--cap-gen), [BR-GEN-951](fn-rules--cap-gen), [BR-ING-05](fn-rules--cap-d2248c61), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243)

#### Test Scenarios

- [Test Scenarios: Upload and ingest source documents](fn-tests--cap-d2248c61) [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)



### UC-ING-07: Retry activation

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-ING-07 | The system checks that the request does not break this rule: Ingestion run not found. | Visitor | Visitor chooses "Retry activation" on Editor history | inferred [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) |

```mermaid
sequenceDiagram
  participant a1 as Visitor
  participant u1 as UI Editor history
  participant s1 as System
  a1->>u1: Retry activation
  u1->>s1: Retry activation
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks run
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: A positive actor ID is required
  end
  break rejected
  s1-->>u1: A valid workspace and membership role a…
  end
  break rejected
  s1-->>u1: A positive membership revision is requi…
  end
  Note over s1: 2 more exceptions: see table
```

[sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)

#### Main Flow

1. Visitor opens Editor history and chooses "Retry activation". [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the ingestion run exists and rejects the request if it does not. [ingestion/routes.py:250-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L250-L251)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E4 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E5 | Rejected with "Workspace owner required" when _owner.role is not "owner" [ingestion/routes.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L72-L73) | Workspace owner required |  | [BR-GEN-916](fn-rules--cap-gen) |
| E6 | Rejected with "Ingestion run not found" when the ingestion run is not found [ingestion/routes.py:250-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L250-L251) | Ingestion run not found |  | [BR-ING-05](fn-rules--cap-d2248c61) |


#### Business Rules

[BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-3457](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-916](fn-rules--cap-gen), [BR-GEN-951](fn-rules--cap-gen), [BR-ING-05](fn-rules--cap-d2248c61), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243)

#### Test Scenarios

- [Test Scenarios: Upload and ingest source documents](fn-tests--cap-d2248c61) [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)



### UC-ING-08: Retry activation

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-ING-08 | The system checks that the request does not break this rule: Ingestion run not found. | Visitor | Visitor chooses "Retry activation" on Run history | inferred [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) |

```mermaid
sequenceDiagram
  participant a1 as Visitor
  participant u1 as UI Run history
  participant s1 as System
  a1->>u1: Retry activation
  u1->>s1: Retry activation
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks run
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: A positive actor ID is required
  end
  break rejected
  s1-->>u1: A valid workspace and membership role a…
  end
  break rejected
  s1-->>u1: A positive membership revision is requi…
  end
  Note over s1: 2 more exceptions: see table
```

[sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)

#### Main Flow

1. Visitor opens Run history and chooses "Retry activation". [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system rejects the request if the ingestion run cannot be found. [ingestion/routes.py:250-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L250-L251)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E4 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E5 | Rejected with "Workspace owner required" when _owner.role is not "owner" [ingestion/routes.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L72-L73) | Workspace owner required |  | [BR-GEN-916](fn-rules--cap-gen) |
| E6 | Rejected with "Ingestion run not found" when the ingestion run is not found [ingestion/routes.py:250-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L250-L251) | Ingestion run not found |  | [BR-ING-05](fn-rules--cap-d2248c61) |


#### Business Rules

[BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-3457](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-916](fn-rules--cap-gen), [BR-GEN-951](fn-rules--cap-gen), [BR-ING-05](fn-rules--cap-d2248c61), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243)

#### Test Scenarios

- [Test Scenarios: Upload and ingest source documents](fn-tests--cap-d2248c61) [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)



### UC-ING-01: Create pick session

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-ING-01 | The system verifies response. | owner | owner starts "Create pick session" on Pick qr dialog | inferred [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) |

```mermaid
sequenceDiagram
  participant a1 as owner
  participant u1 as UI Pick qr dialog
  participant s1 as System
  a1->>u1: Create pick session
  u1->>s1: Create pick session
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break pick unavailable
  s1-->>u1: pick unavailable
  end
  break not allowed
  s1-->>u1: denied
  end
  Note over s1: 1 more exceptions: see table
```

[pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17)

#### Preconditions

- Only owner can run this use case. [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17)
- Requires account write. [pick/routes.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/routes.py#L54-L54)

#### Main Flow

1. owner starts "create pick session" on Pick qr dialog. [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response was unsuccessful and rejects the request if it was. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected when the remaining time is zero or less [pick/public.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L71-L72) | pick unavailable |  | [BR-GEN-3261](fn-rules--cap-gen) |
| E3 | Rejected when the session ID is not an exact 128-bit URL-safe token [pick/public.py:54-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L54-L55) | pick unavailable |  | [BR-GEN-2883](fn-rules--cap-gen) |
| E4 | If the user does not have the required role, the action is denied. [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) | denied |  | — |


#### Business Rules

[BR-GEN-2883](fn-rules--cap-gen), [BR-GEN-3261](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [pick/public.py:54-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L54-L55) [connectors/native_fetch.py:183-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L183-L184)

#### Test Scenarios

- [Test Scenarios: Upload and ingest source documents](fn-tests--cap-d2248c61) [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17)



### UC-ING-13: Send workspace-scoped mutation request

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-ING-13 | Submit a workspace-scoped change and return its result only while the workspace remains current. | User (not determined) | User (not determined) starts "Send workspace-scoped mutation request" on the screen | inferred [settings/provider-review.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L281-L281) [settings/provider-review.tsx:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L279-L280) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant s1 as System
  participant x1 as PUT /api/v1/operator/connectors/ worksp…
  a1->>s1: Send workspace-scoped mutation request
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1->>x1: PUT /api/v1/operator/connectors/ worksp…
  s1-->>a1: result
  break stale workspace error
  s1-->>a1: stale workspace error
  end
```

[settings/provider-review.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L281-L281) [settings/provider-review.tsx:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L279-L280)

#### Main Flow

1. A User (not determined) starts the mutation request. [settings/provider-review.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L281-L281) [settings/provider-review.tsx:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L279-L280)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response is not successful and, if so, dispatches failure events and rejects the request with the error from the response body. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system submits a terms review update for the connector source and for the live map provider through the operator interface. [settings/provider-review.tsx:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L279-L280) [settings/provider-review.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L281-L281)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Postconditions

- The system submits a terms review update for the connector source and for the live map provider through the operator interface. [settings/provider-review.tsx:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L279-L280) [settings/provider-review.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L281-L281)

#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: Upload and ingest source documents](fn-tests--cap-d2248c61) [settings/provider-review.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L281-L281) [settings/provider-review.tsx:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L279-L280)



### UC-ING-09: Scan pick session

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-ING-09 | PickSession changes from waiting to scanned. | Visitor | Visitor starts "Scan pick session" on Pick phone | inferred [pick/api.ts:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L27-L27) |

```mermaid
sequenceDiagram
  participant a1 as Visitor
  participant u1 as UI Pick phone
  participant s1 as System
  participant d1 as Data PickSession
  a1->>u1: Scan pick session
  u1->>s1: Scan pick session
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  Note over d1: status: waiting -> scanned
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break pick unavailable
  s1-->>u1: pick unavailable
  end
  Note over s1: 2 more exceptions: see table
```

[pick/api.ts:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L27-L27)

#### Preconditions

- PickSession state is one of: waiting. [pick/api.ts:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L27-L27)

#### Main Flow

1. The visitor starts the scan pick session action on the Pick phone screen. [pick/api.ts:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L27-L27)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response reports success and, if it does not, reports the failure to the visitor. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. PickSession changes from waiting to scanned. [pick/public.py:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L91-L91)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected when the session ID is not an exact 128-bit URL-safe token [pick/public.py:54-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L54-L55) | pick unavailable |  | [BR-GEN-2883](fn-rules--cap-gen) |
| E3 | Rejected when the pick session is missing, not in the expected state, or past its expiry time [pick/public.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L63-L64) | pick unavailable |  | [BR-GEN-2411](fn-rules--cap-gen) |
| E4 | Rejected when the remaining time is zero or less [pick/public.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L71-L72) | pick unavailable |  | [BR-GEN-3261](fn-rules--cap-gen) |


#### Postconditions

- PickSession changes from waiting to scanned. [pick/public.py:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L91-L91)

#### Business Rules

[BR-GEN-2411](fn-rules--cap-gen), [BR-GEN-2883](fn-rules--cap-gen), [BR-GEN-3261](fn-rules--cap-gen), [BR-ING-07](fn-rules--cap-d2248c61), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [pick/public.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L63-L64) [pick/public.py:54-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L54-L55)

#### Test Scenarios

- [Test Scenarios: Upload and ingest source documents](fn-tests--cap-d2248c61) [pick/api.ts:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L27-L27)



### UC-ING-16: Refresh document list

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-ING-16 | not stated | User with workspace observer read access | User with workspace observer read access chooses "Refresh document list" on Upload | inferred [sources/api.ts:1017-1017](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1017-L1017) [sources/api.ts:478-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L478-L478) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace observer read access
  participant u1 as UI Upload
  participant s1 as System
  a1->>u1: Refresh document list
  u1->>s1: Refresh document list
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks result
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: A positive actor ID is required
  end
  break rejected
  s1-->>u1: A valid workspace and membership role a…
  end
  break rejected
  s1-->>u1: A positive membership revision is requi…
  end
  Note over s1: 6 more exceptions: see table
```

[sources/api.ts:1017-1017](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1017-L1017) [sources/api.ts:478-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L478-L478)

#### Preconditions

- Requires workspace observer read. [sources/routes.py:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L79-L79)

#### Main Flow

1. User with workspace observer read access opens Upload and chooses "Refresh document list". [sources/api.ts:1017-1017](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1017-L1017) [sources/api.ts:478-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L478-L478)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: Ingestion run not found. [ingestion/routes.py:179-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L179-L180)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E3 | If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E4 | If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E5 | If the condition is not met, the system shows "Workspace owner required". [ingestion/routes.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L72-L73) | Workspace owner required |  | [BR-GEN-916](fn-rules--cap-gen) |
| E6 | If the condition is not met, the system shows "Ingestion run not found". [ingestion/routes.py:179-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L179-L180) | Ingestion run not found |  | [BR-ING-04](fn-rules--cap-d2248c61) |
| E7 | If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E8 | If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E9 | If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E10 | If the condition is not met, the system shows "Workspace owner required". [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72) | Workspace owner required |  | [BR-GEN-3459](fn-rules--cap-gen) |


#### Business Rules

[BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-3457](fn-rules--cap-gen), [BR-GEN-3459](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-916](fn-rules--cap-gen), [BR-GEN-951](fn-rules--cap-gen), [BR-ING-04](fn-rules--cap-d2248c61), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)

#### Test Scenarios

- [Test Scenarios: Upload and ingest source documents](fn-tests--cap-d2248c61) [sources/api.ts:1017-1017](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1017-L1017) [sources/api.ts:478-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L478-L478)



### UC-ING-15: Retry stage: {stage}

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-ING-15 | not stated | User (not determined) | User (not determined) chooses "Retry stage: {stage}" on Sync history | inferred [sources/api.ts:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1025-L1025) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Sync history
  participant s1 as System
  a1->>u1: Retry stage stage
  u1->>s1: Retry stage stage
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks result
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: A positive actor ID is required
  end
  break rejected
  s1-->>u1: A valid workspace and membership role a…
  end
  break rejected
  s1-->>u1: A positive membership revision is requi…
  end
  Note over s1: 2 more exceptions: see table
```

[sources/api.ts:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1025-L1025)

#### Main Flow

1. User (not determined) opens Sync history and chooses "Retry stage: {stage}". [sources/api.ts:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1025-L1025)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: Source not found. [ingestion/routes.py:224-225](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L224-L225)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E3 | If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E4 | If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E5 | If the condition is not met, the system shows "Workspace owner required". [ingestion/routes.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L72-L73) | Workspace owner required |  | [BR-GEN-916](fn-rules--cap-gen) |
| E6 | If the condition is not met, the system shows "Source not found". [ingestion/routes.py:224-225](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L224-L225) | Source not found |  | [BR-GEN-1096](fn-rules--cap-gen) |


#### Business Rules

[BR-GEN-1096](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-3305](fn-rules--cap-gen), [BR-GEN-3457](fn-rules--cap-gen), [BR-GEN-3622](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-916](fn-rules--cap-gen), [BR-GEN-951](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [_routes/peers.py:523-529](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L523-L529) [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)

#### Test Scenarios

- [Test Scenarios: Upload and ingest source documents](fn-tests--cap-d2248c61) [sources/api.ts:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1025-L1025)



### UC-ING-14: Pick a prompt from your phone

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-ING-14 | not stated | owner | owner chooses "Pick a prompt from your phone" on Pick qr button | inferred [pick/api.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L12-L12) |

```mermaid
sequenceDiagram
  participant a1 as owner
  participant u1 as UI Pick qr button
  participant s1 as System
  a1->>u1: Pick a prompt from your phone
  u1->>s1: Pick a prompt from your phone
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break not allowed
  s1-->>u1: denied
  end
```

[pick/api.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L12-L12)

#### Preconditions

- Only owner can run this use case. [pick/api.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L12-L12)
- Requires account. [pick/routes.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/routes.py#L47-L47)

#### Main Flow

1. owner opens Pick qr button and chooses "Pick a prompt from your phone". [pick/api.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L12-L12)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | If the user does not have the required role, the action is denied. [pick/api.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L12-L12) | denied |  | — |


#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: Upload and ingest source documents](fn-tests--cap-d2248c61) [pick/api.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L12-L12)



## Screens

| Screen | Route |
|---|---|
| Pick qr button  | — |
| Pick qr dialog [pick/pick-qr-dialog.tsx:96-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-qr-dialog.tsx#L96-L119) | — |
| Pick phone [pick/pick-phone.tsx:26-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L26-L95) | — |
| Sync history [sources/sync-history.tsx:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/sync-history.tsx#L183-L183) | — |
| Upload [ingestion/upload.tsx:22-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L22-L32) | — |

### Upload

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Upload</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Upload a document</div><div style="font-weight:700;margin:4px 0">Upload progress</div><div style="font-size:12px;opacity:.7">Up to 25 MiB. Supported text formats: TXT, Markdown, JSON, CSV, PDF, DOCX.</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">file</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Import type</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Source</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">File</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Upload</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Remove attachment: {name}</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Let it read</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Keep private</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Re-attach as shared</span></div></div></div>

[ingestion/upload.tsx:22-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L22-L32) [chat/chat-attachments.tsx:429-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/chat-attachments.tsx#L429-L441)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| file | text | — | — |
| Import type | select | — | — |
| Source | select | — | — |
| File | text | — | — |
| Upload | button (primary) | — | UC-OTH-30 |
| Remove attachment: {name} | button | — | — |
| Let it read | button | — | — |
| Keep private | button | — | — |
| Re-attach as shared | button | `!disabled` | — |

### Pick qr button

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Pick qr button</span></div><div style="padding:12px"><table style="width:100%;border-collapse:collapse"><tr><th style="border-bottom:1px solid #8884;padding:4px"><div style="height:8px;background:#8883;width:70%"></div></th><th style="border-bottom:1px solid #8884;padding:4px"><div style="height:8px;background:#8883;width:70%"></div></th></tr><tr><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td></tr><tr><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td></tr><tr><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td></tr></table><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Pick a prompt from your phone</span></div></div></div>

[pick/pick-qr-modal.tsx:34-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-qr-modal.tsx#L34-L46)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Pick a prompt from your phone | button | — | — |

### Sync history

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Sync history</span></div><div style="padding:12px"><table style="width:100%;border-collapse:collapse"><tr><th style="border-bottom:1px solid #8884;padding:4px"><div style="height:8px;background:#8883;width:70%"></div></th><th style="border-bottom:1px solid #8884;padding:4px"><div style="height:8px;background:#8883;width:70%"></div></th></tr><tr><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td></tr><tr><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td></tr><tr><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td></tr></table><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Retry stage: {stage}</span></div></div></div>

[sources/sync-history.tsx:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/sync-history.tsx#L183-L183) [sources/sync-history.tsx:275-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/sync-history.tsx#L275-L277)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Retry stage: {stage} | button (primary) | `!retryPending` | UC-ING-05 |

### Pick qr dialog

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Pick qr dialog</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Pick from your phone</div><div style="font-size:12px;opacity:.7">No LAN address was found; the phone may not reach this server.</div><div style="font-size:12px;opacity:.7">Scan the code with a phone on the same network.</div></div></div>

[pick/pick-qr-dialog.tsx:96-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-qr-dialog.tsx#L96-L119)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|

## Rules

The business rules of this feature are listed in [Business Rules: Upload and ingest source documents](fn-rules--cap-d2248c61): 5 validation, 2 state [ingestion/routes.py:604-610](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L604-L610) [ingestion/routes.py:95-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L95-L103).

## Open Questions

| Id | Question | Status |
|---|---|---|
| unk-capability_naming-11 | Which business capability do the labels of cap-d2248c61 describe?  | open |

## Traceability

| Use case | Code |
|---|---|
| UC-ING-02 | `get_chat_attachment` [ingestion/routes.py:683-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L683-L684) |
| UC-ING-10 | `upload_chat_attachment` [ingestion/routes.py:645-650](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L645-L650) |
| UC-ING-12 | `upload_finance_import` [ingestion/routes.py:504-509](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L504-L509) |
| UC-ING-03 | `issue_collector_credential` [ingestion/routes.py:77-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L77-L78) |
| UC-ING-11 | `upload_document` [ingestion/routes.py:479-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L479-L485) |
| UC-ING-04 | `pollPickSession` [pick/api.ts:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L22-L22) |
| UC-ING-05 | `retryRun` [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) |
| UC-ING-06 | `retryRun` [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) |
| UC-ING-07 | `retryRun` [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) |
| UC-ING-08 | `retryRun` [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) |
| UC-ING-01 | `createPickSession` [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) |
| UC-ING-13 | `useProviderReviewController.mutationFn` [settings/provider-review.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L281-L281) [settings/provider-review.tsx:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L279-L280) |
| UC-ING-09 | `scanPickSession` [pick/api.ts:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L27-L27) |
| UC-ING-16 | — [sources/api.ts:1017-1017](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1017-L1017) [sources/api.ts:478-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L478-L478) |
| UC-ING-15 | — [sources/api.ts:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1025-L1025) |
| UC-ING-14 | — [pick/api.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L12-L12) |
