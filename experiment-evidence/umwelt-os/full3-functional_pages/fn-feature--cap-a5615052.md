# Agent and automation access administration

## What It Is For

This feature gives owners one place to control how AI agents and scheduled automations act on their behalf. Owners set up specialist agent profiles, and each profile can allow up to 32 tools. Owners also review durable agent runs and can start or cancel them. Owners manage external tool connections, their access grants, and inbound clients. [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159) [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) An inbound client is created for a user's workspace with validated capabilities, bindings, and an expiry date, and it can have at most 20 capabilities. [sources/mcp-api.ts:175-175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L175-L175) [sources/mcp-model.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-model.ts#L178-L178) Owners can rotate a client's credentials while keeping its workspace access consistent. [sources/mcp-api.ts:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L184-L184) They can also revoke a client so it can no longer be used. [sources/mcp-api.ts:179-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L179-L179) Owners issue, rotate, or revoke the credentials that automations use to receive inbound triggers. [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159) [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) An audience value for these credentials can be up to 255 characters long. [tools/mcp_schemas.py:293-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L293-L293) Any signed-in user can start a blank task in the scheduled tasks workspace. [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154) When a scheduled task item is removed, the remaining order and its webhook credential stay consistent. [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159) The feature also enforces several built-in limits. [agents/schemas.py:86-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/schemas.py#L86-L86) [agents/models.py:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L396-L396)

## Who Uses It

- browser.owner_principal
- External client
- Timer

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-MCP-06 | Revoke inbound token | command | Any authenticated user [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159) |
| UC-MCP-07 | Delete scheduled tasks workspace item | command | Any authenticated user [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159) |
| UC-MCP-09 | [Update agent profile](fn-uc--UC-MCP-09) | command | Any authenticated user [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39) |
| UC-MCP-01 | Cancel agent run | command | Any authenticated user [agents/api.ts:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L89-L89) |
| UC-MCP-03 | Issue or rotate inbound token | command | Any authenticated user [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154) |
| UC-MCP-04 | Create blank scheduled task | command | Any authenticated user [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154) |
| UC-MCP-02 | Create an inbound MCP client | command | Any authenticated user [sources/mcp-api.ts:175-175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L175-L175) |
| UC-MCP-05 | Revoke an inbound MCP client | command | Any authenticated user [sources/mcp-api.ts:179-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L179-L179) |
| UC-MCP-08 | Rotate inbound MCP client credentials | command | Any authenticated user [sources/mcp-api.ts:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L184-L184) |
| UC-MCP-10 | View/Search mcp inbound client | query | Any authenticated user [sources/mcp-api.ts:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L108-L108) [sources/mcp-api.ts:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L128-L128) |

### UC-MCP-06: Revoke inbound token

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MCP-06 [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)
- Goal: Let an authenticated user revoke an inbound token used for automation webhooks. [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)
- Actors: Any authenticated user [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)
- Trigger: Any authenticated user chooses "Revoke inbound token" on Rule editor [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)
- Side effects (conditional): replay head, ReplayRecord [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)
- Confidence: inferred [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)

#### Preconditions

- Requires account write, workspace write. [automations/routes.py:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L248-L248) [automations/routes.py:249-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L249-L249)

#### Main Flow

1. Any authenticated user chooses Revoke inbound token in the Rule editor. [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)
2. The system checks the revocation request before any change is made. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system updates the automation webhook credential. [automations/routes.py:264-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L264-L264)
4. The system calculates the excess value, the final sequence, and the floor value. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
5. The system may create, delete, or update the replay head and replay record entries. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "Actual configured flag and original access fence are required". [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- If the condition is not met, the system shows "Replay batch exceeds its event limit". [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- If the condition is not met, the system shows "A typed replay draft is required". [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- If the condition is not met, the system shows "Replay draft principal does not match admission". [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- If the condition is not met, the system shows "Replay event exceeds its byte limit". [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- Internal checks: BR-GEN-1087, BR-GEN-1377, BR-GEN-1439, BR-GEN-1440, BR-GEN-1495, BR-GEN-1559, BR-GEN-1564, BR-GEN-1567, BR-GEN-1569, BR-GEN-2013, BR-GEN-2254, BR-GEN-2480, BR-GEN-3134, BR-GEN-3138, BR-GEN-3211, BR-GEN-830, BR-GEN-902, BR-GEN-921, BR-GEN-924 [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)

#### Postconditions

- The system updates the automation webhook credential. [automations/routes.py:264-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L264-L264)
- The system may create, delete, or update the replay head and replay record entries. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the feature-flag check is enabled and the multi-workspace setting is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1377: Rejected when the excess is greater than the maximum replay batch size or the remaining count is negative [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)
- BR-GEN-1439: The condition of this rule could not be worded in business terms. [realtime/service.py:661-662](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L661-L662)
- BR-GEN-1440: The condition of this rule could not be worded in business terms. [realtime/service.py:887-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L887-L893)
- BR-GEN-1495: Rejected when the replay head's sequence or floor sequence is out of bounds, the event count exceeds the maximum replay events, an epoch mismatch is present, or the stored event count or boundary sequences do not match the replay head [realtime/service.py:591-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L591-L601)
- BR-GEN-1559: Rejected with "A typed replay scope is required" when the scope is neither a workspace context nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope classes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1567: Rejected with "Workspace owner required" when the scope is a workspace context whose role is not owner and member access is not allowed [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1569: Rejected with "Private replay requires a typed owner scope" (condition: isinstance(scope, workspace context) and scope.role == "owner") [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341)
- BR-GEN-1676: Rejected with "Replay batch exceeds its event limit" when the number of replay drafts is greater than the replay batch limit [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- BR-GEN-1799: Rejected with "Replay event exceeds its byte limit" when the serialized replay event exceeds its byte limit [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- BR-GEN-2013: Rejected when no eligible key remains available to take an excess allocation [realtime/service.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L729-L730)
- BR-GEN-2123: Rejected with "A typed replay draft is required" when a replay draft is not a typed source, ingestion, knowledge or dashboard change [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- BR-GEN-214: Generation must be at least 1 [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a UUID, or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2480: Rejected with "Workspace owner required" when owner-only access is required and the scope is a workspace context whose role is not "owner" [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3118: Rejected with "Actual configured flag and original access fence are required" when the multi-workspace enabled setting is not a boolean or the access fence is not an access fence object [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the actor user identifier is not an integer or is not 1, for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3211: The condition of this rule could not be worded in business terms. [realtime/service.py:785-786](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L785-L786)
- BR-GEN-3237: Rejected with "Replay draft principal does not match admission" when any draft field value differs from the matching value in the principal [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- BR-GEN-3521: This calculation rule applies to a large set of listed operations and screens, but no rule text was supplied describing its logic. [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666)
- BR-GEN-3525: This calculation rule applies to a long list of memory, connector, approval, automation, brief, goal, task, agent and MCP operations. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659)
- BR-GEN-3527: The condition of this rule could not be worded in business terms. [github/sync.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/sync.py#L101-L101) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
- BR-GEN-3672: Floor sequence must be at least 1 [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228)
- BR-GEN-558: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-830: Rejected when the smallest retained replay window is negative, or the total replay events exceed the instance maximum [realtime/service.py:566-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L566-L567)
- BR-GEN-84: Connector state must be at most 48 characters long [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75)
- BR-GEN-902: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or the access fence's user differs from the actor, or the access fence's membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-921: Rejected with "Workspace access fence changed" when the current workspace access fence differs from the fence recorded at admission [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when the admin read-only lock policy applies, the lock is taken, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Rule editor [automations/rule-editor.tsx:138-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/rule-editor.tsx#L138-L191)

#### Test Scenarios

- [Test Scenarios: Agent and automation access administration](fn-tests--cap-a5615052) [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)



### UC-MCP-07: Delete scheduled tasks workspace item

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MCP-07 [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)
- Goal: Remove an item from the scheduled tasks workspace while keeping the remaining order and webhook credential consistent. [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)
- Actors: Any authenticated user [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)
- Trigger: Any authenticated user chooses "Delete" on Scheduled tasks workspace [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)
- Side effects (conditional): replay head, ReplayRecord [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)
- Confidence: inferred [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)

#### Preconditions

- Requires account write, workspace write. [automations/routes.py:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L248-L248) [automations/routes.py:249-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L249-L249)

#### Main Flow

1. An authenticated user chooses Delete on the Scheduled tasks workspace. [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)
2. The system checks the deletion request. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system updates the automation webhook credential. [automations/routes.py:264-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L264-L264)
4. The system calculates the target for excess, final sequence, and floor. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
5. The system may create, delete, or update the replay head and replay records. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the workspace ID is not a valid workspace ID, the request fails with "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the actor ID is not a positive whole number, the request fails with "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the membership revision is not a positive whole number, the request fails with "A positive membership revision is required". [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- If only one of source identity and source generation is supplied, the request fails with "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If a source ID is supplied, it must be a valid ID and the source generation must be a positive whole number, otherwise the request fails with "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the user ID is not a positive whole number, the request fails with "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "Actual configured flag and original access fence are required". [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- If the replay batch has more events than its limit, the request fails with "Replay batch exceeds its event limit". [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- If a replay draft is not one of the supported change types, the request fails with "A typed replay draft is required". [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- If the replay draft's principal does not match the admission, the request fails with "Replay draft principal does not match admission". [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- If a replay event is larger than its byte limit, the request fails with "Replay event exceeds its byte limit". [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- Internal checks: BR-GEN-1087, BR-GEN-1377, BR-GEN-1439, BR-GEN-1440, BR-GEN-1495, BR-GEN-1559, BR-GEN-1564, BR-GEN-1567, BR-GEN-1569, BR-GEN-2013, BR-GEN-2254, BR-GEN-2480, BR-GEN-3134, BR-GEN-3138, BR-GEN-3211, BR-GEN-830, BR-GEN-902, BR-GEN-921, BR-GEN-924 [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)

#### Postconditions

- The system updates the automation webhook credential. [automations/routes.py:264-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L264-L264)
- The system may create, delete, or update the replay head and replay records. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the feature-flag check is enabled and the multi-workspace setting is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1377: Rejected when the excess is greater than the maximum replay batch size or the remaining count is negative [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)
- BR-GEN-1439: The condition of this rule could not be worded in business terms. [realtime/service.py:661-662](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L661-L662)
- BR-GEN-1440: The condition of this rule could not be worded in business terms. [realtime/service.py:887-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L887-L893)
- BR-GEN-1495: Rejected when the replay head's sequence or floor sequence is out of bounds, the event count exceeds the maximum replay events, an epoch mismatch is present, or the stored event count or boundary sequences do not match the replay head [realtime/service.py:591-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L591-L601)
- BR-GEN-1559: Rejected with "A typed replay scope is required" when the scope is neither a workspace context nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope classes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1567: Rejected with "Workspace owner required" when the scope is a workspace context whose role is not owner and member access is not allowed [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1569: Rejected with "Private replay requires a typed owner scope" (condition: isinstance(scope, workspace context) and scope.role == "owner") [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341)
- BR-GEN-1676: Rejected with "Replay batch exceeds its event limit" when the number of replay drafts is greater than the replay batch limit [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- BR-GEN-1799: Rejected with "Replay event exceeds its byte limit" when the serialized replay event exceeds its byte limit [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- BR-GEN-2013: Rejected when no eligible key remains available to take an excess allocation [realtime/service.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L729-L730)
- BR-GEN-2123: Rejected with "A typed replay draft is required" when a replay draft is not a typed source, ingestion, knowledge or dashboard change [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- BR-GEN-214: Generation must be at least 1 [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a UUID, or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2480: Rejected with "Workspace owner required" when owner-only access is required and the scope is a workspace context whose role is not "owner" [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3118: Rejected with "Actual configured flag and original access fence are required" when the multi-workspace enabled setting is not a boolean or the access fence is not an access fence object [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the actor user identifier is not an integer or is not 1, for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3211: The condition of this rule could not be worded in business terms. [realtime/service.py:785-786](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L785-L786)
- BR-GEN-3237: Rejected with "Replay draft principal does not match admission" when any draft field value differs from the matching value in the principal [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- BR-GEN-3521: This calculation rule applies to a large set of listed operations and screens, but no rule text was supplied describing its logic. [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666)
- BR-GEN-3525: This calculation rule applies to a long list of memory, connector, approval, automation, brief, goal, task, agent and MCP operations. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659)
- BR-GEN-3527: The condition of this rule could not be worded in business terms. [github/sync.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/sync.py#L101-L101) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
- BR-GEN-3672: Floor sequence must be at least 1 [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228)
- BR-GEN-558: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-830: Rejected when the smallest retained replay window is negative, or the total replay events exceed the instance maximum [realtime/service.py:566-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L566-L567)
- BR-GEN-84: Connector state must be at most 48 characters long [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75)
- BR-GEN-902: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or the access fence's user differs from the actor, or the access fence's membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-921: Rejected with "Workspace access fence changed" when the current workspace access fence differs from the fence recorded at admission [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when the admin read-only lock policy applies, the lock is taken, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Scheduled tasks workspace [automations/scheduled-tasks.tsx:507-507](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/scheduled-tasks.tsx#L507-L507)

#### Test Scenarios

- [Test Scenarios: Agent and automation access administration](fn-tests--cap-a5615052) [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)



### UC-MCP-01: Cancel agent run

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MCP-01 [agents/api.ts:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L89-L89)
- Goal: The system checks a condition that the request must meet. [agents/api.ts:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L89-L89)
- Actors: Any authenticated user [agents/api.ts:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L89-L89)
- Trigger: Any authenticated user chooses "Discard changes" on Agent settings workspace [agents/api.ts:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L89-L89)
- Confidence: inferred [agents/api.ts:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L89-L89)

#### Preconditions

- Requires account write, default workspace write. [agents/routes.py:256-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L256-L256) [agents/routes.py:257-257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L257-L257)

#### Main Flow

1. Any authenticated user opens Agent settings workspace and chooses "Discard changes". [agents/api.ts:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L89-L89)
2. If the response cannot be read, the system checks whether the workspace is no longer current. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. After the response is read, the system checks again whether the workspace is no longer current. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response reports a successful result. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the condition is not met, the system shows "invariant violated: unexpected type for flag". [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)

#### Business Rules

- BR-GEN-2134: Rejected with "invariant violated: unexpected type for flag" when the multi-workspace setting is not a boolean [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Agent settings workspace [agents/agent-settings.tsx:72-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/agent-settings.tsx#L72-L101)

#### Test Scenarios

- [Test Scenarios: Agent and automation access administration](fn-tests--cap-a5615052) [agents/api.ts:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L89-L89)



### UC-MCP-03: Issue or rotate inbound token

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MCP-03 [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)
- Goal: The system creates/updates AutomationWebhookCredential. [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)
- Actors: Any authenticated user [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)
- Trigger: Any authenticated user chooses "Issue / rotate inbound token" on Rule editor [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)
- Side effects (conditional): replay head, ReplayRecord [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)
- Confidence: inferred [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)

#### Preconditions

- Requires account write, workspace write. [automations/routes.py:194-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L194-L194) [automations/routes.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L195-L195)

#### Main Flow

1. An authenticated user chooses to issue or rotate the inbound token from the rule editor. [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)
2. The system checks the request before any change is made. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system creates or updates the automation webhook credential. [automations/routes.py:224-224](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L224-L224) [automations/routes.py:226-230](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L226-L230)
4. The system works out the excess count, the final sequence, and the floor value. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
5. The system may update, create, or delete the replay position and replay record for the workspace. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- The request fails with the message "A valid workspace ID is required" when the workspace identifier is not valid. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- The request fails with the message "A positive actor ID is required" when the acting user identifier is not valid. [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- The request fails with the message "A positive membership revision is required" when the membership revision is not valid. [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- The request fails with the message "Source identity and generation must be supplied together" when only one of the two is given. [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- The request fails with the message "A valid source ID and positive generation are required" when the source ID or generation is not valid. [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- The request fails with the message "A positive actor ID is required" when the user identifier is not valid. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- The request fails with the message "A valid workspace and membership role are required" when the workspace or role is not valid. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- The request fails with the message "Actual configured flag and original access fence are required" when the configured flag or access fence is missing or not valid. [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- If the condition is not met, the system shows "Replay batch exceeds its event limit". [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- If the condition is not met, the system shows "A typed replay draft is required". [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- If the condition is not met, the system shows "Replay draft principal does not match admission". [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- If the condition is not met, the system shows "Replay event exceeds its byte limit". [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- Internal checks: BR-GEN-1087, BR-GEN-1377, BR-GEN-1439, BR-GEN-1440, BR-GEN-1495, BR-GEN-1559, BR-GEN-1564, BR-GEN-1567, BR-GEN-1569, BR-GEN-2013, BR-GEN-2254, BR-GEN-2335, BR-GEN-2480, BR-GEN-3134, BR-GEN-3138, BR-GEN-3211, BR-GEN-830, BR-GEN-902, BR-GEN-921, BR-GEN-924 [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)

#### Postconditions

- The system creates or updates the automation webhook credential. [automations/routes.py:224-224](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L224-L224) [automations/routes.py:226-230](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L226-L230)
- The system may update, create, or delete the replay position and replay record for the workspace. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the feature-flag check is enabled and the multi-workspace setting is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1377: Rejected when the excess is greater than the maximum replay batch size or the remaining count is negative [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)
- BR-GEN-1439: The condition of this rule could not be worded in business terms. [realtime/service.py:661-662](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L661-L662)
- BR-GEN-1440: The condition of this rule could not be worded in business terms. [realtime/service.py:887-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L887-L893)
- BR-GEN-1495: Rejected when the replay head's sequence or floor sequence is out of bounds, the event count exceeds the maximum replay events, an epoch mismatch is present, or the stored event count or boundary sequences do not match the replay head [realtime/service.py:591-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L591-L601)
- BR-GEN-1559: Rejected with "A typed replay scope is required" when the scope is neither a workspace context nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope classes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1567: Rejected with "Workspace owner required" when the scope is a workspace context whose role is not owner and member access is not allowed [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1569: Rejected with "Private replay requires a typed owner scope" (condition: isinstance(scope, workspace context) and scope.role == "owner") [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341)
- BR-GEN-1676: Rejected with "Replay batch exceeds its event limit" when the number of replay drafts is greater than the replay batch limit [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- BR-GEN-1799: Rejected with "Replay event exceeds its byte limit" when the serialized replay event exceeds its byte limit [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- BR-GEN-20: Call webhook action alias must match the required format [automations/schemas.py:217-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L217-L217) [automations/routes.py:367-367](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L367-L367)
- BR-GEN-2013: Rejected when no eligible key remains available to take an excess allocation [realtime/service.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L729-L730)
- BR-GEN-2123: Rejected with "A typed replay draft is required" when a replay draft is not a typed source, ingestion, knowledge or dashboard change [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- BR-GEN-214: Generation must be at least 1 [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a UUID, or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2335: Rejected with "Inbound token is invalid" when the inbound token is empty or longer than 512 characters [tools/mcp_credentials.py:88-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_credentials.py#L88-L89)
- BR-GEN-2480: Rejected with "Workspace owner required" when owner-only access is required and the scope is a workspace context whose role is not "owner" [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3118: Rejected with "Actual configured flag and original access fence are required" when the multi-workspace enabled setting is not a boolean or the access fence is not an access fence object [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the actor user identifier is not an integer or is not 1, for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3211: The condition of this rule could not be worded in business terms. [realtime/service.py:785-786](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L785-L786)
- BR-GEN-3237: Rejected with "Replay draft principal does not match admission" when any draft field value differs from the matching value in the principal [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- BR-GEN-3521: This calculation rule applies to a large set of listed operations and screens, but no rule text was supplied describing its logic. [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666)
- BR-GEN-3525: This calculation rule applies to a long list of memory, connector, approval, automation, brief, goal, task, agent and MCP operations. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659)
- BR-GEN-3527: The condition of this rule could not be worded in business terms. [github/sync.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/sync.py#L101-L101) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
- BR-GEN-3672: Floor sequence must be at least 1 [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228)
- BR-GEN-497: Inbound token is invalid [providers/news.py:488-488](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/news.py#L488-L488) [tools/mcp_credentials.py:88-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_credentials.py#L88-L89)
- BR-GEN-558: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-830: Rejected when the smallest retained replay window is negative, or the total replay events exceed the instance maximum [realtime/service.py:566-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L566-L567)
- BR-GEN-84: Connector state must be at most 48 characters long [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75)
- BR-GEN-902: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or the access fence's user differs from the actor, or the access fence's membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-921: Rejected with "Workspace access fence changed" when the current workspace access fence differs from the fence recorded at admission [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when the admin read-only lock policy applies, the lock is taken, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Rule editor [automations/rule-editor.tsx:138-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/rule-editor.tsx#L138-L191)

#### Test Scenarios

- [Test Scenarios: Agent and automation access administration](fn-tests--cap-a5615052) [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)



### UC-MCP-04: Create blank scheduled task

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MCP-04 [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)
- Goal: Let any authenticated user start a blank task in the Scheduled tasks workspace. [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)
- Actors: Any authenticated user [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)
- Trigger: Any authenticated user chooses "Blank task" on Scheduled tasks workspace [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)
- Side effects (conditional): replay head, ReplayRecord [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)
- Confidence: inferred [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)

#### Preconditions

- Requires account write, workspace write. [automations/routes.py:194-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L194-L194) [automations/routes.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L195-L195)

#### Main Flow

1. Any authenticated user chooses Blank task in the Scheduled tasks workspace. [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)
2. The system checks the request before it proceeds. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system creates or updates the automation webhook credential. [automations/routes.py:224-224](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L224-L224) [automations/routes.py:226-230](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L226-L230)
4. The system calculates the excess, final sequence, and floor target. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
5. The system may create, delete, or update replay head and replay record entries. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- The system returns "A valid workspace ID is required" when the workspace identifier is not a valid UUID. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- The system returns "A positive actor ID is required" when the actor identifier is not a positive whole number. [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- The system returns "A positive membership revision is required" when the membership revision is not a positive whole number. [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- The system returns "Source identity and generation must be supplied together" when only one of the source identity or source generation is provided. [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- The system returns "A valid source ID and positive generation are required" when the source ID is invalid or the generation is not a positive whole number. [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- The system returns "A positive actor ID is required" when the user identifier is not a positive whole number. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "Actual configured flag and original access fence are required". [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- The system returns "Replay batch exceeds its event limit" when the batch contains more events than allowed. [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- The system returns "A typed replay draft is required" when a draft is not one of the supported replay types. [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- The system returns "Replay draft principal does not match admission" when a draft's principal differs from the admitted principal. [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- The system returns "Replay event exceeds its byte limit" when a serialized replay event is larger than allowed. [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- Internal checks: BR-GEN-1087, BR-GEN-1377, BR-GEN-1439, BR-GEN-1440, BR-GEN-1495, BR-GEN-1559, BR-GEN-1564, BR-GEN-1567, BR-GEN-1569, BR-GEN-2013, BR-GEN-2254, BR-GEN-2335, BR-GEN-2480, BR-GEN-3134, BR-GEN-3138, BR-GEN-3211, BR-GEN-830, BR-GEN-902, BR-GEN-921, BR-GEN-924 [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)

#### Postconditions

- The system creates or updates the automation webhook credential. [automations/routes.py:224-224](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L224-L224) [automations/routes.py:226-230](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L226-L230)
- The system may create, delete, or update replay head and replay record entries. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the feature-flag check is enabled and the multi-workspace setting is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1377: Rejected when the excess is greater than the maximum replay batch size or the remaining count is negative [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)
- BR-GEN-1439: The condition of this rule could not be worded in business terms. [realtime/service.py:661-662](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L661-L662)
- BR-GEN-1440: The condition of this rule could not be worded in business terms. [realtime/service.py:887-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L887-L893)
- BR-GEN-1495: Rejected when the replay head's sequence or floor sequence is out of bounds, the event count exceeds the maximum replay events, an epoch mismatch is present, or the stored event count or boundary sequences do not match the replay head [realtime/service.py:591-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L591-L601)
- BR-GEN-1559: Rejected with "A typed replay scope is required" when the scope is neither a workspace context nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope classes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1567: Rejected with "Workspace owner required" when the scope is a workspace context whose role is not owner and member access is not allowed [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1569: Rejected with "Private replay requires a typed owner scope" (condition: isinstance(scope, workspace context) and scope.role == "owner") [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341)
- BR-GEN-1676: Rejected with "Replay batch exceeds its event limit" when the number of replay drafts is greater than the replay batch limit [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- BR-GEN-1799: Rejected with "Replay event exceeds its byte limit" when the serialized replay event exceeds its byte limit [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- BR-GEN-20: Call webhook action alias must match the required format [automations/schemas.py:217-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L217-L217) [automations/routes.py:367-367](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L367-L367)
- BR-GEN-2013: Rejected when no eligible key remains available to take an excess allocation [realtime/service.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L729-L730)
- BR-GEN-2123: Rejected with "A typed replay draft is required" when a replay draft is not a typed source, ingestion, knowledge or dashboard change [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- BR-GEN-214: Generation must be at least 1 [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a UUID, or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2335: Rejected with "Inbound token is invalid" when the inbound token is empty or longer than 512 characters [tools/mcp_credentials.py:88-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_credentials.py#L88-L89)
- BR-GEN-2480: Rejected with "Workspace owner required" when owner-only access is required and the scope is a workspace context whose role is not "owner" [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3118: Rejected with "Actual configured flag and original access fence are required" when the multi-workspace enabled setting is not a boolean or the access fence is not an access fence object [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the actor user identifier is not an integer or is not 1, for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3211: The condition of this rule could not be worded in business terms. [realtime/service.py:785-786](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L785-L786)
- BR-GEN-3237: Rejected with "Replay draft principal does not match admission" when any draft field value differs from the matching value in the principal [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- BR-GEN-3521: This calculation rule applies to a large set of listed operations and screens, but no rule text was supplied describing its logic. [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666)
- BR-GEN-3525: This calculation rule applies to a long list of memory, connector, approval, automation, brief, goal, task, agent and MCP operations. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659)
- BR-GEN-3527: The condition of this rule could not be worded in business terms. [github/sync.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/sync.py#L101-L101) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
- BR-GEN-3672: Floor sequence must be at least 1 [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228)
- BR-GEN-497: Inbound token is invalid [providers/news.py:488-488](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/news.py#L488-L488) [tools/mcp_credentials.py:88-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_credentials.py#L88-L89)
- BR-GEN-558: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-830: Rejected when the smallest retained replay window is negative, or the total replay events exceed the instance maximum [realtime/service.py:566-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L566-L567)
- BR-GEN-84: Connector state must be at most 48 characters long [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75)
- BR-GEN-902: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or the access fence's user differs from the actor, or the access fence's membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-921: Rejected with "Workspace access fence changed" when the current workspace access fence differs from the fence recorded at admission [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when the admin read-only lock policy applies, the lock is taken, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Scheduled tasks workspace [automations/scheduled-tasks.tsx:507-507](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/scheduled-tasks.tsx#L507-L507)

#### Test Scenarios

- [Test Scenarios: Agent and automation access administration](fn-tests--cap-a5615052) [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)



### UC-MCP-02: Create an inbound MCP client

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MCP-02 [sources/mcp-api.ts:175-175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L175-L175)
- Goal: Give an authenticated user a secure inbound MCP client with validated capabilities, bindings, and expiry for their workspace. [sources/mcp-api.ts:175-175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L175-L175)
- Actors: Any authenticated user [sources/mcp-api.ts:175-175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L175-L175)
- Trigger: Any authenticated user starts "Create an inbound MCP client" on Settings mcp page [sources/mcp-api.ts:175-175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L175-L175)
- Side effects (conditional): replay head, ReplayRecord [sources/mcp-api.ts:175-175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L175-L175)
- Confidence: inferred [sources/mcp-api.ts:175-175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L175-L175)

> Note: +3 more in the rule catalogue [sources/mcp-api.ts:175-175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L175-L175)

#### Main Flow

1. Any authenticated user starts creating an inbound MCP client from the MCP settings page. [sources/mcp-api.ts:175-175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L175-L175)
2. The system checks that the inbound capability scope stays within its size limit, that each capability label is valid, and that the client has unique bindings and a future expiry. [tools/mcp_schemas.py:320-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L320-L321) [tools/mcp_schemas.py:316-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L316-L319)
3. The system saves the new inbound MCP client. [tools/mcp_repository.py:867-867](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L867-L867)
4. The system works out the excess amount and the final sequence, rounding down. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
5. The system may create, delete, or update replay head and replay record entries. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "Inbound capability scope exceeds its aggregate size limit". [tools/mcp_schemas.py:320-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L320-L321)
- If the condition is not met, the system shows "Inbound capability labels must be nonempty strings of at most 80 characters". [tools/mcp_schemas.py:316-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L316-L319)
- If the condition is not met, the system shows "Inbound client needs unique bindings and a future expiry". [tools/mcp_schemas.py:308-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L308-L311)
- If the condition is not met, the system shows "Inbound client expiry must include a timezone". [tools/mcp_schemas.py:305-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L305-L306)
- If the condition is not met, the system shows "Inbound client scopes must be unique". [tools/mcp_schemas.py:312-315](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L312-L315)
- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "Actual configured flag and original access fence are required". [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- If the condition is not met, the system shows "Replay batch exceeds its event limit". [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- Internal checks: BR-GEN-1087, BR-GEN-1377, BR-GEN-1439, BR-GEN-1440, BR-GEN-1495, BR-GEN-1559, BR-GEN-1564, BR-GEN-1567, BR-GEN-1568, BR-GEN-1569, BR-GEN-2013, BR-GEN-2254, BR-GEN-2335, BR-GEN-2480, BR-GEN-3134, BR-GEN-3138, BR-GEN-3211, BR-GEN-830, BR-GEN-902, BR-GEN-921, BR-GEN-924, BR-OWN-105, BR-OWN-61 [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)

#### Postconditions

- The system saves the new inbound MCP client. [tools/mcp_repository.py:867-867](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L867-L867)
- The system may create, delete, or update replay head and replay record entries. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the feature-flag check is enabled and the multi-workspace setting is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1377: Rejected when the excess is greater than the maximum replay batch size or the remaining count is negative [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)
- BR-GEN-1439: The condition of this rule could not be worded in business terms. [realtime/service.py:661-662](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L661-L662)
- BR-GEN-1440: The condition of this rule could not be worded in business terms. [realtime/service.py:887-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L887-L893)
- BR-GEN-1495: Rejected when the replay head's sequence or floor sequence is out of bounds, the event count exceeds the maximum replay events, an epoch mismatch is present, or the stored event count or boundary sequences do not match the replay head [realtime/service.py:591-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L591-L601)
- BR-GEN-1559: Rejected with "A typed replay scope is required" when the scope is neither a workspace context nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope classes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1567: Rejected with "Workspace owner required" when the scope is a workspace context whose role is not owner and member access is not allowed [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1568: Rejected with "Workspace owner required" when the scope is a workspace context whose role is not owner [relationships/_common.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/_common.py#L50-L51) [documents/_scope.py:34-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_scope.py#L34-L35)
- BR-GEN-1569: Rejected with "Private replay requires a typed owner scope" (condition: isinstance(scope, workspace context) and scope.role == "owner") [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341)
- BR-GEN-1676: Rejected with "Replay batch exceeds its event limit" when the number of replay drafts is greater than the replay batch limit [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- BR-GEN-1799: Rejected with "Replay event exceeds its byte limit" when the serialized replay event exceeds its byte limit [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- BR-GEN-2013: Rejected when no eligible key remains available to take an excess allocation [realtime/service.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L729-L730)
- BR-GEN-2123: Rejected with "A typed replay draft is required" when a replay draft is not a typed source, ingestion, knowledge or dashboard change [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- BR-GEN-214: Generation must be at least 1 [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a UUID, or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2335: Rejected with "Inbound token is invalid" when the inbound token is empty or longer than 512 characters [tools/mcp_credentials.py:88-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_credentials.py#L88-L89)
- BR-GEN-2480: Rejected with "Workspace owner required" when owner-only access is required and the scope is a workspace context whose role is not "owner" [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3118: Rejected with "Actual configured flag and original access fence are required" when the multi-workspace enabled setting is not a boolean or the access fence is not an access fence object [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the actor user identifier is not an integer or is not 1, for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3211: The condition of this rule could not be worded in business terms. [realtime/service.py:785-786](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L785-L786)
- BR-GEN-3237: Rejected with "Replay draft principal does not match admission" when any draft field value differs from the matching value in the principal [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- BR-GEN-3521: This calculation rule applies to a large set of listed operations and screens, but no rule text was supplied describing its logic. [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666)
- BR-GEN-3525: This calculation rule applies to a long list of memory, connector, approval, automation, brief, goal, task, agent and MCP operations. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659)
- BR-GEN-3527: The condition of this rule could not be worded in business terms. [github/sync.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/sync.py#L101-L101) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
- BR-GEN-3672: Floor sequence must be at least 1 [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228)
- BR-GEN-497: Inbound token is invalid [providers/news.py:488-488](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/news.py#L488-L488) [tools/mcp_credentials.py:88-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_credentials.py#L88-L89)
- BR-GEN-558: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227)
- BR-GEN-593: Source ids may contain at most 100 items [tools/mcp_schemas.py:295-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L295-L295) [news/schemas.py:14-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L14-L14)
- BR-GEN-701: Tool invocation version must be between 1 and 40 characters long [tools/mcp_schemas.py:285-285](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L285-L285) [tools/routes.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L51-L51)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-830: Rejected when the smallest retained replay window is negative, or the total replay events exceed the instance maximum [realtime/service.py:566-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L566-L567)
- BR-GEN-84: Connector state must be at most 48 characters long [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75)
- BR-GEN-902: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or the access fence's user differs from the actor, or the access fence's membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-921: Rejected with "Workspace access fence changed" when the current workspace access fence differs from the fence recorded at admission [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when the admin read-only lock policy applies, the lock is taken, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-MCP-02: Audience must be at most 255 characters long [tools/mcp_schemas.py:293-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L293-L293)
- BR-MCP-05: Discovery persist capabilities may contain at most 200 items [tools/mcp_schemas.py:147-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L147-L147) [tools/mcp_schemas.py:296-296](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L296-L296)
- BR-MCP-07: Invalid workspace name [tools/mcp_schemas.py:284-284](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L284-L284) [tools/mcp_schemas.py:292-292](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L292-L292)
- BR-MCP-08: Revision must be at least 1 [tools/mcp_schemas.py:354-354](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L354-L354) [tools/models.py:380-380](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L380-L380)
- BR-MCP-09: Schema fingerprint must match the required format [tools/mcp_schemas.py:286-286](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L286-L286)
- BR-MCP-10: Tool bindings must be between 1 and 50 characters long [tools/mcp_schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L294-L294)
- BR-MCP-11: Tool bindings must be between 1 and 50 characters long [tools/mcp_schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L294-L294)
- BR-MCP-12: Slack_version_invalid [tools/mcp_schemas.py:285-285](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L285-L285) [providers/workspace_apps.py:434-435](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/workspace_apps.py#L434-L435)
- BR-MCP-14: Rejected with "Inbound capability labels must be nonempty strings of at most 80 characters" when any inbound capability label is empty or longer than 80 characters [tools/mcp_schemas.py:316-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L316-L319)
- BR-MCP-19: Rejected with "Inbound client scopes must be unique" when the source IDs contain duplicates or the capabilities contain duplicates [tools/mcp_schemas.py:312-315](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L312-L315)
- BR-MCP-27: Rejected with "Inbound client needs unique bindings and a future expiry" when the expiry is at or before the current time, or the tool bindings contain duplicate combinations of name, version and schema fingerprint [tools/mcp_schemas.py:308-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L308-L311)
- BR-MCP-28: Rejected with "Inbound client expiry must include a timezone" when the expiry has no timezone or no UTC offset [tools/mcp_schemas.py:305-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L305-L306)
- BR-MCP-29: Rejected with "Inbound capability scope exceeds its aggregate size limit" when the combined UTF-8 byte length of the inbound capability labels exceeds 1_024 bytes [tools/mcp_schemas.py:320-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L320-L321)
- BR-MCP-37: Token hash must pass its custom check [tools/models.py:379-379](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L379-L379)
- BR-OTH-23: Rule name must be between 1 and 160 characters long [tools/mcp_schemas.py:284-284](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L284-L284) [dashboard/schemas.py:42-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L42-L42)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Settings mcp page [mcp/page.tsx:4-6](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/sources/mcp/page.tsx#L4-L6)

#### Test Scenarios

- [Test Scenarios: Agent and automation access administration](fn-tests--cap-a5615052) [sources/mcp-api.ts:175-175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L175-L175)

#### Open Questions

- +3 more in the rule catalogue [sources/mcp-api.ts:175-175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L175-L175)



### UC-MCP-05: Revoke an inbound MCP client

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MCP-05 [sources/mcp-api.ts:179-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L179-L179)
- Goal: Let any authenticated user revoke an inbound MCP client from the MCP settings page so that it can no longer be used. [sources/mcp-api.ts:179-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L179-L179)
- Actors: Any authenticated user [sources/mcp-api.ts:179-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L179-L179)
- Trigger: Any authenticated user starts "Revoke an inbound MCP client" on Settings mcp page [sources/mcp-api.ts:179-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L179-L179)
- Side effects (conditional): replay head, ReplayRecord [sources/mcp-api.ts:179-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L179-L179)
- Confidence: inferred [sources/mcp-api.ts:179-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L179-L179)

#### Main Flow

1. Any authenticated user starts "revoke mcp inbound client mcp inbound client" on Settings mcp page. [sources/mcp-api.ts:179-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L179-L179)
2. The system checks that the request does not break this rule: A valid workspace ID is required; A valid workspace owner is required. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
3. The system updates mcp inbound client. [tools/mcp_repository.py:953-954](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L953-L954)
4. The system calculates the target excess and final sequence, using floor rounding. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
5. The system may create, delete, or update replay head and replay record entries. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

- The request fails with 'A valid workspace ID is required' when the workspace ID is not a valid identifier. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- The request fails with 'A positive actor ID is required' when the acting user ID is not a positive whole number. [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- The request fails with 'A positive membership revision is required' when the membership revision is not a positive whole number. [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- The request fails with 'Source identity and generation must be supplied together' when only one of the source identity or source generation is provided. [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- The request fails with 'A valid source ID and positive generation are required' when the source ID is invalid or the source generation is not a positive whole number. [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- The request fails with 'A positive actor ID is required' when the user ID is not a positive whole number. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "Inbound MCP client not found". [tools/mcp_repository.py:950-951](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L950-L951)
- If the condition is not met, the system shows "Actual configured flag and original access fence are required". [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- The request fails with 'Replay batch exceeds its event limit' when the batch contains more events than allowed. [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- If the condition is not met, the system shows "A typed replay draft is required". [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- The request fails with 'Replay draft principal does not match admission' when a replay draft's principal differs from the admitted principal. [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- The request fails with 'Replay event exceeds its byte limit' when a serialized replay event is larger than the allowed size. [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- Internal checks: BR-GEN-1087, BR-GEN-1377, BR-GEN-1439, BR-GEN-1440, BR-GEN-1495, BR-GEN-1559, BR-GEN-1564, BR-GEN-1567, BR-GEN-1568, BR-GEN-1569, BR-GEN-2013, BR-GEN-2254, BR-GEN-2480, BR-GEN-3134, BR-GEN-3138, BR-GEN-3211, BR-GEN-830, BR-GEN-902, BR-GEN-921, BR-GEN-924, BR-OWN-105, BR-OWN-61 [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)

#### Postconditions

- The system updates mcp inbound client. [tools/mcp_repository.py:953-954](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L953-L954)
- The system may create, delete, or update replay head and replay record entries. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the feature-flag check is enabled and the multi-workspace setting is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1377: Rejected when the excess is greater than the maximum replay batch size or the remaining count is negative [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)
- BR-GEN-1439: The condition of this rule could not be worded in business terms. [realtime/service.py:661-662](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L661-L662)
- BR-GEN-1440: The condition of this rule could not be worded in business terms. [realtime/service.py:887-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L887-L893)
- BR-GEN-1495: Rejected when the replay head's sequence or floor sequence is out of bounds, the event count exceeds the maximum replay events, an epoch mismatch is present, or the stored event count or boundary sequences do not match the replay head [realtime/service.py:591-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L591-L601)
- BR-GEN-1559: Rejected with "A typed replay scope is required" when the scope is neither a workspace context nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope classes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1567: Rejected with "Workspace owner required" when the scope is a workspace context whose role is not owner and member access is not allowed [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1568: Rejected with "Workspace owner required" when the scope is a workspace context whose role is not owner [relationships/_common.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/_common.py#L50-L51) [documents/_scope.py:34-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_scope.py#L34-L35)
- BR-GEN-1569: Rejected with "Private replay requires a typed owner scope" (condition: isinstance(scope, workspace context) and scope.role == "owner") [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341)
- BR-GEN-1676: Rejected with "Replay batch exceeds its event limit" when the number of replay drafts is greater than the replay batch limit [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- BR-GEN-1799: Rejected with "Replay event exceeds its byte limit" when the serialized replay event exceeds its byte limit [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- BR-GEN-2013: Rejected when no eligible key remains available to take an excess allocation [realtime/service.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L729-L730)
- BR-GEN-2123: Rejected with "A typed replay draft is required" when a replay draft is not a typed source, ingestion, knowledge or dashboard change [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- BR-GEN-214: Generation must be at least 1 [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a UUID, or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2480: Rejected with "Workspace owner required" when owner-only access is required and the scope is a workspace context whose role is not "owner" [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3118: Rejected with "Actual configured flag and original access fence are required" when the multi-workspace enabled setting is not a boolean or the access fence is not an access fence object [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the actor user identifier is not an integer or is not 1, for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3211: The condition of this rule could not be worded in business terms. [realtime/service.py:785-786](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L785-L786)
- BR-GEN-3237: Rejected with "Replay draft principal does not match admission" when any draft field value differs from the matching value in the principal [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- BR-GEN-3521: This calculation rule applies to a large set of listed operations and screens, but no rule text was supplied describing its logic. [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666)
- BR-GEN-3525: This calculation rule applies to a long list of memory, connector, approval, automation, brief, goal, task, agent and MCP operations. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659)
- BR-GEN-3527: The condition of this rule could not be worded in business terms. [github/sync.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/sync.py#L101-L101) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
- BR-GEN-3672: Floor sequence must be at least 1 [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228)
- BR-GEN-558: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227)
- BR-GEN-701: Tool invocation version must be between 1 and 40 characters long [tools/mcp_schemas.py:285-285](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L285-L285) [tools/routes.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L51-L51)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-830: Rejected when the smallest retained replay window is negative, or the total replay events exceed the instance maximum [realtime/service.py:566-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L566-L567)
- BR-GEN-84: Connector state must be at most 48 characters long [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75)
- BR-GEN-902: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or the access fence's user differs from the actor, or the access fence's membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-921: Rejected with "Workspace access fence changed" when the current workspace access fence differs from the fence recorded at admission [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when the admin read-only lock policy applies, the lock is taken, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-MCP-07: Invalid workspace name [tools/mcp_schemas.py:284-284](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L284-L284) [tools/mcp_schemas.py:292-292](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L292-L292)
- BR-MCP-08: Revision must be at least 1 [tools/mcp_schemas.py:354-354](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L354-L354) [tools/models.py:380-380](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L380-L380)
- BR-MCP-09: Schema fingerprint must match the required format [tools/mcp_schemas.py:286-286](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L286-L286)
- BR-MCP-12: Slack_version_invalid [tools/mcp_schemas.py:285-285](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L285-L285) [providers/workspace_apps.py:434-435](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/workspace_apps.py#L434-L435)
- BR-MCP-26: Rejected with "Inbound MCP client not found" when no inbound MCP client matches the requested client within the caller's workspace and ownership scope [tools/mcp_repository.py:1155-1156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L1155-L1156) [tools/mcp_repository.py:950-951](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L950-L951)
- BR-MCP-37: Token hash must pass its custom check [tools/models.py:379-379](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L379-L379)
- BR-OTH-23: Rule name must be between 1 and 160 characters long [tools/mcp_schemas.py:284-284](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L284-L284) [dashboard/schemas.py:42-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L42-L42)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Settings mcp page [mcp/page.tsx:4-6](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/sources/mcp/page.tsx#L4-L6)

#### Test Scenarios

- [Test Scenarios: Agent and automation access administration](fn-tests--cap-a5615052) [sources/mcp-api.ts:179-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L179-L179)



### UC-MCP-08: Rotate inbound MCP client credentials

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MCP-08 [sources/mcp-api.ts:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L184-L184)
- Goal: Let an authenticated user rotate an inbound MCP client's credentials while keeping its workspace access and revision state consistent. [sources/mcp-api.ts:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L184-L184)
- Actors: Any authenticated user [sources/mcp-api.ts:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L184-L184)
- Trigger: Any authenticated user starts "Rotate inbound MCP client credentials" on Settings mcp page [sources/mcp-api.ts:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L184-L184)
- Side effects (conditional): replay head, ReplayRecord [sources/mcp-api.ts:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L184-L184)
- Confidence: inferred [sources/mcp-api.ts:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L184-L184)

> Note: +2 more in the rule catalogue [sources/mcp-api.ts:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L184-L184)

#### Main Flow

1. An authenticated user starts the rotate inbound MCP client action from the Settings MCP page. [sources/mcp-api.ts:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L184-L184)
2. The system checks that the request does not break this rule: A valid workspace ID is required; A valid workspace owner is required; Inbound client audience requires canonical reissue. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
3. The system creates or updates the inbound MCP client record. [tools/mcp_repository.py:896-897](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L896-L897) [tools/mcp_repository.py:912-912](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L912-L912)
4. The system calculates the excess target, the final sequence, and the floor value. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
5. The system may create, delete, or update replay head and replay record entries. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "Inbound MCP client not found". [tools/mcp_repository.py:1155-1156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L1155-L1156)
- If the condition is not met, the system shows "Inbound client audience requires canonical reissue". [tools/mcp_management_routes.py:627-630](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L627-L630)
- If the condition is not met, the system shows "Inbound MCP client not found". [tools/mcp_repository.py:887-888](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L887-L888)
- If the condition is not met, the system shows "Inbound client is changed, revoked, or expired". [tools/mcp_repository.py:889-894](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L889-L894)
- If the condition is not met, the system shows "Actual configured flag and original access fence are required". [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- If the condition is not met, the system shows "Replay batch exceeds its event limit". [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- If the condition is not met, the system shows "A typed replay draft is required". [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- Internal checks: BR-GEN-1087, BR-GEN-1377, BR-GEN-1439, BR-GEN-1440, BR-GEN-1495, BR-GEN-1559, BR-GEN-1564, BR-GEN-1567, BR-GEN-1568, BR-GEN-1569, BR-GEN-2013, BR-GEN-2254, BR-GEN-2335, BR-GEN-2480, BR-GEN-3134, BR-GEN-3138, BR-GEN-3211, BR-GEN-830, BR-GEN-902, BR-GEN-921, BR-GEN-924, BR-OWN-105, BR-OWN-61 [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)

#### Postconditions

- The system creates or updates the inbound MCP client record. [tools/mcp_repository.py:896-897](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L896-L897) [tools/mcp_repository.py:912-912](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L912-L912)
- The system may create, delete, or update replay head and replay record entries. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the feature-flag check is enabled and the multi-workspace setting is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1377: Rejected when the excess is greater than the maximum replay batch size or the remaining count is negative [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)
- BR-GEN-1439: The condition of this rule could not be worded in business terms. [realtime/service.py:661-662](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L661-L662)
- BR-GEN-1440: The condition of this rule could not be worded in business terms. [realtime/service.py:887-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L887-L893)
- BR-GEN-1495: Rejected when the replay head's sequence or floor sequence is out of bounds, the event count exceeds the maximum replay events, an epoch mismatch is present, or the stored event count or boundary sequences do not match the replay head [realtime/service.py:591-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L591-L601)
- BR-GEN-1559: Rejected with "A typed replay scope is required" when the scope is neither a workspace context nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope classes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1567: Rejected with "Workspace owner required" when the scope is a workspace context whose role is not owner and member access is not allowed [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1568: Rejected with "Workspace owner required" when the scope is a workspace context whose role is not owner [relationships/_common.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/_common.py#L50-L51) [documents/_scope.py:34-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_scope.py#L34-L35)
- BR-GEN-1569: Rejected with "Private replay requires a typed owner scope" (condition: isinstance(scope, workspace context) and scope.role == "owner") [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341)
- BR-GEN-1676: Rejected with "Replay batch exceeds its event limit" when the number of replay drafts is greater than the replay batch limit [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- BR-GEN-1799: Rejected with "Replay event exceeds its byte limit" when the serialized replay event exceeds its byte limit [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- BR-GEN-2013: Rejected when no eligible key remains available to take an excess allocation [realtime/service.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L729-L730)
- BR-GEN-2123: Rejected with "A typed replay draft is required" when a replay draft is not a typed source, ingestion, knowledge or dashboard change [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- BR-GEN-214: Generation must be at least 1 [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a UUID, or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2335: Rejected with "Inbound token is invalid" when the inbound token is empty or longer than 512 characters [tools/mcp_credentials.py:88-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_credentials.py#L88-L89)
- BR-GEN-2480: Rejected with "Workspace owner required" when owner-only access is required and the scope is a workspace context whose role is not "owner" [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3118: Rejected with "Actual configured flag and original access fence are required" when the multi-workspace enabled setting is not a boolean or the access fence is not an access fence object [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the actor user identifier is not an integer or is not 1, for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3211: The condition of this rule could not be worded in business terms. [realtime/service.py:785-786](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L785-L786)
- BR-GEN-3237: Rejected with "Replay draft principal does not match admission" when any draft field value differs from the matching value in the principal [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- BR-GEN-3521: This calculation rule applies to a large set of listed operations and screens, but no rule text was supplied describing its logic. [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666)
- BR-GEN-3525: This calculation rule applies to a long list of memory, connector, approval, automation, brief, goal, task, agent and MCP operations. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659)
- BR-GEN-3527: The condition of this rule could not be worded in business terms. [github/sync.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/sync.py#L101-L101) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
- BR-GEN-3672: Floor sequence must be at least 1 [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228)
- BR-GEN-497: Inbound token is invalid [providers/news.py:488-488](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/news.py#L488-L488) [tools/mcp_credentials.py:88-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_credentials.py#L88-L89)
- BR-GEN-558: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227)
- BR-GEN-701: Tool invocation version must be between 1 and 40 characters long [tools/mcp_schemas.py:285-285](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L285-L285) [tools/routes.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L51-L51)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-830: Rejected when the smallest retained replay window is negative, or the total replay events exceed the instance maximum [realtime/service.py:566-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L566-L567)
- BR-GEN-84: Connector state must be at most 48 characters long [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75)
- BR-GEN-902: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or the access fence's user differs from the actor, or the access fence's membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-921: Rejected with "Workspace access fence changed" when the current workspace access fence differs from the fence recorded at admission [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when the admin read-only lock policy applies, the lock is taken, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-MCP-07: Invalid workspace name [tools/mcp_schemas.py:284-284](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L284-L284) [tools/mcp_schemas.py:292-292](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L292-L292)
- BR-MCP-08: Revision must be at least 1 [tools/mcp_schemas.py:354-354](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L354-L354) [tools/models.py:380-380](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L380-L380)
- BR-MCP-09: Schema fingerprint must match the required format [tools/mcp_schemas.py:286-286](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L286-L286)
- BR-MCP-12: Slack_version_invalid [tools/mcp_schemas.py:285-285](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L285-L285) [providers/workspace_apps.py:434-435](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/workspace_apps.py#L434-L435)
- BR-MCP-15: Rejected with "Inbound client audience requires canonical reissue" when the inbound client audience differs from the MCP runtime audience [tools/mcp_management_routes.py:627-630](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L627-L630)
- BR-MCP-22: Rejected with "Inbound MCP client not found" when the inbound MCP client lookup returns no record [tools/mcp_repository.py:887-888](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L887-L888)
- BR-MCP-23: Rejected with "Inbound client is changed, revoked, or expired" when the inbound client's revision differs from the expected revision, or the client has been revoked, or the client has expired [tools/mcp_repository.py:889-894](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L889-L894)
- BR-MCP-26: Rejected with "Inbound MCP client not found" when no inbound MCP client matches the requested client within the caller's workspace and ownership scope [tools/mcp_repository.py:1155-1156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L1155-L1156) [tools/mcp_repository.py:950-951](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L950-L951)
- BR-MCP-37: Token hash must pass its custom check [tools/models.py:379-379](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L379-L379)
- BR-OTH-23: Rule name must be between 1 and 160 characters long [tools/mcp_schemas.py:284-284](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L284-L284) [dashboard/schemas.py:42-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L42-L42)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Settings mcp page [mcp/page.tsx:4-6](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/sources/mcp/page.tsx#L4-L6)

#### Test Scenarios

- [Test Scenarios: Agent and automation access administration](fn-tests--cap-a5615052) [sources/mcp-api.ts:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L184-L184)

#### Open Questions

- +2 more in the rule catalogue [sources/mcp-api.ts:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L184-L184)



### UC-MCP-10: View/Search mcp inbound client

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MCP-10 [sources/mcp-api.ts:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L108-L108) [sources/mcp-api.ts:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L128-L128)
- Goal: not stated [sources/mcp-api.ts:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L108-L108) [sources/mcp-api.ts:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L128-L128)
- Actors: Any authenticated user [sources/mcp-api.ts:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L108-L108) [sources/mcp-api.ts:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L128-L128)
- Trigger: Any authenticated user starts "View/Search mcp inbound client" on Settings mcp page [sources/mcp-api.ts:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L108-L108) [sources/mcp-api.ts:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L128-L128)
- Confidence: inferred [sources/mcp-api.ts:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L108-L108) [sources/mcp-api.ts:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L128-L128)

> Note: flow may be incomplete [sources/mcp-api.ts:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L108-L108) [sources/mcp-api.ts:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L128-L128)

#### Preconditions

- Requires account, workspace read. [tools/routes.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L80-L80)

#### Main Flow

1. Any authenticated user starts "View/Search mcp inbound client" on Settings mcp page. [sources/mcp-api.ts:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L108-L108) [sources/mcp-api.ts:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L128-L128)
2. The system checks that the request does not break this rule: A valid workspace ID is required. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
3. The system validates the request. [tools/models.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L163-L163)
4. The system checks that the request does not break this rule: MCP connection catalog exceeds its 100-connection limit. [tools/mcp_management_routes.py:84-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L84-L88)
5. The system validates the request. [tools/mcp_schemas.py:253-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L253-L253) [tools/models.py:321-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L321-L321)
6. The system checks that the request does not break this rule: Workspace owner required. [tools/routes.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L83-L84)
7. The system reads ModuleLifecycleRecord. [settings/lifecycle.py:75-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L75-L82)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "MCP connection catalog exceeds its 100-connection limit". [tools/mcp_management_routes.py:84-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L84-L88)
- If the condition is not met, the system shows "Workspace owner required". [tools/routes.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L83-L84)
- Internal checks: BR-GEN-1087, BR-GEN-1564, BR-GEN-1568, BR-GEN-2254, BR-GEN-2480, BR-GEN-3134, BR-GEN-3138, BR-GEN-924, BR-OTH-119, BR-OTH-74, BR-OWN-105, BR-OWN-61 [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)

#### Business Rules

- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the feature-flag check is enabled and the multi-workspace setting is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope classes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1568: Rejected with "Workspace owner required" when the scope is a workspace context whose role is not owner [relationships/_common.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/_common.py#L50-L51) [documents/_scope.py:34-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_scope.py#L34-L35)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a UUID, or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2480: Rejected with "Workspace owner required" when owner-only access is required and the scope is a workspace context whose role is not "owner" [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the actor user identifier is not an integer or is not 1, for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3711: Mcp connection timeout seconds has a value limit [tools/models.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L163-L163)
- BR-GEN-701: Tool invocation version must be between 1 and 40 characters long [tools/mcp_schemas.py:285-285](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L285-L285) [tools/routes.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L51-L51)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-889: Rejected with "Workspace owner required" when the requester's scope role is not owner [tools/routes.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L83-L84)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when the admin read-only lock policy applies, the lock is taken, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-MCP-07: Invalid workspace name [tools/mcp_schemas.py:284-284](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L284-L284) [tools/mcp_schemas.py:292-292](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L292-L292)
- BR-MCP-08: Revision must be at least 1 [tools/mcp_schemas.py:354-354](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L354-L354) [tools/models.py:380-380](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L380-L380)
- BR-MCP-09: Schema fingerprint must match the required format [tools/mcp_schemas.py:286-286](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L286-L286)
- BR-MCP-12: Slack_version_invalid [tools/mcp_schemas.py:285-285](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L285-L285) [providers/workspace_apps.py:434-435](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/workspace_apps.py#L434-L435)
- BR-MCP-25: Rejected with "MCP connection catalog exceeds its 100-connection limit" (condition: repository.list_connections raises McpConflict) [tools/mcp_management_routes.py:84-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L84-L88)
- BR-MCP-37: Token hash must pass its custom check [tools/models.py:379-379](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L379-L379)
- BR-MEM-130: Purpose must pass its custom check [tools/models.py:321-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L321-L321)
- BR-MEM-131: Risk must pass its custom check [tools/models.py:323-323](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L323-L323)
- BR-MEM-32: Reviewed profile hash must match the required format [tools/mcp_schemas.py:253-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L253-L253)
- BR-OTH-119: Rejected with "Module {descriptor.id} has missing dependencies" when any module has dependencies or optional dependencies that are missing from the registry [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115)
- BR-OTH-23: Rule name must be between 1 and 160 characters long [tools/mcp_schemas.py:284-284](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L284-L284) [dashboard/schemas.py:42-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L42-L42)
- BR-OTH-74: Rejected with "Duplicate module id" when the module ID is already in the registry [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Settings mcp page [mcp/page.tsx:4-6](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/sources/mcp/page.tsx#L4-L6)

#### Test Scenarios

- [Test Scenarios: Agent and automation access administration](fn-tests--cap-a5615052) [sources/mcp-api.ts:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L108-L108) [sources/mcp-api.ts:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L128-L128)

#### Open Questions

- flow may be incomplete [sources/mcp-api.ts:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L108-L108) [sources/mcp-api.ts:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L128-L128)


> Coverage: the analysed code path for this use case is incomplete.


## Screens

| Screen | Route |
|---|---|
| Agent settings workspace [agents/agent-settings.tsx:72-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/agent-settings.tsx#L72-L101) | — |
| Rule editor [automations/rule-editor.tsx:138-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/rule-editor.tsx#L138-L191) | — |
| Settings mcp page [mcp/page.tsx:4-6](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/sources/mcp/page.tsx#L4-L6) | — |
| Use chat send handle send  | — |

## Data

- Agent Profile [agents/models.py:381-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L381-L387)
- Agent Profile Version [agents/models.py:430-468](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L430-L468)
- AutomationWebhookCredential 
- mcp inbound client [tools/models.py:371-417](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L371-L417)
- ModuleLifecycleRecord 
- replay head [realtime/service.py:219-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L219-L252)
- ReplayRecord 
- Data Source [sources/models.py:26-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/models.py#L26-L73)

## Rules

The business rules of this feature are listed in [Business Rules: Agent and automation access administration](fn-rules--cap-a5615052) [agents/schemas.py:86-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/schemas.py#L86-L86) [agents/models.py:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L396-L396).

## Traceability

| Use case | Code |
|---|---|
| UC-MCP-06 | `revokeWebhookCredential` [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159) |
| UC-MCP-07 | `revokeWebhookCredential` [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159) |
| UC-MCP-09 | `updateAgentProfile` [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39) |
| UC-MCP-01 | `cancelAgentRun` [agents/api.ts:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L89-L89) |
| UC-MCP-03 | `issueWebhookCredential` [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154) |
| UC-MCP-04 | `issueWebhookCredential` [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154) |
| UC-MCP-02 | `createMcpInboundClient` [sources/mcp-api.ts:175-175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L175-L175) |
| UC-MCP-05 | `revokeMcpInboundClient` [sources/mcp-api.ts:179-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L179-L179) |
| UC-MCP-08 | `rotateMcpInboundClient` [sources/mcp-api.ts:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L184-L184) |
| UC-MCP-10 | — [sources/mcp-api.ts:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L108-L108) [sources/mcp-api.ts:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L128-L128) [sources/mcp-api.ts:148-148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L148-L148) [sources/mcp-api.ts:152-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L152-L152) |
