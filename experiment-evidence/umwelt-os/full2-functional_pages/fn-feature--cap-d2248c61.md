# Document Ingestion and Source Sync

## What It Is For

Owners can see when collections ran, retry syncs that need another attempt, and issue collector credentials for sources. [sources/api.ts:1017-1017](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1017-L1017) [sources/api.ts:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1025-L1025) External clients can upload files for ingestion so that they enter the knowledge pipeline. [ingestion/routes.py:479-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L479-L485) They can also submit chat attachments so that the material becomes searchable knowledge. [ingestion/routes.py:645-650](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L645-L650) Finance records can be imported into personal knowledge through the same route. [ingestion/routes.py:504-509](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L504-L509) Stored chat attachments can be retrieved later, but only after the requester's identity, workspace membership and document revision are confirmed. [ingestion/routes.py:683-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L683-L684) A request is refused when the attachment cannot be found or when its source is not a chat attachments source. [ingestion/routes.py:604-610](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L604-L610) A request is also refused when the document does not exist or its expiry time has passed. [pick/public.py:111-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L111-L112) When a managed source's collector grants change during connector activation, the system rejects the affected request so that access stays consistent. [ingestion/routes.py:77-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L77-L78) [ingestion/routes.py:95-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L95-L103)

## Who Uses It

- browser.owner_principal
- External client
- Timer

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-ING-02 | Retrieve a chat attachment | command | External client [ingestion/routes.py:683-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L683-L684) |
| UC-ING-10 | Upload chat attachments for ingestion | command | External client [ingestion/routes.py:645-650](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L645-L650) |
| UC-ING-12 | Import finance data into personal knowledge | command | External client [ingestion/routes.py:504-509](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L504-L509) |
| UC-ING-03 | Issue collector credential for an ingestion source | command | External client [ingestion/routes.py:77-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L77-L78) |
| UC-ING-11 | Upload files for ingestion | command | External client [ingestion/routes.py:479-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L479-L485) |
| UC-ING-04 | Poll pick session | command | Any authenticated user [pick/api.ts:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L22-L22) |
| UC-ING-05 | Retry stage: {stage} | command | Any authenticated user [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) |
| UC-ING-06 | Retry a source ingestion run | command | Any authenticated user [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) |
| UC-ING-07 | Retry activation | command | Any authenticated user [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) |
| UC-ING-08 | Retry activation of an ingestion run | command | Any authenticated user [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) |
| UC-ING-01 | Create pick session | command | owner [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17) |
| UC-ING-13 | Submit authenticated workspace mutation requests | command | Any authenticated user [settings/provider-review.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L281-L281) [settings/provider-review.tsx:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L279-L280) |
| UC-ING-09 | Scan a pick session | command | Any authenticated user [pick/api.ts:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L27-L27) |
| UC-ING-16 | Refresh document list | query | Any authenticated user [sources/api.ts:1017-1017](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1017-L1017) [sources/api.ts:478-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L478-L478) |
| UC-ING-15 | Retry stage: {stage} | query | Any authenticated user [sources/api.ts:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1025-L1025) |
| UC-ING-14 | Pick a prompt from your phone | query | owner [pick/api.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L12-L12) |

### UC-ING-02: Retrieve a chat attachment

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ING-02 [ingestion/routes.py:683-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L683-L684)
- Goal: Let an external client retrieve a chat attachment from workspace ingestion after its actor, workspace membership and revision are validated. [ingestion/routes.py:683-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L683-L684)
- Actors: External client [ingestion/routes.py:683-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L683-L684)
- Trigger: GET /api/v1/ingestion/chat-attachments/{document_id} [ingestion/routes.py:683-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L683-L684)
- Confidence: inferred [ingestion/routes.py:683-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L683-L684)

#### Preconditions

- Requires default workspace read. [ingestion/routes.py:688-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L688-L688)

#### Main Flow

1. An external client requests a chat attachment by its document identifier. [ingestion/routes.py:683-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L683-L684)
2. The system checks that the actor identifier is a positive integer. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
3. The system checks that the request does not break this rule: A valid workspace and membership role are required. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
4. The system checks that the membership revision is a positive integer. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Chat attachment not found". [ingestion/routes.py:604-610](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L604-L610)
- If the condition is not met, the system shows "Workspace owner required". [ingestion/routes.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L72-L73)

#### Business Rules

- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2841: Rejected with "Workspace owner required" when the access role is not owner, in state owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-881: Rejected with "Workspace owner required" [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-GEN-914: Rejected with "Workspace owner required" [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-ING-01: Rejected with "Chat attachment not found" when the document is None or the source is not a chat attachments source [ingestion/routes.py:604-610](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L604-L610)

#### Test Scenarios

- [Test Scenarios: Document Ingestion and Source Sync](fn-tests--cap-d2248c61) [ingestion/routes.py:683-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L683-L684)



### UC-ING-10: Upload chat attachments for ingestion

#### Summary

- Id: UC-ING-10 [ingestion/routes.py:645-650](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L645-L650)
- Goal: An external client submits chat attachments so they can be ingested into the knowledge store. [ingestion/routes.py:645-650](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L645-L650)
- Actors: External client [ingestion/routes.py:645-650](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L645-L650)
- Trigger: POST /api/v1/ingestion/chat-attachments [ingestion/routes.py:645-650](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L645-L650)
- Confidence: confirmed [ingestion/routes.py:645-650](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L645-L650)

#### Main Flow

1. The external client submits chat attachments to the ingestion service. [ingestion/routes.py:645-650](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L645-L650)

#### Test Scenarios

- [Test Scenarios: Document Ingestion and Source Sync](fn-tests--cap-d2248c61) [ingestion/routes.py:645-650](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L645-L650)


> Coverage: the analysed code path for this use case is incomplete.


### UC-ING-12: Import finance data into personal knowledge

#### Summary

- Id: UC-ING-12 [ingestion/routes.py:504-509](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L504-L509)
- Goal: External client calls POST /api/v1/ingestion/finance-import. [ingestion/routes.py:504-509](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L504-L509)
- Actors: External client [ingestion/routes.py:504-509](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L504-L509)
- Trigger: POST /api/v1/ingestion/finance-import [ingestion/routes.py:504-509](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L504-L509)
- Confidence: confirmed [ingestion/routes.py:504-509](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L504-L509)

#### Main Flow

1. The external client submits a finance data import request to the ingestion service. [ingestion/routes.py:504-509](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L504-L509)

#### Test Scenarios

- [Test Scenarios: Document Ingestion and Source Sync](fn-tests--cap-d2248c61) [ingestion/routes.py:504-509](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L504-L509)


> Coverage: the analysed code path for this use case is incomplete.


### UC-ING-03: Issue collector credential for an ingestion source

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ING-03 [ingestion/routes.py:77-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L77-L78)
- Goal: The system checks that the request does not break this rule: Managed collector grants rotate during connector activation. [ingestion/routes.py:77-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L77-L78)
- Actors: External client [ingestion/routes.py:77-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L77-L78)
- Trigger: POST /api/v1/ingestion/sources/{source_id}/collector-credential [ingestion/routes.py:77-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L77-L78)
- Confidence: inferred [ingestion/routes.py:77-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L77-L78)

#### Main Flow

1. The external client submits a request to issue a collector credential for a specified ingestion source. [ingestion/routes.py:77-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L77-L78)
2. The system checks that the source identifier matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the requesting actor has a positive user ID. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
4. The system checks that the workspace identifier is valid and that the membership role is valid. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
5. The system checks whether connector activation currently allows managed collector grants to be issued. [ingestion/routes.py:95-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L95-L103)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace owner required". [ingestion/routes.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L72-L73)
- If the condition is not met, the system shows "Managed collector grants rotate during connector activation". [ingestion/routes.py:95-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L95-L103)

#### Business Rules

- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-2841: Rejected with "Workspace owner required" when the access role is not owner, in state owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3653: Share document account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Share document email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Share document id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-881: Rejected with "Workspace owner required" [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-GEN-914: Rejected with "Workspace owner required" [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-ING-02: Rejected with "Managed collector grants rotate during connector activation" [ingestion/routes.py:95-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L95-L103)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)

#### Test Scenarios

- [Test Scenarios: Document Ingestion and Source Sync](fn-tests--cap-d2248c61) [ingestion/routes.py:77-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L77-L78)



### UC-ING-11: Upload files for ingestion

#### Summary

- Id: UC-ING-11 [ingestion/routes.py:479-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L479-L485)
- Goal: An external client submits a file so that it enters the knowledge ingestion pipeline. [ingestion/routes.py:479-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L479-L485)
- Actors: External client [ingestion/routes.py:479-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L479-L485)
- Trigger: POST /api/v1/ingestion/upload [ingestion/routes.py:479-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L479-L485)
- Confidence: confirmed [ingestion/routes.py:479-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L479-L485)

#### Main Flow

1. The external client sends a file upload request to the ingestion service. [ingestion/routes.py:479-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L479-L485)

#### Test Scenarios

- [Test Scenarios: Document Ingestion and Source Sync](fn-tests--cap-d2248c61) [ingestion/routes.py:479-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L479-L485)


> Coverage: the analysed code path for this use case is incomplete.


### UC-ING-04: Poll pick session

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ING-04 [pick/api.ts:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L22-L22)
- Goal: Let an authenticated user check the state of a pick session and receive its prompt once it has been picked. [pick/api.ts:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L22-L22)
- Actors: Any authenticated user [pick/api.ts:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L22-L22)
- Trigger: Any authenticated user starts "Poll pick session" on Pick qr dialog [pick/api.ts:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L22-L22)
- Confidence: inferred [pick/api.ts:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L22-L22)

#### Preconditions

- PickSession state is one of: picked. [pick/api.ts:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L22-L22)
- Requires account. [pick/routes.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/routes.py#L68-L68)

#### Main Flow

1. An authenticated user starts polling the pick session from the Pick QR dialog. [pick/api.ts:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L22-L22)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks the response returned for the pick session. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system moves the pick session from picked to consumed. [pick/public.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L115-L115)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the request is rejected (pick unavailable). [pick/public.py:54-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L54-L55)
- If the condition is not met, the request is rejected (pick unavailable). [pick/public.py:111-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L111-L112)
- If the condition is not met, the request is rejected (pick unavailable). [pick/public.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L63-L64)

#### Postconditions

- The system moves the pick session from picked to consumed. [pick/public.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L115-L115)

#### Business Rules

- BR-GEN-2059: The condition of this rule could not be worded in business terms. [pick/public.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L63-L64)
- BR-GEN-2369: Rejected when the session identifier does not match the required pattern [pick/public.py:54-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L54-L55)
- BR-ING-03: Rejected when no document exists, or the document's expiry time is not later than the current time [pick/public.py:111-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L111-L112)
- BR-ING-06: PickSession can change from picked to consumed. [pick/public.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L115-L115)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Pick qr dialog [pick/pick-qr-dialog.tsx:96-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-qr-dialog.tsx#L96-L119)

#### Test Scenarios

- [Test Scenarios: Document Ingestion and Source Sync](fn-tests--cap-d2248c61) [pick/api.ts:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L22-L22)



### UC-ING-05: Retry stage: {stage}

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ING-05 [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
- Goal: The system checks that the request does not break this rule: Ingestion run not found. [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
- Actors: Any authenticated user [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
- Trigger: Any authenticated user chooses "Retry stage: {stage}" on Sync history [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
- Confidence: inferred [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)

#### Main Flow

1. Any authenticated user opens Sync history and chooses "Retry stage: {stage}". [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system looks up the ingestion run for the requested stage and, if the run cannot be found, it returns the error Ingestion run not found. [ingestion/routes.py:250-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L250-L251)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the actor ID is not a positive whole number, the system rejects the request with A positive actor ID is required. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the membership revision is not a positive whole number, the system rejects the request with A positive membership revision is required. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace owner required". [ingestion/routes.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L72-L73)
- If no ingestion run matches the request, the system returns Ingestion run not found. [ingestion/routes.py:250-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L250-L251)

#### Business Rules

- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2841: Rejected with "Workspace owner required" when the access role is not owner, in state owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-881: Rejected with "Workspace owner required" [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-GEN-914: Rejected with "Workspace owner required" [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-ING-05: Rejected with "Ingestion run not found" [ingestion/routes.py:250-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L250-L251)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Sync history [sources/sync-history.tsx:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/sync-history.tsx#L183-L183)

#### Test Scenarios

- [Test Scenarios: Document Ingestion and Source Sync](fn-tests--cap-d2248c61) [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)



### UC-ING-06: Retry a source ingestion run

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ING-06 [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
- Goal: The system checks that the request does not break this rule: Ingestion run not found. [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
- Actors: Any authenticated user [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
- Trigger: Any authenticated user chooses "Retry" on Source editor body [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
- Confidence: inferred [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)

#### Main Flow

1. Any authenticated user chooses Retry in the source editor body. [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the ingestion run exists, and if it does not, responds that the run was not found. [ingestion/routes.py:250-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L250-L251)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace owner required". [ingestion/routes.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L72-L73)
- If the condition is not met, the system shows "Ingestion run not found". [ingestion/routes.py:250-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L250-L251)

#### Business Rules

- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2841: Rejected with "Workspace owner required" when the access role is not owner, in state owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-881: Rejected with "Workspace owner required" [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-GEN-914: Rejected with "Workspace owner required" [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-ING-05: Rejected with "Ingestion run not found" [ingestion/routes.py:250-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L250-L251)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Source editor body [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)

#### Test Scenarios

- [Test Scenarios: Document Ingestion and Source Sync](fn-tests--cap-d2248c61) [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)



### UC-ING-07: Retry activation

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ING-07 [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
- Goal: The system checks that the request does not break this rule: Ingestion run not found. [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
- Actors: Any authenticated user [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
- Trigger: Any authenticated user chooses "Retry activation" on Editor history [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
- Confidence: inferred [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)

#### Main Flow

1. Any authenticated user opens Editor history and chooses "Retry activation". [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the ingestion run exists for the requested run and stage. [ingestion/routes.py:250-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L250-L251)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the actor identifier is not a positive whole number, the system rejects the request with "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the membership revision is not a positive whole number, the system rejects the request with "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace owner required". [ingestion/routes.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L72-L73)
- If the ingestion run cannot be found, the system rejects the request with "Ingestion run not found". [ingestion/routes.py:250-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L250-L251)

#### Business Rules

- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2841: Rejected with "Workspace owner required" when the access role is not owner, in state owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-881: Rejected with "Workspace owner required" [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-GEN-914: Rejected with "Workspace owner required" [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-ING-05: Rejected with "Ingestion run not found" [ingestion/routes.py:250-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L250-L251)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Editor history [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)

#### Test Scenarios

- [Test Scenarios: Document Ingestion and Source Sync](fn-tests--cap-d2248c61) [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)



### UC-ING-08: Retry activation of an ingestion run

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ING-08 [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
- Goal: The system checks that the request does not break this rule: Ingestion run not found. [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
- Actors: Any authenticated user [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
- Trigger: Any authenticated user chooses "Retry activation" on Run history [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
- Confidence: inferred [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)

#### Main Flow

1. Any authenticated user opens Run history and chooses "Retry activation". [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the ingestion run exists, and if it does not, it returns "Ingestion run not found". [ingestion/routes.py:250-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L250-L251)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the actor identity is malformed, the system rejects it with "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the workspace identity or membership role is invalid, the system rejects it with "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the membership revision is invalid, the system rejects it with "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace owner required". [ingestion/routes.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L72-L73)
- If the ingestion run cannot be found, the system rejects the request with "Ingestion run not found". [ingestion/routes.py:250-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L250-L251)

#### Business Rules

- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2841: Rejected with "Workspace owner required" when the access role is not owner, in state owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-881: Rejected with "Workspace owner required" [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-GEN-914: Rejected with "Workspace owner required" [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-ING-05: Rejected with "Ingestion run not found" [ingestion/routes.py:250-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L250-L251)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Run history [sources/source-entry.tsx:628-643](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/source-entry.tsx#L628-L643)

#### Test Scenarios

- [Test Scenarios: Document Ingestion and Source Sync](fn-tests--cap-d2248c61) [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)



### UC-ING-01: Create pick session

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ING-01 [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17)
- Goal: The system checks a condition that the request must meet. [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17)
- Actors: owner [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17)
- Trigger: owner starts "Create pick session" on Pick qr dialog [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17)
- Confidence: inferred [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17)

#### Preconditions

- Only owner can run this use case. [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17)
- Requires account write. [pick/routes.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/routes.py#L54-L54)

#### Main Flow

1. owner starts "create pick session" on Pick qr dialog. [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response reports a failure before returning its body. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the request is rejected (pick unavailable). [pick/public.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L71-L72)
- If the condition is not met, the request is rejected (pick unavailable). [pick/public.py:54-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L54-L55)
- If the user does not have the required role, the action is denied. [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17)

#### Business Rules

- BR-GEN-2369: Rejected when the session identifier does not match the required pattern [pick/public.py:54-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L54-L55)
- BR-GEN-2671: Rejected when the remaining time is zero or less [connectors/native_fetch.py:183-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L183-L184) [pick/public.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L71-L72)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Pick qr dialog [pick/pick-qr-dialog.tsx:96-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-qr-dialog.tsx#L96-L119)

#### Test Scenarios

- [Test Scenarios: Document Ingestion and Source Sync](fn-tests--cap-d2248c61) [pick/api.ts:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L17-L17)



### UC-ING-13: Submit authenticated workspace mutation requests

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ING-13 [settings/provider-review.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L281-L281) [settings/provider-review.tsx:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L279-L280)
- Goal: An authenticated user submits a workspace mutation and the system verifies the workspace is still current before accepting the result. [settings/provider-review.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L281-L281) [settings/provider-review.tsx:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L279-L280)
- Actors: Any authenticated user [settings/provider-review.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L281-L281) [settings/provider-review.tsx:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L279-L280)
- Trigger: Any authenticated user starts "Submit authenticated workspace mutation requests" on the screen [settings/provider-review.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L281-L281) [settings/provider-review.tsx:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L279-L280)
- Confidence: inferred [settings/provider-review.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L281-L281) [settings/provider-review.tsx:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L279-L280)

#### Main Flow

1. An authenticated user starts a workspace mutation request. [settings/provider-review.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L281-L281) [settings/provider-review.tsx:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L279-L280)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response indicates success or failure. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system sends terms-review updates for the connector or live-map provider to the operator endpoints. [settings/provider-review.tsx:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L279-L280) [settings/provider-review.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L281-L281)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Postconditions

- The system sends terms-review updates for the connector or live-map provider to the operator endpoints. [settings/provider-review.tsx:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L279-L280) [settings/provider-review.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L281-L281)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Test Scenarios

- [Test Scenarios: Document Ingestion and Source Sync](fn-tests--cap-d2248c61) [settings/provider-review.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L281-L281) [settings/provider-review.tsx:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L279-L280)



### UC-ING-09: Scan a pick session

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ING-09 [pick/api.ts:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L27-L27)
- Goal: Let any authenticated user move a waiting pick session to scanned from the Pick phone without extending its lifetime. [pick/api.ts:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L27-L27)
- Actors: Any authenticated user [pick/api.ts:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L27-L27)
- Trigger: Any authenticated user starts "Scan a pick session" on Pick phone [pick/api.ts:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L27-L27)
- Confidence: inferred [pick/api.ts:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L27-L27)

#### Preconditions

- PickSession state is one of: waiting. [pick/api.ts:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L27-L27)

#### Main Flow

1. Any authenticated user starts a pick session scan on the Pick phone screen. [pick/api.ts:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L27-L27)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks the response to confirm it is a valid result before continuing. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. PickSession changes from waiting to scanned. [pick/public.py:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L91-L91)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the request is rejected (pick unavailable). [pick/public.py:54-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L54-L55)
- If the condition is not met, the request is rejected (pick unavailable). [pick/public.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L63-L64)
- If the condition is not met, the request is rejected (pick unavailable). [pick/public.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L71-L72)

#### Postconditions

- PickSession changes from waiting to scanned. [pick/public.py:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L91-L91)

#### Business Rules

- BR-GEN-2059: The condition of this rule could not be worded in business terms. [pick/public.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L63-L64)
- BR-GEN-2369: Rejected when the session identifier does not match the required pattern [pick/public.py:54-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L54-L55)
- BR-GEN-2671: Rejected when the remaining time is zero or less [connectors/native_fetch.py:183-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L183-L184) [pick/public.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L71-L72)
- BR-ING-07: PickSession can change from waiting to scanned. [pick/public.py:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L91-L91)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Pick phone [pick/pick-phone.tsx:26-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L26-L95)

#### Test Scenarios

- [Test Scenarios: Document Ingestion and Source Sync](fn-tests--cap-d2248c61) [pick/api.ts:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L27-L27)



### UC-ING-16: Refresh document list

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ING-16 [sources/api.ts:1017-1017](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1017-L1017) [sources/api.ts:478-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L478-L478)
- Goal: not stated [sources/api.ts:1017-1017](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1017-L1017) [sources/api.ts:478-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L478-L478)
- Actors: Any authenticated user [sources/api.ts:1017-1017](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1017-L1017) [sources/api.ts:478-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L478-L478)
- Trigger: Any authenticated user chooses "Refresh document list" on Upload [sources/api.ts:1017-1017](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1017-L1017) [sources/api.ts:478-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L478-L478)
- Confidence: inferred [sources/api.ts:1017-1017](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1017-L1017) [sources/api.ts:478-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L478-L478)

#### Preconditions

- Requires workspace observer read. [sources/routes.py:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L79-L79)

#### Main Flow

1. Any authenticated user opens Upload and chooses "Refresh document list". [sources/api.ts:1017-1017](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1017-L1017) [sources/api.ts:478-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L478-L478)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: Ingestion run not found. [ingestion/routes.py:179-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L179-L180)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace owner required". [ingestion/routes.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L72-L73)
- If the condition is not met, the system shows "Ingestion run not found". [ingestion/routes.py:179-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L179-L180)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "Workspace owner required". [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72)

#### Business Rules

- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid UUID or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2841: Rejected with "Workspace owner required" when the access role is not owner, in state owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2843: Rejected with "Workspace owner required" [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72) [connectors/routes.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L107-L108)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the acting user identifier is not an integer or is not 1 (roles: instance operator, instance_operator) [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" when the workspace owner user identifier is not an integer or is zero or negative (state: owner; roles: owner, workspace owner) [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-881: Rejected with "Workspace owner required" [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-GEN-914: Rejected with "Workspace owner required" [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-ING-04: Rejected with "Ingestion run not found" when the document list refresh produces no result [ingestion/routes.py:179-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L179-L180)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Upload [ingestion/upload.tsx:22-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L22-L32)

#### Test Scenarios

- [Test Scenarios: Document Ingestion and Source Sync](fn-tests--cap-d2248c61) [sources/api.ts:1017-1017](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1017-L1017) [sources/api.ts:478-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L478-L478)



### UC-ING-15: Retry stage: {stage}

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ING-15 [sources/api.ts:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1025-L1025)
- Goal: not stated [sources/api.ts:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1025-L1025)
- Actors: Any authenticated user [sources/api.ts:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1025-L1025)
- Trigger: Any authenticated user chooses "Retry stage: {stage}" on Sync history [sources/api.ts:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1025-L1025)
- Confidence: inferred [sources/api.ts:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1025-L1025)

#### Main Flow

1. Any authenticated user opens Sync history and chooses "Retry stage: {stage}". [sources/api.ts:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1025-L1025)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: Source not found. [ingestion/routes.py:224-225](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L224-L225)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace owner required". [ingestion/routes.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L72-L73)
- If the condition is not met, the system shows "Source not found". [ingestion/routes.py:224-225](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L224-L225)

#### Business Rules

- BR-GEN-1018: Rejected with "Source not found" when the connector source cannot be found, in state None [_routes/peers.py:523-529](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L523-L529)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2709: Rejected with "Source not found" [_routes/peers.py:523-529](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L523-L529)
- BR-GEN-2841: Rejected with "Workspace owner required" when the access role is not owner, in state owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2967: Rejected with "Connector source not found" when the source is None or the source provider is not one of the supported providers [_routes/peers.py:523-529](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L523-L529)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-881: Rejected with "Workspace owner required" [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-GEN-914: Rejected with "Workspace owner required" [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Sync history [sources/sync-history.tsx:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/sync-history.tsx#L183-L183)

#### Test Scenarios

- [Test Scenarios: Document Ingestion and Source Sync](fn-tests--cap-d2248c61) [sources/api.ts:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1025-L1025)



### UC-ING-14: Pick a prompt from your phone

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ING-14 [pick/api.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L12-L12)
- Goal: not stated [pick/api.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L12-L12)
- Actors: owner [pick/api.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L12-L12)
- Trigger: owner chooses "Pick a prompt from your phone" on Pick qr button [pick/api.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L12-L12)
- Confidence: inferred [pick/api.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L12-L12)

#### Preconditions

- Only owner can run this use case. [pick/api.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L12-L12)
- Requires account. [pick/routes.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/routes.py#L47-L47)

#### Main Flow

1. owner opens Pick qr button and chooses "Pick a prompt from your phone". [pick/api.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L12-L12)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the user does not have the required role, the action is denied. [pick/api.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L12-L12)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Pick qr button [pick/api.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L12-L12)

#### Test Scenarios

- [Test Scenarios: Document Ingestion and Source Sync](fn-tests--cap-d2248c61) [pick/api.ts:12-12](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/api.ts#L12-L12)



## Screens

| Screen | Route |
|---|---|
| Pick qr button  | — |
| Pick qr dialog [pick/pick-qr-dialog.tsx:96-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-qr-dialog.tsx#L96-L119) | — |
| Pick phone [pick/pick-phone.tsx:26-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/pick/pick-phone.tsx#L26-L95) | — |
| Sync history [sources/sync-history.tsx:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/sync-history.tsx#L183-L183) | — |
| Upload [ingestion/upload.tsx:22-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L22-L32) | — |

## Rules

The business rules of this feature are listed in [Business Rules: Document Ingestion and Source Sync](fn-rules--cap-d2248c61) [ingestion/routes.py:604-610](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L604-L610) [ingestion/routes.py:95-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L95-L103).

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
