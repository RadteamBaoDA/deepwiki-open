# UC-MCP-09: Update agent profile

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-MCP-09 [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39)
- Goal: The system creates/updates Agent Profile. [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39)
- Actors: Any authenticated user [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39)
- Trigger: Any authenticated user chooses "Save profile" on Agent settings workspace [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39)
- Side effects (conditional): replay head, ReplayRecord [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39)
- Confidence: inferred [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39)

> Note: +9 more in the rule catalogue [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39)
> Note: flow may be incomplete [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39)

## Preconditions

- Requires account write, default workspace write. [agents/routes.py:180-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L180-L180) [agents/routes.py:181-181](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L181-L181)

## Main Flow

1. The user chooses Save profile on the agent settings workspace to update the agent profile. [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system reads the module lifecycle record and the data source records. [settings/lifecycle.py:75-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L75-L82) [sources/_tools.py:399-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_tools.py#L399-L405)
4. The system creates or updates the agent profile. [agents/specialists.py:368-369](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L368-L369) [agents/specialists.py:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L370-L370)
5. The system reads the stored agent profile version. [agents/specialists.py:375-376](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L375-L376)
6. The system calculates the excess and the final sequence, rounded down to the floor value. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
7. The system may create, delete, or update the replay head and replay records. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

## Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the condition is not met, the system shows "invariant violated: unexpected type for flag". [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)
- If the condition is not met, the system shows "Agent profile changed; reload before saving". [agents/specialists.py:326-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L326-L327)
- If the condition is not met, the system shows "Agent prompt exceeds the size limit". [agents/specialists.py:328-329](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L328-L329)
- If the condition is not met, the system shows "Selected tool contract is no longer available". [agents/specialists.py:332-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L332-L335)
- If the condition is not met, the system shows "This profile cannot request external actions". [agents/specialists.py:336-340](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L336-L340)
- If the condition is not met, the system shows "This profile cannot use task or goal tools". [agents/specialists.py:341-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L341-L344)
- If the condition is not met, the system shows "Only the Supervisor profile may delegate". [agents/specialists.py:345-346](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L345-L346)
- If the condition is not met, the system shows "This profile cannot use automation tools". [agents/specialists.py:347-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L347-L350)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "An explicit Source scope is required". [sources/_scope.py:20-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_scope.py#L20-L21)
- If the condition is not met, the system shows "Workspace owner required". [sources/_scope.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_scope.py#L22-L23)
- If the condition is not met, the system shows "Admin workspace access is read-only". [sources/_scope.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_scope.py#L66-L67)
- Internal checks: BR-GEN-1377, BR-GEN-1439, BR-GEN-1440, BR-GEN-1495, BR-GEN-1559, BR-GEN-1560, BR-GEN-1567, BR-GEN-1569, BR-GEN-2013, BR-GEN-2255, BR-GEN-2256, BR-GEN-2841, BR-GEN-2907, BR-GEN-2910, BR-GEN-3135, BR-GEN-3136, BR-GEN-3137, BR-GEN-3211, BR-GEN-802, BR-GEN-828, BR-GEN-830, BR-GEN-902, BR-GEN-921, BR-OTH-119, BR-OTH-74 [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668) [realtime/service.py:661-662](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L661-L662)

## Postconditions

- The system creates or updates the agent profile. [agents/specialists.py:368-369](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L368-L369) [agents/specialists.py:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L370-L370)
- The system may create, delete, or update the replay head and replay records. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

## Business Rules

- BR-GEN-1377: Rejected when the excess is greater than the maximum replay batch size or the remaining count is negative [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)
- BR-GEN-1439: The condition of this rule could not be worded in business terms. [realtime/service.py:661-662](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L661-L662)
- BR-GEN-1440: The condition of this rule could not be worded in business terms. [realtime/service.py:887-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L887-L893)
- BR-GEN-1495: Rejected when the replay head's sequence or floor sequence is out of bounds, the event count exceeds the maximum replay events, an epoch mismatch is present, or the stored event count or boundary sequences do not match the replay head [realtime/service.py:591-601](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L591-L601)
- BR-GEN-1557: Rejected with "An explicit Source scope is required" when the scope is neither a workspace context, an admin workspace read context, nor an internal job scope [sources/_scope.py:20-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_scope.py#L20-L21)
- BR-GEN-1559: Rejected with "A typed replay scope is required" when the scope is neither a workspace context nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1560: Rejected with "An explicit Agents workspace scope is required" when the scope is neither a workspace context nor an internal job scope [agents/access.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L46-L47)
- BR-GEN-1567: Rejected with "Workspace owner required" when the scope is a workspace context whose role is not owner and member access is not allowed [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1568: Rejected with "Workspace owner required" when the scope is a workspace context whose role is not owner [relationships/_common.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/_common.py#L50-L51) [documents/_scope.py:34-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_scope.py#L34-L35)
- BR-GEN-1569: Rejected with "Private replay requires a typed owner scope" (condition: isinstance(scope, workspace context) and scope.role == "owner") [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341)
- BR-GEN-1676: Rejected with "Replay batch exceeds its event limit" when the number of replay drafts is greater than the replay batch limit [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- BR-GEN-1799: Rejected with "Replay event exceeds its byte limit" when the serialized replay event exceeds its byte limit [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- BR-GEN-1866: Rejected with "Admin workspace access is read-only" when a lock is requested for an admin workspace read context [relationships/_common.py:54-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/_common.py#L54-L55) [sources/_scope.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_scope.py#L66-L67)
- BR-GEN-2013: Rejected when no eligible key remains available to take an excess allocation [realtime/service.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L729-L730)
- BR-GEN-2123: Rejected with "A typed replay draft is required" when a replay draft is not a typed source, ingestion, knowledge or dashboard change [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- BR-GEN-2134: Rejected with "invariant violated: unexpected type for flag" when the multi-workspace setting is not a boolean [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)
- BR-GEN-214: Generation must be at least 1 [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a UUID, or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2841: Rejected with "Workspace owner required" when the workspace context's role is not owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3118: Rejected with "Actual configured flag and original access fence are required" when the multi-workspace enabled setting is not a boolean or the access fence is not an access fence object [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- BR-GEN-3121: Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace enabled flag is not a boolean [agents/access.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L50-L51) [timeline/seed.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/seed.py#L24-L25)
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
- BR-GEN-802: Rejected with "Cursor must be unpadded" when the cursor value contains "=" padding [core/pagination.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/pagination.py#L22-L23) [documents/_versions.py:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_versions.py#L247-L248)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-830: Rejected when the smallest retained replay window is negative, or the total replay events exceed the instance maximum [realtime/service.py:566-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L566-L567)
- BR-GEN-84: Connector state must be at most 48 characters long [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75)
- BR-GEN-902: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or the access fence's user differs from the actor, or the access fence's membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-921: Rejected with "Workspace access fence changed" when the current workspace access fence differs from the fence recorded at admission [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-MCP-01: Agent Profile allowed tools may contain at most 32 items [agents/schemas.py:86-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/schemas.py#L86-L86) [agents/models.py:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L396-L396)
- BR-MCP-06: Agent Profile expected revision must be at least 0 [agents/schemas.py:83-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/schemas.py#L83-L83)
- BR-MCP-13: Rejected with "This profile cannot request external actions" when the selected tools include the webhook send tool and the profile is neither supervisor nor research [agents/specialists.py:336-340](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L336-L340)
- BR-MCP-16: Rejected with "Only the Supervisor profile may delegate" when the handoff tool is among the chosen tools and the profile is not the supervisor profile [agents/specialists.py:345-346](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L345-L346)
- BR-MCP-17: Rejected when the cursor is longer than 1024 characters or contains an equals sign [sources/_export.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_export.py#L57-L58) [memory/_privacy_cleanup.py:758-759](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L758-L759)
- BR-MCP-18: Rejected with "Agent prompt exceeds the size limit" when the UTF-8 encoded agent prompt is longer than 32,000 bytes [agents/specialists.py:328-329](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L328-L329)
- BR-MCP-20: Rejected with "Selected tool contract is no longer available" when the selected tool names contain duplicates, or any selected tool contract does not match the currently available contract for that tool name [agents/specialists.py:332-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L332-L335)
- BR-MCP-21: Rejected with "Source tool page size is outside its supported bound" [sources/_tools.py:380-381](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_tools.py#L380-L381)
- BR-MCP-24: Rejected with "Agent profile changed; reload before saving" when the expected revision of the agent profile differs from its current revision [agents/specialists.py:326-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L326-L327)
- BR-MCP-30: Rejected with "Source scope contains an inactive source" when the source IDs returned for the source scope differ from the selected source IDs (only when `patch.source_ids`) [agents/specialists.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L364-L365)
- BR-MCP-31: Rejected with "This profile cannot use automation tools" (condition: {item["name"] for item in chosen} & AUTOMATION_PROFILE_TOOLS and profile_id != AUTOMATION_PROFILE_ID) [agents/specialists.py:347-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L347-L350)
- BR-MCP-32: Rejected with "This profile cannot use task or goal tools" (condition: {item["name"] for item in chosen} & INTERNAL_PROFILE_TOOLS and profile_id not in INTERNAL_WRITE_PROFILES) [agents/specialists.py:341-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L341-L344)
- BR-OTH-08: Policy gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-OTH-119: Rejected with "Module {descriptor.id} has missing dependencies" when any module has dependencies or optional dependencies that are missing from the registry [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115)
- BR-OTH-74: Rejected with "Duplicate module id" when the module ID is already in the registry [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

## Screens

- Agent settings workspace [agents/agent-settings.tsx:72-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/agent-settings.tsx#L72-L101)

## Test Scenarios

- [Test Scenarios: Agent and automation access administration](fn-tests--cap-a5615052) [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39)

## Open Questions

- +9 more in the rule catalogue [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39)
- flow may be incomplete [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39)

## Traceability

| Item | Code |
|---|---|
| S1 | `updateAgentProfile` [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39) |
| S2 | `apiRequest` [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [agents/schemas.py:86-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/schemas.py#L86-L86) [agents/schemas.py:83-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/schemas.py#L83-L83) [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75) [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73) [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227) |
| S3 | `get_disabled_modules` [settings/lifecycle.py:75-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L75-L82) [sources/_tools.py:399-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_tools.py#L399-L405) |
| S4 | `update_profile_in_uow` [agents/specialists.py:368-369](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L368-L369) [agents/specialists.py:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L370-L370) |
| S5 | `update_profile_in_uow` [agents/specialists.py:375-376](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L375-L376) |
| S6 | `_plan_retention` [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663) [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666) |
| S7 | `_lock_retention_heads` [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816) [realtime/service.py:873-882](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L873-L882) [realtime/service.py:883-883](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L883-L883) |
| E1 | `apiRequest` [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) |
| E2 | `_flag` [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53) |
| E3 | `update_profile_in_uow` [agents/specialists.py:326-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L326-L327) |
| E4 | `update_profile_in_uow` [agents/specialists.py:328-329](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L328-L329) |
| E5 | `update_profile_in_uow` [agents/specialists.py:332-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L332-L335) |
| E6 | `update_profile_in_uow` [agents/specialists.py:336-340](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L336-L340) |
| E7 | `update_profile_in_uow` [agents/specialists.py:341-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L341-L344) |
| E8 | `update_profile_in_uow` [agents/specialists.py:345-346](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L345-L346) |
| E9 | `update_profile_in_uow` [agents/specialists.py:347-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L347-L350) |
| E10 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) |
| E11 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) |
| E12 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) |
| E13 | `_require_source_owner` [sources/_scope.py:20-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_scope.py#L20-L21) |
| E14 | `_require_source_owner` [sources/_scope.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_scope.py#L22-L23) |
| E15 | `_admit_source_scope` [sources/_scope.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_scope.py#L66-L67) |
| UC-MCP-09 | `updateAgentProfile` [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39) |

> Coverage: the analysed code path for this use case is incomplete.
