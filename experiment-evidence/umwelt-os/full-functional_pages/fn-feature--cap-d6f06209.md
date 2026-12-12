# Workspace knowledge document and graph management

## What It Is For

The web screens cover documents, entities, graph views, and sharing. Deletion is a separate action from editing. [knowledge/api.ts:378-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L378-L378) [news/api.ts:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L52-L52) - Each new document submission is validated before the system accepts it. [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352) Only then is the document removed from the workspace. [knowledge/api.ts:378-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L378-L378) - External clients can retrieve a list of the documents they are permitted to access, and nothing beyond that. [documents/routes.py:215-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L215-L216) - Provider snapshots can be requested only for a valid workspace and must use positive revision numbers. [documents/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L165-L166) Only a valid workspace owner can create them. [documents/routes.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L143-L144) - An entity reference list may not contain duplicate entries, so the same entity cannot be linked twice to one record. [news/types.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L18-L18) - Entity reference lists have a maximum length, and longer lists are refused. [news/topics.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L167-L167) [news/topics.py:205-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L205-L205) - Descriptions are capped at 500 characters, which keeps summaries concise and consistent across the workspace. [news/topics.py:165-165](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L165-L165) [news/topics.py:203-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L203-L203)

## Who Uses It

- browser.owner_principal
- External client

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-DOC-06 | List documents | command | External client [documents/routes.py:215-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L215-L216) |
| UC-DOC-07 | GET /api/v1/documents/provider-snapshots | command | External client [documents/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L165-L166) |
| UC-DOC-03 | Submit a document to a workspace | command | External client [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352) |
| UC-DOC-08 | POST /api/v1/documents/provider-snapshots | command | External client [documents/routes.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L143-L144) |
| UC-DOC-04 | Delete document | command | Any authenticated user [knowledge/api.ts:378-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L378-L378) |
| UC-DOC-05 | Remove tracked topic | command | Any authenticated user [news/api.ts:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L52-L52) |
| UC-DOC-12 | Update document | command | Any authenticated user [knowledge/api.ts:362-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L362-L362) |
| UC-DOC-13 | Edit tracked topic | command | Any authenticated user [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) |
| UC-DOC-14 | Save identity | command | Any authenticated user [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) |
| UC-DOC-15 | Update onboarding topic | command | Any authenticated user [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) |
| UC-DOC-16 | Upload chat attachment | command | Any authenticated user [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877) |
| UC-DOC-01 | Add topic | command | Any authenticated user [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34) |
| UC-DOC-02 | Add confirmed alias | command | Any authenticated user [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34) |
| UC-DOC-11 | Update Document content | command | Any authenticated user [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) |
| UC-DOC-09 | Mark media document read | command | Any authenticated user [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) |
| UC-DOC-10 | Bookmark a Video panel document | command | Any authenticated user [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) |
| UC-DOC-17 | Refresh document list | query | Any authenticated user [knowledge/api.ts:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L273-L273) |
| UC-DOC-20 | get chat attachment | query | Any authenticated user [chat/api.ts:887-887](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L887-L887) |
| UC-DOC-18 | list gadget document projections | query | Any authenticated user [knowledge/api.ts:321-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L321-L321) |
| UC-DOC-19 | get topic | query | Any authenticated user [news/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L29-L29) |

### UC-DOC-06: List documents

#### Summary

- Id: UC-DOC-06 [documents/routes.py:215-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L215-L216)
- Goal: Let an external client retrieve the list of documents it is permitted to access. [documents/routes.py:215-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L215-L216)
- Actors: External client [documents/routes.py:215-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L215-L216)
- Trigger: GET /api/v1/documents [documents/routes.py:215-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L215-L216)
- Confidence: confirmed [documents/routes.py:215-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L215-L216)

#### Main Flow

1. The external client requests the list of documents. [documents/routes.py:215-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L215-L216)

#### Test Scenarios

- [Test Scenarios: Workspace knowledge document and graph management](fn-tests--cap-d6f06209) [documents/routes.py:215-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L215-L216)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DOC-07: GET /api/v1/documents/provider-snapshots

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DOC-07 [documents/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L165-L166)
- Goal: The system checks that the request does not break this rule: A valid workspace and positive revisions are required. [documents/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L165-L166)
- Actors: External client [documents/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L165-L166)
- Trigger: GET /api/v1/documents/provider-snapshots [documents/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L165-L166)
- Confidence: inferred [documents/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L165-L166)

#### Preconditions

- Requires workspace observer read. [documents/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L165-L166)

#### Main Flow

1. External client calls GET /api/v1/documents/provider-snapshots. [documents/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L165-L166)
2. The system checks that the request identifier matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the request does not break this rule: Instance operator identity is required. [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
4. The system checks that the request does not break this rule: A valid workspace owner is required. [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
5. The system checks that a valid workspace and positive membership and configuration revisions are provided. [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)

#### Business Rules

- BR-DAS2-07: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-GEN-2244: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid workspace identifier, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-262: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3163: Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3168: Rejected with "A valid workspace owner is required" when the workspace owner user ID is not an integer or is 0 or less while the state is owner [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3655: Account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Email address must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)

#### Test Scenarios

- [Test Scenarios: Workspace knowledge document and graph management](fn-tests--cap-d6f06209) [documents/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L165-L166)



### UC-DOC-03: Submit a document to a workspace

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DOC-03 [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352)
- Goal: The system validates the request. [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352)
- Actors: External client [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352)
- Trigger: POST /api/v1/documents [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352)
- Confidence: inferred [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352)

#### Preconditions

- Requires workspace write. [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352)

#### Main Flow

1. The external client submits a document creation request. [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352)
2. The system checks that the identifiers in the request match the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the actor ID is a positive value. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
4. The system checks that the request does not break this rule: A valid workspace and membership role are required. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
5. The system checks that the membership revision is a positive value. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
6. The system checks that the account ID is at least 1 and that a session digest is provided. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the condition is not met, the system shows "Authentication required". [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)

#### Business Rules

- BR-DAS2-07: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-GEN-08: Cloudflare account ID (32 hex characters) must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
- BR-GEN-2107: Rejected with "Authentication required" when the current session is not an authenticated session, the account is not an account read record, the identifiers are missing, or the first identifier does not equal the account's identifier; states: None [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-2244: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid workspace identifier, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-262: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-2930: Rejected with "A valid source ID and positive generation are required" when a source identifier is provided but it is not a valid UUID, or the source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2935: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and is either not an integer or is less than or equal to zero, with state None or owner, for roles owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3163: Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3164: Rejected with "A positive actor ID is required" when the acting user ID is not an integer or is 0 or less [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3168: Rejected with "A valid workspace owner is required" when the workspace owner user ID is not an integer or is 0 or less while the state is owner [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3655: Account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Email address must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-677: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)

#### Test Scenarios

- [Test Scenarios: Workspace knowledge document and graph management](fn-tests--cap-d6f06209) [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352)



### UC-DOC-08: POST /api/v1/documents/provider-snapshots

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DOC-08 [documents/routes.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L143-L144)
- Goal: The system checks that the request does not break this rule: A valid workspace owner is required. [documents/routes.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L143-L144)
- Actors: External client [documents/routes.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L143-L144)
- Trigger: POST /api/v1/documents/provider-snapshots [documents/routes.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L143-L144)
- Confidence: inferred [documents/routes.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L143-L144)

#### Preconditions

- Requires workspace read. [documents/routes.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L143-L144)

#### Main Flow

1. External client calls POST /api/v1/documents/provider-snapshots. [documents/routes.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L143-L144)
2. The system checks that each identifier in the request matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the version identifiers in the request are unique. [documents/schemas.py:682-683](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L682-L683)
4. The system checks that the request contains between 1 and 100 version identifiers and that none of them is repeated. [documents/schemas.py:682-683](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L682-L683) [documents/schemas.py:676-676](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L676-L676)
5. The system checks that the request does not break this rule: Instance operator identity is required. [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
6. The system checks that the request does not break this rule: A valid workspace owner is required. [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "version_ids must be unique". [documents/schemas.py:682-683](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L682-L683)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)

#### Business Rules

- BR-DAS2-07: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-DOC-20: Version_ids must be unique [documents/schemas.py:682-683](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L682-L683)
- BR-DOC-21: Version ids may contain between 1 and 100 items [documents/schemas.py:676-676](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L676-L676)
- BR-DOC-22: Version ids may contain between 1 and 100 items [documents/schemas.py:676-676](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L676-L676)
- BR-DOC-27: Rejected with "version_ids must be unique" [documents/schemas.py:682-683](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L682-L683)
- BR-GEN-2244: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid workspace identifier, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-262: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3163: Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3168: Rejected with "A valid workspace owner is required" when the workspace owner user ID is not an integer or is 0 or less while the state is owner [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3655: Account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Email address must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)

#### Test Scenarios

- [Test Scenarios: Workspace knowledge document and graph management](fn-tests--cap-d6f06209) [documents/routes.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L143-L144)



### UC-DOC-04: Delete document

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DOC-04 [knowledge/api.ts:378-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L378-L378)
- Goal: Allow an authenticated user to remove a document from the workspace only after the request passes staleness, ownership, and identity checks. [knowledge/api.ts:378-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L378-L378)
- Actors: Any authenticated user [knowledge/api.ts:378-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L378-L378)
- Trigger: Any authenticated user starts "Delete document" on the screen [knowledge/api.ts:378-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L378-L378)
- Confidence: inferred [knowledge/api.ts:378-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L378-L378)

#### Preconditions

- Requires workspace write. [knowledge/api.ts:378-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L378-L378)

#### Main Flow

1. An authenticated user starts the delete document action. [knowledge/api.ts:378-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L378-L378)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: Unknown cleanup owner code. [documents/schemas.py:976-977](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L976-L977)
4. The system checks that the account ID is at least 1 and that a session digest is provided. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
5. The system checks that the deletion operation is present in the request. [documents/routes.py:488-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L488-L490)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "Unknown cleanup owner code". [documents/schemas.py:976-977](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L976-L977)
- If the actor ID is not a positive whole number, the request fails with "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the membership revision is not a positive whole number, the request fails with "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the workspace identifier is invalid or any revision is not a positive whole number, the request fails with "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the workspace identifier is invalid, the request fails with "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the actor ID is not a positive whole number, the request fails with "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If only one of the source identity and the source generation is provided, the request fails with "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the source identity is not a valid identifier or the source generation is not a positive whole number, the request fails with "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the session, account, or ownership check fails, the request fails with "Authentication required". [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)

#### Business Rules

- BR-DOC-28: Rejected with "Unknown cleanup owner code" when the owner code is not one of the recognized owner codes [documents/schemas.py:976-977](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L976-L977)
- BR-GEN-08: Cloudflare account ID (32 hex characters) must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2107: Rejected with "Authentication required" when the current session is not an authenticated session, the account is not an account read record, the identifiers are missing, or the first identifier does not equal the account's identifier; states: None [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-2244: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid workspace identifier, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-2930: Rejected with "A valid source ID and positive generation are required" when a source identifier is provided but it is not a valid UUID, or the source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2935: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and is either not an integer or is less than or equal to zero, with state None or owner, for roles owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3163: Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3164: Rejected with "A positive actor ID is required" when the acting user ID is not an integer or is 0 or less [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3168: Rejected with "A valid workspace owner is required" when the workspace owner user ID is not an integer or is 0 or less while the state is owner [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3268: The condition of this rule could not be worded in business terms. [entities/routes.py:228-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L228-L231) [connectors/crawl.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L792-L792)
- BR-GEN-677: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)

#### Test Scenarios

- [Test Scenarios: Workspace knowledge document and graph management](fn-tests--cap-d6f06209) [knowledge/api.ts:378-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L378-L378)



### UC-DOC-05: Remove tracked topic

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DOC-05 [news/api.ts:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L52-L52)
- Goal: The system checks that the request does not break this rule: response.ok. [news/api.ts:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L52-L52)
- Actors: Any authenticated user [news/api.ts:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L52-L52)
- Trigger: Any authenticated user chooses "Remove topic" on Remove tracked topic? [news/api.ts:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L52-L52)
- Confidence: inferred [news/api.ts:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L52-L52)

#### Preconditions

- Requires account write, workspace write. [news/api.ts:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L52-L52)

#### Main Flow

1. Any authenticated user chooses to remove a tracked topic on the 'Remove tracked topic?' screen using the 'Remove topic' option. [news/api.ts:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L52-L52)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response was successful and, if it was not, reports the failure instead of returning the result. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-DOC-07: Expected revision must be between 1 and 9007199254740991 [news/topics.py:1229-1229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L1229-L1229)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Screens

- Remove tracked topic? [news/topic-settings.tsx:287-326](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/topic-settings.tsx#L287-L326)

#### Test Scenarios

- [Test Scenarios: Workspace knowledge document and graph management](fn-tests--cap-d6f06209) [news/api.ts:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L52-L52)



### UC-DOC-12: Update document

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DOC-12 [knowledge/api.ts:362-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L362-L362)
- Goal: The system checks that the request does not break this rule: UPDATE:document_missing. [knowledge/api.ts:362-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L362-L362)
- Actors: Any authenticated user [knowledge/api.ts:362-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L362-L362)
- Trigger: Any authenticated user starts "Update document" on the screen [knowledge/api.ts:362-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L362-L362)
- Confidence: inferred [knowledge/api.ts:362-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L362-L362)

#### Preconditions

- Requires workspace write. [knowledge/api.ts:362-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L362-L362)

#### Main Flow

1. Any authenticated user starts the update document action. [knowledge/api.ts:362-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L362-L362)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system validates the request: metadata must pass its custom check, the title must be at least 1 characters long, the account ID must be at least 1, and a session digest is required. [documents/schemas.py:699-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L699-L699) [documents/schemas.py:692-692](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L692-L692)
5. The system checks that the request does not break this rule: UPDATE:document_missing. [documents/routes.py:468-471](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L468-L471)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- A valid source ID and positive generation are required; when a source is given, its ID must be valid and its generation a positive whole number. [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the condition is not met, the system shows "Authentication required". [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)

#### Business Rules

- BR-DOC-19: Conversation title must be between 1 and 500 characters long [documents/schemas.py:692-692](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L692-L692) [tasks/tools.py:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L32-L32)
- BR-GEN-08: Cloudflare account ID (32 hex characters) must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2107: Rejected with "Authentication required" when the current session is not an authenticated session, the account is not an account read record, the identifiers are missing, or the first identifier does not equal the account's identifier; states: None [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-2244: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid workspace identifier, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-2930: Rejected with "A valid source ID and positive generation are required" when a source identifier is provided but it is not a valid UUID, or the source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2935: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and is either not an integer or is less than or equal to zero, with state None or owner, for roles owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3163: Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3164: Rejected with "A positive actor ID is required" when the acting user ID is not an integer or is 0 or less [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3168: Rejected with "A valid workspace owner is required" when the workspace owner user ID is not an integer or is 0 or less while the state is owner [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3268: The condition of this rule could not be worded in business terms. [entities/routes.py:228-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L228-L231) [connectors/crawl.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L792-L792)
- BR-GEN-396: Metadata (JSON object) must pass its custom check [documents/schemas.py:699-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L699-L699) [timeline/schemas.py:324-324](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L324-L324)
- BR-GEN-677: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)

#### Test Scenarios

- [Test Scenarios: Workspace knowledge document and graph management](fn-tests--cap-d6f06209) [knowledge/api.ts:362-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L362-L362)



### UC-DOC-13: Edit tracked topic

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DOC-13 [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)
- Goal: The system validates the request. [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)
- Actors: Any authenticated user [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)
- Trigger: Any authenticated user chooses "Edit" on Remove tracked topic? [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)
- Confidence: inferred [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)

#### Preconditions

- Requires account write, workspace write. [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)

#### Main Flow

1. Any authenticated user chooses Edit on the Remove tracked topic? screen. [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)
2. The system validates the request. [news/types.ts:3-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L3-L3)
3. The value is checked so that Keywords cannot be null, and an empty list is required to clear them. [news/topics.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L234-L235)
4. The value is checked so that the topic name cannot be null. [news/topics.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L220-L221)
5. The update is checked so that at least one topic field must be updated. [news/topics.py:212-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L212-L213)
6. The request is checked against the field rules: Description must be at most 2000 characters long, Entity ids may contain at most a maximum number of items, Expected revision has a value limit, Keywords may contain at most a maximum number of items, Name must be at most 200 characters long, Name must be at least 1 characters long, and Weight has a value limit. [news/topics.py:203-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L203-L203) [news/topics.py:205-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L205-L205)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If Keywords is null, the edit is refused with the message "Keywords cannot be null; use an empty list to clear them". [news/topics.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L234-L235)
- If the topic name is null, the edit is refused with the message "Topic name cannot be null". [news/topics.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L220-L221)
- If the condition is not met, the system shows "At least one topic field must be updated". [news/topics.py:212-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L212-L213)
- If Entity IDs is null, the edit is refused with the message "Entity IDs cannot be null; use an empty list to clear them". [news/topics.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L242-L243)

#### Business Rules

- BR-DOC-03: Description must be at most 500 characters long [news/topics.py:203-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L203-L203)
- BR-DOC-05: Entity reference IDs may contain at most MAX_ENTITIES items [news/topics.py:205-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L205-L205)
- BR-DOC-08: Expected revision must be between 1 and 9007199254740991 [news/topics.py:201-201](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L201-L201)
- BR-DOC-12: Keywords (any match) may contain between 1 and MAX_KEYWORDS items [news/topics.py:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L204-L204)
- BR-DOC-16: Rule name must be between 1 and 160 characters long [news/topics.py:202-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L202-L202)
- BR-DOC-18: Rule name must be between 1 and 160 characters long [news/topics.py:202-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L202-L202)
- BR-DOC-23: Weight has a value limit [news/types.ts:3-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L3-L3)
- BR-DOC-25: Weight has a value limit [news/topics.py:207-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L207-L207)
- BR-DOC-31: Rejected with "At least one topic field must be updated" when the request supplies no fields other than the expected revision [news/topics.py:212-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L212-L213)
- BR-DOC-32: Rejected with "Entity IDs cannot be null; use an empty list to clear them" when the value is None [news/topics.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L242-L243)
- BR-DOC-33: Rejected with "Keywords cannot be null; use an empty list to clear them" when the value is None and the state is None [news/topics.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L234-L235)
- BR-DOC-34: Rejected with "Topic name cannot be null" when the value is None and the state is None [news/topics.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L220-L221)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Screens

- Remove tracked topic? [news/topic-settings.tsx:287-326](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/topic-settings.tsx#L287-L326)

#### Test Scenarios

- [Test Scenarios: Workspace knowledge document and graph management](fn-tests--cap-d6f06209) [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)



### UC-DOC-14: Save identity

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DOC-14 [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)
- Goal: Allow a user to save an identity change after confirming an alias removal, with the system validating the submitted topic fields before accepting the write. [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)
- Actors: Any authenticated user [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)
- Trigger: Any authenticated user chooses "Save identity" on Confirm alias removal [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)
- Confidence: inferred [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)

#### Preconditions

- Requires account write, workspace write. [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)

#### Main Flow

1. Any authenticated user chooses Save identity on the Confirm alias removal screen. [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)
2. The system checks that the submitted weight stays within its value limit. [news/types.ts:3-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L3-L3)
3. The system checks that keywords are not null, because an empty list is the only way to clear them. [news/topics.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L234-L235)
4. The system checks that the topic name is not null. [news/topics.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L220-L221)
5. The system checks that at least one topic field is being updated, not only the expected revision. [news/topics.py:212-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L212-L213)
6. The system checks the request limits: description at most 2000 characters, entity ids within the allowed item count, expected revision within its value limit, keywords within the allowed item count, name between 1 and 200 characters, and weight within its value limit. [news/topics.py:203-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L203-L203) [news/topics.py:205-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L205-L205)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "Keywords cannot be null; use an empty list to clear them". [news/topics.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L234-L235)
- If the condition is not met, the system shows "Topic name cannot be null". [news/topics.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L220-L221)
- If the condition is not met, the system shows "At least one topic field must be updated". [news/topics.py:212-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L212-L213)
- If the condition is not met, the system shows "Entity IDs cannot be null; use an empty list to clear them". [news/topics.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L242-L243)

#### Business Rules

- BR-DOC-03: Description must be at most 500 characters long [news/topics.py:203-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L203-L203)
- BR-DOC-05: Entity reference IDs may contain at most MAX_ENTITIES items [news/topics.py:205-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L205-L205)
- BR-DOC-08: Expected revision must be between 1 and 9007199254740991 [news/topics.py:201-201](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L201-L201)
- BR-DOC-12: Keywords (any match) may contain between 1 and MAX_KEYWORDS items [news/topics.py:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L204-L204)
- BR-DOC-16: Rule name must be between 1 and 160 characters long [news/topics.py:202-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L202-L202)
- BR-DOC-18: Rule name must be between 1 and 160 characters long [news/topics.py:202-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L202-L202)
- BR-DOC-23: Weight has a value limit [news/types.ts:3-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L3-L3)
- BR-DOC-25: Weight has a value limit [news/topics.py:207-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L207-L207)
- BR-DOC-31: Rejected with "At least one topic field must be updated" when the request supplies no fields other than the expected revision [news/topics.py:212-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L212-L213)
- BR-DOC-32: Rejected with "Entity IDs cannot be null; use an empty list to clear them" when the value is None [news/topics.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L242-L243)
- BR-DOC-33: Rejected with "Keywords cannot be null; use an empty list to clear them" when the value is None and the state is None [news/topics.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L234-L235)
- BR-DOC-34: Rejected with "Topic name cannot be null" when the value is None and the state is None [news/topics.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L220-L221)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Screens

- Confirm alias removal [knowledge/entity-detail-view.tsx:712-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail-view.tsx#L712-L729)

#### Test Scenarios

- [Test Scenarios: Workspace knowledge document and graph management](fn-tests--cap-d6f06209) [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)



### UC-DOC-15: Update onboarding topic

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DOC-15 [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)
- Goal: Let any authenticated user change an onboarding topic's details while the system rejects invalid or empty updates. [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)
- Actors: Any authenticated user [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)
- Trigger: Any authenticated user starts "Update onboarding topic" on Onboarding topics [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)
- Confidence: inferred [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)

#### Preconditions

- Requires account write, workspace write. [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)

#### Main Flow

1. Any authenticated user starts by toggling a topic on the Onboarding topics screen. [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)
2. The system checks that Weight has a value limit. [news/types.ts:3-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L3-L3)
3. The system checks that Keywords cannot be null; use an empty list to clear them. [news/topics.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L234-L235)
4. The system checks that Topic name cannot be null. [news/topics.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L220-L221)
5. The system checks that at least one topic field must be updated. [news/topics.py:212-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L212-L213)
6. The system checks the request against these limits: Description must be at most 2000 characters long; Entity ids may contain at most the maximum number of entities allowed; Expected revision has a value limit; Keywords may contain at most the maximum number of keywords allowed; Name must be at most 200 characters long; Name must be at least 1 characters long; Weight has a value limit. [news/topics.py:203-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L203-L203) [news/topics.py:205-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L205-L205)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "Keywords cannot be null; use an empty list to clear them". [news/topics.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L234-L235)
- If the condition is not met, the system shows "Topic name cannot be null". [news/topics.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L220-L221)
- If the condition is not met, the system shows "At least one topic field must be updated". [news/topics.py:212-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L212-L213)
- If the condition is not met, the system shows "Entity IDs cannot be null; use an empty list to clear them". [news/topics.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L242-L243)

#### Business Rules

- BR-DOC-03: Description must be at most 500 characters long [news/topics.py:203-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L203-L203)
- BR-DOC-05: Entity reference IDs may contain at most MAX_ENTITIES items [news/topics.py:205-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L205-L205)
- BR-DOC-08: Expected revision must be between 1 and 9007199254740991 [news/topics.py:201-201](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L201-L201)
- BR-DOC-12: Keywords (any match) may contain between 1 and MAX_KEYWORDS items [news/topics.py:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L204-L204)
- BR-DOC-16: Rule name must be between 1 and 160 characters long [news/topics.py:202-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L202-L202)
- BR-DOC-18: Rule name must be between 1 and 160 characters long [news/topics.py:202-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L202-L202)
- BR-DOC-23: Weight has a value limit [news/types.ts:3-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L3-L3)
- BR-DOC-25: Weight has a value limit [news/topics.py:207-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L207-L207)
- BR-DOC-31: Rejected with "At least one topic field must be updated" when the request supplies no fields other than the expected revision [news/topics.py:212-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L212-L213)
- BR-DOC-32: Rejected with "Entity IDs cannot be null; use an empty list to clear them" when the value is None [news/topics.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L242-L243)
- BR-DOC-33: Rejected with "Keywords cannot be null; use an empty list to clear them" when the value is None and the state is None [news/topics.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L234-L235)
- BR-DOC-34: Rejected with "Topic name cannot be null" when the value is None and the state is None [news/topics.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L220-L221)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Screens

- Onboarding topics [settings/onboarding-topics.tsx:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/onboarding-topics.tsx#L27-L27)

#### Test Scenarios

- [Test Scenarios: Workspace knowledge document and graph management](fn-tests--cap-d6f06209) [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43)



### UC-DOC-16: Upload chat attachment

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DOC-16 [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877)
- Goal: An authenticated user attaches a file to a chat so the assistant can use its contents. [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877)
- Actors: Any authenticated user [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877)
- Trigger: Any authenticated user starts "Upload chat attachment" on Use share gate [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877)
- Confidence: inferred [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877)

#### Main Flow

1. Any authenticated user starts uploading a chat attachment from the share gate screen. [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877)
2. The app sends the attachment to the chat attachment upload service. [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877)
3. The app may check whether the workspace has changed since the upload began. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The app may check again for a workspace change after receiving the reply. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks that the request does not break this rule: response.ok. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Postconditions

- The app sends the attachment to the chat attachment upload service. [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Screens

- Use share gate [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877)

#### Test Scenarios

- [Test Scenarios: Workspace knowledge document and graph management](fn-tests--cap-d6f06209) [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877)



### UC-DOC-01: Add topic

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DOC-01 [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34)
- Goal: Let a signed-in user add a tracked topic with validated name, description, keywords, linked entities and weight. [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34)
- Actors: Any authenticated user [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34)
- Trigger: Any authenticated user chooses "Add topic" on Remove tracked topic? [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34)
- Confidence: inferred [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34)

#### Preconditions

- Requires account write, workspace write. [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34)

#### Main Flow

1. Any authenticated user chooses Add topic. [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34)
2. The system checks the topic request for valid weight within its value limit, unique entity IDs, at most 50 keywords, and keywords of at most 100 characters each. [news/types.ts:3-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L3-L3) [news/types.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L18-L18)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the server response was successful. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
6. The system checks that the name is between 1 and 200 characters, the description is at most 2000 characters, keywords and entity IDs stay within their maximum counts, and the weight stays within its value limit. [news/topics.py:165-165](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L165-L165) [news/topics.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L167-L167)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-DOC-02: Description must be at most 500 characters long [news/topics.py:165-165](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L165-L165)
- BR-DOC-04: Entity reference IDs may contain at most MAX_ENTITIES items [news/topics.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L167-L167)
- BR-DOC-06: Entity reference IDs must be unique [news/types.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L18-L18)
- BR-DOC-10: Keywords (any match) must be at most 50 [news/types.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L18-L18) [dashboard/gadget-editor.tsx:171-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadget-editor.tsx#L171-L171)
- BR-DOC-11: Keywords (any match) may contain between 1 and MAX_KEYWORDS items [news/types.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L18-L18) [news/topics.py:166-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L166-L166)
- BR-DOC-15: Rule name must be between 1 and 160 characters long [news/topics.py:164-164](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L164-L164)
- BR-DOC-17: Rule name must be between 1 and 160 characters long [news/topics.py:164-164](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L164-L164)
- BR-DOC-23: Weight has a value limit [news/types.ts:3-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L3-L3)
- BR-DOC-24: Weight has a value limit [news/topics.py:169-169](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L169-L169)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Screens

- Remove tracked topic? [news/topic-settings.tsx:287-326](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/topic-settings.tsx#L287-L326)

#### Test Scenarios

- [Test Scenarios: Workspace knowledge document and graph management](fn-tests--cap-d6f06209) [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34)



### UC-DOC-02: Add confirmed alias

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DOC-02 [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34)
- Goal: The system validates the request. [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34)
- Actors: Any authenticated user [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34)
- Trigger: Any authenticated user chooses "Add confirmed alias" on Confirm alias removal [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34)
- Confidence: inferred [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34)

#### Preconditions

- Requires account write, workspace write. [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34)

#### Main Flow

1. Any authenticated user chooses Add confirmed alias on the Confirm alias removal screen. [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34)
2. The system checks the request so that the weight stays within its value limit, entity IDs are unique, keywords number no more than 50, and each keyword is at most 100 characters long. [news/types.ts:3-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L3-L3) [news/types.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L18-L18)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the response was successful before it returns the response body. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
6. The system validates the topic fields so that the description is at most 2000 characters, the number of entity IDs and keywords stays within the allowed maximums, the name is between 1 and 200 characters, and the weight stays within its value limit. [news/topics.py:165-165](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L165-L165) [news/topics.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L167-L167)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-DOC-02: Description must be at most 500 characters long [news/topics.py:165-165](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L165-L165)
- BR-DOC-04: Entity reference IDs may contain at most MAX_ENTITIES items [news/topics.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L167-L167)
- BR-DOC-06: Entity reference IDs must be unique [news/types.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L18-L18)
- BR-DOC-10: Keywords (any match) must be at most 50 [news/types.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L18-L18) [dashboard/gadget-editor.tsx:171-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadget-editor.tsx#L171-L171)
- BR-DOC-11: Keywords (any match) may contain between 1 and MAX_KEYWORDS items [news/types.ts:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L18-L18) [news/topics.py:166-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L166-L166)
- BR-DOC-15: Rule name must be between 1 and 160 characters long [news/topics.py:164-164](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L164-L164)
- BR-DOC-17: Rule name must be between 1 and 160 characters long [news/topics.py:164-164](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L164-L164)
- BR-DOC-23: Weight has a value limit [news/types.ts:3-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L3-L3)
- BR-DOC-24: Weight has a value limit [news/topics.py:169-169](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L169-L169)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Screens

- Confirm alias removal [knowledge/entity-detail-view.tsx:712-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail-view.tsx#L712-L729)

#### Test Scenarios

- [Test Scenarios: Workspace knowledge document and graph management](fn-tests--cap-d6f06209) [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34)



### UC-DOC-11: Update Document content

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DOC-11 [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370)
- Goal: An authenticated user updates the content of an existing Document in the workspace, provided the request and the workspace state are valid. [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370)
- Actors: Any authenticated user [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370)
- Trigger: Any authenticated user starts "Update Document content" on the screen [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370)
- Confidence: inferred [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370)

#### Preconditions

- Requires workspace write. [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370)

#### Main Flow

1. An authenticated user starts updating the content of a Document. [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the content passes its custom check, the expected version is at least 1, the account ID is at least 1, and a session digest is present. [documents/schemas.py:714-714](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L714-L714) [documents/schemas.py:707-707](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L707-L707)
5. The system writes the update to the Document. [documents/routes.py:588-588](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L588-L588)
6. The system checks that the Document exists and reports that the Document was not found if it does not. [documents/routes.py:598-599](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L598-L599)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the condition is not met, the system shows "Authentication required". [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- If the condition is not met, the system shows "Document not found". [documents/routes.py:598-599](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L598-L599)

#### Postconditions

- The system writes the update to the Document. [documents/routes.py:588-588](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L588-L588)

#### Business Rules

- BR-DOC-01: Chat message exceeds the export content bound [chat/schemas.py:637-638](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L637-L638) [documents/schemas.py:714-714](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L714-L714)
- BR-DOC-09: Expected version must be at least 1 [documents/schemas.py:707-707](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L707-L707)
- BR-DOC-26: Rejected with "Document not found" when the document is None; states None [documents/routes.py:598-599](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L598-L599)
- BR-GEN-08: Cloudflare account ID (32 hex characters) must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2107: Rejected with "Authentication required" when the current session is not an authenticated session, the account is not an account read record, the identifiers are missing, or the first identifier does not equal the account's identifier; states: None [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-2244: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid workspace identifier, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-2930: Rejected with "A valid source ID and positive generation are required" when a source identifier is provided but it is not a valid UUID, or the source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2935: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and is either not an integer or is less than or equal to zero, with state None or owner, for roles owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3163: Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3164: Rejected with "A positive actor ID is required" when the acting user ID is not an integer or is 0 or less [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3168: Rejected with "A valid workspace owner is required" when the workspace owner user ID is not an integer or is 0 or less while the state is owner [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-677: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)

#### Test Scenarios

- [Test Scenarios: Workspace knowledge document and graph management](fn-tests--cap-d6f06209) [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370)



### UC-DOC-09: Mark media document read

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DOC-09 [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332)
- Goal: Let an authenticated user record read, bookmarked, or dismissed state for a document in the media collection. [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332)
- Actors: Any authenticated user [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332)
- Trigger: Any authenticated user chooses "Mark read" on Media collection [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332)
- Confidence: inferred [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332)

#### Main Flow

1. Any authenticated user chooses Mark read on the Media collection screen. [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that at least one interaction state (read, bookmarked, or dismissed) is supplied. [documents/schemas.py:649-650](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L649-L650)
4. The system checks that the account ID is at least 1 and that a session digest is present. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
5. The system checks that the request does not break this rule: Document version is stale or unavailable. [documents/routes.py:346-347](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L346-L347)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "At least one interaction state is required". [documents/schemas.py:649-650](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L649-L650)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the condition is not met, the system shows "Authentication required". [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- If the condition is not met, the system shows "Document version is stale or unavailable". [documents/routes.py:346-347](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L346-L347)

#### Business Rules

- BR-DOC-29: Rejected with "Document version is stale or unavailable" when the mark read (Media collection) or bookmark (Video panel) result is missing, in the None, stale, or unavailable state [documents/routes.py:346-347](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L346-L347)
- BR-DOC-30: Rejected with "At least one interaction state is required" when none of the read, bookmarked, or dismissed flags is provided [documents/schemas.py:649-650](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L649-L650)
- BR-GEN-08: Cloudflare account ID (32 hex characters) must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2107: Rejected with "Authentication required" when the current session is not an authenticated session, the account is not an account read record, the identifiers are missing, or the first identifier does not equal the account's identifier; states: None [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-2244: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid workspace identifier, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-2930: Rejected with "A valid source ID and positive generation are required" when a source identifier is provided but it is not a valid UUID, or the source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2935: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and is either not an integer or is less than or equal to zero, with state None or owner, for roles owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3163: Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3164: Rejected with "A positive actor ID is required" when the acting user ID is not an integer or is 0 or less [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3168: Rejected with "A valid workspace owner is required" when the workspace owner user ID is not an integer or is 0 or less while the state is owner [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-677: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)

#### Screens

- Media collection [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332)

#### Test Scenarios

- [Test Scenarios: Workspace knowledge document and graph management](fn-tests--cap-d6f06209) [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332)



### UC-DOC-10: Bookmark a Video panel document

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DOC-10 [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332)
- Goal: An authenticated user marks a document version from the Video panel as bookmarked, with the change recorded only when the request is valid and the version is current. [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332)
- Actors: Any authenticated user [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332)
- Trigger: Any authenticated user chooses "Bookmark" on Video panel [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332)
- Confidence: inferred [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332)

#### Main Flow

1. An authenticated user chooses Bookmark in the Video panel. [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that at least one interaction state (read, bookmarked, or dismissed) is provided. [documents/schemas.py:649-650](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L649-L650)
4. The system checks that the account ID is at least 1 and that a session digest is provided. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
5. The system checks that the request does not break this rule: Document version is stale or unavailable. [documents/routes.py:346-347](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L346-L347)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If no interaction state is provided, the system rejects the request with "At least one interaction state is required". [documents/schemas.py:649-650](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L649-L650)
- If the actor ID is not a positive whole number, the system rejects the request with "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the membership revision is not a positive whole number, the system rejects the request with "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the workspace ID is invalid or any membership or configuration revision is not a positive whole number, the system rejects the request with "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the workspace ID is invalid, the system rejects the request with "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the actor ID is not a positive whole number, the system rejects the request with "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If only one of source identity or source generation is supplied, the system rejects the request with "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the source ID is invalid or the source generation is not a positive whole number, the system rejects the request with "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the session, account, or ownership check fails, the system rejects the request with "Authentication required". [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- If the condition is not met, the system shows "Document version is stale or unavailable". [documents/routes.py:346-347](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L346-L347)

#### Business Rules

- BR-DOC-29: Rejected with "Document version is stale or unavailable" when the mark read (Media collection) or bookmark (Video panel) result is missing, in the None, stale, or unavailable state [documents/routes.py:346-347](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L346-L347)
- BR-DOC-30: Rejected with "At least one interaction state is required" when none of the read, bookmarked, or dismissed flags is provided [documents/schemas.py:649-650](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L649-L650)
- BR-GEN-08: Cloudflare account ID (32 hex characters) must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2107: Rejected with "Authentication required" when the current session is not an authenticated session, the account is not an account read record, the identifiers are missing, or the first identifier does not equal the account's identifier; states: None [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-2244: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid workspace identifier, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-2930: Rejected with "A valid source ID and positive generation are required" when a source identifier is provided but it is not a valid UUID, or the source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2935: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and is either not an integer or is less than or equal to zero, with state None or owner, for roles owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3163: Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3164: Rejected with "A positive actor ID is required" when the acting user ID is not an integer or is 0 or less [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3168: Rejected with "A valid workspace owner is required" when the workspace owner user ID is not an integer or is 0 or less while the state is owner [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-677: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)

#### Screens

- Video panel [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332)

#### Test Scenarios

- [Test Scenarios: Workspace knowledge document and graph management](fn-tests--cap-d6f06209) [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332)



### UC-DOC-17: Refresh document list

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DOC-17 [knowledge/api.ts:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L273-L273)
- Goal: not stated [knowledge/api.ts:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L273-L273)
- Actors: Any authenticated user [knowledge/api.ts:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L273-L273)
- Trigger: Any authenticated user chooses "Refresh document list" on Knowledge document list [knowledge/api.ts:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L273-L273)
- Confidence: inferred [knowledge/api.ts:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L273-L273)

#### Main Flow

1. Any authenticated user opens Knowledge document list and chooses "Refresh document list". [knowledge/api.ts:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L273-L273)
2. The system calls GET /api/v1/documents. [knowledge/api.ts:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L273-L273)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks that the request does not break this rule: response.ok. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Screens

- Knowledge document list [knowledge/document-list.tsx:20-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/document-list.tsx#L20-L55)

#### Test Scenarios

- [Test Scenarios: Workspace knowledge document and graph management](fn-tests--cap-d6f06209) [knowledge/api.ts:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L273-L273)



### UC-DOC-20: get chat attachment

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DOC-20 [chat/api.ts:887-887](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L887-L887)
- Goal: not stated [chat/api.ts:887-887](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L887-L887)
- Actors: Any authenticated user [chat/api.ts:887-887](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L887-L887)
- Trigger: Any authenticated user starts "get chat attachment" on Use share gate [chat/api.ts:887-887](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L887-L887)
- Confidence: inferred [chat/api.ts:887-887](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L887-L887)

#### Main Flow

1. Any authenticated user starts "get chat attachment" on Use share gate. [chat/api.ts:887-887](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L887-L887)
2. The system calls GET /api/v1/documents/chat-attachments/{documentId}. [chat/api.ts:887-887](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L887-L887)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks that the request does not break this rule: response.ok. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Screens

- Use share gate [chat/api.ts:887-887](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L887-L887)

#### Test Scenarios

- [Test Scenarios: Workspace knowledge document and graph management](fn-tests--cap-d6f06209) [chat/api.ts:887-887](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L887-L887)



### UC-DOC-18: list gadget document projections

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DOC-18 [knowledge/api.ts:321-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L321-L321)
- Goal: not stated [knowledge/api.ts:321-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L321-L321)
- Actors: Any authenticated user [knowledge/api.ts:321-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L321-L321)
- Trigger: Any authenticated user starts "list gadget document projections" on Text panel [knowledge/api.ts:321-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L321-L321)
- Confidence: inferred [knowledge/api.ts:321-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L321-L321)

#### Preconditions

- Requires workspace observer read. [knowledge/api.ts:321-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L321-L321)

#### Main Flow

1. Any authenticated user starts "list gadget document projections" on Text panel. [knowledge/api.ts:321-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L321-L321)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: response.ok. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system validates the request. [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)

#### Business Rules

- BR-DOC-13: Language must match the required format [documents/routes.py:258-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L258-L258) [providers/media_movie_sources.py:129-129](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movie_sources.py#L129-L129)
- BR-DOC-14: Min_rating must be a finite number between 0 and 100 [dashboard/schemas.py:147-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L147-L147) [dashboard/gadget-editor-model.ts:334-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadget-editor-model.ts#L334-L334)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-219: Gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-GEN-2244: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid workspace identifier, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-3163: Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3168: Rejected with "A valid workspace owner is required" when the workspace owner user ID is not an integer or is 0 or less while the state is owner [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-335: Timeline export kind or limit is invalid [chat/db_query.py:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/db_query.py#L142-L142) [news/schemas.py:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L20-L20)
- BR-GEN-603: Allowed sources may contain between 1 and 32 items [tools/mcp_schemas.py:295-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L295-L295) [news/schemas.py:14-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L14-L14)
- BR-GEN-604: Allowed sources may contain between 1 and 32 items [dashboard/schemas.py:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L809-L809) [observations/schemas.py:59-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L59-L59)

#### Screens

- Text panel [gadgets/text-panel.tsx:30-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/text-panel.tsx#L30-L95)

#### Test Scenarios

- [Test Scenarios: Workspace knowledge document and graph management](fn-tests--cap-d6f06209) [knowledge/api.ts:321-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L321-L321)



### UC-DOC-19: get topic

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DOC-19 [news/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L29-L29)
- Goal: not stated [news/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L29-L29)
- Actors: Any authenticated user [news/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L29-L29)
- Trigger: Any authenticated user starts "get topic" on the screen [news/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L29-L29)
- Confidence: inferred [news/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L29-L29)

#### Preconditions

- Requires account, owner workspace read. [news/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L29-L29)

#### Main Flow

1. Any authenticated user starts "get topic" on the screen. [news/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L29-L29)
2. The system validates the request. [news/types.ts:3-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L3-L3)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks that the request does not break this rule: response.ok. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-DOC-23: Weight has a value limit [news/types.ts:3-3](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/types.ts#L3-L3)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Test Scenarios

- [Test Scenarios: Workspace knowledge document and graph management](fn-tests--cap-d6f06209) [news/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L29-L29)



## Screens

| Screen | Route |
|---|---|
| Remove tracked topic? [news/topic-settings.tsx:287-326](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/topic-settings.tsx#L287-L326) | — |
| Feed gadget [gadgets/feed-gadget.tsx:66-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/feed-gadget.tsx#L66-L96) | — |
| Knowledge document list [knowledge/document-list.tsx:20-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/document-list.tsx#L20-L55) | — |
| Text panel [gadgets/text-panel.tsx:30-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/text-panel.tsx#L30-L95) | — |
| Use share gate  | — |

## Data

- Document [documents/models.py:31-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/models.py#L31-L95)

## Rules

The business rules of this feature are listed in [Business Rules: Workspace knowledge document and graph management](fn-rules--cap-d6f06209) [chat/schemas.py:637-638](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L637-L638) [documents/schemas.py:714-714](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L714-L714).

## Traceability

| Use case | Code |
|---|---|
| UC-DOC-06 | `list_documents` [documents/routes.py:215-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L215-L216) |
| UC-DOC-07 | `list_provider_snapshots` [documents/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L165-L166) |
| UC-DOC-03 | `create_document` [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352) |
| UC-DOC-08 | `read_provider_snapshots` [documents/routes.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L143-L144) |
| UC-DOC-04 | `deleteDocument` [knowledge/api.ts:378-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L378-L378) |
| UC-DOC-05 | `deleteTopic` [news/api.ts:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L52-L52) |
| UC-DOC-12 | `updateDocument` [knowledge/api.ts:362-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L362-L362) |
| UC-DOC-13 | `updateTopic` [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) |
| UC-DOC-14 | `updateTopic` [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) |
| UC-DOC-15 | `updateTopic` [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) |
| UC-DOC-16 | `uploadChatAttachment` [chat/api.ts:877-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L877-L877) |
| UC-DOC-01 | `createTopic` [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34) |
| UC-DOC-02 | `createTopic` [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34) |
| UC-DOC-11 | `updateContent` [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) |
| UC-DOC-09 | `setGadgetDocumentInteraction` [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) |
| UC-DOC-10 | `setGadgetDocumentInteraction` [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) |
| UC-DOC-17 | — [knowledge/api.ts:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L273-L273) |
| UC-DOC-20 | — [chat/api.ts:887-887](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L887-L887) |
| UC-DOC-18 | — [knowledge/api.ts:321-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L321-L321) |
| UC-DOC-19 | — [news/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L29-L29) |
