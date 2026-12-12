# Connect and manage external data sources

## What It Is For

Ownership, revision, and authorization are checked before any connection is made. [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781) A Google account can be connected for a workspace data source, and a Reddit account can be linked through a validated, recorded approval attempt. [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781) [sources/api.ts:822-823](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L822-L823) They can create an HTTP header credential from the credential screen, replace its value later, and remove stored credentials that are no longer needed. [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249) [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277) Requests are rejected when the source or its setup revision is stale, or when the connection does not match what was expected. [connectors/routes.py:367-380](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L367-L380) [connectors/mcp.py:511-512](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L511-L512) Requests are also refused when the collector's access has been revoked, and when the safety boundary check cannot find a valid record. [connectors/mcp.py:570-573](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L570-L573) [connectors/mcp.py:636-648](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L636-L648) Each collection run uses a network capacity slot that is updated as work proceeds. [connectors/routes.py:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L331-L332)

## Who Uses It

- browser.owner_principal
- External client
- Timer

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-MEMO-07 | [Remove a connector's provider credential](fn-uc--UC-MEMO-07) | command | External client [_routes/activation.py:702-703](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L702-L703) |
| UC-MEMO-04 | GET /api/v1/exports/{output_format} | command | External client [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353) |
| UC-MEMO-02 | [Collect data from an MCP source for an external client](fn-uc--UC-MEMO-02) | command | External client [connectors/routes.py:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L331-L332) |
| UC-MEMO-06 | [PUT /{source_id}/credentials/native-rest ConnectorRestCredential](fn-uc--UC-MEMO-06) | command | External client [_routes/activation.py:1196-1197](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L1196-L1197) |
| UC-MEMO-03 | Delete a credential | command | Any authenticated user [connectors/credentials.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L297-L298) |
| UC-MEMO-05 | Read Memory Privacy Settings | command | Any authenticated user [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851) |
| UC-MEMO-08 | Rotate HTTP header credential | command | Any authenticated user [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277) |
| UC-MEMO-09 | Connect an API to a source | command | Any authenticated user [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781) |
| UC-MEMO-10 | Connect Google account to workspace | command | Any authenticated user [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781) |
| UC-MEMO-11 | Add source to the datasource picker | command | Any authenticated user [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781) |
| UC-MEMO-12 | Connect Reddit account | command | Any authenticated user [sources/api.ts:822-823](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L822-L823) |
| UC-MEMO-01 | Create HTTP header | command | Any authenticated user [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249) |
| UC-MEMO-13 | Update memory privacy settings | command | Any authenticated user [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856) |
| UC-MEMO-14 | account deletion intro | query | Any authenticated user [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52) |

### UC-MEMO-04: GET /api/v1/exports/{output_format}

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEMO-04 [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353)
- Goal: The system checks that the request does not break this rule: A positive membership revision is required. [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353)
- Actors: External client [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353)
- Trigger: GET /api/v1/exports/{output_format} [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353)
- Confidence: inferred [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353)

#### Preconditions

- Requires account, default workspace read. [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353)

#### Main Flow

1. The external client requests a workspace data export in the chosen output format. [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353)
2. The requested output format identifier is checked against the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the acting user identifier is a positive integer. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
4. The system checks that the request does not break this rule: A valid workspace and membership role are required. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
5. The system checks that the membership revision is a positive integer. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)

#### Alternative and Exception Flows

- The request is refused with the message "A positive actor ID is required" when the actor ID is not a positive integer. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- The request is refused with the message "A positive membership revision is required" when the membership revision is not a positive integer. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Export actor does not match the workspace owner". [export/routes.py:281-284](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L281-L284)
- If the condition is not met, the system shows "Owner export exceeded its declared page bound". [export/routes.py:183-186](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L183-L186)
- The export is refused with the message "Export exceeds the 32 MiB download bound" when the accumulated records exceed 32 MiB. [export/routes.py:190-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L190-L193)
- The export is refused with the message "Export contains too many records for one bounded download" when the records or fences exceed 100_000. [export/routes.py:196-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L196-L199)
- If the condition is not met, the system shows "Rendered export exceeds the 32 MiB download bound". [export/routes.py:330-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L330-L333)

#### Business Rules

- BR-DAS2-07: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-262: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3655: Account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Email address must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-MEMO-04: Rejected with "Export exceeds the 32 MiB download bound" when the first byte budget entry is greater than the maximum export bytes limit [export/routes.py:190-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L190-L193)
- BR-MEMO-12: Rejected with "Rendered export exceeds the 32 MiB download bound" when the content is larger than the maximum allowed export size in bytes [export/routes.py:330-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L330-L333)
- BR-MEMO-13: Rejected with "Export contains too many records for one bounded download" when the export is requested for an output format and the number of records exceeds 100,000 or the number of fences exceeds 100,000 [export/routes.py:196-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L196-L199)
- BR-MEMO-17: Rejected with "Owner export exceeded its declared page bound" [export/routes.py:183-186](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L183-L186)
- BR-MEMO-29: Rejected with "Export actor does not match the workspace owner" [export/routes.py:281-284](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L281-L284)

#### Test Scenarios

- [Test Scenarios: Connect and manage external data sources](fn-tests--cap-d00df085) [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353)



### UC-MEMO-03: Delete a credential

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEMO-03 [connectors/credentials.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L297-L298)
- Goal: An authenticated user removes a stored credential from the system. [connectors/credentials.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L297-L298)
- Actors: Any authenticated user [connectors/credentials.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L297-L298)
- Trigger: Any authenticated user starts "Delete a credential" on the screen [connectors/credentials.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L297-L298)
- Confidence: inferred [connectors/credentials.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L297-L298)

#### Main Flow

1. An authenticated user starts the delete action. [connectors/credentials.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L297-L298)
2. The system sends a request to the credential service to delete the selected credential. [connectors/credentials.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L297-L298)

#### Postconditions

- The system sends a request to the credential service to delete the selected credential. [connectors/credentials.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L297-L298)

#### Test Scenarios

- [Test Scenarios: Connect and manage external data sources](fn-tests--cap-d00df085) [connectors/credentials.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L297-L298)



### UC-MEMO-05: Read Memory Privacy Settings

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEMO-05 [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851)
- Goal: Let any authenticated user retrieve their memory privacy configuration, with the request checked for staleness and valid input before the settings are returned. [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851)
- Actors: Any authenticated user [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851)
- Trigger: Any authenticated user starts "Read Memory Privacy Settings" on the screen [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851)
- Side effects (conditional): Replay Position, ReplayRecord [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851)
- Confidence: inferred [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851)

> Note: +20 more in the rule catalogue [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851)

#### Preconditions

- Requires account, default workspace read. [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851)

#### Main Flow

1. Any authenticated user starts the get memory privacy config request for Memory Privacy Settings. [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851)
2. The system checks that the request does not break this rule: is stale(); response.ok; Connector state must be at most 48 characters long; Generation must be at least 1; Floor sequence must be at least 1; Sequence must be at least 0. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system creates the Memory Privacy Settings record. [memory/_service.py:699-707](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L699-L707)
4. The system recalculates excess, final sequence, floor. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
5. The system may create, delete, or update the Replay Position and Replay Record. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- The system rejects the request with the message “A valid workspace ID is required” when the workspace ID is not a valid identifier. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- The system rejects the request with the message “A positive actor ID is required” when the actor ID is not a positive whole number. [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- The system rejects the request with the message “A positive membership revision is required” when the membership revision is not a positive whole number. [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- The system rejects the request with the message “Source identity and generation must be supplied together” when only one of the source identity and source generation is provided. [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- The system rejects the request with the message “A valid source ID and positive generation are required” when the source ID is invalid or the source generation is not a positive whole number. [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- The system rejects the request with the message “A positive actor ID is required” when the user ID is not a positive whole number. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- The system rejects the request with the message “A valid workspace and positive revisions are required” when the workspace ID is invalid or any membership or configuration revision is not a positive whole number. [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "An explicit &lt;label&gt; scope is required". [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- If the condition is not met, the system shows "Workspace owner required". [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- The system rejects the request with the message “Admin workspace access is read-only” when an admin read-only workspace scope is used on a locked workspace. [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)

#### Postconditions

- The system creates the Memory Privacy Settings record. [memory/_service.py:699-707](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L699-L707)
- The system may create, delete, or update the Replay Position and Replay Record. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1365: Rejected when the excess count is greater than the maximum replay batch size or the remaining count is below zero [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)
- BR-GEN-1418: Rejected when the final sequence is greater than or equal to the maximum replay sequence [realtime/service.py:661-662](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L661-L662)
- BR-GEN-1419: Rejected when the final total is negative or exceeds the maximum instance replay events, or the writer's sequence minus its floor sequence plus one is negative or exceeds the maximum replay events [realtime/service.py:887-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L887-L893)
- BR-GEN-1471: Rejected when the replay head sequence is negative or exceeds the maximum replay sequence, or the floor sequence is below 1 or above the head sequence plus 1, or the event count exceeds the maximum replay events, or the epoch is wrong, or the event count does not equal the number of events from the floor sequence through the head sequence inclusive, or events are present and the first or last event does not match the floor sequence or head sequence [realtime/service.py:591-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L591-L601)
- BR-GEN-1536: Rejected with "A typed replay scope is required" when the request scope is not a workspace context or an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1541: Rejected with "An explicit &lt;label&gt; scope is required" when the request scope is not one of the allowed scopes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1544: Rejected with "Workspace owner required" [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1546: Rejected with "Private replay requires a typed owner scope" [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-1647: Rejected with "Replay batch exceeds its event limit" when the number of drafts exceeds the maximum replay batch size [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- BR-GEN-1780: Rejected with "Replay event exceeds its byte limit" when the UTF-8 encoded serialized event is larger than the maximum allowed replay event size [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- BR-GEN-2004: Rejected when the requested capability is not available [realtime/service.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L729-L730)
- BR-GEN-2115: Rejected with "A typed replay draft is required" when the draft is not a source, ingestion, knowledge, or dashboard change [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- BR-GEN-2125: Rejected with "invariant violated: unexpected type for flag" when the flag is a boolean value [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)
- BR-GEN-223: Generation must be at least 1 [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73)
- BR-GEN-2244: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid workspace identifier, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2500: Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-2930: Rejected with "A valid source ID and positive generation are required" when a source identifier is provided but it is not a valid UUID, or the source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2935: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and is either not an integer or is less than or equal to zero, with state None or owner, for roles owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3148: Rejected with "Actual configured flag and original access fence are required" when the multi-workspace setting is not a boolean value or the access fence is not an access fence instance [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- BR-GEN-3163: Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3164: Rejected with "A positive actor ID is required" when the acting user ID is not an integer or is 0 or less [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3168: Rejected with "A valid workspace owner is required" when the workspace owner user ID is not an integer or is 0 or less while the state is owner [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3239: Rejected when the victim count is less than the allocation for that key [realtime/service.py:785-786](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L785-L786)
- BR-GEN-3270: Rejected with "Replay draft principal does not match admission" when any draft field differs from the value the principal supplies for that field [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- BR-GEN-3541: When any of the listed operations succeeds, the affected record is set to the state deleted. [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666)
- BR-GEN-3546: The calculation applies to every operation listed in its applies_to scope. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659)
- BR-GEN-3548: The calculation applies to every operation listed in its applies_to scope and tracks the history state. [github/sync.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/sync.py#L101-L101) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
- BR-GEN-3672: Floor sequence must be at least 1 [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228)
- BR-GEN-572: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-826: Rejected when the smallest replay event number is below zero, or the total number of instance replay events is greater than the maximum allowed instance replay events [realtime/service.py:566-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L566-L567)
- BR-GEN-86: Connector state must be at most 48 characters long [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75)
- BR-GEN-899: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or the access fence's user differs from the actor, or the access fence's membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-914: Rejected with "Workspace access fence changed" when the actual access fence differs from the access fence [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-GEN-918: Rejected with "Admin workspace access is read-only" when the workspace is locked with admin read-only access and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-MEMO-07: Rejected with "invariant violated: fence must not be None" when the fence is None, with state None [core/publication.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/publication.py#L73-L74) [memory/_service.py:697-698](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L697-L698)

#### Test Scenarios

- [Test Scenarios: Connect and manage external data sources](fn-tests--cap-d00df085) [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851)

#### Open Questions

- +20 more in the rule catalogue [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851)



### UC-MEMO-08: Rotate HTTP header credential

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEMO-08 [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277)
- Goal: An authenticated user replaces the value of an HTTP header credential stored in the external automation platform. [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277)
- Actors: Any authenticated user [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277)
- Trigger: Any authenticated user starts "Rotate HTTP header credential" on Drive credential operation [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277)
- Confidence: inferred [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277)

#### Main Flow

1. Any authenticated user starts rotating an HTTP header credential from the credential operation screen. [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277)
2. The system sends the credential's new name, type and header value to the external automation platform to update the stored credential. [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277)
3. The system checks that the request does not break this rule: Credential update outcome is unknown. [connectors/credentials.py:285-286](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L285-L286)
4. The system checks that the request does not break this rule: n8n rejected credential update. [connectors/credentials.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L287-L288)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "Credential update outcome is unknown". [connectors/credentials.py:285-286](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L285-L286)
- If the condition is not met, the system shows "n8n rejected credential update". [connectors/credentials.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L287-L288)

#### Postconditions

- The system sends the credential's new name, type and header value to the external automation platform to update the stored credential. [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277)

#### Business Rules

- BR-MEMO-21: Rejected with "n8n rejected credential update" when the response is an error, with state rejected [connectors/credentials.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L287-L288)
- BR-MEMO-22: Rejected with "Credential update outcome is unknown" when the status code of the rotate HTTP header response is 408, or is 500 or higher [connectors/credentials.py:285-286](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L285-L286)

#### Screens

- Drive credential operation [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277)

#### Test Scenarios

- [Test Scenarios: Connect and manage external data sources](fn-tests--cap-d00df085) [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277)



### UC-MEMO-09: Connect an API to a source

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEMO-09 [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)
- Goal: A signed-in user links an external API to a source so that its data can be collected under the workspace's authorization and quota rules. [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)
- Actors: Any authenticated user [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)
- Trigger: Any authenticated user chooses "Connect an API" on Source list [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)
- Side effects (conditional): Replay Position, ReplayRecord [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)
- Confidence: inferred [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)

> Note: +21 more in the rule catalogue [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)

#### Preconditions

- Requires account write, workspace write. [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)

#### Main Flow

1. The user chooses Connect an API from the Source list. [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)
2. The system checks that the expected revision and expected source generation are at least 1, that the connector provider exists, that the account ID is at least 1, that a session digest is provided, that the GitHub source configuration and connector credential ownership have not changed, that the connector state is at most 48 characters long, that the generation and floor sequence are at least 1, and that the sequence is at least 0; if a check fails, the user is asked to reload before connecting. [connectors/oauth_routes.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L68-L68) [connectors/oauth_routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L67-L67)
3. The system reads the existing Connector OAuth Grant. [connectors/oauth_routes.py:358-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L358-L358)
4. The system creates a new Connector OAuth Authorization Attempt. [connectors/oauth_routes.py:392-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L392-L392)
5. The system recalculates excess, final sequence, floor. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
6. The system may create, delete, or update the Replay Position and the Replay Record. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "Google connector authorization is unavailable". [connectors/oauth_routes.py:140-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L140-L158)
- Connector provider not found is returned when the requested provider is not among the supported providers. [connectors/oauth_routes.py:341-342](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L341-L342)
- A valid workspace ID is required when the workspace ID is not a valid UUID. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- A positive actor ID is required when the actor ID is not a positive whole number. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- A positive membership revision is required when the membership revision is not a positive whole number. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace owner required". [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- A valid workspace and positive revisions are required when the workspace ID is invalid or the membership or configuration revision is not a positive whole number. [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- A positive actor ID is required when the actor ID is not a positive whole number. [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- Source identity and generation must be supplied together when only one of the source ID and source generation is given. [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- A valid source ID and positive generation are required when the source ID is not a valid UUID or the source generation is not a positive whole number. [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)

#### Postconditions

- The system creates a new Connector OAuth Authorization Attempt. [connectors/oauth_routes.py:392-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L392-L392)
- The system may create, delete, or update the Replay Position and the Replay Record. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

- BR-GEN-08: Cloudflare account ID (32 hex characters) must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
- BR-GEN-1365: Rejected when the excess count is greater than the maximum replay batch size or the remaining count is below zero [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)
- BR-GEN-1418: Rejected when the final sequence is greater than or equal to the maximum replay sequence [realtime/service.py:661-662](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L661-L662)
- BR-GEN-1419: Rejected when the final total is negative or exceeds the maximum instance replay events, or the writer's sequence minus its floor sequence plus one is negative or exceeds the maximum replay events [realtime/service.py:887-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L887-L893)
- BR-GEN-1471: Rejected when the replay head sequence is negative or exceeds the maximum replay sequence, or the floor sequence is below 1 or above the head sequence plus 1, or the event count exceeds the maximum replay events, or the epoch is wrong, or the event count does not equal the number of events from the floor sequence through the head sequence inclusive, or events are present and the first or last event does not match the floor sequence or head sequence [realtime/service.py:591-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L591-L601)
- BR-GEN-1536: Rejected with "A typed replay scope is required" when the request scope is not a workspace context or an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1544: Rejected with "Workspace owner required" [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1546: Rejected with "Private replay requires a typed owner scope" [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-1647: Rejected with "Replay batch exceeds its event limit" when the number of drafts exceeds the maximum replay batch size [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- BR-GEN-1780: Rejected with "Replay event exceeds its byte limit" when the UTF-8 encoded serialized event is larger than the maximum allowed replay event size [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- BR-GEN-184: Expected revision must be between 1 and 9007199254740991 [connectors/oauth_routes.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L76-L76) [connectors/oauth_routes.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L68-L68)
- BR-GEN-1891: Rejected with "Google connector authorization is unavailable" when the Google client id, client secret or key is missing, the callback scheme, path, query, fragment or credentials are invalid, the origin does not match, or a non-https callback is used outside development; state unavailable [connectors/oauth_routes.py:140-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L140-L158)
- BR-GEN-2004: Rejected when the requested capability is not available [realtime/service.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L729-L730)
- BR-GEN-2107: Rejected with "Authentication required" when the current session is not an authenticated session, the account is not an account read record, the identifiers are missing, or the first identifier does not equal the account's identifier; states: None [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-2115: Rejected with "A typed replay draft is required" when the draft is not a source, ingestion, knowledge, or dashboard change [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- BR-GEN-223: Generation must be at least 1 [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73)
- BR-GEN-2244: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid workspace identifier, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2628: Rejected with "Connector provider not found" when the provider is not among the permitted provider scopes [connectors/oauth_routes.py:341-342](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L341-L342) [connectors/oauth_routes.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L916-L917)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-2861: Rejected with "Workspace owner required" [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2930: Rejected with "A valid source ID and positive generation are required" when a source identifier is provided but it is not a valid UUID, or the source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2935: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and is either not an integer or is less than or equal to zero, with state None or owner, for roles owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3148: Rejected with "Actual configured flag and original access fence are required" when the multi-workspace setting is not a boolean value or the access fence is not an access fence instance [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- BR-GEN-3163: Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3164: Rejected with "A positive actor ID is required" when the acting user ID is not an integer or is 0 or less [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3168: Rejected with "A valid workspace owner is required" when the workspace owner user ID is not an integer or is 0 or less while the state is owner [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3239: Rejected when the victim count is less than the allocation for that key [realtime/service.py:785-786](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L785-L786)
- BR-GEN-3270: Rejected with "Replay draft principal does not match admission" when any draft field differs from the value the principal supplies for that field [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- BR-GEN-3349: Rejected with "Connector source not found" when the source is missing, its provider is not one of the supported providers, its status is not one of the allowed statuses, the source fence is missing, or the row is missing [connectors/oauth_routes.py:315-324](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L315-L324)
- BR-GEN-3541: When any of the listed operations succeeds, the affected record is set to the state deleted. [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666)
- BR-GEN-3546: The calculation applies to every operation listed in its applies_to scope. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659)
- BR-GEN-3548: The calculation applies to every operation listed in its applies_to scope and tracks the history state. [github/sync.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/sync.py#L101-L101) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
- BR-GEN-3672: Floor sequence must be at least 1 [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228)
- BR-GEN-572: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227)
- BR-GEN-677: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-826: Rejected when the smallest replay event number is below zero, or the total number of instance replay events is greater than the maximum allowed instance replay events [realtime/service.py:566-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L566-L567)
- BR-GEN-86: Connector state must be at most 48 characters long [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75)
- BR-GEN-899: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or the access fence's user differs from the actor, or the access fence's membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-914: Rejected with "Workspace access fence changed" when the actual access fence differs from the access fence [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-MEMO-01: Expected source generation must be at least 1 [connectors/oauth_routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L67-L67) [connectors/reddit_oauth_routes.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L62-L62)
- BR-MEMO-10: Rejected with "Connector credential ownership changed; reload before connecting" when the grant provider differs from the provider, its workspace differs from the scope workspace, or its owner differs from the owner [connectors/oauth_routes.py:359-367](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L359-L367)
- BR-MEMO-24: Rejected with "A GitHub source configuration changed" when no matching record is found, or its desired revision differs from the item's configuration revision [_routes/peers.py:356-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L356-L358)
- BR-MEMO-33: Rejected with "Connector configuration changed; reload before connecting" when the source generation is not the expected source generation in the payload, or the row's desired revision is not the expected revision in the payload [connectors/reddit_oauth_routes.py:453-459](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L453-L459) [_routes/peers.py:356-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L356-L358)

#### Screens

- Source list [sources/source-list.tsx:411-446](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/source-list.tsx#L411-L446)

#### Test Scenarios

- [Test Scenarios: Connect and manage external data sources](fn-tests--cap-d00df085) [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)

#### Open Questions

- +21 more in the rule catalogue [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)



### UC-MEMO-10: Connect Google account to workspace

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEMO-10 [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)
- Goal: Let a signed-in user start a secure Google connection for a workspace data source. [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)
- Actors: Any authenticated user [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)
- Trigger: Any authenticated user chooses "Connect Google" on Google connect [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)
- Side effects (conditional): Replay Position, ReplayRecord [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)
- Confidence: inferred [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)

> Note: +21 more in the rule catalogue [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)

#### Preconditions

- Requires account write, workspace write. [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)

#### Main Flow

1. Any authenticated user chooses Connect Google on the Google connect screen. [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)
2. The system checks the request against the connection rules, including that the connector provider is recognized, that expected revisions and generations are at least 1, and that the connector state is at most 48 characters long. [connectors/oauth_routes.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L68-L68) [connectors/oauth_routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L67-L67)
3. The system reads the workspace's existing Google connector grant. [connectors/oauth_routes.py:358-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L358-L358)
4. The system creates a short-lived sign-in attempt record, bound to the user's browser session, for the Google source. [connectors/oauth_routes.py:392-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L392-L392)
5. The system calculates the final replay sequence, the replay floor, and any excess replay events so that the replay stays within its limits. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
6. The system may create, delete, or update the replay position and the replay record. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "Google connector authorization is unavailable". [connectors/oauth_routes.py:140-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L140-L158)
- If the requested provider is not a supported provider, the system returns "Connector provider not found". [connectors/oauth_routes.py:341-342](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L341-L342)
- If the workspace ID is not a valid identifier, the system rejects the request with "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the actor ID is not a positive whole number, the system rejects the request with "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the membership revision is not a positive whole number, the system rejects the request with "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace owner required". [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the workspace ID is invalid or the membership or configuration revision is not a positive whole number, the system rejects the request with "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the actor ID is not a positive whole number, the system rejects the request with "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If only one of the source identity or the source generation is supplied, the system rejects the request with "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the source ID is not a valid identifier or the source generation is not a positive whole number, the system rejects the request with "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)

#### Postconditions

- The system creates a short-lived sign-in attempt record, bound to the user's browser session, for the Google source. [connectors/oauth_routes.py:392-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L392-L392)
- The system may create, delete, or update the replay position and the replay record. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

- BR-GEN-08: Cloudflare account ID (32 hex characters) must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
- BR-GEN-1365: Rejected when the excess count is greater than the maximum replay batch size or the remaining count is below zero [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)
- BR-GEN-1418: Rejected when the final sequence is greater than or equal to the maximum replay sequence [realtime/service.py:661-662](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L661-L662)
- BR-GEN-1419: Rejected when the final total is negative or exceeds the maximum instance replay events, or the writer's sequence minus its floor sequence plus one is negative or exceeds the maximum replay events [realtime/service.py:887-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L887-L893)
- BR-GEN-1471: Rejected when the replay head sequence is negative or exceeds the maximum replay sequence, or the floor sequence is below 1 or above the head sequence plus 1, or the event count exceeds the maximum replay events, or the epoch is wrong, or the event count does not equal the number of events from the floor sequence through the head sequence inclusive, or events are present and the first or last event does not match the floor sequence or head sequence [realtime/service.py:591-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L591-L601)
- BR-GEN-1536: Rejected with "A typed replay scope is required" when the request scope is not a workspace context or an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1544: Rejected with "Workspace owner required" [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1546: Rejected with "Private replay requires a typed owner scope" [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-1647: Rejected with "Replay batch exceeds its event limit" when the number of drafts exceeds the maximum replay batch size [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- BR-GEN-1780: Rejected with "Replay event exceeds its byte limit" when the UTF-8 encoded serialized event is larger than the maximum allowed replay event size [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- BR-GEN-184: Expected revision must be between 1 and 9007199254740991 [connectors/oauth_routes.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L76-L76) [connectors/oauth_routes.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L68-L68)
- BR-GEN-1891: Rejected with "Google connector authorization is unavailable" when the Google client id, client secret or key is missing, the callback scheme, path, query, fragment or credentials are invalid, the origin does not match, or a non-https callback is used outside development; state unavailable [connectors/oauth_routes.py:140-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L140-L158)
- BR-GEN-2004: Rejected when the requested capability is not available [realtime/service.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L729-L730)
- BR-GEN-2107: Rejected with "Authentication required" when the current session is not an authenticated session, the account is not an account read record, the identifiers are missing, or the first identifier does not equal the account's identifier; states: None [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-2115: Rejected with "A typed replay draft is required" when the draft is not a source, ingestion, knowledge, or dashboard change [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- BR-GEN-223: Generation must be at least 1 [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73)
- BR-GEN-2244: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid workspace identifier, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2628: Rejected with "Connector provider not found" when the provider is not among the permitted provider scopes [connectors/oauth_routes.py:341-342](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L341-L342) [connectors/oauth_routes.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L916-L917)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-2861: Rejected with "Workspace owner required" [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2930: Rejected with "A valid source ID and positive generation are required" when a source identifier is provided but it is not a valid UUID, or the source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2935: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and is either not an integer or is less than or equal to zero, with state None or owner, for roles owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3148: Rejected with "Actual configured flag and original access fence are required" when the multi-workspace setting is not a boolean value or the access fence is not an access fence instance [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- BR-GEN-3163: Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3164: Rejected with "A positive actor ID is required" when the acting user ID is not an integer or is 0 or less [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3168: Rejected with "A valid workspace owner is required" when the workspace owner user ID is not an integer or is 0 or less while the state is owner [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3239: Rejected when the victim count is less than the allocation for that key [realtime/service.py:785-786](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L785-L786)
- BR-GEN-3270: Rejected with "Replay draft principal does not match admission" when any draft field differs from the value the principal supplies for that field [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- BR-GEN-3349: Rejected with "Connector source not found" when the source is missing, its provider is not one of the supported providers, its status is not one of the allowed statuses, the source fence is missing, or the row is missing [connectors/oauth_routes.py:315-324](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L315-L324)
- BR-GEN-3541: When any of the listed operations succeeds, the affected record is set to the state deleted. [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666)
- BR-GEN-3546: The calculation applies to every operation listed in its applies_to scope. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659)
- BR-GEN-3548: The calculation applies to every operation listed in its applies_to scope and tracks the history state. [github/sync.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/sync.py#L101-L101) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
- BR-GEN-3672: Floor sequence must be at least 1 [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228)
- BR-GEN-572: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227)
- BR-GEN-677: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-826: Rejected when the smallest replay event number is below zero, or the total number of instance replay events is greater than the maximum allowed instance replay events [realtime/service.py:566-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L566-L567)
- BR-GEN-86: Connector state must be at most 48 characters long [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75)
- BR-GEN-899: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or the access fence's user differs from the actor, or the access fence's membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-914: Rejected with "Workspace access fence changed" when the actual access fence differs from the access fence [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-MEMO-01: Expected source generation must be at least 1 [connectors/oauth_routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L67-L67) [connectors/reddit_oauth_routes.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L62-L62)
- BR-MEMO-10: Rejected with "Connector credential ownership changed; reload before connecting" when the grant provider differs from the provider, its workspace differs from the scope workspace, or its owner differs from the owner [connectors/oauth_routes.py:359-367](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L359-L367)
- BR-MEMO-24: Rejected with "A GitHub source configuration changed" when no matching record is found, or its desired revision differs from the item's configuration revision [_routes/peers.py:356-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L356-L358)
- BR-MEMO-33: Rejected with "Connector configuration changed; reload before connecting" when the source generation is not the expected source generation in the payload, or the row's desired revision is not the expected revision in the payload [connectors/reddit_oauth_routes.py:453-459](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L453-L459) [_routes/peers.py:356-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L356-L358)

#### Screens

- Google connect [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)

#### Test Scenarios

- [Test Scenarios: Connect and manage external data sources](fn-tests--cap-d00df085) [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)

#### Open Questions

- +21 more in the rule catalogue [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)



### UC-MEMO-11: Add source to the datasource picker

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEMO-11 [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)
- Goal: Let an authenticated user connect a new external data source to their workspace through the datasource picker, with ownership, revision, and authorization checks applied before any connection is made. [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)
- Actors: Any authenticated user [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)
- Trigger: Any authenticated user chooses "Add source" on Datasource picker [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)
- Side effects (conditional): Replay Position, ReplayRecord [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)
- Confidence: inferred [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)

> Note: +21 more in the rule catalogue [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)

#### Preconditions

- Requires account write, workspace write. [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)

#### Main Flow

1. An authenticated user chooses Add source on the Datasource picker screen. [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)
2. The system checks that the expected revision and expected source generation are at least 1, that the connector provider exists, that the account ID is at least 1, that a session digest is supplied, that the GitHub source configuration and connector credential ownership have not changed, that the connector state is at most 48 characters long, and that the generation, floor sequence, and sequence values are within their allowed minimums. [connectors/oauth_routes.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L68-L68) [connectors/oauth_routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L67-L67)
3. The system reads the Connector OAuth Grant for the account. [connectors/oauth_routes.py:358-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L358-L358)
4. The system creates a Connector OAuth Authorization Attempt. [connectors/oauth_routes.py:392-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L392-L392)
5. The system recalculates excess, final sequence, floor. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
6. The system may create, delete, or update the Replay Position and Replay Record. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "Google connector authorization is unavailable". [connectors/oauth_routes.py:140-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L140-L158)
- The request fails with Connector provider not found when the requested provider is not among the configured provider scopes. [connectors/oauth_routes.py:341-342](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L341-L342)
- The request fails with "A valid workspace ID is required" when the workspace identifier is not a valid UUID. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- The request fails with "A positive actor ID is required" when the user ID is not a positive whole number. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- The request fails with "A positive membership revision is required" when the membership revision is not a positive whole number. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace owner required". [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- The request fails with "A valid workspace and positive revisions are required" when the workspace identifier is invalid or the membership or configuration revision is not a positive whole number. [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- The request fails with "A positive actor ID is required" when the actor ID is not a positive whole number. [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- The request fails with "Source identity and generation must be supplied together" when only one of the source identity or source generation is provided. [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- The request fails with "A valid source ID and positive generation are required" when the source ID is not a valid UUID or the source generation is not a positive whole number. [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)

#### Postconditions

- The system creates a Connector OAuth Authorization Attempt. [connectors/oauth_routes.py:392-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L392-L392)
- The system may create, delete, or update the Replay Position and Replay Record. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

- BR-GEN-08: Cloudflare account ID (32 hex characters) must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
- BR-GEN-1365: Rejected when the excess count is greater than the maximum replay batch size or the remaining count is below zero [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)
- BR-GEN-1418: Rejected when the final sequence is greater than or equal to the maximum replay sequence [realtime/service.py:661-662](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L661-L662)
- BR-GEN-1419: Rejected when the final total is negative or exceeds the maximum instance replay events, or the writer's sequence minus its floor sequence plus one is negative or exceeds the maximum replay events [realtime/service.py:887-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L887-L893)
- BR-GEN-1471: Rejected when the replay head sequence is negative or exceeds the maximum replay sequence, or the floor sequence is below 1 or above the head sequence plus 1, or the event count exceeds the maximum replay events, or the epoch is wrong, or the event count does not equal the number of events from the floor sequence through the head sequence inclusive, or events are present and the first or last event does not match the floor sequence or head sequence [realtime/service.py:591-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L591-L601)
- BR-GEN-1536: Rejected with "A typed replay scope is required" when the request scope is not a workspace context or an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1544: Rejected with "Workspace owner required" [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1546: Rejected with "Private replay requires a typed owner scope" [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-1647: Rejected with "Replay batch exceeds its event limit" when the number of drafts exceeds the maximum replay batch size [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- BR-GEN-1780: Rejected with "Replay event exceeds its byte limit" when the UTF-8 encoded serialized event is larger than the maximum allowed replay event size [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- BR-GEN-184: Expected revision must be between 1 and 9007199254740991 [connectors/oauth_routes.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L76-L76) [connectors/oauth_routes.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L68-L68)
- BR-GEN-1891: Rejected with "Google connector authorization is unavailable" when the Google client id, client secret or key is missing, the callback scheme, path, query, fragment or credentials are invalid, the origin does not match, or a non-https callback is used outside development; state unavailable [connectors/oauth_routes.py:140-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L140-L158)
- BR-GEN-2004: Rejected when the requested capability is not available [realtime/service.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L729-L730)
- BR-GEN-2107: Rejected with "Authentication required" when the current session is not an authenticated session, the account is not an account read record, the identifiers are missing, or the first identifier does not equal the account's identifier; states: None [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-2115: Rejected with "A typed replay draft is required" when the draft is not a source, ingestion, knowledge, or dashboard change [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- BR-GEN-223: Generation must be at least 1 [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73)
- BR-GEN-2244: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid workspace identifier, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2628: Rejected with "Connector provider not found" when the provider is not among the permitted provider scopes [connectors/oauth_routes.py:341-342](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L341-L342) [connectors/oauth_routes.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L916-L917)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-2861: Rejected with "Workspace owner required" [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2930: Rejected with "A valid source ID and positive generation are required" when a source identifier is provided but it is not a valid UUID, or the source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2935: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and is either not an integer or is less than or equal to zero, with state None or owner, for roles owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3148: Rejected with "Actual configured flag and original access fence are required" when the multi-workspace setting is not a boolean value or the access fence is not an access fence instance [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- BR-GEN-3163: Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3164: Rejected with "A positive actor ID is required" when the acting user ID is not an integer or is 0 or less [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3168: Rejected with "A valid workspace owner is required" when the workspace owner user ID is not an integer or is 0 or less while the state is owner [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3239: Rejected when the victim count is less than the allocation for that key [realtime/service.py:785-786](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L785-L786)
- BR-GEN-3270: Rejected with "Replay draft principal does not match admission" when any draft field differs from the value the principal supplies for that field [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- BR-GEN-3349: Rejected with "Connector source not found" when the source is missing, its provider is not one of the supported providers, its status is not one of the allowed statuses, the source fence is missing, or the row is missing [connectors/oauth_routes.py:315-324](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L315-L324)
- BR-GEN-3541: When any of the listed operations succeeds, the affected record is set to the state deleted. [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666)
- BR-GEN-3546: The calculation applies to every operation listed in its applies_to scope. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659)
- BR-GEN-3548: The calculation applies to every operation listed in its applies_to scope and tracks the history state. [github/sync.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/sync.py#L101-L101) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
- BR-GEN-3672: Floor sequence must be at least 1 [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228)
- BR-GEN-572: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227)
- BR-GEN-677: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-826: Rejected when the smallest replay event number is below zero, or the total number of instance replay events is greater than the maximum allowed instance replay events [realtime/service.py:566-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L566-L567)
- BR-GEN-86: Connector state must be at most 48 characters long [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75)
- BR-GEN-899: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or the access fence's user differs from the actor, or the access fence's membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-914: Rejected with "Workspace access fence changed" when the actual access fence differs from the access fence [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-MEMO-01: Expected source generation must be at least 1 [connectors/oauth_routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L67-L67) [connectors/reddit_oauth_routes.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L62-L62)
- BR-MEMO-10: Rejected with "Connector credential ownership changed; reload before connecting" when the grant provider differs from the provider, its workspace differs from the scope workspace, or its owner differs from the owner [connectors/oauth_routes.py:359-367](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L359-L367)
- BR-MEMO-24: Rejected with "A GitHub source configuration changed" when no matching record is found, or its desired revision differs from the item's configuration revision [_routes/peers.py:356-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L356-L358)
- BR-MEMO-33: Rejected with "Connector configuration changed; reload before connecting" when the source generation is not the expected source generation in the payload, or the row's desired revision is not the expected revision in the payload [connectors/reddit_oauth_routes.py:453-459](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L453-L459) [_routes/peers.py:356-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L356-L358)

#### Screens

- Datasource picker [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)

#### Test Scenarios

- [Test Scenarios: Connect and manage external data sources](fn-tests--cap-d00df085) [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)

#### Open Questions

- +21 more in the rule catalogue [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781)



### UC-MEMO-12: Connect Reddit account

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEMO-12 [sources/api.ts:822-823](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L822-L823)
- Goal: A signed-in user links a Reddit account to the workspace through a validated, recorded OAuth attempt. [sources/api.ts:822-823](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L822-L823)
- Actors: Any authenticated user [sources/api.ts:822-823](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L822-L823)
- Trigger: Any authenticated user chooses "Connect Reddit" on Reddit connect [sources/api.ts:822-823](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L822-L823)
- Side effects (conditional): Replay Position, ReplayRecord [sources/api.ts:822-823](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L822-L823)
- Confidence: inferred [sources/api.ts:822-823](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L822-L823)

> Note: +19 more in the rule catalogue [sources/api.ts:822-823](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L822-L823)

#### Preconditions

- Requires account write, workspace write. [sources/api.ts:822-823](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L822-L823)

#### Main Flow

1. Any authenticated user chooses Connect Reddit on the Reddit connect screen to start a Reddit OAuth connector attempt. [sources/api.ts:822-823](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L822-L823)
2. The system checks that the request does not break this rule: is stale(); Expected revision must be at least 1; Expected source generation must be at least 1; Account id must be at least 1; A session digest is required; Connector configuration changed; reload before connecting; Connector credential ownership changed; reload before connecting; Connector state must be at most 48 characters long; Generation must be at least 1; Floor sequence must be at least 1; Sequence must be at least 0. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [connectors/reddit_oauth_routes.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L63-L63)
3. The system creates a connector OAuth attempt record for this connection. [connectors/reddit_oauth_routes.py:496-496](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L496-L496)
4. The system recalculates excess, final sequence, floor. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
5. The system may create, delete, or update the replay position and replay record. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "Reddit connector authorization is unavailable". [connectors/reddit_oauth_routes.py:130-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L130-L144)
- The system stops with the message "A valid workspace ID is required" when the workspace ID is not a valid UUID. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- The system stops with the message "A positive actor ID is required" when the actor ID is not a positive whole number. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- The system stops with the message "A positive membership revision is required" when the membership revision is not a positive whole number. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace owner required". [connectors/reddit_oauth_routes.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L355-L356)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- The system stops with the message "A valid workspace and positive revisions are required" when the workspace ID is invalid or any revision is not a positive whole number. [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- The system stops with the message "A positive actor ID is required" when the actor ID is not a positive whole number. [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- The system stops with the message "Source identity and generation must be supplied together" when only one of the source identity and source generation is given. [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- The system stops with the message "A valid source ID and positive generation are required" when the source ID is not a valid UUID or the source generation is not a positive whole number. [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- The system stops with the message "Authentication required" when the session or account cannot be verified or does not match the requested identity. [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)

#### Postconditions

- The system creates a connector OAuth attempt record for this connection. [connectors/reddit_oauth_routes.py:496-496](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L496-L496)
- The system may create, delete, or update the replay position and replay record. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

- BR-GEN-08: Cloudflare account ID (32 hex characters) must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
- BR-GEN-1365: Rejected when the excess count is greater than the maximum replay batch size or the remaining count is below zero [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)
- BR-GEN-1418: Rejected when the final sequence is greater than or equal to the maximum replay sequence [realtime/service.py:661-662](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L661-L662)
- BR-GEN-1419: Rejected when the final total is negative or exceeds the maximum instance replay events, or the writer's sequence minus its floor sequence plus one is negative or exceeds the maximum replay events [realtime/service.py:887-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L887-L893)
- BR-GEN-1471: Rejected when the replay head sequence is negative or exceeds the maximum replay sequence, or the floor sequence is below 1 or above the head sequence plus 1, or the event count exceeds the maximum replay events, or the epoch is wrong, or the event count does not equal the number of events from the floor sequence through the head sequence inclusive, or events are present and the first or last event does not match the floor sequence or head sequence [realtime/service.py:591-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L591-L601)
- BR-GEN-1536: Rejected with "A typed replay scope is required" when the request scope is not a workspace context or an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1544: Rejected with "Workspace owner required" [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1546: Rejected with "Private replay requires a typed owner scope" [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-1647: Rejected with "Replay batch exceeds its event limit" when the number of drafts exceeds the maximum replay batch size [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- BR-GEN-1780: Rejected with "Replay event exceeds its byte limit" when the UTF-8 encoded serialized event is larger than the maximum allowed replay event size [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- BR-GEN-184: Expected revision must be between 1 and 9007199254740991 [connectors/oauth_routes.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L76-L76) [connectors/oauth_routes.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L68-L68)
- BR-GEN-2004: Rejected when the requested capability is not available [realtime/service.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L729-L730)
- BR-GEN-2107: Rejected with "Authentication required" when the current session is not an authenticated session, the account is not an account read record, the identifiers are missing, or the first identifier does not equal the account's identifier; states: None [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-2115: Rejected with "A typed replay draft is required" when the draft is not a source, ingestion, knowledge, or dashboard change [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- BR-GEN-223: Generation must be at least 1 [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73)
- BR-GEN-2244: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid workspace identifier, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2672: Rejected with "Reddit connector authorization is unavailable" when the Reddit client ID, client secret, encryption key, or callback URL is missing or invalid; the state is unavailable [connectors/reddit_oauth_routes.py:130-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L130-L144)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-2861: Rejected with "Workspace owner required" [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2930: Rejected with "A valid source ID and positive generation are required" when a source identifier is provided but it is not a valid UUID, or the source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2935: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and is either not an integer or is less than or equal to zero, with state None or owner, for roles owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3148: Rejected with "Actual configured flag and original access fence are required" when the multi-workspace setting is not a boolean value or the access fence is not an access fence instance [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- BR-GEN-3163: Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3164: Rejected with "A positive actor ID is required" when the acting user ID is not an integer or is 0 or less [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3168: Rejected with "A valid workspace owner is required" when the workspace owner user ID is not an integer or is 0 or less while the state is owner [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3239: Rejected when the victim count is less than the allocation for that key [realtime/service.py:785-786](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L785-L786)
- BR-GEN-3270: Rejected with "Replay draft principal does not match admission" when any draft field differs from the value the principal supplies for that field [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- BR-GEN-3541: When any of the listed operations succeeds, the affected record is set to the state deleted. [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666)
- BR-GEN-3546: The calculation applies to every operation listed in its applies_to scope. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659)
- BR-GEN-3548: The calculation applies to every operation listed in its applies_to scope and tracks the history state. [github/sync.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/sync.py#L101-L101) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
- BR-GEN-3672: Floor sequence must be at least 1 [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228)
- BR-GEN-572: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227)
- BR-GEN-677: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-826: Rejected when the smallest replay event number is below zero, or the total number of instance replay events is greater than the maximum allowed instance replay events [realtime/service.py:566-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L566-L567)
- BR-GEN-86: Connector state must be at most 48 characters long [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75)
- BR-GEN-883: Rejected with "Workspace owner required" when the requester's role is not owner (states: owner; roles: owner, workspace owner) [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-GEN-899: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or the access fence's user differs from the actor, or the access fence's membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-909: Rejected with "Workspace owner required" [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-GEN-914: Rejected with "Workspace access fence changed" when the actual access fence differs from the access fence [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-MEMO-01: Expected source generation must be at least 1 [connectors/oauth_routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L67-L67) [connectors/reddit_oauth_routes.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L62-L62)
- BR-MEMO-09: Rejected with "Connector credential ownership changed; reload before connecting" [connectors/reddit_oauth_routes.py:461-469](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L461-L469)
- BR-MEMO-33: Rejected with "Connector configuration changed; reload before connecting" when the source generation is not the expected source generation in the payload, or the row's desired revision is not the expected revision in the payload [connectors/reddit_oauth_routes.py:453-459](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L453-L459) [_routes/peers.py:356-358](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L356-L358)

#### Screens

- Reddit connect [sources/api.ts:822-823](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L822-L823)

#### Test Scenarios

- [Test Scenarios: Connect and manage external data sources](fn-tests--cap-d00df085) [sources/api.ts:822-823](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L822-L823)

#### Open Questions

- +19 more in the rule catalogue [sources/api.ts:822-823](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L822-L823)



### UC-MEMO-01: Create HTTP header

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEMO-01 [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249)
- Goal: An authenticated user creates an HTTP header credential from the Drive credential operation screen. [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249)
- Actors: Any authenticated user [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249)
- Trigger: Any authenticated user starts "Create HTTP header" on Drive credential operation [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249)
- Confidence: inferred [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249)

#### Main Flow

1. Any authenticated user starts the create HTTP header action from the Drive credential operation screen. [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249)
2. The system submits the new HTTP header credential to be stored. [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249)

#### Postconditions

- The system submits the new HTTP header credential to be stored. [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249)

#### Screens

- Drive credential operation [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249)

#### Test Scenarios

- [Test Scenarios: Connect and manage external data sources](fn-tests--cap-d00df085) [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249)



### UC-MEMO-13: Update memory privacy settings

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEMO-13 [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856)
- Goal: The system creates/updates Memory Privacy Settings. [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856)
- Actors: Any authenticated user [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856)
- Trigger: Any authenticated user chooses "Save memory settings" on Memory privacy settings [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856)
- Side effects (conditional): Replay Position, ReplayRecord [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856)
- Confidence: inferred [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856)

> Note: +19 more in the rule catalogue [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856)

#### Preconditions

- Requires account write, default workspace write. [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856)

#### Main Flow

1. The user chooses Save memory settings on the Memory privacy settings screen to update the memory privacy configuration. [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856)
2. The system checks that the request does not break this rule: is stale(); response.ok; Connector state must be at most 48 characters long; Generation must be at least 1; Floor sequence must be at least 1; Sequence must be at least 0. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system creates or updates the Memory Privacy Settings record. [memory/_service.py:797-799](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L797-L799) [memory/_service.py:802-802](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L802-L802)
4. The system recalculates excess, final sequence, floor. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
5. The system may create, delete or update the Replay Position and ReplayRecord entries based on the calculated values. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "An explicit &lt;label&gt; scope is required". [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- If the condition is not met, the system shows "Workspace owner required". [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- If the condition is not met, the system shows "Admin workspace access is read-only". [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)

#### Postconditions

- The system creates or updates the Memory Privacy Settings record. [memory/_service.py:797-799](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L797-L799) [memory/_service.py:802-802](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L802-L802)
- The system may create, delete or update the Replay Position and ReplayRecord entries based on the calculated values. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1365: Rejected when the excess count is greater than the maximum replay batch size or the remaining count is below zero [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)
- BR-GEN-1418: Rejected when the final sequence is greater than or equal to the maximum replay sequence [realtime/service.py:661-662](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L661-L662)
- BR-GEN-1419: Rejected when the final total is negative or exceeds the maximum instance replay events, or the writer's sequence minus its floor sequence plus one is negative or exceeds the maximum replay events [realtime/service.py:887-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L887-L893)
- BR-GEN-1471: Rejected when the replay head sequence is negative or exceeds the maximum replay sequence, or the floor sequence is below 1 or above the head sequence plus 1, or the event count exceeds the maximum replay events, or the epoch is wrong, or the event count does not equal the number of events from the floor sequence through the head sequence inclusive, or events are present and the first or last event does not match the floor sequence or head sequence [realtime/service.py:591-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L591-L601)
- BR-GEN-1536: Rejected with "A typed replay scope is required" when the request scope is not a workspace context or an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1541: Rejected with "An explicit &lt;label&gt; scope is required" when the request scope is not one of the allowed scopes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1544: Rejected with "Workspace owner required" [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1546: Rejected with "Private replay requires a typed owner scope" [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-1647: Rejected with "Replay batch exceeds its event limit" when the number of drafts exceeds the maximum replay batch size [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- BR-GEN-1780: Rejected with "Replay event exceeds its byte limit" when the UTF-8 encoded serialized event is larger than the maximum allowed replay event size [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- BR-GEN-2004: Rejected when the requested capability is not available [realtime/service.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L729-L730)
- BR-GEN-2115: Rejected with "A typed replay draft is required" when the draft is not a source, ingestion, knowledge, or dashboard change [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- BR-GEN-2125: Rejected with "invariant violated: unexpected type for flag" when the flag is a boolean value [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)
- BR-GEN-223: Generation must be at least 1 [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73)
- BR-GEN-2244: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid workspace identifier, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2500: Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-2930: Rejected with "A valid source ID and positive generation are required" when a source identifier is provided but it is not a valid UUID, or the source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2935: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and is either not an integer or is less than or equal to zero, with state None or owner, for roles owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3148: Rejected with "Actual configured flag and original access fence are required" when the multi-workspace setting is not a boolean value or the access fence is not an access fence instance [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- BR-GEN-3163: Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3164: Rejected with "A positive actor ID is required" when the acting user ID is not an integer or is 0 or less [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3168: Rejected with "A valid workspace owner is required" when the workspace owner user ID is not an integer or is 0 or less while the state is owner [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3239: Rejected when the victim count is less than the allocation for that key [realtime/service.py:785-786](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L785-L786)
- BR-GEN-3270: Rejected with "Replay draft principal does not match admission" when any draft field differs from the value the principal supplies for that field [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- BR-GEN-3541: When any of the listed operations succeeds, the affected record is set to the state deleted. [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666)
- BR-GEN-3546: The calculation applies to every operation listed in its applies_to scope. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659)
- BR-GEN-3548: The calculation applies to every operation listed in its applies_to scope and tracks the history state. [github/sync.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/sync.py#L101-L101) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
- BR-GEN-3672: Floor sequence must be at least 1 [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228)
- BR-GEN-572: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-826: Rejected when the smallest replay event number is below zero, or the total number of instance replay events is greater than the maximum allowed instance replay events [realtime/service.py:566-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L566-L567)
- BR-GEN-86: Connector state must be at most 48 characters long [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75)
- BR-GEN-899: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or the access fence's user differs from the actor, or the access fence's membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-914: Rejected with "Workspace access fence changed" when the actual access fence differs from the access fence [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-GEN-918: Rejected with "Admin workspace access is read-only" when the workspace is locked with admin read-only access and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)

#### Screens

- Memory privacy settings [settings/memory-privacy.tsx:26-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/memory-privacy.tsx#L26-L89)

#### Test Scenarios

- [Test Scenarios: Connect and manage external data sources](fn-tests--cap-d00df085) [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856)

#### Open Questions

- +19 more in the rule catalogue [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856)



### UC-MEMO-14: account deletion intro

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MEMO-14 [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)
- Goal: not stated [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)
- Actors: Any authenticated user [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)
- Trigger: Any authenticated user starts "account deletion intro" on the screen [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)
- Confidence: inferred [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)

#### Main Flow

1. Any authenticated user starts "account deletion intro" on the screen. [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)
2. The system calls GET /api/v1/exports/json. [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)

#### Test Scenarios

- [Test Scenarios: Connect and manage external data sources](fn-tests--cap-d00df085) [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)



## Screens

| Screen | Route |
|---|---|
| Connector wizard [sources/source-wizard.tsx:373-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/source-wizard.tsx#L373-L407) | — |
| Memory privacy settings [settings/memory-privacy.tsx:26-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/memory-privacy.tsx#L26-L89) | — |
| Reddit connect  | — |
| Drive credential operation  | — |

## Data

- Connector Network Capacity Slot [connectors/models.py:861-908](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L861-L908)
- ConnectorOAuthAttempt 
- ConnectorOAuthGrant 
- ConnectorRestCredential 
- Memory Privacy Settings [memory/models.py:209-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/models.py#L209-L244)
- Replay Position [realtime/service.py:219-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L219-L252)
- ReplayRecord 

## Rules

The business rules of this feature are listed in [Business Rules: Connect and manage external data sources](fn-rules--cap-d00df085) [connectors/oauth_routes.py:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L67-L67) [connectors/reddit_oauth_routes.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L62-L62).

## Traceability

| Use case | Code |
|---|---|
| UC-MEMO-07 | `remove_provider_credential` [_routes/activation.py:702-703](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L702-L703) |
| UC-MEMO-04 | `download_export` [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353) |
| UC-MEMO-02 | `collect_mcp_scheduled` [connectors/routes.py:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L331-L332) |
| UC-MEMO-06 | `reenter_native_rest_credential` [_routes/activation.py:1196-1197](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L1196-L1197) |
| UC-MEMO-03 | `delete` [connectors/credentials.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L297-L298) |
| UC-MEMO-05 | `getMemoryPrivacyConfig` [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851) |
| UC-MEMO-08 | `rotate_http_header` [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277) |
| UC-MEMO-09 | `startGoogleOAuth` [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781) |
| UC-MEMO-10 | `startGoogleOAuth` [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781) |
| UC-MEMO-11 | `startGoogleOAuth` [sources/api.ts:780-781](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L780-L781) |
| UC-MEMO-12 | `startRedditOAuth` [sources/api.ts:822-823](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L822-L823) |
| UC-MEMO-01 | `N8nCredentials.create_http_header` [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249) |
| UC-MEMO-13 | `updateMemoryPrivacyConfig` [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856) |
| UC-MEMO-14 | — [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52) |
