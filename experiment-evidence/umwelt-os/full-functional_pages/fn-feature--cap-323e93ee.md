# Connect and manage external data sources

## What It Is For

Owners can connect a built-in data source to their workspace, which allows its data collection to begin. [sources/api.ts:1137-1137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1137-L1137) Connections can also be moved to a different backend while the system keeps the source's replay position consistent, so collection continues from the right point. [_routes/activation.py:1017-1018](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L1017-L1018) An external client can deactivate a data source, and the system updates its replay and connector state together and records the change for reconciliation. [_routes/activation.py:612-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L612-L613) For services such as GitHub, owners can restart reconciliation for a single source to re-establish its connection state and keep its replay position consistent. [_routes/oauth.py:416-417](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L416-L417) Owners can check the status of a Reddit connection, and if the source cannot be found, the system reports that the request cannot be fulfilled. [connectors/reddit_oauth_routes.py:651-652](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L651-L652) An authenticated user saves an MCP connection only after the system has checked the submitted values and the user's access to the workspace. [sources/mcp-api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L116-L116) Each MCP connection is then discovered and granted specific capabilities, which controls what it is allowed to do. [sources/mcp-api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L116-L116) [agents/api.ts:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L58-L58) Authentication values must match the required format, connection revisions must be at least 1, and deployment profile and descriptor values must match their required formats. [tools/mcp_schemas.py:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L60-L60) [tools/mcp_schemas.py:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L142-L142) Owners may list at most eight allowed destination IDs for a connection. [sources/mcp-model.ts:153-153](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-model.ts#L153-L153)

## Who Uses It

- browser.owner_principal
- External client

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-REP-05 | [GET /api/v1/connectors/oauth/google/callback ConnectorOAuthAttempt](fn-uc--UC-REP-05) | command | External client [connectors/oauth_routes.py:583-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L583-L584) |
| UC-REP-06 | [GET /api/v1/connectors/oauth/reddit/callback ConnectorOAuthGrant](fn-uc--UC-REP-06) | command | External client [connectors/reddit_oauth_routes.py:505-506](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L505-L506) |
| UC-REP-15 | GET /api/v1/connectors/{source_id}/oauth/reddit/status ConnectorOAuthGrant | command | External client [connectors/reddit_oauth_routes.py:651-652](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L651-L652) |
| UC-REP-04 | [POST /api/v1/approvals/{approval_id}/approve Agent Tool Invocation](fn-uc--UC-REP-04) | command | External client [agents/routes.py:386-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L386-L387) |
| UC-REP-09 | [Deny an agent action approval](fn-uc--UC-REP-09) | command | External client [agents/routes.py:407-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L407-L408) |
| UC-REP-20 | [POST /github/oauth/callback/{source_id}/github/oauth/start Replay Position](fn-uc--UC-REP-20) | command | External client [_routes/oauth.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L52-L53) |
| UC-REP-03 | [Reconnect GitHub reconciliation for a source](fn-uc--UC-REP-03) | command | External client [_routes/oauth.py:416-417](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L416-L417) |
| UC-REP-19 | [Transition external source backend](fn-uc--UC-REP-19) | command | External client [_routes/activation.py:1017-1018](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L1017-L1018) |
| UC-REP-08 | [Deactivate a data source for an external client](fn-uc--UC-REP-08) | command | External client [_routes/activation.py:612-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L612-L613) |
| UC-REP-17 | [Save MCP connection](fn-uc--UC-REP-17) | command | Any authenticated user [sources/mcp-api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L116-L116) |
| UC-REP-18 | [Start an agent run for Replay Position](fn-uc--UC-REP-18) | command | Any authenticated user [agents/api.ts:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L58-L58) |
| UC-REP-10 | [Connect a built-in data source](fn-uc--UC-REP-10) | command | Any authenticated user [sources/api.ts:1137-1137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1137-L1137) |
| UC-REP-12 | [Disconnect Reddit account](fn-uc--UC-REP-12) | command | Any authenticated user [sources/api.ts:839-840](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L839-L840) |
| UC-REP-01 | [Accept Replay Position plan](fn-uc--UC-REP-01) | command | Any authenticated user [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) |
| UC-REP-02 | [Create a new goal](fn-uc--UC-REP-02) | command | Any authenticated user [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) |
| UC-REP-07 | Create MCP connection | command | Any authenticated user [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112) |
| UC-REP-11 | [Disable MCP connection](fn-uc--UC-REP-11) | command | Any authenticated user [sources/mcp-api.ts:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L144-L144) |
| UC-REP-13 | [Discover MCP Connection Capabilities](fn-uc--UC-REP-13) | command | Any authenticated user [sources/mcp-api.ts:124-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L124-L124) |
| UC-REP-14 | [Enable MCP connection for replay position](fn-uc--UC-REP-14) | command | Any authenticated user [sources/mcp-api.ts:140-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L140-L140) |
| UC-REP-16 | [Replace MCP capability grants](fn-uc--UC-REP-16) | command | Any authenticated user [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132) |

### UC-REP-15: GET /api/v1/connectors/{source_id}/oauth/reddit/status ConnectorOAuthGrant

#### Summary

- Id: UC-REP-15 [connectors/reddit_oauth_routes.py:651-652](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L651-L652)
- Goal: The system checks that the request does not break this rule: Reddit connector source not found. [connectors/reddit_oauth_routes.py:651-652](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L651-L652)
- Actors: External client [connectors/reddit_oauth_routes.py:651-652](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L651-L652)
- Trigger: GET /api/v1/connectors/{source_id}/oauth/reddit/status [connectors/reddit_oauth_routes.py:651-652](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L651-L652)
- Confidence: confirmed [connectors/reddit_oauth_routes.py:651-652](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L651-L652)

#### Preconditions

- Requires account, workspace read. [connectors/reddit_oauth_routes.py:651-652](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L651-L652)

#### Main Flow

1. External client calls GET /api/v1/connectors/{source_id}/oauth/reddit/status. [connectors/reddit_oauth_routes.py:651-652](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L651-L652)
2. The system checks that the connector source identifier has the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the request does not break this rule: Workspace owner required. [connectors/reddit_oauth_routes.py:660-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L660-L661)
4. The system checks that the connector source exists and is a Reddit source. [connectors/reddit_oauth_routes.py:672-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L672-L673)
5. The system checks that the request does not break this rule: Reddit connector source not found. [connectors/reddit_oauth_routes.py:677-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L677-L682)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "Workspace owner required". [connectors/reddit_oauth_routes.py:660-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L660-L661)
- If the condition is not met, the system shows "Reddit connector source not found". [connectors/reddit_oauth_routes.py:672-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L672-L673)
- If the condition is not met, the system shows "Reddit connector source not found". [connectors/reddit_oauth_routes.py:677-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L677-L682)

#### Business Rules

- BR-DAS2-07: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-GEN-262: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-2861: Rejected with "Workspace owner required" [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-3655: Account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Email address must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-REP-110: Rejected with "Reddit connector source not found" when the source does not exist or its provider is not reddit [connectors/reddit_oauth_routes.py:672-673](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L672-L673)
- BR-REP-55: Rejected with "Reddit connector source not found" [connectors/reddit_oauth_routes.py:677-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L677-L682)

#### Test Scenarios

- [Test Scenarios: Connect and manage external data sources](fn-tests--cap-323e93ee) [connectors/reddit_oauth_routes.py:651-652](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L651-L652)



### UC-REP-07: Create MCP connection

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-REP-07 [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112)
- Goal: Let a signed-in user register a new MCP connection to an HTTP endpoint or a local deployment profile once its settings and credentials pass validation. [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112)
- Actors: Any authenticated user [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112)
- Trigger: Any authenticated user starts "Create MCP connection" on Settings mcp page [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112)
- Side effects (conditional): Replay Position, ReplayRecord [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112)
- Confidence: inferred [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112)

> Note: +27 more in the rule catalogue [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112)

#### Main Flow

1. Any authenticated user starts creating an MCP connection from the Settings MCP page. [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112)
2. The system checks the connection draft against the rules for endpoint or deployment profile, authentication method, credentials, name length, timeout, connector state, generation, floor sequence, and sequence values. [tools/mcp_schemas.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L86-L87) [tools/mcp_schemas.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L82-L83)
3. The system writes the new MCP connection record. [tools/mcp_repository.py:270-270](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L270-L270)
4. The system calculates the excess, final sequence, and floor values for replay tracking from the old sequence plus batch size and the replay limits. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
5. The system may create, delete, or update replay position and replay records. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "Bearer authentication requires a credential". [tools/mcp_schemas.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L86-L87)
- If the condition is not met, the system shows "Plain HTTP MCP endpoints cannot use bearer authentication". [tools/mcp_schemas.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L82-L83)
- If the condition is not met, the system shows "Specify exactly one endpoint or deployment profile". [tools/mcp_schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L70-L71)
- If the condition is not met, the system shows "stdio profiles cannot use bearer authentication or supplied credentials". [tools/mcp_schemas.py:74-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L74-L79)
- If the condition is not met, the system shows "HTTP requires endpoint and stdio requires deployment profile". [tools/mcp_schemas.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L72-L73)
- If the condition is not met, the system shows "Unauthenticated connections cannot set a bearer credential". [tools/mcp_schemas.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L84-L85)
- If the condition is not met, the system shows "MCP stdio deployment profile is unavailable". [tools/mcp_management_routes.py:114-117](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L114-L117)
- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)

#### Postconditions

- The system writes the new MCP connection record. [tools/mcp_repository.py:270-270](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L270-L270)
- The system may create, delete, or update replay position and replay records. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1365: Rejected when the excess count is greater than the maximum replay batch size or the remaining count is below zero [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)
- BR-GEN-1418: Rejected when the final sequence is greater than or equal to the maximum replay sequence [realtime/service.py:661-662](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L661-L662)
- BR-GEN-1419: Rejected when the final total is negative or exceeds the maximum instance replay events, or the writer's sequence minus its floor sequence plus one is negative or exceeds the maximum replay events [realtime/service.py:887-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L887-L893)
- BR-GEN-1471: Rejected when the replay head sequence is negative or exceeds the maximum replay sequence, or the floor sequence is below 1 or above the head sequence plus 1, or the event count exceeds the maximum replay events, or the epoch is wrong, or the event count does not equal the number of events from the floor sequence through the head sequence inclusive, or events are present and the first or last event does not match the floor sequence or head sequence [realtime/service.py:591-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L591-L601)
- BR-GEN-1536: Rejected with "A typed replay scope is required" when the request scope is not a workspace context or an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1541: Rejected with "An explicit &lt;label&gt; scope is required" when the request scope is not one of the allowed scopes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1544: Rejected with "Workspace owner required" [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1545: Rejected with "Workspace owner required" [relationships/_common.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/_common.py#L50-L51) [documents/_scope.py:34-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_scope.py#L34-L35)
- BR-GEN-1546: Rejected with "Private replay requires a typed owner scope" [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-1647: Rejected with "Replay batch exceeds its event limit" when the number of drafts exceeds the maximum replay batch size [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- BR-GEN-1780: Rejected with "Replay event exceeds its byte limit" when the UTF-8 encoded serialized event is larger than the maximum allowed replay event size [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- BR-GEN-2004: Rejected when the requested capability is not available [realtime/service.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L729-L730)
- BR-GEN-2115: Rejected with "A typed replay draft is required" when the draft is not a source, ingestion, knowledge, or dashboard change [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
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
- BR-GEN-3711: Timeout seconds must be between 1 and 60 [tools/models.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L163-L163)
- BR-GEN-572: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-826: Rejected when the smallest replay event number is below zero, or the total number of instance replay events is greater than the maximum allowed instance replay events [realtime/service.py:566-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L566-L567)
- BR-GEN-86: Connector state must be at most 48 characters long [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75)
- BR-GEN-899: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or the access fence's user differs from the actor, or the access fence's membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-914: Rejected with "Workspace access fence changed" when the actual access fence differs from the access fence [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-GEN-918: Rejected with "Admin workspace access is read-only" when the workspace is locked with admin read-only access and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-REP-03: Authentication must match the required format [tools/mcp_schemas.py:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L60-L60)
- BR-REP-102: Rejected with "MCP connection input is invalid" [tools/mcp_management_routes.py:147-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L147-L149)
- BR-REP-103: Rejected with "Plain HTTP MCP endpoints cannot use bearer authentication" [tools/mcp_schemas.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L82-L83)
- BR-REP-104: Rejected with "Bearer authentication requires a credential" when the authentication method is bearer and the credential update action is remove [tools/mcp_schemas.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L86-L87)
- BR-REP-105: Rejected with "Unauthenticated connections cannot set a bearer credential" when the authentication method is none and the credential update action is replace [tools/mcp_schemas.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L84-L85)
- BR-REP-108: Rejected with "stdio profiles cannot use bearer authentication or supplied credentials" [tools/mcp_schemas.py:74-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L74-L79)
- BR-REP-11: Endpoint URL must be at most 2048 characters long [tools/mcp_schemas.py:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L58-L58)
- BR-REP-17: Rule name must be between 1 and 160 characters long [tools/mcp_schemas.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L56-L56)
- BR-REP-18: Rule name must be between 1 and 160 characters long [tools/mcp_schemas.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L56-L56)
- BR-REP-31: Timeout seconds must be between 1 and 60 [tools/mcp_schemas.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L64-L64)
- BR-REP-34: Rejected with "Specify exactly one endpoint or deployment profile" when the endpoint and the deployment profile identifier are both given or both missing [tools/mcp_schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L70-L71)
- BR-REP-35: Rejected with "HTTP requires endpoint and stdio requires deployment profile" when whether the transport is streamable HTTP does not match whether an endpoint is provided [tools/mcp_schemas.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L72-L73)
- BR-REP-54: Rejected with "MCP stdio deployment profile is unavailable" when identity lookup for a stdio-transport MCP connection reports the MCP service as unavailable [tools/mcp_management_routes.py:114-117](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L114-L117)

#### Screens

- Settings mcp page [mcp/page.tsx:4-6](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/sources/mcp/page.tsx#L4-L6)

#### Test Scenarios

- [Test Scenarios: Connect and manage external data sources](fn-tests--cap-323e93ee) [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112)

#### Open Questions

- +27 more in the rule catalogue [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112)



## Screens

| Screen | Route |
|---|---|
| Goals gadget  | — |
| Reddit connect  | — |
| Settings mcp page [mcp/page.tsx:4-6](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/sources/mcp/page.tsx#L4-L6) | — |
| Builtin pick step [sources/builtin-sources.tsx:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/builtin-sources.tsx#L370-L371) | — |
| Use chat send handle send  | — |

## Data

- AISettingsRecord 
- Agent Activity Share Link [chat/models.py:301-354](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/models.py#L301-L354)
- Agent Action Approval [agents/models.py:209-268](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L209-L268)
- Agent External Action Record [agents/models.py:326-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L326-L378)
- agent run [agents/models.py:28-148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L28-L148)
- Agent Tool Invocation [agents/models.py:151-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L151-L199)
- Login Session [auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82)
- ConnectorOAuthAttempt 
- ConnectorOAuthGrant 
- Connector Setup Job [connectors/models.py:29-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L29-L102)
- DocumentChunk 
- MCP Capability [tools/models.py:286-310](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L286-L310)
- MCP Capability Grant [tools/models.py:313-368](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L313-L368)
- mcp connection 
- MCP Discovery Run [tools/models.py:237-283](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L237-L283)
- Account Owner [auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62)
- Replay Position [realtime/service.py:219-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L219-L252)
- ReplayRecord 
- Task [tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

## Rules

The business rules of this feature are listed in [Business Rules: Connect and manage external data sources](fn-rules--cap-323e93ee) [_routes/common.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L131-L131) [chat/user_input.py:111-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/user_input.py#L111-L112).

## Open Questions

| Id | Question | Status |
|---|---|---|
| unk-capability_naming-5 | Which business capability do the labels of cap-323e93ee describe?  | open |

## Traceability

| Use case | Code |
|---|---|
| UC-REP-05 | `complete_google_authorization` [connectors/oauth_routes.py:583-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L583-L584) |
| UC-REP-06 | `complete_reddit_authorization` [connectors/reddit_oauth_routes.py:505-506](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L505-L506) |
| UC-REP-15 | `reddit_authorization_status` [connectors/reddit_oauth_routes.py:651-652](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/reddit_oauth_routes.py#L651-L652) |
| UC-REP-04 | `approve_action` [agents/routes.py:386-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L386-L387) |
| UC-REP-09 | `deny_action` [agents/routes.py:407-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L407-L408) |
| UC-REP-20 | `start_github_authorization` [_routes/oauth.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L52-L53) |
| UC-REP-03 | `acknowledge_github_reconnect` [_routes/oauth.py:416-417](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L416-L417) |
| UC-REP-19 | `start_backend_transition` [_routes/activation.py:1017-1018](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L1017-L1018) |
| UC-REP-08 | `deactivate_source` [_routes/activation.py:612-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L612-L613) |
| UC-REP-17 | `saveMcpConnection` [sources/mcp-api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L116-L116) |
| UC-REP-18 | `startAgentRun` [agents/api.ts:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L58-L58) |
| UC-REP-10 | `disableBuiltinSource` [sources/api.ts:1137-1137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1137-L1137) |
| UC-REP-12 | `disconnectRedditOAuth` [sources/api.ts:839-840](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L839-L840) |
| UC-REP-01 | `acceptPlan` [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) |
| UC-REP-02 | `acceptPlan` [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) |
| UC-REP-07 | `createMcpConnection` [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112) |
| UC-REP-11 | `disableMcpConnection` [sources/mcp-api.ts:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L144-L144) |
| UC-REP-13 | `discoverMcpConnection` [sources/mcp-api.ts:124-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L124-L124) |
| UC-REP-14 | `enableMcpConnection` [sources/mcp-api.ts:140-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L140-L140) |
| UC-REP-16 | `replaceMcpGrants` [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132) |
